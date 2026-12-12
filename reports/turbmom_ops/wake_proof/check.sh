#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
lean reports/turbmom_ops/wake_proof/Wake.lean
python reports/turbmom_ops/wake_proof/bracket.py
python validation/turbmom_wake_memory.py | diff -u validation/turbmom_wake_memory.log -
echo 'Lean checks and numerical replay passed.'
