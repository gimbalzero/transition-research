#!/usr/bin/env bash
# Recreate the Dedalus 3.0.5 environment used by tools/dedalus_wall1d.py (Burns et al. 2020, Phys. Rev. Research 2,
# 023068). It is a separate conda-forge environment (Python 3.12), not the project .venv: the two sides exchange data
# only through data/dedalus_wall1d/results.csv.
#
#   tools/dedalus_env.sh [ENV_DIR]        # default: $DEDALUS_ENV or ~/.local/share/turbmom/dedalus-3.0.5
#   OMP_NUM_THREADS=1 ENV_DIR/bin/python tools/dedalus_wall1d.py
#
# Idempotent: does nothing when ENV_DIR already holds a working Dedalus 3.0.5; reuses a micromamba binary already
# downloaded next to it. Needs curl, tar with bzip2, and network access to micro.mamba.pm and conda-forge.
set -euo pipefail

ENV_DIR="${1:-${DEDALUS_ENV:-$HOME/.local/share/turbmom/dedalus-3.0.5}}"
BASE="$(cd "$(dirname "$ENV_DIR")" 2>/dev/null && pwd || dirname "$ENV_DIR")"
MM_DIR="$BASE/micromamba"
MM="$MM_DIR/bin/micromamba"
export MAMBA_ROOT_PREFIX="$MM_DIR/root"

check() {
  OMP_NUM_THREADS=1 "$ENV_DIR/bin/python" -c \
    'import sys, dedalus; sys.exit(0 if dedalus.__version__ == "3.0.5" else 1)' >/dev/null 2>&1
}

if [ -x "$ENV_DIR/bin/python" ] && check; then
  echo "Dedalus 3.0.5 already present in $ENV_DIR"
  exit 0
fi

mkdir -p "$MM_DIR"
if [ ! -x "$MM" ]; then
  echo "downloading micromamba to $MM_DIR"
  curl -fsSL https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xj -C "$MM_DIR" bin/micromamba
fi
"$MM" --version

if [ -d "$ENV_DIR/conda-meta" ]; then
  "$MM" install -y -p "$ENV_DIR" -c conda-forge dedalus=3.0.5 python=3.12
else
  "$MM" create -y -p "$ENV_DIR" -c conda-forge dedalus=3.0.5 python=3.12
fi

check || { echo "Dedalus 3.0.5 not importable from $ENV_DIR" >&2; exit 1; }
OMP_NUM_THREADS=1 "$ENV_DIR/bin/python" -c \
  'import sys, numpy, scipy, dedalus; print("python", sys.version.split()[0], "numpy", numpy.__version__, "scipy", scipy.__version__, "dedalus", dedalus.__version__)'
echo "ok: $ENV_DIR"
