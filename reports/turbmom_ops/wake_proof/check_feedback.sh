#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../../.."
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
lean reports/turbmom_ops/wake_proof/Feedback.lean
for script in wake_feedback stationary_feedback force_phase; do
  python "validation/turbmom_${script}.py" | diff -u "validation/turbmom_${script}.log" -
done
echo 'Lean checks, transient replay and steady enclosures passed.'
