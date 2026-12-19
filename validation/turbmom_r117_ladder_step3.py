"""Result 117 reading (R117 §7, §10 item 5): test-ladder step 3 (free shear) with candidate principle_lea (D86 item 9')
beside the textbook baseline, at the ladder's own grids and checks (validation/turbmom_ladder.py, frozen verdict rule).
A reading on calibration rows only; steps 2 and 4 are not re-run (identical by P86a, R117 §10 item 5).
    python validation/turbmom_r117_ladder_step3.py   -> .log
"""
import sys
import warnings
from pathlib import Path

V = Path(__file__).resolve().parent
sys.path.insert(0, str(V))
import turbmom_ladder as LAD  # noqa: E402

L = []


def P(s=""):
    print(s, flush=True); L.append(s)


if __name__ == "__main__":
    warnings.filterwarnings("ignore")
    LAD.run("principle_lea", [3], 4, P)
    V.joinpath("turbmom_r117_ladder_step3.log").write_text("\n".join(L) + "\n")
