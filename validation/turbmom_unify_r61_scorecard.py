"""Result 61 on the shared harness (src/turbmom/scorecard.py, mode 'full'): model 'r61' (Result 52 + axis factor
at the production site + geometric entrainment width + forcing-set min(tau_hat, 1)^p). The other models' full-mode
columns are in reports/turbmom_results/scorecard.md (validation/turbmom_scorecard_unified.log and
turbmom_unify_entrain_scorecard.log). The harness's tolerances are its own (TOL_DNS 3%, TOL_LES 5%), not Result 61's
declared criteria; its mixing-layer rows use n 1201 on path 'r52' (not grid-converged; see turbmom_unify_r61.log).

    .venv/bin/python validation/turbmom_unify_r61_scorecard.py -> .log alongside (about 20 min, 4 cores)
"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC  # noqa: E402

if __name__ == "__main__":
    res = SC.score_many({"r61": "r61"}, mode="full")
    txt = SC.markdown(res) + "\n\n" + SC.markdown(res, detail=True)
    print(txt)
    Path(__file__).with_suffix(".log").write_text(txt + "\n")
