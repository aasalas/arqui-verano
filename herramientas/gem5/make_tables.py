"""Genera las tablas LaTeX del informe a partir de los CSV de E1–E6.

Lee ``results/<exp>/<exp>_summary.csv`` (escrito por ``parse_stats.py``) y
escribe solo el entorno ``tabular`` en ``report/tables/<exp>.tex``. El
``\\caption`` y la etiqueta viven en ``report/src/main.tex``, que inserta cada
tabla con ``\\exptable`` si el archivo existe. Así ningún número del informe
se escribe a mano: todos salen de un ``stats.txt`` real.

Uso:
    python3 scripts/make_tables.py --exp e4
    python3 scripts/make_tables.py --all
"""

from __future__ import annotations

import argparse
import csv
import re
from collections.abc import Callable
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT_DIR / "results"
TABLES_DIR = ROOT_DIR / "report" / "tables"

Row = dict[str, str]

CPU_LABELS = {"timingsimple": "TimingSimple", "minor": "Minor", "o3": "O3"}


def read_csv(results_dir: Path, exp: str) -> list[Row]:
    """Lee ``<results_dir>/<exp>/<exp>_summary.csv`` si existe."""
    path = results_dir / exp / f"{exp}_summary.csv"
    if not path.is_file():
        return []
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def num(value: str | float, digits: int = 3) -> str:
    """Formatea un número con ``digits`` decimales."""
    return f"{float(value):.{digits}f}"


def integer(value: str | float) -> str:
    """Formatea un entero con separador de miles de ``siunitx``."""
    return f"\\num{{{int(float(value))}}}"


def pct(value: str | float) -> str:
    """Convierte una tasa en [0, 1] a porcentaje con un decimal."""
    return f"{100.0 * float(value):.1f}"


def ms(seconds: str | float) -> str:
    """Convierte segundos a milisegundos con tres decimales."""
    return f"{1e3 * float(seconds):.3f}"


def tabular(spec: str, header: list[str], body: list[list[str]]) -> str:
    """Arma un ``tabular`` con ``booktabs``."""
    lines = [f"\\begin{{tabular}}{{{spec}}}", "\\toprule"]
    lines.append(" & ".join(header) + " \\\\")
    lines.append("\\midrule")
    lines.extend(" & ".join(cells) + " \\\\" for cells in body)
    lines.extend(["\\bottomrule", "\\end{tabular}", ""])
    return "\n".join(lines)


def table_e1(rows: list[Row]) -> str | None:
    """E1: ciclos, IPC, CPI y tasas de fallo por CPU y tamaño."""
    body = []
    for n in ("64", "128"):
        for tag, label in CPU_LABELS.items():
            r = next((x for x in rows if x["run"] == f"{tag}_n{n}"), None)
            if r is None:
                continue
            body.append(
                [
                    label,
                    n,
                    integer(r["cycles"]),
                    num(r["ipc"]),
                    num(r["cpi"]),
                    pct(r["l1d_miss_rate"]),
                    pct(r["l2_miss_rate"]),
                ]
            )
    if not body:
        return None
    header = ["CPU", "$N$", "Ciclos", "IPC", "CPI", "L1D (\\%)", "L2 (\\%)"]
    return tabular("@{}lrrrrrr@{}", header, body)


def table_e2(rows: list[Row]) -> str | None:
    """E2: IPC y eventos de saturación por ancho y ROB (N = 128)."""
    body = []
    for r in rows:
        m = re.fullmatch(r"w(\d+)_rob(\d+)_n128", r["run"])
        if m:
            body.append(
                (
                    int(m.group(1)),
                    int(m.group(2)),
                    [
                        m.group(1),
                        m.group(2),
                        num(r["ipc"]),
                        integer(r["rob_full"]),
                        integer(r["iq_full"]),
                        integer(r["lq_full"]),
                        integer(r["sq_full"]),
                        integer(r["branch_mispredicts"]),
                    ],
                )
            )
    if not body:
        return None
    body.sort(key=lambda item: (item[0], item[1]))
    header = ["$W$", "ROB", "IPC", "ROB ll.", "IQ ll.", "LQ ll.", "SQ ll.", "Pred."]
    return tabular("@{}rrrrrrrr@{}", header, [cells for _, _, cells in body])


def table_e3(rows: list[Row]) -> str | None:
    """E3: instrucciones, ciclos y speedup de SVE frente al escalar."""
    body = []
    for n in ("64", "128"):
        variants = [("scalar", "Escalar")] + [
            (f"sve_vl{vl}", f"SVE {vl}") for vl in (128, 256, 512, 1024)
        ]
        for tag, label in variants:
            r = next((x for x in rows if x["run"] == f"{tag}_n{n}"), None)
            if r is None:
                continue
            body.append(
                [
                    label,
                    n,
                    integer(r["sim_insts"]),
                    integer(r["cycles"]),
                    num(r["ipc"]),
                    num(r["speedup"], 2),
                ]
            )
    if not body:
        return None
    header = ["Versión", "$N$", "Instr.", "Ciclos", "IPC", "Speedup"]
    return tabular("@{}lrrrrr@{}", header, body)


