LIBRARIAN REPORT  commit=d582d75
Idea batch: "all-round room", five questions. Flows the growers must stay blind on are given in words only. No scores or score files are reported.

## Short answers
1. **Yes for the length, on channel and pipe, a priori.** `l = kappa/(4<1/s>)` is ledger 145: FAILED, too long from mid-height outward. The card's F2 is, as far as my algebra goes, the same law.
2. **Yes, several readings**, mostly from simulations, with pipe/channel about 0.75 to 0.9 in the outer layer.
3. **Yes.** Zero-stress surfaces treated as walls collapsed jets and wakes, and the edges pulled inward. I found the zero-flux argument nowhere in these words.
4. **Yes, three forms:** Result 57, sketch S3 and audition I13. None is the card's ball.
5. **The quantity has been used here as a Bradshaw Ri factor.** The card's additive-closeness form I did not find.

## 1. Integral or solid-angle wall length

**A. SAME FORM, length only** (`/home/user/transition-research/reports/turbmom_ops/b1d/v2_supply_law.md`, sections 8 to 15; `/home/user/transition-research/validation/turbmom_v2_supply_forms.log`; ledger 145 in `/home/user/transition-research/reports/turbmom_ops/discriminator/assumptions.md`)
- Form: `l = kappa/(4<1/s>)`, all directions equal, kappa = 0.401. It gives `kappa d1 d2/(d1+d2)` in a plane gap and `kappa (R^2-r^2)/(2R E(r/R))` in a pipe, the card's formulas.
- Tested against the needed length `l = nu_t^(3/4)/eps^(1/4)`: channels at Re_tau 547, 934, 1000, 2003, 5186; pipes 360, 550, 1000 (180 printed, not counted).
- Channel: +4 to +9% at y/h 0.2, +30 to +36% at 0.5, +57 to +70% at 0.9.
- Pipe 1000: -7% at 0.2, 0% at 0.3, +12% at 0.5, +33% at 0.7, +42% at 0.9.
- Pipe over channel at mid-radius: 0.83 measured, 0.68 from the length.
- Status: plan and kill lines committed first; judge UPHELD WITH LIMITS for this averaging rule only. Data only, no solve. The author had predicted failure from an existing length, so it was not blind.
- The judge's allowed sentence: "A carried intensity whose length is the direction-averaged wall distance is refuted on simulated channel and pipe data: that length is 30 to 70% too long from mid-height outward in the channel. Supply with another finite length is not refuted; ..."

**How the card's forms compare**
- **F2: SAME FORM as "form (i)"** (my algebra, not judged). With `q = C^(1/4) sqrt(k)` and `l = kappa y_r`: `nu_t = q l` and `eps = q^3/l`. With sigma_k = 1 the supply constant in that page's units is `C^(-1/2)` = 3.7 at C = 0.073; the page reads 4.0 to 5.5 from the channel budget. The damping functions differ. Form (i) was never solved; its length was refuted as above.
- **F1:** same geometry, but used as a mixing length. That differs from the needed length above by `(P/eps)^(1/4)`. I found no solve. In a plane channel it is `kappa H(y, 2h-y)`: version 1's harmonic form with every wall counted as a bound. Version 1's wall rows do not use that branch; they use `kappa D d tau^p`.
- **F3, F4:** the length is the same geometry; for the velocity scale see items 3 and 4.

**B. Relatives, different forms**
- **Harmonic of two walls with a frictionless wall counted** (Result 32(a), `/home/user/transition-research/reports/turbmom_results/R32.md`), Couette-Poiseuille type: clearly worse than each wall owning only its stress region. It kept the stress factor and is not the direction average.
- **"Every wall limits the eddy", minimum over walls** (ledger 147), unequal walls: failed with version 1's constants.
- **D7's width** (integral of the stress, not of view), in `L = [(1.43y)^-2 + W^-2]^(-1/2)`: meets the needed length within -15 to +12% on channel and pipe. This was a known answer, not a prediction.
- **Square duct** (Result 19): nearest wall only. I found no integral wall length tried on a duct.
- **Annulus:** the direction average was discussed on paper only ("geometry too strong in the pipe"). I found no solve.

**Published**, all second-hand in the repo: Buleev 1963 (rod bundles, no open text found), Launder, Reece & Rodi 1975 (average over directions, for wall reflection), Mellor & Yamada 1982 (the plane-gap form), Tucker et al. 2004 (solid-angle distance, read in full), Gessner & Emery 1981 (abstract only). See `/home/user/transition-research/reports/turbmom_ops/prior_art_reports/principle_2d_tensor_form_before.md`.

