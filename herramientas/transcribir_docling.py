"""Transcribe el material del curso (PDF/HTML) a Markdown con Docling.

Uso (desde la raíz del repo, en Windows o Linux con docling instalado):

    python tools/transcribir_docling.py [--solo PATRON] [--sin-ocr] [--forzar]

- Lee docs/context/presentaciones/ y escribe un .md por documento en
  docs/context/md/, con un encabezado "## Página N" por página para que
  ninguna diapositiva se pierda en silencio.
- El OCR (RapidOCR) solo actúa sobre las zonas de imagen: recupera pies de
  figura y código pegado como captura. --sin-ocr lo apaga.
- Es reanudable: salta lo ya transcrito salvo que se pase --forzar.
- Nunca guarda una conversión parcial: si Docling pierde páginas, el
  documento queda registrado como error en _transcripcion.json.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / "docs" / "context" / "presentaciones"
DESTINO = RAIZ / "docs" / "context" / "md"
REGISTRO = DESTINO / "_transcripcion.json"

# Manuales de referencia de miles de páginas: no se transcriben aunque
# alguien los copie a la carpeta de origen.
OMITIR = {"Manual_x86.pdf", "gdb.pdf", "X86NasmBook.pdf"}
MIN_CARACTERES = 40  # por debajo, la página se marca como gráfica
MARCA_FIGURA = "<!-- figura -->"


def nombre_salida(rel: Path) -> str:
    semana = next((p for p in rel.parts if p.lower().startswith("semana_")), None)
    pref = f"S{int(semana.split('_')[1]):02d}_" if semana else ""
    # Sin tildes ni símbolos: el nombre sirve de clave para citar, [nombre, p. N].
    ascii_ = unicodedata.normalize("NFKD", rel.stem).encode("ascii", "ignore").decode()
    base = re.sub(r"[^A-Za-z0-9\-]+", "_", ascii_).strip("_")
    return f"{pref}{base}.md"


_TILDES = {
    "a": "á", "e": "é", "i": "í", "ı": "í", "o": "ó", "u": "ú",
    "A": "Á", "E": "É", "I": "Í", "O": "Ó", "U": "Ú",
}  # fmt: skip


def reparar_tildes(texto: str) -> str:
    """Une los acentos sueltos de los PDF hechos con LaTeX sin T1.

    Esos PDF guardan "capítulo" como "cap´ıtulo" y "diseño" como "dise˜no".
    """
    texto = re.sub(r"´\s?([aeiouıAEIOU])", lambda m: _TILDES[m.group(1)], texto)
    texto = re.sub(r"˜\s?n", "ñ", texto)
    texto = re.sub(r"˜\s?N", "Ñ", texto)
    texto = re.sub(r"¨\s?u", "ü", texto)
    # Acentos que quedaron flotando lejos de su letra: se descartan.
    texto = re.sub(r"[ \t]?[´˜¨](?=\s|$)", "", texto, flags=re.MULTILINE)
    return texto.replace("ı", "i")


def construir_convertidor(ocr: bool, hilos: int):
    from docling.backend.pypdfium2_backend import PyPdfiumDocumentBackend
    from docling.datamodel.base_models import InputFormat
    from docling.datamodel.pipeline_options import PdfPipelineOptions
    from docling.datamodel.settings import settings
    from docling.document_converter import DocumentConverter, PdfFormatOption

    try:
        from docling.datamodel.accelerator_options import (
            AcceleratorDevice,
            AcceleratorOptions,
        )
    except ImportError:  # versiones anteriores de docling
        from docling.datamodel.pipeline_options import (
            AcceleratorDevice,
            AcceleratorOptions,
        )

    # Con poca RAM libre, el backend por defecto y los lotes de 4 páginas
    # lanzan std::bad_alloc y Docling descarta páginas sin avisar. El backend
    # pypdfium2 y los lotes de una página lo evitan.
    settings.perf.page_batch_size = 1

    op = PdfPipelineOptions()
    op.do_ocr = ocr
    op.do_table_structure = True
    op.generate_picture_images = False
    op.generate_page_images = False
    op.images_scale = 1.0
    op.accelerator_options = AcceleratorOptions(
        num_threads=hilos, device=AcceleratorDevice.CPU
    )
    for campo in ("layout_batch_size", "table_batch_size", "ocr_batch_size"):
        if hasattr(op, campo):
            setattr(op, campo, 1)
    if hasattr(op, "queue_max_size"):
        op.queue_max_size = 2
    return DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(
                pipeline_options=op, backend=PyPdfiumDocumentBackend
            )
        }
    )


def a_markdown(doc, es_pdf: bool) -> tuple[str, int, list[int]]:
    """Devuelve (markdown, n_paginas, paginas_sin_texto)."""
    if not es_pdf:
        return doc.export_to_markdown(image_placeholder=MARCA_FIGURA), 0, []
    paginas = sorted(doc.pages.keys())
    partes, vacias = [], []
    for n in paginas:
        texto = doc.export_to_markdown(
            page_no=n, image_placeholder=MARCA_FIGURA
        ).strip()
        util = texto.replace(MARCA_FIGURA, "").strip()
        if len(util) < MIN_CARACTERES:
            vacias.append(n)
            texto = (
                texto + "\n\n" if texto else ""
            ) + "_(página gráfica: sin texto extraíble)_"
        partes.append(f"## Página {n}\n\n{texto}")
    return "\n\n---\n\n".join(partes), len(paginas), vacias


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--solo", help="subcadena que debe aparecer en la ruta")
    ap.add_argument("--sin-ocr", action="store_true")
    ap.add_argument("--forzar", action="store_true")
    ap.add_argument("--hilos", type=int, default=4)
    args = ap.parse_args()
    ocr = not args.sin_ocr

    DESTINO.mkdir(parents=True, exist_ok=True)
    registro = (
        json.loads(REGISTRO.read_text(encoding="utf-8")) if REGISTRO.exists() else {}
    )

    cola = []
    for p in sorted(ORIGEN.rglob("*")):
        if p.suffix.lower() not in {".pdf", ".html"} or p.name in OMITIR:
            continue
        rel = p.relative_to(ORIGEN)
        if args.solo and args.solo.lower() not in rel.as_posix().lower():
            continue
        salida = DESTINO / nombre_salida(rel)
        if salida.exists() and not args.forzar:
            continue
        cola.append((p, rel, salida))

    print(f"{len(cola)} documentos por transcribir (ocr={ocr})", flush=True)
    if not cola:
        return 0

    conv = construir_convertidor(ocr, args.hilos)
    errores = 0
    for i, (p, rel, salida) in enumerate(cola, 1):
        t0 = time.time()
        try:
            res = conv.convert(str(p))
            estado = getattr(res.status, "name", str(res.status))
            if estado != "SUCCESS":
                detalle = "; ".join(
                    str(getattr(e, "error_message", e))[:80] for e in res.errors[:3]
                )
                raise RuntimeError(f"estado {estado}: {detalle}")
            md, n_pag, vacias = a_markdown(res.document, p.suffix.lower() == ".pdf")
            md = reparar_tildes(md)
        except Exception as e:  # noqa: BLE001
            errores += 1
            print(f"[{i}/{len(cola)}] ERROR {rel}: {e}", flush=True)
            registro[rel.as_posix()] = {"error": str(e)}
            REGISTRO.write_text(
                json.dumps(registro, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            continue
        dt = time.time() - t0
        cab = (
            f"<!-- Fuente: docs/context/presentaciones/{rel.as_posix()} | Docling, ocr={ocr} -->\n"
            f"# {rel.stem}\n\n"
        )
        salida.write_text(cab + md + "\n", encoding="utf-8")
        registro[rel.as_posix()] = {
            "md": salida.name,
            "paginas": n_pag,
            "sin_texto": vacias,
            "segundos": round(dt, 1),
            "ocr": ocr,
        }
        REGISTRO.write_text(
            json.dumps(registro, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        ritmo = f"{dt / n_pag:.1f} s/pág" if n_pag else "html"
        print(
            f"[{i}/{len(cola)}] {rel} -> {salida.name} | {n_pag} pág | {dt:.0f} s ({ritmo}) | sin texto: {vacias}",
            flush=True,
        )
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
