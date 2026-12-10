---
name: turbmom-env-setup
description: Set up or repair the Python environment for the turbmom/hyptran repo in a fresh cloud container (missing numpy/scipy, slow tests, BLAS threading). Use at the start of any session before running scripts or tests.
---
# Environment setup

1. `python3 -c "import numpy, scipy, sympy, matplotlib, pytest"`. If that fails:
   `python3 -m pip install -q numpy scipy sympy matplotlib pytest` (a `.venv` is optional; both work).
   A container restart can drop packages: re-run the import check after any restart.
2. Export single-threaded BLAS for small dense problems (much faster here; CI does the same):
   `export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1`.
3. Machine: 4 CPUs, 16 GB. Run independent validation scripts in parallel (up to 4) as background jobs.
   Do not run one script multi-threaded.
4. Test suite: `python3 -m pytest -q` takes about 3 min (73 tests). Run it once at the end, not after every edit.
5. Caches: `validation/*.cache.json` are gitignored. `UNIFY_FRESH=1` bypasses them (verify_logs sets it).
6. Before launching long work, check free disk: `du -sh /tmp ~/.cache` and delete stale worktrees and caches if needed.