## 2. Pipe against channel, outer layer, matched y/h

| Record | Quantity | Pipe/channel | Status |
|---|---|---|---|
| Result 4 (`turbmom_results/R04.md`) | DNS mixing length | 0.83 to 0.90, already from eta 0.1 | result |
| Judge audit of the supply law (`judge/v2_supply_law_audit.md`) | needed length `nu_t^(3/4)/eps^(1/4)` | Re 1000: 0.91 (y/h 0.2) to 0.76 (0.9). Re 550: 0.94 to 0.75 | judge's reading |
| `ideas/scout_2026-12-11.md` | l/delta | about 0.83 to 0.88 at eta 0.3; 0.77 to 0.88 at 0.5 | scout, seen data |
| `turbmom_derivations.md`, D5 part A | `nu_t/v'` plateau | 0.75 to 0.80 | data reading |
| D41, assumption A31 | outer nu_t scale, same tau(eta) and W | pipe about 0.77 to 0.88 (four pairs, one unmatched in Re) | DNS spread not separated |

- The card's superpipe-over-channel figure (0.87 to 0.95) is higher than most of these. They are DNS against DNS at Re_tau up to about 2000, and not all the same quantity. I did not reconcile the two.
- Near-wall, low Re (judged): 4 to 8% shorter in the pipe at Re_tau 181, y+ 5 to 40.
- D37 E5: at Re_tau about 1000 the pipe/channel difference in the dissipation length splits mostly into shear, but the two pipe DNS differ too much to rule out P/eps.
- What has been said about the cause: the ratio is not shown to follow from geometry, nor not to (judge). D7's width gives 0.87 to 0.69 and comes within 11%.

## 3. Free edge closed by a distance-like length

| Form | What happened |
|---|---|
| **Result 36, "region":** `kappa H` between the region's own boundaries, zero-stress surfaces acting as walls | jets and wakes collapsed; "with a self-consistent edge the solution narrows, which pulls the edge in further". The wall jet's velocity maximum moved into the measured range, but it spread too slowly |
| **Result 18, side reading:** centre plane and one edge as if by a wall | every spreading rate far too low |
| **Result 18, main:** `kappa H` of the two turbulent edges, edges at c = 1.118 times the 1% point | jets too fast; plane wake and mixing layer about right. Here the edges do close the length |
| **Result 36, "uniform":** `(kappa/4) W`, W the half-layer (nearest relative of F4) | mixed: plane jet close, mixing layer high, round jet and wake low. In the wall jet the edge ran outward without bound |
| **Result 52:** edges pushed out by entrainment, length finite at the front, Laplace field | mixed; no pass |
| **Result 63:** nu_t uniform over the region | fronts moved into the profile tail; strongly over-spread |

- **F4 differs:** uniform `kappa/(4 phi min c)` from the whole section, with a fitted phi. I found no round-wake test of a uniform or edge-bounded length in the Results; I did not search them exhaustively.
- **Measured reading** (Results 24 and 51): a wall limits the eddy viscosity; an interface or a zero-stress surface does not, and the length stays finite at an edge.
- **Zero flux:** nearest record is Result 53, a different law (carried length). There the front advances by the flux of a carried intensity with a degenerate diffusivity; a harmonic face mean froze it numerically and an arithmetic mean did not. I found no record of the card's case (length proportional to distance from a moving edge). I did not check the card's argument.
- **Boundary layer, view closed at the edge:** `y(1 - y/delta)` is the harmonic of wall and edge. Version 1 uses that shape with a virtual edge at c times delta99, together with the stress factor (minimum of the two). The card's m = 1 is that edge term with c = 1.

## 4. Velocity differences averaged over a neighbourhood

**A. Result 57** (`turbmom_results/R57.md`), solved, negative by criteria fixed first
- Form: `nu_t = C_e l^2 u_e/(2s)`, `u_e = 2 sqrt(3) x` (standard deviation of U over `[y-s, y+s]`), with `s = l/kappa`, `l` version 1's length, window cut at walls. One constant, fitted on channel 2000.
- Outcome: wall flows drifted with Re and Couette type got worse; boundary layers lost friction; jets and wake moved together, so their ratio did not change. nu_t became finite on free-shear centrelines. Widening the span to reach the wall raised channel drag.
- Difference from F3: in the log layer at a flat wall both reach [0, 2y]. F3 uses differences from the centre point weighted 1/r^2, over a ball, with the length from geometry and no stress factor. At a channel centre R57's span is zero and F3's radius is h.

