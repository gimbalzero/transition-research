# Known answers of measure.py (trial seed 99001, small boxes); prints differences only.   bash checks.sh WORK
P=$(cd "$(dirname "$0")" && pwd); cd "$1" || exit 1; export PYTHONPATH=$P OMP_NUM_THREADS=1; rm -f c_*.npz*
m() { python "$P/measure.py" 99001 0 "$@"; }
m c_a.npz 64 .5 .02 .4 2 0 1 & m c_ride.npz 64 .5 .02 .4 2 2 1 & m c_fine.npz 64 .5 .02 .4 1 0 1 & (STOPAT=13 m c_res.npz 64 .5 .02 .4 2 0 1; m c_res.npz 64 .5 .02 .4 2 0 1) & wait
m c_big.npz 96 .333333333333333 .02 .8 1 & python "$P/flowD.py" 99001 0 c_path.npz 96 .333333333333333 .02 .8 1 60000 0 & wait
python - <<'P'
import numpy as np
L = lambda x: np.load("c_" + x + ".npz")
a, b, f, r, B, p = map(L, ("a", "ride", "fine", "res", "big", "path"))
def g(z, lo, hi):
    k = np.sqrt(np.arange(z["C"].shape[1]))*float(z["q"]); m = (k >= lo) & (k < hi); return z["C"][:, m].sum(1)/z["E0"][:, m].sum(1)
for lo, hi in ((1.5, 2.5), (2.5, 4), (4, 6), (6, 7.5)): print("k %.1f to %.1f: memory changes by a ride of 2 %.1e, by particle grid 1 against 2 %.1e" % (lo, hi, abs(g(a, lo, hi) - g(b, lo, hi)).max(), abs(g(a, lo, hi) - g(f, lo, hi)).max()))
print("broken off and resumed, bit for bit:", all(np.array_equal(a[k], r[k]) for k in a.files))
i = [j for j, (t, s) in enumerate(zip(B["t"], B["r"])) if abs(t - .8) < 1e-6 and s == 0][0]; e = B["E"][0].sum()
print("memory from 0 to .8, all sizes, against flowD's own particles: %.4f of the energy (their noise about .0024)" % ((B["C"][i].sum() - 1.5*p["path"][0])/e))
P
