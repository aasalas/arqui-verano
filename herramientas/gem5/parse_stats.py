"""Extrae métricas del primer bloque (ROI) de stats.txt y genera archivos CSV.

Cumple la regla crítica del enunciado: todas las métricas deben corresponder
únicamente a la Región de Interés (ROI) delimitada por ``m5_reset_stats()`` y
``m5_dump_stats()``. Por ello este parser lee **exclusivamente el primer bloque**
comprendido entre ``Begin Simulation Statistics`` y ``End Simulation Statistics``,
descartando el segundo bloque automático de cierre del proceso.

Uso:
    python3 scripts/parse_stats.py --exp e1
    python3 scripts/parse_stats.py --all
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT_DIR / "results"

# gem5 escribe el marcador de fin con tres espacios ("Statistics   ------"),
# así que los marcadores se reconocen por su texto y no por la línea exacta.
BEGIN_MARKER = "Begin Simulation Statistics"
END_MARKER = "End Simulation Statistics"

_STAT_LINE_RE = re.compile(
    r"^([A-Za-z0-9_.:+-]+)\s+([-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)"
)


def parse_first_roi_block(stats_path: Path) -> tuple[dict[str, float], int]:
    """Lee únicamente el primer bloque de estadísticas (ROI) de ``stats.txt``.

    Args:
        stats_path: Ruta al archivo ``stats.txt`` generado por gem5.

    Returns:
        Tupla ``(metricas, total_bloques)`` donde ``metricas`` mapea el nombre
        de cada estadística a su valor numérico en el primer bloque y
        ``total_bloques`` indica cuántos volcados contiene el archivo.
    """
    metrics: dict[str, float] = {}
    in_block = False
    first_closed = False
    blocks_seen = 0

    with stats_path.open(encoding="utf-8", errors="replace") as fh:
        for raw in fh:
            line = raw.strip()
            if line.startswith("-") and BEGIN_MARKER in line:
                blocks_seen += 1
                in_block = blocks_seen == 1
                continue
            if line.startswith("-") and END_MARKER in line:
                if in_block:
                    first_closed = True
                in_block = False
                continue
            # Solo el primer bloque (la ROI); los siguientes solo se cuentan.
            if in_block and not first_closed and line and not line.startswith("#"):
                m = _STAT_LINE_RE.match(line)
                if m:
                    metrics[m.group(1)] = float(m.group(2))

    return metrics, blocks_seen


def _first_match(stats: dict[str, float], candidates: list[str]) -> float:
    """Devuelve el primer valor presente en ``stats`` de una lista de claves."""
    for key in candidates:
        if key in stats:
            return stats[key]
    return 0.0


def _sum_regex(stats: dict[str, float], pattern: str) -> float:
    """Suma todas las entradas de ``stats`` cuyo nombre coincida con ``pattern``."""
    rx = re.compile(pattern)
    return sum(val for key, val in stats.items() if rx.search(key))


def _max_regex(stats: dict[str, float], pattern: str) -> float:
    """Obtiene el máximo entre las entradas cuyo nombre coincida con ``pattern``."""
    rx = re.compile(pattern)
    vals = [val for key, val in stats.items() if rx.search(key)]
    return max(vals) if vals else 0.0


def extract_common_row(run_dir: Path) -> dict[str, str | int | float] | None:
    """Extrae un diccionario normalizado de métricas de la ROI para una corrida."""
    stats_file = run_dir / "stats.txt"
    if not stats_file.is_file() or stats_file.stat().st_size == 0:
        return None

    stats, n_blocks = parse_first_roi_block(stats_file)
    if not stats:
        return None
    if n_blocks < 2:
        print(
            f"AVISO: {stats_file} solo tiene {n_blocks} bloque(s); "
            "verificá que m5_reset_stats/m5_dump_stats se hayan ejecutado.",
            file=sys.stderr,
        )

    sim_ticks = _first_match(stats, ["simTicks", "sim_ticks"])
    sim_freq = _first_match(stats, ["simFreq", "sim_freq"])
    sim_insts = _first_match(stats, ["simInsts", "sim_insts"])
    # simSeconds se imprime con solo 6 decimales (resolución de 1 us), así que
    # el tiempo se calcula con simTicks / simFreq, que son enteros exactos.
    if sim_ticks > 0 and sim_freq > 0:
        sim_seconds = sim_ticks / sim_freq
    else:
        sim_seconds = _first_match(stats, ["simSeconds", "sim_seconds"])

    # En multicore tomamos el máximo de ciclos entre los núcleos activos.
    cycles = _max_regex(stats, r"^system\.cpu\d*\.numCycles$")
    if cycles == 0.0:
        cycles = _first_match(stats, ["system.cpu.numCycles"])

    ipc = _first_match(stats, ["system.cpu.ipc", "system.cpu.ipc::total"])
    if ipc == 0.0 and cycles > 0:
        ipc = sim_insts / cycles
    cpi = (1.0 / ipc) if ipc > 0 else 0.0

    l1d_misses = _sum_regex(
        stats,
        r"^system\.cpu\d*\.dcache\.(overallMisses::total|overall_misses::total)$",
    )
    l1d_accesses = _sum_regex(
        stats,
        r"^system\.cpu\d*\.dcache\.(overallAccesses::total|overall_accesses::total)$",
    )
    l1d_miss_rate = (l1d_misses / l1d_accesses) if l1d_accesses > 0 else 0.0

    l2_misses = _first_match(
        stats,
        [
            "system.l2.overallMisses::total",
            "system.l2.overall_misses::total",
            "system.l2.demandMisses::total",
        ],
    )
    l2_accesses = _first_match(
        stats,
        [
            "system.l2.overallAccesses::total",
            "system.l2.overall_accesses::total",
            "system.l2.demandAccesses::total",
        ],
    )
    l2_miss_rate = (l2_misses / l2_accesses) if l2_accesses > 0 else 0.0

    # Eventos de saturación superescalar (E2)
    rob_full = _sum_regex(stats, r"^system\.cpu\d*\.rename\.ROBFullEvents$")
    iq_full = _sum_regex(stats, r"^system\.cpu\d*\.rename\.IQFullEvents$")
    lq_full = _sum_regex(stats, r"^system\.cpu\d*\.rename\.LQFullEvents$")
    sq_full = _sum_regex(stats, r"^system\.cpu\d*\.rename\.SQFullEvents$")
    reg_full = _sum_regex(stats, r"^system\.cpu\d*\.rename\.fullRegistersEvents$")
    branch_misp = _sum_regex(
        stats,
        r"^system\.cpu\d*\.(commit\.branchMispredicts|branchPred\.condIncorrect)$",
    )

    # Eventos Ruby de coherencia (E5), comprobados en gem5 24.1 con
    # MESI_Two_Level y MOESI_CMP_directory. Una L1 pierde su copia por una
    # invalidación de una copia compartida (Inv) o porque otro núcleo pide la
    # línea para escribir mientras ella la tiene modificada (Fwd_GETX); solo
    # se suman los totales, no los subtotales por estado.
    ruby_inv = _sum_regex(
        stats, r"^system\.ruby\.L1Cache_Controller\.(Inv|Fwd_GETX)::total$"
    )
    ruby_fwd_gets = _first_match(
        stats, ["system.ruby.L1Cache_Controller.Fwd_GETS::total"]
    )
    ruby_msgs = _sum_regex(stats, r"^system\.ruby\.network\.msg_count\.[A-Za-z_]+$")
    ruby_misses = _first_match(stats, ["system.ruby.m_missLatencyHistSeqr::total"])
    ruby_miss_lat = _first_match(stats, ["system.ruby.m_missLatencyHistSeqr::mean"])

    return {
        "run": run_dir.name,
        "roi_blocks": n_blocks,
        "sim_seconds": round(sim_seconds, 12),
        "sim_ticks": int(sim_ticks),
        "sim_insts": int(sim_insts),
        "cycles": int(cycles),
        "ipc": round(ipc, 6),
        "cpi": round(cpi, 6),
        "l1d_misses": int(l1d_misses),
        "l1d_miss_rate": round(l1d_miss_rate, 6),
        "l2_misses": int(l2_misses),
        "l2_miss_rate": round(l2_miss_rate, 6),
        "rob_full": int(rob_full),
        "iq_full": int(iq_full),
        "lq_full": int(lq_full),
        "sq_full": int(sq_full),
        "reg_full": int(reg_full),
        "branch_mispredicts": int(branch_misp),
        "ruby_invalidations": int(ruby_inv),
        "ruby_fwd_gets": int(ruby_fwd_gets),
        "ruby_messages": int(ruby_msgs),
        "ruby_misses": int(ruby_misses),
        "ruby_miss_latency": round(ruby_miss_lat, 4),
    }


def enrich_experiment_rows(exp: str, rows: list[dict[str, str | int | float]]) -> None:
    """Agrega columnas derivadas (speedup, eficiencia, Amdahl y costo) según el experimento."""
    if exp == "e3":
        # Speedup de SVE respecto a la corrida escalar del mismo N
        base_cycles = {
            r["run"].split("_n")[-1]: float(r["cycles"])
            for r in rows
            if str(r["run"]).startswith("scalar_n") and float(r["cycles"]) > 0
        }
        for r in rows:
            n_str = str(r["run"]).split("_n")[-1]
            c0 = base_cycles.get(n_str, 0.0)
            c = float(r["cycles"])
            r["speedup"] = round(c0 / c, 4) if c > 0 and c0 > 0 else 1.0

    elif exp == "e4":
        # Speedup, eficiencia y fracción serial de Amdahl respecto a 1 núcleo
        base_sec = {
            str(r["run"]).split("_n")[-1]: float(r["sim_seconds"])
            for r in rows
            if str(r["run"]).startswith("c1_n") and float(r["sim_seconds"]) > 0
        }
        for r in rows:
            m = re.match(r"c(\d+)_n(\d+)", str(r["run"]))
            if not m:
                continue
            cores = int(m.group(1))
            n_str = m.group(2)
            t1 = base_sec.get(n_str, 0.0)
            tn = float(r["sim_seconds"])
            sp = (t1 / tn) if tn > 0 and t1 > 0 else 1.0
            eff = sp / cores if cores > 0 else 0.0
            serial_f = (
                ((1.0 / sp - 1.0 / cores) / (1.0 - 1.0 / cores))
                if cores > 1 and sp > 0
                else 0.0
            )
            r["cores"] = cores
            r["N"] = int(n_str)
            r["speedup"] = round(sp, 4)
            r["efficiency"] = round(eff, 4)
            r["amdahl_serial_f"] = round(max(0.0, serial_f), 5)

    elif exp == "e6":
        # Costo = cores * (W / 2 + VL / 128) y rendimiento/costo = 1 / (sim_seconds * costo)
        for r in rows:
            m = re.match(r"(c\d+)_c(\d+)_w(\d+)_vl(\d+)_n(\d+)", str(r["run"]))
            if not m:
                continue
            cid, cores, width, vl, n_val = (
                m.group(1).upper(),
                int(m.group(2)),
                int(m.group(3)),
                int(m.group(4)),
                int(m.group(5)),
            )
            cost = cores * (width / 2.0 + vl / 128.0)
            sec = float(r["sim_seconds"])
            r["candidate"] = cid
            r["cores"] = cores
            r["width"] = width
            r["vl_bits"] = vl
            r["N"] = n_val
            r["cost"] = round(cost, 2)
            r["perf_per_cost"] = (
                round(1.0 / (sec * cost), 4) if sec > 0 and cost > 0 else 0.0
            )


def process_experiment(exp: str) -> Path | None:
    """Procesa todas las subcarpetas de ``results/<exp>`` y escribe ``<exp>_summary.csv``."""
    exp_dir = RESULTS_DIR / exp
    if not exp_dir.is_dir():
        print(f"[{exp}] Sin directorio {exp_dir}; se omite.")
        return None

    rows: list[dict[str, str | int | float]] = []
    for sub in sorted(exp_dir.iterdir()):
        if sub.is_dir():
            row = extract_common_row(sub)
            if row is not None:
                rows.append(row)

    if not rows:
        print(f"[{exp}] No se encontraron archivos stats.txt completos en {exp_dir}.")
        return None

    enrich_experiment_rows(exp, rows)

    fieldnames = list(rows[0].keys())
    for r in rows[1:]:
        for k in r:
            if k not in fieldnames:
                fieldnames.append(k)

    out_csv = exp_dir / f"{exp}_summary.csv"
    with out_csv.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"[{exp}] Escrito {out_csv} ({len(rows)} corridas).")
    return out_csv


def main() -> int:
    """Punto de entrada de línea de comandos."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--exp",
        choices=["e1", "e2", "e3", "e4", "e5", "e6"],
        help="Experimento a procesar.",
    )
    parser.add_argument("--all", action="store_true", help="Procesar E1 a E6.")
    args = parser.parse_args()

    exps = (
        ["e1", "e2", "e3", "e4", "e5", "e6"] if args.all or not args.exp else [args.exp]
    )
    for exp in exps:
        process_experiment(exp)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