def table_e4(rows: list[Row]) -> str | None:
    """E4: tiempo, speedup, eficiencia, fracción serial y fallos de L2."""
    body = []
    for r in rows:
        if "cores" not in r or not r["cores"]:
            continue
        cores, n = int(r["cores"]), int(r["N"])
        f_s = "---" if cores == 1 else num(r["amdahl_serial_f"])
        body.append(
            (
                n,
                cores,
                [
                    str(n),
                    str(cores),
                    ms(r["sim_seconds"]),
                    num(r["speedup"], 2),
                    num(r["efficiency"], 2),
                    f_s,
                    integer(r["l2_misses"]),
                ],
            )
        )
    if not body:
        return None
    body.sort(key=lambda item: (item[0], item[1]))
    header = ["$N$", "$P$", "$t$ (ms)", "$S(P)$", "$E(P)$", "$f_s$", "Fallos L2"]
    return tabular("@{}rrrrrrr@{}", header, [cells for _, _, cells in body])


def table_e5(rows: list[Row]) -> str | None:
    """E5: falso compartido y GEMM (N = 64) bajo MESI y MOESI."""
    proto = {"mesi": "MESI", "moesi": "MOESI"}
    body = []
    for r in rows:
        m_fs = re.fullmatch(r"fs_(mesi|moesi)_(nopad|pad)_c(\d+)", r["run"])
        m_gm = re.fullmatch(r"gemm_(mesi|moesi)_c(\d+)_n64", r["run"])
        if m_fs:
            key = (0, m_fs.group(2) == "pad", m_fs.group(1), int(m_fs.group(3)))
            prog = f"FS {m_fs.group(2)}"
            p, cores = m_fs.group(1), m_fs.group(3)
        elif m_gm:
            key = (1, False, m_gm.group(1), int(m_gm.group(2)))
            prog = "GEMM 64"
            p, cores = m_gm.group(1), m_gm.group(2)
        else:
            continue
        body.append(
            (
                key,
                [
                    prog,
                    proto[p],
                    cores,
                    ms(r["sim_seconds"]),
                    integer(r["ruby_invalidations"]),
                    integer(r["ruby_messages"]),
                    num(r["ruby_miss_latency"], 1),
                ],
            )
        )
    if not body:
        return None
    body.sort(key=lambda item: item[0])
    header = ["Programa", "Prot.", "$P$", "$t$ (ms)", "Inval.", "Mensajes", "Lat."]
    return tabular("@{}llrrrrr@{}", header, [cells for _, cells in body])


def pareto_ids(rows: list[Row]) -> set[str]:
    """Devuelve las candidatas no dominadas en (costo, tiempo)."""
    front: set[str] = set()
    for a in rows:
        ca, ta = float(a["cost"]), float(a["sim_seconds"])
        dominated = any(
            float(b["cost"]) <= ca
            and float(b["sim_seconds"]) <= ta
            and (float(b["cost"]) < ca or float(b["sim_seconds"]) < ta)
            for b in rows
        )
        if not dominated:
            front.add(a["candidate"])
    return front


def table_e6(rows: list[Row]) -> str | None:
    """E6: tabla final de candidatas con costo, tiempo y rendimiento/costo."""
    cands = [r for r in rows if r.get("candidate")]
    if not cands:
        return None
    main = [r for r in cands if r["N"] == "128"]
    front = pareto_ids(main)
    body = []
    for r in sorted(cands, key=lambda x: (int(x["N"]), int(x["candidate"][1:]))):
        mark = "$\\star$" if r["N"] == "128" and r["candidate"] in front else ""
        body.append(
            [
                r["candidate"] + mark,
                r["cores"],
                r["width"],
                r["vl_bits"],
                r["N"],
                num(r["cost"], 1),
                ms(r["sim_seconds"]),
                f"{float(r['perf_per_cost']):.1f}",
            ]
        )
    header = ["ID", "$P$", "$W$", "VL", "$N$", "Costo", "$t$ (ms)", "Rend./costo"]
    return tabular("@{}lrrrrrrr@{}", header, body)


BUILDERS: dict[str, Callable[[list[Row]], str | None]] = {
    "e1": table_e1,
    "e2": table_e2,
    "e3": table_e3,
    "e4": table_e4,
    "e5": table_e5,
    "e6": table_e6,
}


def main() -> int:
    """Punto de entrada de línea de comandos."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exp", choices=sorted(BUILDERS), help="Experimento.")
    parser.add_argument("--all", action="store_true", help="Tablas de E1 a E6.")
    parser.add_argument("--results-dir", type=Path, default=RESULTS_DIR)
    parser.add_argument("--out-dir", type=Path, default=TABLES_DIR)
    args = parser.parse_args()

    exps = sorted(BUILDERS) if args.all or not args.exp else [args.exp]
    for exp in exps:
        text = BUILDERS[exp](read_csv(args.results_dir, exp))
        if text is None:
            print(f"[{exp}] Sin CSV con datos; no se escribe tabla.")
            continue
        args.out_dir.mkdir(parents=True, exist_ok=True)
        out = args.out_dir / f"{exp}.tex"
        out.write_text(text, encoding="utf-8")
        print(f"[TABLE] {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
