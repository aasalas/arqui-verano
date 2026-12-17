"""Genera las figuras vectoriales en formato IEEE a partir de los CSV de E1–E6.

Cada figura se guarda en ``report/figures/<exp>_*.pdf`` con el ancho exacto de
una columna IEEE (3.5 in) y tipografía de 8 pt, junto con una copia de vista
previa ``report/figures/<exp>_*_preview.png`` a 300 ppp.

Uso:
    python3 scripts/plot_results.py --exp e1
    python3 scripts/plot_results.py --all
"""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT_DIR = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT_DIR / "results"
FIGURES_DIR = ROOT_DIR / "report" / "figures"

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 8,
        "axes.labelsize": 8,
        "axes.titlesize": 8,
        "legend.fontsize": 7,
        "xtick.labelsize": 7,
        "ytick.labelsize": 7,
        "axes.linewidth": 0.6,
        "lines.linewidth": 1.1,
        "lines.markersize": 4,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "pdf.fonttype": 42,
    }
)


def read_csv(exp: str) -> list[dict[str, str]]:
    """Lee ``results/<exp>/<exp>_summary.csv`` si existe."""
    path = RESULTS_DIR / exp / f"{exp}_summary.csv"
    if not path.is_file():
        return []
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def save_ieee_fig(fig: plt.Figure, name: str) -> None:
    """Exporta ``fig`` como PDF vectorial y PNG de vista previa en ``report/figures/``."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    pdf_path = FIGURES_DIR / f"{name}.pdf"
    png_path = FIGURES_DIR / f"{name}_preview.png"
    fig.tight_layout(pad=0.3)
    fig.savefig(pdf_path, format="pdf")
    fig.savefig(png_path, format="png", dpi=300)
    plt.close(fig)
    print(f"[PLOT] {pdf_path}")


def plot_e1(rows: list[dict[str, str]]) -> None:
    """E1: IPC por modelo de CPU (TimingSimple, Minor, O3) para N=64 y N=128."""
    if not rows:
        return
    cpus = ["timingsimple", "minor", "o3"]
    labels = ["TimingSimple", "Minor (in-order)", "O3 (out-of-order)"]
    ipc_64 = {
        r["run"].replace("_n64", ""): float(r["ipc"])
        for r in rows
        if r["run"].endswith("_n64")
    }
    ipc_128 = {
        r["run"].replace("_n128", ""): float(r["ipc"])
        for r in rows
        if r["run"].endswith("_n128")
    }

    x = range(len(cpus))
    w = 0.35
    fig, ax = plt.subplots(figsize=(3.5, 2.1))
    ax.bar(
        [i - w / 2 for i in x],
        [ipc_64.get(c, 0.0) for c in cpus],
        width=w,
        label="N = 64",
        color="#005a9c",
    )
    ax.bar(
        [i + w / 2 for i in x],
        [ipc_128.get(c, 0.0) for c in cpus],
        width=w,
        label="N = 128",
        color="#cc3311",
    )
    ax.set_xticks(list(x))
    ax.set_xticklabels(labels)
    ax.set_ylabel("IPC en la ROI")
    ax.grid(axis="y", linestyle=":", alpha=0.5)
    ax.legend(frameon=True)
    save_ieee_fig(fig, "e1_ipc_baseline")


def plot_e2(rows: list[dict[str, str]]) -> None:
    """E2: IPC en función del ancho superescalar W para cada tamaño de ROB (N=128)."""
    if not rows:
        return
    fig, ax = plt.subplots(figsize=(3.5, 2.2))
    colors = {32: "#cc3311", 64: "#e69f00", 192: "#005a9c"}
    markers = {32: "s", 64: "^", 192: "o"}

    for rob in (32, 64, 192):
        pts: list[tuple[int, float]] = []
        for r in rows:
            m = re.match(rf"w(\d+)_rob{rob}_n128", r["run"])
            if m:
                pts.append((int(m.group(1)), float(r["ipc"])))
        pts.sort()
        if pts:
            ax.plot(
                [p[0] for p in pts],
                [p[1] for p in pts],
                marker=markers[rob],
                color=colors[rob],
                label=f"ROB = {rob}",
            )

    ax.set_xlabel("Ancho superescalar W")
    ax.set_ylabel("IPC (N = 128)")
    ax.set_xticks([1, 2, 4, 8])
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(frameon=True)
    save_ieee_fig(fig, "e2_superscalar_ipc")


def plot_e3(rows: list[dict[str, str]]) -> None:
    """E3: Speedup de SVE en función de la longitud vectorial VL (128 a 1024 bits)."""
    if not rows:
        return
    fig, ax = plt.subplots(figsize=(3.5, 2.2))
    for n_val, col, mk in ((64, "#005a9c", "o"), (128, "#cc3311", "s")):
        pts: list[tuple[int, float]] = []
        for r in rows:
            m = re.match(rf"sve_vl(\d+)_n{n_val}", r["run"])
            if m:
                pts.append((int(m.group(1)), float(r.get("speedup", 1.0))))
        pts.sort()
        if pts:
            ax.plot(
                [p[0] for p in pts],
                [p[1] for p in pts],
                marker=mk,
                color=col,
                label=f"N = {n_val}",
            )

    ax.set_xlabel("Longitud vectorial SVE (bits)")
    ax.set_ylabel("Speedup frente a escalar")
    ax.set_xticks([128, 256, 512, 1024])
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(frameon=True)
    save_ieee_fig(fig, "e3_sve_speedup")


def plot_e4(rows: list[dict[str, str]]) -> None:
    """E4: Speedup multiprocesador frente a la recta ideal (1, 2, 4, 8 núcleos)."""
    if not rows:
        return
    fig, ax = plt.subplots(figsize=(3.5, 2.2))
    ax.plot([1, 2, 4, 8], [1, 2, 4, 8], "k--", linewidth=0.8, label="Lineal ideal")

    for n_val, col, mk in ((64, "#005a9c", "o"), (128, "#cc3311", "s")):
        pts = [
            (int(r["cores"]), float(r["speedup"]))
            for r in rows
            if int(r.get("N", 0)) == n_val and "cores" in r
        ]
        pts.sort()
        if pts:
            ax.plot(
                [p[0] for p in pts],
                [p[1] for p in pts],
                marker=mk,
                color=col,
                label=f"N = {n_val}",
            )

    ax.set_xlabel("Número de núcleos")
    ax.set_ylabel("Speedup S(p)")
    ax.set_xticks([1, 2, 4, 8])
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(frameon=True)
    save_ieee_fig(fig, "e4_multicore_speedup")


def plot_e5(rows: list[dict[str, str]]) -> None:
    """E5: Ciclos en false_sharing (nopad vs. pad) para MESI y MOESI."""
    if not rows:
        return
    fig, ax = plt.subplots(figsize=(3.5, 2.2))
    styles = [
        ("mesi", "nopad", "#cc3311", "-", "o", "MESI sin padding"),
        ("mesi", "pad", "#cc3311", "--", "o", "MESI con padding"),
        ("moesi", "nopad", "#005a9c", "-", "s", "MOESI sin padding"),
        ("moesi", "pad", "#005a9c", "--", "s", "MOESI con padding"),
    ]
    for proto, mode, col, ls, mk, lbl in styles:
        pts: list[tuple[int, float]] = []
        for r in rows:
            m = re.match(rf"fs_{proto}_{mode}_c(\d+)", r["run"])
            if m:
                pts.append((int(m.group(1)), float(r["cycles"]) / 1e6))
        pts.sort()
        if pts:
            ax.plot(
                [p[0] for p in pts],
                [p[1] for p in pts],
                color=col,
                linestyle=ls,
                marker=mk,
                label=lbl,
            )

    ax.set_xlabel("Número de núcleos")
    ax.set_ylabel("Ciclos en la ROI ($\\times 10^6$)")
    ax.set_xticks([2, 4, 8])
    ax.grid(True, linestyle=":", alpha=0.5)
    ax.legend(frameon=True)
    save_ieee_fig(fig, "e5_coherence_false_sharing")


def plot_e6(rows: list[dict[str, str]]) -> None:
    """E6: Tiempo de ejecución vs. costo y frontera de Pareto (N=128)."""
    cands = [r for r in rows if int(r.get("N", 0)) == 128 and "cost" in r]
    if not cands:
        return

    fig, ax = plt.subplots(figsize=(3.5, 2.3))
    pts = [
        (float(r["cost"]), float(r["sim_seconds"]) * 1e3, r["candidate"]) for r in cands
    ]
    ax.scatter([p[0] for p in pts], [p[1] for p in pts], color="#005a9c", zorder=3)
    # Candidatas con el mismo costo y tiempos casi iguales (p. ej. C4 y C9) se
    # etiquetan una arriba y otra abajo para que los nombres no se encimen.
    span = max(p[1] for p in pts) - min(p[1] for p in pts) or 1.0
    placed: list[tuple[float, float]] = []
    for cost, ms, cid in sorted(pts, key=lambda p: (p[0], -p[1])):
        clash = any(
            abs(cost - c) < 1.0 and abs(ms - m) < 0.05 * span for c, m in placed
        )
        ax.annotate(
            cid,
            (cost, ms),
            xytext=(4, -9) if clash else (4, 3),
            textcoords="offset points",
            fontsize=7,
        )
        placed.append((cost, ms))

    # Frontera de Pareto (menor tiempo a medida que aumenta el costo)
    pts_sorted = sorted(pts, key=lambda x: (x[0], x[1]))
    pareto: list[tuple[float, float]] = []
    best_ms = float("inf")
    for cost, ms, _ in pts_sorted:
        if ms < best_ms:
            pareto.append((cost, ms))
            best_ms = ms
    if len(pareto) >= 2:
        ax.plot(
            [p[0] for p in pareto],
            [p[1] for p in pareto],
            "r--",
            linewidth=0.9,
            label="Frontera de Pareto",
        )
        ax.legend(frameon=True)

    ax.set_xlabel("Costo arquitectural (presupuesto $\\leq 32$)")
    ax.set_ylabel("Tiempo en la ROI (ms)")
    ax.set_xlim(right=max(p[0] for p in pts) + 2.5)
    ax.margins(y=0.12)
    ax.grid(True, linestyle=":", alpha=0.5)
    save_ieee_fig(fig, "e6_pareto_cost_time")


def main() -> int:
    """Punto de entrada de línea de comandos."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--exp",
        choices=["e1", "e2", "e3", "e4", "e5", "e6"],
        help="Experimento a graficar.",
    )
    parser.add_argument("--all", action="store_true", help="Graficar E1 a E6.")
    args = parser.parse_args()

    dispatch = {
        "e1": plot_e1,
        "e2": plot_e2,
        "e3": plot_e3,
        "e4": plot_e4,
        "e5": plot_e5,
        "e6": plot_e6,
    }
    exps = list(dispatch.keys()) if args.all or not args.exp else [args.exp]
    for exp in exps:
        dispatch[exp](read_csv(exp))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
