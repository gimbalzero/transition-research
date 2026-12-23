"""S-A-RC / SST-RC: the entry point for the side columns, `b1d_rc.run_case` (finer grids, Newton correction, check
solves as for any row), on stand-in rows of off-row cases, and its time.  A stand-in's centre and band are
placeholders (1 and 0.05): nothing is compared.  SST-RC on the rotating channel is not run here (grids log)."""
import time

import numpy as np

from turbmom_b1d_rc_common import CASES
from turbmom_b1d_solver_common import solver_tag
from turbmom import b1d_rc

GROUPS = dict(rotating_channel=["rotating_channel.Retau_unstable", "rotating_channel.Retau_stable"],
              rotating_pipe=["rotating_pipe.lambda"],
              curved_channel=["curved_channel.Cf_convex", "curved_channel.Cf_concave"])


def stand_ins(flow):
    quantity = dict(rotating_channel="Retau", rotating_pipe="lambda", curved_channel="Cf")[flow]
    return [dict(row_id=f"stand-in {g}", family="F3", flow=flow, quantity=quantity, quantity_group=g,
                 value_unit="fraction of the value", value_centre=1.0, w=0.05) for g in GROUPS[flow]]


def main():
    print("run_case on off-row stand-ins" + solver_tag("b1d_rc"))
    for name in ("rotating_channel", "rotating_pipe", "curved_channel"):
        for model in b1d_rc.MODELS:
            if name == "rotating_channel" and model == "sst":
                continue
            case, beside, t = CASES[name], {}, time.time()
            out = b1d_rc.run_case(case, stand_ins(case["flow"]), model, beside=beside)
            seconds = time.time() - t
            for row, solves in out.items():
                recs = solves["main"]["starts"]
                values = [r.get("values", [None])[-1] for r in recs]
                note = beside[row]
                print(f"{name:18s} {model:4s} {row:40s} "
                      + " ".join("-" if v is None else f"{v:.6g}" for v in values)
                      + f"  grids {recs[0].get('grids')} labels "
                      + str(sorted({x for f in note.get("finer_grids", {}).values() for s in f for x in s["labels"]}))
                      + f" failed checks {len(note['failed_checks'])} held "
                      + str(any(v > 1e-5 for v in note["newton_correction"].values())))
            print(f"{name:18s} {model:4s} run time {seconds:.0f} s", flush=True)


if __name__ == "__main__":
    np.seterr(all="ignore")
    main()
