"""Result 61 re-scored in the per-row scorecard_k format with the two-grid check (planner item r61-gridcheck).

The progress bar reads Result 61 from validation/turbmom_unify_r61_scorecard.log, which has no per-row grid check
(the bar's caveat). This script runs the same harness as validation/turbmom_scorecard_k.py (same rows, targets,
primary and coarse configurations, the same 2% grid rule) on three models: the principle and k-w 2006 (controls,
which must reproduce turbmom_scorecard_k.log) and Result 61 (scorecard model 'r61'; nothing changed in its physics).
A cell passes only with ✓ and without * or † (tools/progress.py rule).

    python validation/turbmom_scorecard_k_r61.py [--jobs 2]   -> .log, .json
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_scorecard_k as K  # noqa: E402

K.MODELS = {"Principle": "principle", "k-w 2006": "komega", "Result 61": "r61"}
K.HERE = Path(__file__).resolve()
K.published = lambda: {}

if __name__ == "__main__":
    K.main()
