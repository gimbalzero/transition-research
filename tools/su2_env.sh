#!/usr/bin/env bash
# Recreate the SU2 reference environment (owner decision 2026-12-17: SU2 is the project's reference RANS code).
#
#   tools/su2_env.sh DIR
#
# Idempotent. Creates DIR/bin/micromamba, DIR/root (package cache) and DIR/env_su2 (SU2 8.5.0, Python 3.11,
# conda-forge). If DIR/env_su2/bin/SU2_CFD already runs, it only prints the version. SU2 is not on PyPI and the
# conda-forge build does not install with Python 3.12. Afterwards:
#   DIR/env_su2/bin/SU2_CFD cfg              (serial)
#   DIR/env_su2/bin/mpirun -n 4 DIR/env_su2/bin/SU2_CFD cfg   (if the build has MPI)
#   PYTHONPATH=DIR/env_su2/bin DIR/env_su2/bin/python -c "import pysu2"
set -euo pipefail
[ "$#" -eq 1 ] || { echo "usage: $0 DIR" >&2; exit 2; }
DIR=$(mkdir -p "$1" && cd "$1" && pwd)
MM="$DIR/bin/micromamba"
ENV="$DIR/env_su2"
SU2_VERSION=8.5.0
if [ -x "$ENV/bin/SU2_CFD" ] && ls "$ENV/conda-meta/su2-$SU2_VERSION-"*.json >/dev/null 2>&1; then
  echo "su2_env: $ENV already holds SU2 $SU2_VERSION"; exit 0
fi
if [ ! -x "$MM" ]; then
  echo "su2_env: downloading micromamba"
  curl -fsSL --retry 4 https://micro.mamba.pm/api/micromamba/linux-64/latest | tar -xj -C "$DIR" bin/micromamba
fi
export MAMBA_ROOT_PREFIX="$DIR/root"
"$MM" create -y -p "$ENV" -c conda-forge "su2=$SU2_VERSION" python=3.11
"$MM" list -p "$ENV" | grep -i -E '^ *(su2|python|mpich|openmpi) ' || true
echo "su2_env: done; SU2_CFD at $ENV/bin/SU2_CFD"