**B. Sketch S3** (`lines/nonlocal/STATE.md`), screen-grade: window span chosen by fastest turnover. It stayed wall-attached: nu_t 1.3 to 1.5 times DNS at y/h 0.05 to 0.2 and 2 to 4.5 times at 0.4 to 0.8 in the channel. Implied half-window from DNS: about 0.96y near the wall, 0.72y at mid-height, 0.61y at 0.9.

**C. Audition I13** (`lines/wildcard/STATE.md`), screen-grade: length = distance at which the total variation of U reaches `c sqrt(k)`, on a line (the ball version was proposed, the line version run). It overshot the outer length of channel and pipe by 40 to 140% for every c. KILLED as declared.

**A remark relevant to F3** (same STATE file, on paper): a jet and a far wake have nearly the same similarity profile, so any closure built only from the cross-stream profile at one station gives them nearly the same `nu_t/(U_s b)`.

## 5. Rotation length from strain-axis rotation and absolute vorticity

**Same quantity, my algebra:** in a rotating plane channel and in a curved channel, `2 Omega_ax omega_a` equals `Ri x S^2` with Bradshaw's Ri as used here. So F1c's N is that Ri's numerator.

**Tested with that Ri** (words only)

| Result | Flow | Form | Outcome |
|---|---|---|---|
| 17 | curved channel | `l/(1 + beta Ri)`, beta fitted on one case | works for mild curvature, fails for strong |
| 20 | rotating pipe | same beta | needed, but suppresses too strongly at large rotation |
| 28 | rotating plane channel | same beta | negative; "no local Ri law covers rotation and curvature". Better on the destabilised side with a marginal-stability floor |
| 29, 30 | both | search for a shared rule; held-out curved | stabilised side collapses on a global rotation number (empirical); the floor helps at high Re only |

**The card's form is different:** inverse lengths add, `c + beta N/u*`. In a log layer that is `l/l0 = 1/(1 + (4 beta/kappa) sqrt(Ri))` (my algebra), so it is linear in sqrt(Ri), not in Ri.
- **Nearest relative:** inventor C3 (`ideas/inventor_rotation_2026-12-23.md`), `l = l0 [1 + (N l0/v)^2]^(-1/2)`, v = 1.1 u_tau, stabilised side only. On paper it was much weaker than the slope on record. It adds in quadrature, not linearly. Not solved.
- **Ledger 68:** a `1 - beta Ri` cut for rotation-dominated strain on jet flanks was screened out.
- **Strain-axis rotation in the published form:** S-A-RC (Spalart-Shur) and SST-VRC were built and run as side columns on the rotating and curved family (`b1d/baseline_rc.md`). It is a factor on production, not a length. Scored outcomes exist; the coordinator must decide whether to give them.
- **Homogeneous rotating shear:** I found no screen of this term. Conditions 2 and 3 of `b1d/what_a_rule_needs.md` are the existing checks.

## Search record

| Question | Terms (at least four wordings) | Main hits |
|---|---|---|
| 1 | Buleev; Gessner, Emery; solid angle; mean distance; harmonic mean; integral length; `<1/s>`; direction-averaged; geometric length; every wall; duct, rod bundle | supply-law page, ledger 145 and 147, R19, R32, prior-art reports |
| 2 | pipe/channel; pipe over/less/against channel; pipe and channel with mixing length, l/R, matched y/h | R04, D5, D37, D41, scout 12-11, supply audit, condition 14 |
| 3 | free edge; edge distance; turbulent front/interface; collapse; zero flux; cannot spread; self-consistent edge | R18, R24, R36, R51, R52, R53, R63 |
| 4 | finite step; velocity difference across; neighbourhood; ball; window; filter width; parcel length; total variation | R57, S3, I13, `scout_2026-12-12.md` |
| 5 | strain axes; absolute vorticity; Spalart-Shur, S-A-RC; rotation length/term; Rayleigh; Richardson; curtain | R17, R20, R28 to R30, ledger 68, inventor C3, `baseline_rc.md` |

**Not searched or not read**
- Score, run and table files (including `rc_table.md`), sealed or injection files, and data folders.
- Source code beyond grep hits, the PDFs, and other branches.
- The many long lines my searches truncated.
- `prior_art.md` and `RESTART` were only searched, not read through.
- `lines/nonlocal` kernel forms beyond S1 to S3.
