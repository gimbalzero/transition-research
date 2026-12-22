# Target consistency: criteria, written before computing

Data only. No model is run or read. No target, limit, row or frozen file is changed.

**Seen beforehand.** No version-1 score, run1 file, judge report on run 1, F4 row or injection/suction file was opened.
I have seen screen-grade errors of one published stress model (S-RSM and later screens) on rotating-channel, curved-
channel, rotating-pipe and plane Couette flows at Reynolds numbers that are not those of the rows. I have read the
rows' centres and limits, and the Corenflos source files. The coordinator's brief says the Couette rows seem to put the
Couette-type Re_tau near 144.

## Part A, Corenflos
For each case and wall, routes to u_tau, each compared with the value tabulated on the source page:
1. **Stress balance** (source's numbers only): total stress nu dU/dy - <uv> from the profile, fitted by a straight line
   over 0.1 <= y/h <= 0.9, extrapolated to each wall.
2. **Wall law** (needs an outside law): u_tau that best fits a Reichardt profile to U at 5 < y+ < 100 and within 0.25 h
   of that wall. Constants (kappa 0.41, B 5.0), (0.40, 5.5), (0.384, 4.17). Not applied where tabulated u_tau < 0.07 m/s.
   **Control:** the same fit on DNS of known u_tau (Couette for the Couette-type case, channel for the others), sampled
   at the experiment's y/h; its bias is divided out.
3. **Flow rate** (source only): the integral of U/Uq over the gap is 1 at every station of a two-dimensional channel.
4. **Development:** station 5 against station 4. **Three-dimensionality:** size of W and uw. **Couette symmetry:**
   U(y) + U(h - y) = U_w. **Couette limit:** Re_tau at the case's Re from the Couette rows' own law.
A row's **disagreement of the source with itself** is the largest |route / tabulated - 1| over routes 1 and 2 (route 2
bias-corrected), reported also for route 1 alone.

## Part B, verdicts
g is a gap in units of the limits and u the uncertainty of the bridge in the same units.
- Two rows (or a row and another source) compared through a bridge: g = |t1 - t2'| / (w1 + w2), t2' the second carried to
  the first's case; u = half the spread of t2' over the listed bridges, divided by (w1 + w2).
- A group under one law: for each listed law form, the smallest possible largest |law - target| / w over the group
  (linear programme); g is the middle and u the half-range over the forms.
- **consistent:** g + u <= 1. **contradictory:** g - u > 1. **can't tell:** u >= 1 and |g - 1| <= u, or no bridge
  exists. **marginal:** anything else.

## Part B, groups and bridges
| Group | Bridge |
|---|---|
| channel (5), pipe DNS (6), open channel (6), Couette (6) rows, each alone | U+ = a + b ln Re_tau, and the same + c / Re_tau |
| Superpipe rows alone, and with the pipe DNS rows | the same, on U_b+ = sqrt(8 / lambda) |
| annulus radius ratio 0.99 against channel | the channel rows' two forms at the annulus' bulk Re |
| rotation to 0: the rotating-channel source's Ro = 0 case against channel rows | the same two forms |
| rotation to 0: the rotating-pipe source's N = 0 case against pipe DNS and Superpipe rows | the same two forms |
| curvature to 0: the curved-channel source's least curved data against channel rows | its straight case if it has one; else "can't tell" |
| Couette-Poiseuille zero-stress wall: CPQS against Cheng rows | log law in the common Reynolds number, two forms |
| Couette-Poiseuille (Corenflos) against Couette rows | the Couette rows' two forms (Part A) |
| Mach to 0: supersonic against incompressible | van Driest II and wall-viscosity Reynolds number with density factor |
| fully rough pipe (Nikuradse) rows among themselves; rough to smooth | 1/sqrt(lambda) = a + b log10(r/k), b free and b = 2 |
| fully rough channel Delta U+ pair | slope 1/kappa, kappa 0.38 to 0.42 |
| mixing layers r = 0 and 0.6; other F7, transitional roughness, sink flow | only where a stated law links rows; else "can't tell" |

A group not in this table that is found later is marked "added after computing".
