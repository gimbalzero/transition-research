"""fp53 (seconds): a channel kappa target from committed DNS profiles (data/channel_dns, register keys Hoyas2008,
Hoyas2006, Lozano-Duran2014). Diagnostic, no model. The files give -Om_z+ = dU+/dy+ (column 7), so the log-law
indicator Xi = y+ dU+/dy+ needs no differentiation; kappa = 1/Xi where Xi is flat.
Two log-region definitions: A) 3 Re_tau^0.5 < y+ < 0.15 Re_tau (the overlap bound often used for high-Re wall flows,
from memory, unverified); B) 200 < y+ < 0.12 Re_tau. Reported: 1/mean(Xi) and the range 1/max .. 1/min of Xi in the
band. The finite-Re drift of Xi in the band is the honest spread of this target."""
import numpy as np, pathlib
root = pathlib.Path(__file__).resolve().parents[3] / "data" / "channel_dns"
print("fp53: channel kappa from the log-law indicator y+ dU+/dy+ (committed DNS)")
for name in ("hoyas_jimenez_Re950.prof", "hoyas_jimenez_Re2000.prof", "lozano_jimenez_Re4200.prof"):
    rows = [l.split() for l in open(root / name) if l.strip() and not l.lstrip().startswith("%")]
    a = np.array([[float(x) for x in r[:7]] for r in rows])
    yp, dU = a[:, 1], a[:, 6]
    ret = yp[np.argmax(a[:, 0])] / a[:, 0].max()
    Xi = yp * dU
    for lab, lo, hi in (("A", 3 * ret**0.5, 0.15 * ret), ("B", 200.0, 0.12 * ret)):
        m = (yp > lo) & (yp < hi)
        if m.sum() < 3:
            print(f"  {name}: Re_tau = {ret:.0f}, band {lab}: fewer than 3 points"); continue
        x = Xi[m]
        print(f"  {name}: Re_tau = {ret:.0f}, band {lab} ({lo:.0f} < y+ < {hi:.0f}, {m.sum()} pts): "
              f"kappa = 1/<Xi> = {1 / x.mean():.3f}, range {1 / x.max():.3f} .. {1 / x.min():.3f}")
