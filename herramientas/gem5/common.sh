#!/usr/bin/env bash
# common.sh - Funciones y parámetros base compartidos por run_e1.sh .. run_e6.sh.
#
# Sistema base (docs/plan.md §5):
#   - Reloj: 2 GHz
#   - Cachés: L1I = 32 kB, L1D = 32 kB (privadas), L2 = 256 kB (compartida)
#   - Línea de caché: 64 B
#   - Todas las corridas verifican si stats.txt ya existe y está completo antes
#     de relanzar (ejecución idempotente y reanudable).
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
GEM5_BIN="${GEM5_BIN:-gem5}"
GEM5_SRC="${GEM5_SRC:-$ROOT_DIR/gem5}"
SE_PY="${SE_PY:-$GEM5_SRC/configs/deprecated/example/se.py}"
MAX_JOBS="${MAX_JOBS:-3}"

BASE_CLOCK_FLAGS=(
    --sys-clock=2GHz
    --cpu-clock=2GHz
)

BASE_CACHE_FLAGS=(
    --caches
    --l2cache
    --l1i_size=32kB
    --l1d_size=32kB
    --l2_size=256kB
    --cacheline_size=64
)

# Comprueba que los binarios AArch64 y se.py existan antes de lanzar un barrido.
ensure_ready() {
    if [ ! -f "$SE_PY" ]; then
        echo "No se encontró '$SE_PY'. Ejecutá primero: bash scripts/setup_env.sh" >&2
        exit 1
    fi
    if [ ! -x "$ROOT_DIR/bin/gemm_scalar" ]; then
        echo "Compilando benchmarks AArch64 con 'make all'..."
        make -C "$ROOT_DIR" all
    fi
}

# Resuelve el nombre del modelo de CPU según el binario instalado (ALL vs ARM).
cpu_model_name() {
    local short="$1"
    if "$GEM5_BIN" "$SE_PY" --list-cpu-types 2>/dev/null | grep -q "Arm${short}"; then
        echo "Arm${short}"
    else
        echo "${short}"
    fi
}

# Devuelve la cadena --param para fijar los anchos de O3CPU y el ROB.
# wbWidth se deja en su valor por defecto (8): en gem5 24.1, con wbWidth
# angosto y varios núcleos, más instrucciones terminan en un ciclo de las que
# caben en la ventana de writeback y gem5 aborta con
# "Assertion `idx >= -past && idx <= future' failed" (comprobado con
# gemm_omp, N = 64, 8 núcleos). El enunciado no pide escalar wbWidth.
o3_params() {
    local w="$1"
    local rob="${2:-192}"
    echo "system.cpu[:].fetchWidth=${w};system.cpu[:].decodeWidth=${w};system.cpu[:].renameWidth=${w};system.cpu[:].dispatchWidth=${w};system.cpu[:].issueWidth=${w};system.cpu[:].commitWidth=${w};system.cpu[:].squashWidth=${w};system.cpu[:].numROBEntries=${rob}"
}

# Devuelve la cadena --param para fijar la longitud vectorial SVE en modo SE.
# sve_vl_se se expresa en múltiplos de 128 bits (1=128b, 2=256b, 4=512b, 8=1024b).
sve_param() {
    local vl_bits="$1"
    local mult=$((vl_bits / 128))
    echo "system.cpu[:].isa[:].sve_vl_se=${mult}"
}

# Lanza una simulación de gem5 en segundo plano respetando MAX_JOBS.
# Si <out_dir>/stats.txt ya tiene al menos un bloque completo, la salta.
launch_sim() {
    local out_dir="$1"
    shift

    if [ -s "$out_dir/stats.txt" ] && grep -q "End Simulation Statistics" "$out_dir/stats.txt"; then
        echo "[SKIP] $out_dir (stats.txt ya existe)"
        return 0
    fi

    # Guion de configuración: se.py, o lo que fije SIM_CONFIG (p. ej. el
    # envoltorio de Ruby de run_e5.sh). Se copia ahora porque la corrida va
    # en segundo plano y el llamador puede cambiar SIM_CONFIG enseguida.
    local -a config=("${SIM_CONFIG[@]:-$SE_PY}")

    mkdir -p "$out_dir"
    printf '%q ' "$GEM5_BIN" -d "$out_dir" "${config[@]}" "$@" >"$out_dir/cmd.txt"
    echo >>"$out_dir/cmd.txt"

    while [ "$(jobs -rp | wc -l)" -ge "$MAX_JOBS" ]; do
        sleep 1
    done

    echo "[RUN ] $out_dir"
    "$GEM5_BIN" -d "$out_dir" "${config[@]}" "$@" >"$out_dir/sim.log" 2>&1 &
}

# Espera a que terminen todos los trabajos en segundo plano y verifica errores.
wait_all() {
    local fail=0
    for pid in $(jobs -rp); do
        if ! wait "$pid"; then
            fail=1
        fi
    done
    if [ "$fail" -ne 0 ]; then
        echo "ERROR: una o más simulaciones fallaron. Revisá los archivos sim.log." >&2
        return 1
    fi
}
