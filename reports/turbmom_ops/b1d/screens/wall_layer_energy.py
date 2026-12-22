"""Reading S-SHAPE-1 (ideas/v2_wall_layer_shape.md, section 4): does energy carried in make the length pass kappa y?  One reading, no solve.
Committed before the budgets were opened by this session.  Channel Re_tau 1000 and 5200, Lee & Moser 2015.
  X = mean over y+ 60 to 100 of l/(kappa y that^p) - 1,   l = sqrt(-uv)/(dU/dy);   E = the same mean of (eps/P)^(1/4) - 1.
  P is -uv dU/dy from the mean and stress tables (the budget's own P is printed beside it).  eps is the budget's column
  "Viscous_Dissipation", taken as the pseudo-dissipation nu <du_i/dx_j du_i/dx_j>: tested by its partner, "Viscous_Transport",
  being nu d2k/dy2.  The true dissipation is that plus nu d2(vv)/dy2, printed beside it.
Outcome, at kappa 0.401, both flows:  E >= X/2: transport makes the excess, route 2 lives;  E <= X/4: it does not, route 2 is
dead as its cause;  otherwise undecided;  X < 0.02 in either: the necessary condition N1 falls.
If the outcome differs at kappa 0.384 or 0.41, or between the two dissipations, or if the budget's residual could change it: undecided.
Corrected after the first run: the residual added eps in place of taking it off (it printed 220% of P).  The outcome was
"undecided" before and after.
Description only: which term carries the energy over y+ 60 to 100, in % of P."""
from pathlib import Path

import numpy as np

B = Path(__file__).resolve().parents[4] / "data/wall_budget_dns/channel_lee_moser"
P_EXP = 0.639


def outcome(X, E):
    if min(X) < 0.02:
        return "N1 falls"
    if all(e >= x / 2 for x, e in zip(X, E)):
        return "route 2 lives"
    if all(e <= x / 4 for x, e in zip(X, E)):
        return "route 2 dead"
    return "undecided"


rows = []
for n in (1000, 5200):
    m, f, b = (np.loadtxt(B / f"LM_Channel_{n}_{t}.dat", comments="%") for t in ("mean_prof", "vel_fluc_prof", "RSTE_k_prof"))
    y, S, uv = m[:, 1], m[:, 3], -f[:, 5]
    vv, k = f[:, 3], 0.5 * (f[:, 2] + f[:, 3] + f[:, 4])
    assert np.allclose(y, b[:, 1]) and np.allclose(y, f[:, 1])
    Rt = y[-1] / m[-1, 0]
    grid = np.linspace(60, 100, 81)
    mean = lambda q: float(np.mean(np.interp(grid, y, q)))  # noqa: E731
    P = uv * S
    eps = np.abs(b[:, 7])
    d2 = lambda q: np.gradient(np.gradient(q, y), y)  # noqa: E731
    wall = (y > 5) & (y < 30)
    visc = np.max(np.abs(d2(k) - b[:, 4])[wall]) / np.max(np.abs(b[:, 4])[wall])
    residual = b[:, 2:7].sum(axis=1) - eps          # corrected after the first run: the file gives eps as positive
    true = eps + d2(vv)
    with np.errstate(all="ignore"):
        l = np.sqrt(np.maximum(uv, 0)) / S
        base = l / (y * (1 - y / Rt) ** P_EXP)
        r = eps / P
        E = [mean(q**0.25) - 1 for q in (r, true / P, (eps + np.abs(residual)) / P, (eps - np.abs(residual)) / P)]
        print(f"channel Re_tau {n}: viscous transport against d2k/dy2, y+ 5 to 30, off by at most {100 * visc:.1f}%; "
              f"budget P over -uv dU/dy {mean(b[:, 2] / P):.4f}; residual {100 * mean(residual / P):+.2f}% of P")
        print("  y+      l/(kappa y that^p)   eps/P   (eps/P)^(1/4)")
        for a in (30, 40, 50, 60, 70, 80, 90, 100, 150):
            print(f"  {a:3d}  {np.interp(a, y, base) / 0.401:14.3f}  {np.interp(a, y, r):12.3f}  {np.interp(a, y, r**0.25):10.3f}")
        terms = {name: 100 * mean(b[:, i] / P) for i, name in ((3, "turbulent transport"), (6, "pressure transport"), (4, "viscous diffusion"),
                                                               (5, "pressure strain (zero for k)"))}
    print("  carried in, % of P, y+ 60 to 100: " + ", ".join(f"{a} {v:+.2f}" for a, v in terms.items()))
    rows.append((mean(base), E))
print("\nkappa   X (1000, 5200)      E pseudo            E true              outcome pseudo, true")
found = set()
for kappa in (0.401, 0.384, 0.41):
    X = [q[0] / kappa - 1 for q in rows]
    res = [outcome(X, [q[1][i] for q in rows]) for i in range(4)]
    found |= set(res)
    print(f"{kappa:.3f}  " + "  ".join(" ".join(f"{100 * v:+7.2f}%" for v in w) for w in (X, [q[1][0] for q in rows], [q[1][1] for q in rows])),
          " ", res[0], ",", res[1], "| with the residual added, taken off:", res[2], ",", res[3])
print("OUTCOME:", found.pop() if len(found) == 1 else "undecided")
