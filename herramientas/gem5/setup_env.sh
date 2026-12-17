#!/usr/bin/env bash
# Prepara el entorno dentro del contenedor ghcr.io/gem5/devcontainer.
#
# La imagen trae el simulador compilado (/usr/local/bin/gem5) y el compilador
# cruzado AArch64, pero no el árbol de fuentes de gem5. Este script:
#   1. clona gem5 en la etiqueta que coincide con el binario instalado, solo
#      para tener configs/, include/gem5/m5ops.h y util/m5 (no compila gem5);
#   2. compila libm5.a para AArch64;
#   3. imprime la versión y los tipos de CPU disponibles.
#
# Uso: bash scripts/setup_env.sh        (es idempotente)
set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
GEM5_SRC="${GEM5_SRC:-$RAIZ/gem5}"
GEM5_BIN="${GEM5_BIN:-gem5}"

command -v "$GEM5_BIN" >/dev/null || {
    echo "No se encontró '$GEM5_BIN'. ¿Estás dentro del devcontainer?" >&2
    exit 1
}
command -v aarch64-linux-gnu-gcc >/dev/null || {
    echo "Falta aarch64-linux-gnu-gcc." >&2
    exit 1
}

# La imagen no trae matplotlib (ni pip), que usa scripts/plot_results.py.
if ! python3 -c "import matplotlib" 2>/dev/null; then
    echo "Instalando python3-matplotlib ..."
    SUDO=""
    [ "$(id -u)" -ne 0 ] && SUDO="sudo"
    $SUDO apt-get update -qq
    $SUDO env DEBIAN_FRONTEND=noninteractive apt-get install -y -qq python3-matplotlib
fi

# 1. Versión del binario y clon de las fuentes en esa etiqueta.
# gem5 no tiene --version: la versión sale en el encabezado que imprime al
# ejecutar cualquier guion, así que se le pasa uno vacío.
VACIO="$(mktemp --suffix=.py)"
echo "pass" >"$VACIO"
VERSION="$("$GEM5_BIN" -d "$(mktemp -d)" "$VACIO" 2>&1 | grep -oE 'gem5 version [0-9]+(\.[0-9]+)+' | grep -oE '[0-9]+(\.[0-9]+)+' | head -n 1 || true)"
rm -f "$VACIO"
echo "gem5 instalado: versión ${VERSION:-desconocida}"

if [ ! -d "$GEM5_SRC/.git" ]; then
    ETIQUETA="v${VERSION}"
    if [ -n "$VERSION" ] && git ls-remote --exit-code --tags https://github.com/gem5/gem5 "refs/tags/$ETIQUETA" >/dev/null 2>&1; then
        echo "Clonando gem5 en la etiqueta $ETIQUETA ..."
        git clone --quiet --depth 1 --branch "$ETIQUETA" https://github.com/gem5/gem5 "$GEM5_SRC"
    else
        echo "AVISO: no existe la etiqueta '$ETIQUETA'; se clona la rama stable." >&2
        echo "       Comprueba que configs/ corresponda al binario instalado." >&2
        git clone --quiet --depth 1 --branch stable https://github.com/gem5/gem5 "$GEM5_SRC"
    fi
fi
echo "Fuentes de gem5: $GEM5_SRC ($(git -C "$GEM5_SRC" describe --tags --always 2>/dev/null || echo '?'))"

# 2. libm5.a para AArch64 (operaciones m5 que delimitan la ROI).
LIBM5="$GEM5_SRC/util/m5/build/arm64/out/libm5.a"
if [ ! -f "$LIBM5" ]; then
    echo "Compilando libm5.a para AArch64 ..."
    scons -C "$GEM5_SRC/util/m5" -j"$(nproc)" build/arm64/out/libm5.a
fi
echo "libm5: $LIBM5"

# 3. Resumen para anotar en el README y en la bitácora.
SE_PY="$GEM5_SRC/configs/deprecated/example/se.py"
if [ -f "$SE_PY" ]; then
    echo "se.py: $SE_PY"
    echo "Tipos de CPU disponibles:"
    "$GEM5_BIN" "$SE_PY" --list-cpu-types 2>/dev/null | grep -iE 'arm|^\s*(O3|Minor|TimingSimple|AtomicSimple)' || true
else
    echo "AVISO: no existe $SE_PY en esta versión; busca se.py con:" >&2
    echo "       find $GEM5_SRC/configs -name se.py" >&2
fi
