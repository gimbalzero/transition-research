"""Result 60 on the shared harness (src/turbmom/scorecard.py, mode 'full'): model 'r60' next to 'r52'.
The harness's tolerances are its own (TOL_DNS 3%, TOL_LES 5%), not Result 60's declared criteria; its
mixing-layer rows use n 1201 for path 'r52' (not grid-converged; see turbmom_unify_entrain_mlgrid.log).

    .venv/bin/python validation/turbmom_unify_entrain_scorecard.py -> .log alongside
"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import scorecard as SC  # noqa: E402

if __name__ == "__main__":
    res = SC.score_many({"r52": "r52", "r60": "r60"}, mode="full")
    txt = SC.markdown(res) + "\n\n" + SC.markdown(res, detail=True)
    print(txt)
    Path(__file__).with_suffix(".log").write_text(txt + "\n")
