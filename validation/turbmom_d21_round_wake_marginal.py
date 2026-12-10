"""D21 (reports/turbmom_derivations.md): the round wake sits next to a marginal state of the k-width model.
Scan of the outer-length factor for the round and the plane wake (Result 74 model, committed constants, grid 1001
and 2001).  Printed: S, q = sqrt(k)max/u_s, integral P/eps, and S/q."""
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


out("Measured round wake: disk S 0.68, q 1.13, P/eps 0.09-0.13; DNS S 0.27, q 0.60, P/eps 0.25-0.33 (Result 64)")
out("flow | length factor | grid | S  q  P/eps  S/q")
for kind in ("round_wake", "plane_wake"):
    for f in (0.7, 0.85, 1.0, 1.1, 1.15, 1.2):
        for n in (1001, 2001):
            m = R.sim(kind, n, C=R.C0 * f, CD=R.CD0 / f)
            out(f"{kind} | {f:.2f} | {n} | {m['S']:.4f} {m['qmax']:.3f} {m['Peps']:.3f} {m['S'] / m['qmax']:.3f}")
out("Free decay with L = lambda b and Gaussian spreading: d ln sqrt(k) / d ln b = -C_D / (4 ln2 C lambda^2);")
out("the round wake needs -2 (u_s b^2 constant), the plane wake -1.")
LOG.close()
