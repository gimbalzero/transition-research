"""Could a factor of 2 in the weak slope be seen?  ../direction_rotation_curvature_visible.md.  Case parameters and errors only: of HOM27 the curvature parameter and
the strain, of Brethouwer 2005 the rates, run lengths and the printed range of S k/eps.  No stress is read, no slope is formed.
R = 2 Omega/S;  s = (U/r)/(dU/dn);  R = 2 s/(1 - s) puts curved shear on rotating shear (exact in the production terms);  B = R (1 + R)."""
import csv
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[4] / "data"
E12, HALF, RUN = .010, 3.0, .15        # error of b12 within one paper (T-ID's choice, not the source's), adjustment in shear times (T-ID's), rough plain b12
el = .5 * E12 / RUN                    # in the length: it goes as the root of the shear stress
B = lambda R: R * (1 + R)
print(f"error of one length: {100*el:.1f}% (b12 +-{E12} on about {RUN}); of a response, run against its plain reference: {100*el*2**.5:.1f}%\n")
print("case            s      R       B     strain  adjusted |  beta |B| for beta 2, 5 | weak (at most 0.3)? | 1-sigma error of beta | from rounding of s")
curved = {}
for c in "ABCDEF":
    v = [ln.split() for ln in open(D / f"curved_shear_holloway_tavoularis1992/HOM27{c}.DAT", errors="replace")]
    v = [(float(t[0]), float(t[2])) for t in v if len(t) > 9 and t[0].lstrip("+-").replace(".", "").isdigit()]
    s, tau = v[-1]
    R = 2 * s / (1 - s)
    b, adj = B(R), 1 - np.exp(-tau / HALF)
    dB = abs(B(2 * (s + .005) / (1 - s - .005)) - B(2 * (s - .005) / (1 - s + .005))) / 2 / abs(b)
    curved[c] = (s, b, adj)
    print(f"HOM27{c}       {s:+.2f}  {R:+.3f}  {b:+.3f}   {tau:5.1f}    {adj:.2f}    |     {2*abs(b):.2f}   {5*abs(b):.2f}      |  " + ("beta 5 too" if 5 * abs(b) <= .3 else "for beta 2" if 2 * abs(b) <= .3 else "no        ")
          + f"         |     {el*2**.5/abs(b)/adj:.2f}              |  {100*dB:.0f}%")
last = {}
for r in csv.DictReader(ln for ln in open(D / "rotating_homogeneous_shear_brethouwer2005/energy.csv") if ln[0] != "#"):
    lo, hi = float(r["Sk_over_eps_low"]), float(r["Sk_over_eps_high"])
    last.setdefault(float(r["R"]), {}).setdefault(r["series"], []).append((float(r["St"]), 100 * (hi - lo) / (hi + lo)))
for R in (-.5, -1., -1.5, .5):
    b = B(R)
    St = max(q[-1][0] for q in last[R].values())
    wide = [w for q in last[R].values() for t, w in q]
    print(f"rotation       -     {R:+.3f}  {b:+.3f}   {St:5.1f}    {1-np.exp(-St/HALF):.2f}    |     {2*abs(b):.2f}   {5*abs(b):.2f}      |  " + ("B = 0     " if b == 0 else "no        ")
          + "         |     " + ("no slope" if b == 0 else f"{el*2**.5/abs(b):.2f}    ") + f"          |  S k/eps known to {min(wide):.0f} to {max(wide):.0f}%")
print("\nfactor 1 - beta B of the trial law")
for bt in (2., 3., 5.):
    print(f"   beta {bt:.0f}: rotation R -1/2 {1-bt*B(-.5):.2f}, R +1/2 and -3/2 {1-bt*.75:.2f}; curved E {1-bt*curved['E'][1]:.2f}, F {1-bt*curved['F'][1]:.2f}, C {1-bt*curved['C'][1]:.2f}, D {1-bt*curved['D'][1]:.2f}")
print("\nThe slope from R = -1/2 alone.  True law 1 - beta B + c (beta B)^2 with c unknown between -1 and +1: slope read over true slope")
for bt in (2., 3., 5.):
    x = bt * .25
    print(f"   beta {bt:.0f}: {1-x:.2f} to {1+x:.2f}, a factor {(1+x)/(1-x):.1f} apart" if x < 1 else f"   beta {bt:.0f}: {1-x:.2f} to {1+x:.2f}, the sign isn't fixed")
print("the same for the curved cases, from the difference of the two bends (C against D, A against B), where the square mostly drops out")
for a, b in ("AB", "CD"):
    p, q = curved[a][1], curved[b][1]
    err = el * 2**.5 / abs(p - q) / curved[a][2]
    for bt in (2., 5.):
        lo, hi = (1 + c * bt * (p * p - q * q) / (p - q) for c in (1, -1))
        print(f"   {a}{b}, beta {bt:.0f}: {min(lo, hi):.2f} to {max(lo, hi):.2f}; error of beta {err:.2f}")
print("\nOne point against another at like B: curved F (B %.3f) against R = -1/2 (B -0.250), response of F if the slope is the same / twice as large" % curved["F"][1])
for bt in (2., 5.):
    f = abs(curved["F"][1])
    print(f"   beta {bt:.0f}: rotation {1+bt*.25:.2f}; F same {1+bt*f:.2f}, twice {1+2*bt*f:.2f}: {100*np.log((1+2*bt*f)/(1+bt*f)):.0f}% apart; F has done {100*curved['F'][2]:.0f}% of its adjustment")
