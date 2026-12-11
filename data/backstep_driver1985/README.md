# Driver & Seegmiller 1985: backward-facing step, reattachment length

Source: D. M. Driver & H. L. Seegmiller, "Features of a reattaching turbulent shear layer in divergent channel
flow", AIAA J. 23(2), 163-171 (1985), doi:10.2514/3.8890. Numbers and files taken from the NASA Turbulence Modeling
Resource (TMR) validation case 2DBFS, now served at https://tmbwg.github.io/turbmodels/backstep_val.html (the old
host turbmodels.larc.nasa.gov fails TLS with a redirect certificate, Dec 2026). The data files are US-government
works distributed openly by TMR; the paper itself is not redistributed. Also ERCOFTAC Classic Collection case C.30.

Files (verbatim copies of the TMR files, downloaded 2026-12-11):
- `cf.exp.dat`: bottom-wall C_f vs x/H with error bars (laser oil-flow interferometry), referenced to conditions
  near x/H = -4 (TMR file revised 2015-10-17).
- `cp.expnew.dat`: bottom-wall C_p vs x/H, original and shifted so C_p = 0 near x/H = 40 (revised 2014-02-28).
- `cf_zero_crossings.py` / `.log`: linear-interpolation zero crossings of `cf.exp.dat` (cross-check below).

Flow (TMR page): Re based on step height H about 36,000 (corrected from the 50,000 earlier listed; Driver, personal
communication to TMR); Re_theta about 5000 before the step; boundary layer about 1.5 H thick at the step;
M = 0.128; top wall straight (zero divergence angle) for the TMR case; expansion ratio 1.125 (Ko 1993 Table 1).

Definition: x_r = streamwise distance from the step face to the mean reattachment point, where the mean wall shear
stress on the bottom wall changes sign from negative to positive; scaled by step height H.

| Source | Expansion ratio | Re_h | Method | x_r / H |
|---|---|---|---|---|
| Driver & Seegmiller 1985 (TMR page) | 1.125 | ~36,000 | oil-flow interferometry, interpolated zero C_f | **6.26 +- 0.10** |
| same, `cf_zero_crossings.log` (linear interpolation of the 21 C_f points, this directory) | 1.125 | | | 6.28 |
| same, as listed by Ko 1993 Table 1 (CTR Annual Research Briefs 1993, NTRS 19940019672) | 1.125 | 37,500 | | 6.3 |
| Jovic & Driver 1993 experiment (Ko 1993 Table 1) | 1.2 | 5,100 | | 6 |
| Le, Moin & Kim 1997 DNS, J. Fluid Mech., doi:10.1017/S0022112096003941 (abstract as quoted by a web search; paper not read) | 1.2 | 5,100 | DNS, mean of oscillating reattachment | 6.28 |
| Kim, Kline & Johnston 1980 (Ko 1993 Table 1) | 1.5 | 45,000 | | 7 |

Cross-check: the committed C_f data cross zero between x/H 5.882 (-0.22e-3) and 7.090 (+0.45e-3); linear
interpolation gives 6.28, inside 6.26 +- 0.10. The log also shows a sign change at x/H about 1.1: C_f is slightly
positive at x/H 0.484 (a secondary corner eddy under the primary bubble), so the wall shear of the primary
bubble is negative over 1.1 < x/H < 6.3. Only the reattachment crossing is a target.

Spread: for this geometry the measurement uncertainty is +-0.10 H (1.6%). Across step flows x_r/H runs from 6
(Er 1.2, Re_h 5100) to 7 (Er 1.5, strong pressure gradient); Ko 1993 notes the large expansion ratio of Kim et al.
imposes a significant freestream pressure gradient. Jovic & Driver report that x_r is only a weak function of Re.

Consequence for scoring: score the Driver & Seegmiller geometry only (Er 1.125, Re_h ~36,000, inflow boundary layer
matched to the measured C_f near x/H = -4). Proposed band x_r/H = 6.0-6.6: the measured +-0.10 widened to cover
the 6.0-6.3 spread at Er 1.2-1.125 and the inflow-thickness sensitivity noted on the TMR page; the Er 1.5 value (7)
is a different flow and is not used.
