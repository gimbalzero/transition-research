"""D17b (reports/turbmom_derivations.md): the plane jet / plane wake ratio of the Result 74 k-width model as its
transport constant is scaled, and the round flows at the same constants.  The wake rate S = (U_inf/u_s) db/dx is a
rate in time; by the symmetry in D17b it is also the model's temporal-jet rate.  Grid 1001 and 2001."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "validation"))
import turbmom_r74_kwidth as R  # noqa: E402

LOG = open(pathlib.Path(__file__).with_suffix(".log"), "w")


def out(s):
    print(s, flush=True)
    LOG.write(s + "\n")


out("Measured: plane wake S 0.060 (DNS unforced) to 0.105 (weakly forced; experiments 0.075-0.105); temporal plane jet 0.0715;")
out("          spatial plane jet 0.100-0.110, q 0.29, P/eps 0.79-0.80; round jet 0.086-0.102, q 0.30; round wake 0.27-0.68")
out("scale on C | grid | plane wake S, q, P/eps | plane jet S, q, P/eps | jet/wake | round jet S, q | round wake S")
for s in (1.0, 0.8):
    for n in (1001, 2001):
        r = {k: R.sim(k, n, C=R.C0 * s, CD=R.CD0) for k in ("plane_wake", "plane_jet", "round_jet", "round_wake")}
        w, j, rj, rw = (r[k] for k in ("plane_wake", "plane_jet", "round_jet", "round_wake"))
        out(f"{s:.2f} | {n} | {w['S']:.4f} {w['qmax']:.3f} {w['Peps']:.3f} | {j['S']:.4f} {j['qmax']:.3f} {j['Peps']:.3f} | "
            f"{j['S'] / w['S']:.3f} | {rj['S']:.4f} {rj['qmax']:.3f} | {rw['S']:.4f}")
out("Uniform eddy viscosity (closed form): spatial plane jet S = 3.107/R_T, temporal S = 1.386/R_T, ratio 2.24")
LOG.close()
