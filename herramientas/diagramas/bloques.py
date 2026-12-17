#!/usr/bin/env python3
"""Diagramas de bloques de la jerarquía de memoria (SVG puro, sin dependencias).

    python herramientas/diagramas/bloques.py             # escribe los .svg en docs/jerarquia_memoria/diagramas/
    python herramientas/diagramas/bloques.py --png       # además los exporta a .png con Edge/Chrome (headless)

Convenciones de dibujo
  * el datapath fluye de izquierda a derecha, solo con líneas rectas horizontales o verticales (90°)
  * flecha hacia la derecha = petición (req) · flecha hacia la izquierda = respuesta (rsp)
  * cada flecha lleva "señal: tipo_t"; los tipos están definidos en docs/jerarquia_memoria/README.md
  * azul = instrucciones · verde = datos · violeta = compartido · naranja = memoria principal
  * caja punteada = hardware abstraído (fuera de la jerarquía de memoria o por definir)

Para cambiar un tamaño o un nombre, edite los textos de nivel1() / nivel2() y vuelva a ejecutar.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

SANS = "Segoe UI, Helvetica, Arial, sans-serif"
MONO = "Consolas, 'Courier New', monospace"
INK, MUTED, FAINT = "#1f2937", "#6b7280", "#9ca3af"

# tipo: (relleno, trazo)
ESTILOS = {
    "instr": ("#eef4ff", "#2b59c3"),
    "datos": ("#ecf8ef", "#2f7d46"),
    "compartida": ("#f4effb", "#7a3fb0"),
    "memoria": ("#fff3e6", "#c26a12"),
    "neutro": ("#ffffff", INK),
}


class Lienzo:
    def __init__(self, ancho: int, alto: int):
        self.w, self.h = ancho, alto
        self.partes: list[str] = []
        self.colores_flecha: set[str] = set()

    # ----------------------------------------------------------------- primitivas
    def texto(self, x, y, s, size=13, peso="normal", color=INK, anchor="start", mono=False):
        fam = MONO if mono else SANS
        self.partes.append(
            f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{peso}" '
            f'fill="{color}" text-anchor="{anchor}">{escape(s)}</text>'
        )

    def caja(self, x, y, w, h, titulo, lineas=(), tipo="neutro", size_titulo=17):
        fondo, trazo = ESTILOS[tipo]
        self.partes.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fondo}" stroke="{trazo}" stroke-width="1.8"/>'
        )
        self.partes.append(f'<rect x="{x}" y="{y}" width="5" height="{h}" fill="{trazo}"/>')
        self.texto(x + 18, y + 27, titulo, size_titulo, "700", trazo)
        for i, ln in enumerate(lineas):
            self.texto(x + 18, y + 52 + i * 20, ln, 11.5, color=INK, mono=True)

    def mini(self, x, y, w, h, titulo, tipo):
        fondo, trazo = ESTILOS[tipo]
        self.partes.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fondo}" stroke="{trazo}" stroke-width="1.5"/>'
        )
        self.texto(x + w / 2, y + h / 2 + 4.5, titulo, 12, "600", trazo, "middle")

    def abstracto(self, x, y, w, h, titulo, nota=None, size=13.5):
        self.partes.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="url(#rayas)" stroke="{FAINT}" '
            f'stroke-width="1.5" stroke-dasharray="6 4"/>'
        )
        notas = [] if nota is None else ([nota] if isinstance(nota, str) else list(nota))
        base = y + h / 2 - 8 * len(notas) + 5
        self.texto(x + w / 2, base, titulo, size, "600", MUTED, "middle")
        for i, t in enumerate(notas):
            self.texto(x + w / 2, base + 20 + i * 16, t, 11, color=MUTED, anchor="middle")

    def contenedor(self, x, y, w, h, titulo, color=MUTED):
        self.partes.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="{color}" '
            f'stroke-width="1.4" stroke-dasharray="3 5"/>'
        )
        self.texto(x + 16, y + 24, titulo, 12.5, "600", color)

    def flecha(self, x1, y1, x2, y2, color=INK, grosor=3.0, doble=False):
        self.colores_flecha.add(color)
        mid = color.lstrip("#")
        fin = f' marker-end="url(#pta-{mid})"'
        ini = f' marker-start="url(#pta-{mid})"' if doble else ""
        self.partes.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{grosor}"{fin}{ini}/>'
        )

    def enlace_h(self, x1, x2, y, req, rsp=None, color=INK, sep=9, grosor=3.0):
        """Par horizontal: petición (hacia la derecha, arriba) y respuesta (hacia la izquierda, abajo)."""
        self.flecha(x1, y - sep, x2, y - sep, color, grosor)
        self.flecha(x2, y + sep, x1, y + sep, color, grosor)
        xm = (x1 + x2) / 2
        self.texto(xm, y - sep - 8, req, 12, color=color, anchor="middle", mono=True)
        if rsp:
            self.texto(xm, y + sep + 19, rsp, 12, color=color, anchor="middle", mono=True)

    def bloque(self, x, y, w, h, titulo, sub=None):
        """Bloque funcional del núcleo (hardware con nombre propio, fuera de la jerarquía de memoria)."""
        self.partes.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="#ffffff" stroke="#475569" stroke-width="1.6"/>')
        if sub:
            self.texto(x + w / 2, y + h / 2 - 3, titulo, 13, "700", INK, "middle")
            self.texto(x + w / 2, y + h / 2 + 13, sub, 10.5, color=MUTED, anchor="middle")
        else:
            self.texto(x + w / 2, y + h / 2 + 4.5, titulo, 12.5, "700", INK, "middle")

    def enlace_v(self, x, y_arriba, y_abajo, req, rsp, color=INK, sep=9, grosor=3.0):
        """Par vertical hacia la memoria de arriba: petición sube (izquierda), respuesta baja (derecha)."""
        self.flecha(x - sep, y_abajo, x - sep, y_arriba, color, grosor)
        self.flecha(x + sep, y_arriba, x + sep, y_abajo, color, grosor)
        ym = (y_arriba + y_abajo) / 2 + 4
        self.texto(x - sep - 9, ym, req, 12, color=color, anchor="end", mono=True)
        self.texto(x + sep + 9, ym, rsp, 12, color=color, anchor="start", mono=True)

    def texto_vertical(self, cx, cy, s, size=13.5, peso="600", color=MUTED):
        self.partes.append(
            f'<text transform="translate({cx},{cy}) rotate(-90)" font-family="{SANS}" font-size="{size}" '
            f'font-weight="{peso}" fill="{color}" text-anchor="middle">{escape(s)}</text>'
        )

    # ----------------------------------------------------------------- salida
    def svg(self) -> str:
        defs = [
            '<pattern id="rayas" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
            '<rect width="8" height="8" fill="#fafafa"/><line x1="0" y1="0" x2="0" y2="8" stroke="#e5e7eb" stroke-width="2"/></pattern>'
        ]
        for c in sorted(self.colores_flecha):
            defs.append(
                f'<marker id="pta-{c.lstrip("#")}" viewBox="0 0 11 11" refX="10" refY="5.5" markerWidth="11" '
                f'markerHeight="11" markerUnits="userSpaceOnUse" orient="auto-start-reverse">'
                f'<path d="M0,0 L11,5.5 L0,11 Z" fill="{c}"/></marker>'
            )
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}">'
            f'<rect width="100%" height="100%" fill="#ffffff"/><defs>{"".join(defs)}</defs>'
            + "".join(self.partes)
            + "</svg>\n"
        )


# =========================================================================== nivel 1
AZUL, VERDE = "#2b59c3", "#2f7d46"


def _nucleo(z, x0, y0, idx, espejo):
    """Un núcleo de 500x210. espejo=True: lógica a la derecha y L2 hacia la izquierda (hacia el centro del chip)."""
    W, H = 500, 210
    z.partes.append(f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" rx="4" fill="#f6f8fb" stroke="#334155" stroke-width="2.4"/>')
    z.texto(x0 + W - 14 if espejo else x0 + 14, y0 + 25, f"Núcleo {idx}", 15, "700", anchor="end" if espejo else "start")

    def px(desde_borde_exterior, ancho):
        return x0 + W - desde_borde_exterior - ancho if espejo else x0 + desde_borde_exterior

    lx, lw = px(14, 150), 150
    l1x, l1w = px(210, 104), 104
    l2x, l2w = px(350, 104), 104
    yi, ya, yd = y0 + 62, y0 + 120, y0 + 178
    z.bloque(lx, yi - 22, lw, 44, "Instruction Logic")
    z.bloque(lx, ya - 22, lw, 44, "ALU", "Arithmetic and Logic Unit")
    z.bloque(lx, yd - 22, lw, 44, "Load/Store Logic")
    z.mini(l1x, yi - 19, l1w, 38, "L1I · 32 KiB", "instr")
    z.mini(l1x, yd - 19, l1w, 38, "L1D · 32 KiB", "datos")
    z.mini(l2x, yi - 19, l2w, 38, "L2I · 256 KiB", "instr")
    z.mini(l2x, yd - 19, l2w, 38, "L2D · 256 KiB", "datos")
    xf = XF_R if espejo else XF_L  # borde de la interconexión hacia el que sale cada línea
    for yy, c in ((yi, AZUL), (yd, VERDE)):
        z.flecha(lx + lw if not espejo else lx, yy, l1x if not espejo else l1x + l1w, yy, c, 2.4, doble=True)
        z.flecha(l1x + l1w if not espejo else l1x, yy, l2x if not espejo else l2x + l2w, yy, c, 2.4, doble=True)
        z.flecha(l2x + l2w if not espejo else l2x, yy, xf, yy, c, 2.4, doble=True)


XF_L, XF_R = 600, 1150  # bordes izquierdo y derecho de la interconexión


def nivel1() -> Lienzo:
    z = Lienzo(1750, 1010)
    cx = (XF_L + XF_R) // 2  # eje central del chip
    z.texto(40, 40, "Nivel 1 · Procesador: núcleos, L3 compartida y bus a memoria", 22, "700")
    z.texto(40, 62, "L3 al centro y núcleos alrededor · los núcleos de la derecha van espejados: el datapath siempre avanza hacia la L3 · propuesta: 4 núcleos · mapeo directo en todo", 13, color=MUTED)

    # ---- memoria principal: bloque EXTERNO, arriba
    z.caja(cx - 125, 84, 250, 96, "Memoria principal", ["4 GiB direccionables (32 bits)", "línea de 64 B"], "memoria")
    z.texto(cx + 142, 136, "externa al procesador", 12, "600", "#c26a12")

    # ---- frontera del procesador (chip)
    z.partes.append('<rect x="24" y="264" width="1702" height="566" rx="10" fill="#fcfdff" stroke="#0f172a" stroke-width="3.2"/>')
    z.texto(44, 292, "PROCESADOR (chip) · propuesta: 4 núcleos", 14, "700", "#0f172a")

    # bus entre memoria y la interfaz del chip
    z.flecha(cx, 180, cx, 284, INK, 3.0, doble=True)
    z.texto(cx + 18, 230, "bus de memoria · por definir", 12, color=MUTED)
    z.abstracto(cx - 100, 284, 200, 52, "Interfaz de bus", "(por definir)")

    # ---- interconexión (marco) con la L3 al centro
    z.abstracto(XF_L, 366, XF_R - XF_L, 440, "")
    z.texto(cx, 770, "Interconexión núcleos ↔ L3 (por definir: crossbar, anillo o bus)", 13.5, "600", MUTED, "middle")
    z.texto(cx, 790, "arbitra 8 puertos (4 núcleos × instrucciones/datos) y etiqueta cada petición con su origen: port_id_t", 11, color=MUTED, anchor="middle")
    z.enlace_h(XF_L, 750, 586, "l3_req: l3_req_t", "l3_rsp: l3_rsp_t")
    z.enlace_h(XF_R, 1000, 586, "l3_req: l3_req_t", "l3_rsp: l3_rsp_t")
    z.enlace_v(cx, 336, 522, "mem_req: line_req_t", "mem_rsp: line_rsp_t")
    z.caja(750, 522, 250, 128, "L3 compartida", ["8 MiB · mapeo directo", "unificada · write-back", "131072 líneas", "tag 9 · idx 17 · off 6"], "compartida")

    # ---- núcleos: 0 y 1 a la izquierda, 2 y 3 a la derecha
    _nucleo(z, 40, 366, 0, False)
    _nucleo(z, 40, 596, 1, False)
    _nucleo(z, 1210, 366, 2, True)
    _nucleo(z, 1210, 596, 3, True)

    # ---- notas
    z.partes.append('<rect x="40" y="860" width="330" height="120" rx="3" fill="#fff8e1" stroke="#c28a00" stroke-width="1.4"/>')
    z.texto(54, 884, "Decisión abierta: coherencia", 13, "700", "#8a6100")
    for i, ln in enumerate(["L1D y L2D son privadas de cada núcleo", "sobre una L3 compartida: si dos núcleos", "escriben el mismo dato hace falta un", "protocolo de coherencia (por definir)."]):
        z.texto(54, 906 + i * 17, ln, 11.5, color=INK)

    z.partes.append(f'<rect x="400" y="860" width="520" height="120" rx="3" fill="#ffffff" stroke="{FAINT}" stroke-width="1.2"/>')
    z.texto(414, 884, "Enlaces de cada núcleo a la interconexión", 12.5, "700")
    for x0, c, nom, pre in ((414, AZUL, "instrucciones", "l2i"), (674, VERDE, "datos", "l2d")):
        z.partes.append(f'<line x1="{x0}" y1="902" x2="{x0 + 32}" y2="902" stroke="{c}" stroke-width="3"/>')
        z.texto(x0 + 40, 906, nom, 12, color=INK)
        z.texto(x0, 924, f"{pre}_dn_req: line_req_t", 11.5, color=c, mono=True)
        z.texto(x0, 940, f"{pre}_dn_rsp: line_rsp_t", 11.5, color=c, mono=True)
    z.texto(414, 966, "cada enlace lleva valid/ready en ambos sentidos", 11, color=MUTED)
    return z


# =========================================================================== nivel 2
def nivel2() -> Lienzo:
    z = Lienzo(1640, 690)
    z.texto(40, 44, "Nivel 2 · Jerarquía de memoria de un núcleo", 22, "700")
    z.texto(40, 68, "Datapath de izquierda a derecha · L1 y L2 separadas en instrucciones y datos · mapeo directo · el resto del núcleo queda abstraído", 13, color=MUTED)

    yi, yd = 208, 418  # ejes de las filas: instrucciones arriba, datos abajo

    z.abstracto(40, 128, 180, 368, "Núcleo (caja negra)", ["Instruction Logic,", "Load/Store Logic, ALU", "y el resto del núcleo", "", "fuera del alcance", "de este diagrama"])
    z.contenedor(424, 104, 780, 420, "Jerarquía de memoria privada del núcleo")

    z.enlace_h(220, 440, yi, "imem_req: cpu_req_t", "imem_rsp: cpu_rsp_t", AZUL)
    z.enlace_h(220, 440, yd, "dmem_req: cpu_req_t", "dmem_rsp: cpu_rsp_t", VERDE)

    z.caja(440, yi - 58, 270, 116, "L1I", ["32 KiB · mapeo directo", "512 líneas · tag 17 · idx 9 · off 6", "solo lectura"], "instr")
    z.caja(440, yd - 58, 270, 116, "L1D", ["32 KiB · mapeo directo", "512 líneas · tag 17 · idx 9 · off 6", "write-back · write-allocate"], "datos")

    z.enlace_h(710, 910, yi, "l1i_dn_req: line_req_t", "l1i_dn_rsp: line_rsp_t", AZUL)
    z.enlace_h(710, 910, yd, "l1d_dn_req: line_req_t", "l1d_dn_rsp: line_rsp_t", VERDE)

    z.caja(910, yi - 58, 270, 116, "L2I", ["256 KiB · mapeo directo", "4096 líneas · tag 14 · idx 12 · off 6", "solo lectura"], "instr")
    z.caja(910, yd - 58, 270, 116, "L2D", ["256 KiB · mapeo directo", "4096 líneas · tag 14 · idx 12 · off 6", "write-back · write-allocate"], "datos")

    z.enlace_h(1180, 1400, yi, "l2i_dn_req: line_req_t", "l2i_dn_rsp: line_rsp_t", AZUL)
    z.enlace_h(1180, 1400, yd, "l2d_dn_req: line_req_t", "l2d_dn_rsp: line_rsp_t", VERDE)

    z.abstracto(1400, 128, 200, 368, "Hacia la interconexión", ["y la L3 compartida", "(nivel 1)"])

    z.partes.append(f'<rect x="40" y="566" width="1560" height="92" rx="3" fill="#ffffff" stroke="{FAINT}" stroke-width="1.2"/>')
    z.texto(60, 592, "Cómo leer el diagrama", 12.5, "700")
    z.texto(60, 614, "flecha hacia la derecha (arriba) = petición req · flecha hacia la izquierda (abajo) = respuesta rsp · cada enlace lleva valid/ready en ambos sentidos", 12, color=INK)
    z.texto(60, 636, "L1 recibe palabras (cpu_req_t, 32 bits); de L1 hacia abajo todo viaja en líneas de 64 B (line_req_t).  Azul = instrucciones · verde = datos.  Tipos definidos en README.md.", 12, color=MUTED)
    return z


DIAGRAMAS = {"01_nivel1_procesador": nivel1, "02_nivel2_nucleo": nivel2}


def navegador() -> str | None:
    for p in (
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    ):
        if Path(p).exists():
            return p
    for n in ("msedge", "chrome", "chromium", "google-chrome"):
        if shutil.which(n):
            return shutil.which(n)
    return None


def a_png(svg: Path, png: Path, ancho: int, alto: int) -> None:
    exe = navegador()
    if not exe:
        sys.exit("No encontré Edge ni Chrome para exportar a PNG (el SVG ya está generado).")
    subprocess.run(
        [exe, "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
         f"--window-size={ancho},{alto}", f"--screenshot={png.resolve()}", svg.resolve().as_uri()],
        check=True, capture_output=True, timeout=120,
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--png", action="store_true", help="exporta también a PNG (requiere Edge o Chrome)")
    ap.add_argument("--salida", type=Path, default=Path(__file__).resolve().parents[2] / "docs" / "jerarquia_memoria" / "diagramas")
    a = ap.parse_args()
    a.salida.mkdir(parents=True, exist_ok=True)
    for nombre, fn in DIAGRAMAS.items():
        z = fn()
        svg = a.salida / f"{nombre}.svg"
        svg.write_text(z.svg(), encoding="utf-8")
        print("escrito", svg)
        if a.png:
            a_png(svg, a.salida / f"{nombre}.png", z.w, z.h)
            print("escrito", a.salida / f"{nombre}.png")
