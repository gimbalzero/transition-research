"""How much of the low-Re fall of l = sqrt(-uv)/S at fixed y+ is the exact momentum balance with an unchanged shear?  Data only, screen-grade.
Rosa's remark: -uv+ = that - S+, that = 1 - y+/Re_tau, exact.  Hold S+(y+) at its high-Re value: the fall that follows is
   F0 = -ln sqrt[(that_lo - S_hi)/(that_hi - S_hi)],   and what is left over is the change of S+ itself.
NOT BLIND and no line: the S+ changes (3 to 13%) were seen in normal_share_shear_time_output.txt.  Count: 1 hypothesis (S+ universal) x 2 flows = 2."""
import numpy as np

import normal_share_shear_time as N

for name, lo, hi, Rl, Rh in (("channel 186/2004", N.channel("Re180"), N.channel("Re2000"), 186.337, 2004.304),
                             ("pipe 181/1000", N.pipe(180), N.pipe(1000), 181.06, 1000.0)):
    Sl, Sh, tl, th = 1 / lo["1/S"], 1 / hi["1/S"], 1 - N.AT / Rl, 1 - N.AT / Rh
    F = -np.log(np.sqrt(lo["-uv"]) / Sl * Sh / np.sqrt(hi["-uv"]))
    F0 = -0.5 * np.log((tl - Sh) / (th - Sh))
    show = lambda t, x: print(f"   {t:44s}", *(f"{a:+.3f}" for a in x), f"  mean {x.mean():+.3f}")  # noqa: E731
    print(name, "at y+", *N.AT.astype(int), f"  (balance closes within {np.abs(tl - Sl - lo['-uv']).max():.3f}, {np.abs(th - Sh - hi['-uv']).max():.3f})")
    show("fall of l, measured", F)
    show("fall of l from the balance, S+ unchanged", F0)
    show("change of S+, ln(low/high)", np.log(Sl / Sh))
    show("change of S+ if l kept its high-Re value", np.log(2 * tl / (1 + np.sqrt(1 + 4 * tl * hi["-uv"] / Sh**2)) / Sh))
