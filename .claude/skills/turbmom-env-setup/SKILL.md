---
name: turbmom-env-setup
description: Set up or repair the Python environment for the turbmom/hyptran repo in a fresh cloud container (missing numpy/scipy, slow tests, BLAS threading). Use at the start of any session before running scripts or tests.
---
# Environment setup

1. `python3 -c "import numpy, scipy, sympy, matplotlib, pytest"`. If that fails:
   `python3 -m pip install -q -r requirements-turbmom.txt` (pinned versions; a `.venv` is optional).
   A container restart can drop packages: re-run the import check after any restart.
2. Export single-threaded BLAS for small dense problems (much faster here; CI does the same):
   `export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1`.
3. Check the available CPU and memory for this session. Run independent validation scripts in parallel within the
   CPU budget your task gives, and never more processes than cores. Keep each script single-threaded.
4. Test suite: `python3 -m pytest -q` can take several minutes. Run it once at the end, not after every edit.
5. Caches: `validation/*.cache.json` are gitignored. `UNIFY_FRESH=1` bypasses them (verify_logs sets it).
6. Before launching long work, check free disk: `du -sh /tmp ~/.cache` and delete stale worktrees and caches if needed.
