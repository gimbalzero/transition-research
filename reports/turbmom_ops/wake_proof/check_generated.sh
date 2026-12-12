#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
lean reports/turbmom_ops/wake_proof/Generated.lean
python validation/turbmom_generated_phase.py | diff -u validation/turbmom_generated_phase.log -
python reports/turbmom_ops/wake_proof/phase_crosscheck.py
