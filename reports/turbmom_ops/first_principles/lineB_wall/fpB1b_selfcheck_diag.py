"""fpB1b: after-verdict diagnostic for the two self-checks that failed in fpB1 (C1 link, C2). Does not change the
LOOPB1 verdict. Owner sandbox, line B, 2026-12-13. Screen-grade."""
import numpy as np
from fpB1_wall_modes import trajectories, mode_fields, grid

# C2: the birth state does not need the renewal solution (which has no growing state at c = 1e-3)
n0, wt = grid(28, 56)
out = trajectories(1e-3, 28, 56, 2)
b = np.sum(wt[:, None] * out[2][0].astype(float), 0)
print(f"C2 diagnostic, birth state at c = 1e-3 computed directly: uu, vv, ww = {b[0]/b[:3].sum():.4f}, {b[1]/b[:3].sum():.4f}, "
      f"{b[2]/b[:3].sum():.4f}; energy relative to the free mode {b[:3].sum():.4f} (exact 1/2, 0, 1/2; 1)")
# C1 link: error of the production fields against the independent evaluation, as the step is halved
rng = np.random.default_rng(7)
modes = []
for _ in range(20):
    k0 = rng.normal(size=3); k0 *= rng.uniform(0.5, 2.0) / np.linalg.norm(k0)
    u0 = rng.normal(size=3); u0 -= k0 * (u0 @ k0) / (k0 @ k0)
    rng.uniform(0.3, 2.0), rng.uniform(0.5, 3.0)
    modes.append((k0, u0))
for steps in (1600, 2000, 4000, 8000):
    worst = 0.0
    for k0, u0 in modes:
        c = np.linalg.norm(k0)
        o = trajectories(c, 0, 0, steps, n0=(k0 / c)[None, :], wt=np.ones(1), keepA=True)
        for beta in (1.0, 2.0, 3.0):
            i = int(round(beta / (80.0 / steps)))
            ref = mode_fields(k0, u0, 1.0, o[0][i])
            worst = max(worst, np.linalg.norm(o[4][i][0] @ u0 - ref) / np.linalg.norm(ref))
    print(f"C1 link diagnostic, {steps} steps (step {80.0/steps:.3f}): worst relative difference {worst:.1e}")
