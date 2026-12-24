# Third direction: does the failure in fast shear from isotropy matter for the benchmark?

**Status: independent view, corrected after judging.** 2026-12-23. [Ruling](../judge/v2_third_direction.md) on 20464b2a: **UNSOUND as written.** The recommendation survives on other grounds. The judge's wording stands in quotation marks; the first version is in the history at 20464b2a. No fit, no solve, no model evaluated on data. Numbers: [script](../../../validation/turbmom_v2_third_direction.py), `.log` beside it. Only simulations of flows that are not rows, and the calibration list.
**Not blind:** the coordinator told me T-ID's outcome (MISFIT), that the first four shear times carry much of it, and that the inferred rapid coefficients drift. I had not read the pages, audits or gates behind that when I wrote it. No scored row's value is used. x = S k/ε; |b| is the size of the anisotropy (b as in T-ID); R = 2Ω/S.

## Answer
1. "Directly: not for the fast runs, open for the slow ones. No steady flow mapped with its dissipation reaches the P/ε of the fast runs' first times (4.5 to 4.7, against at most 1.7). The slow runs' states at S t 2 to 4 do occur in b: in the outer layer of the concave wall of strongly curved channels (r_c/H 6, within 0.01 to 0.05 in b, at R about −0.35 to −0.55, dissipation not given) and roughly in the core of a mixing layer (within about 0.03 to 0.04, at higher x and P/ε). Plain channel and pipe don't have them. The slow runs are not shown to be where the law fails."
2. "Indirectly, probably: on made-up data the early times, mostly those of the slow runs, carry much of the list's power over the constants that decide rotation. T-ID's page credits the approach and the fast runs together."
3. **No new term follows from this failure,** because no broken assumption is identified. No refit now.
4. **I recommend no third stress-only version now,** but a record of judged negatives. A full pass by such a version: below 0.5%.

## 1. Relevance

**Where flows lie**

| Flow (not a row) | Place | x | P/ε | \|b\| |
|---|---|---|---|---|
| Channel Re_τ 5186, pipe 999 | y⁺ 5 to 15 | 12 to 19 | 0.6 to 1.7 | 0.58 to 0.63 |
| | y⁺ 30 | 6 to 7 | 1.1 | 0.47 |
| | y⁺ 60 to y/h 0.8 | 1.9 to 5.1 | 0.35 to 1.1 | 0.21 to 0.38 |
| | y/h 0.95 | 0.5 to 0.7 | below 0.05 | 0.12 to 0.15 |
| Rotating pipe N = 1, y⁺ 60 to y/R 0.7 | | 5 to 6 (as k S/P) | not given | 0.34 to 0.18, with R from 0.9 to 3.7 (axial shear only) |
| Curved channel r_c/H 6, Re_b 10000 | concave wall, y/H 0.80 to 0.89 (outer layer) | 2.5 to 3.0 (as k S/P) | not given | 0.28 to 0.31, **b₁₁ 0.02 to 0.14, b₂₂ 0 to −0.13, b₁₂ −0.20 to −0.17** |
| | convex side, y/H 0.05 to 0.15 | 8 to 10 (as k S/P) | not given | 0.32 to 0.61 |
| Mixing layer in time (Rogers & Moser), from time 105 | centre | 3.8 to 5.0 | 1.2 to 1.7 | 0.25 to 0.27, **b₁₁ 0.07 to 0.09, b₂₂ −0.04 to −0.09, b₁₂ −0.16 to −0.18** |
| | 3 momentum thicknesses out | 2.0 to 2.8 | 0.5 to 0.9 | 0.22 to 0.32 |
| *From isotropy, slow* (Rogers & Moin, 3 runs) | S t 0 to 2 | 1.2 to 2.4 | 0 to 0.8 | 0 to 0.29 |
| | S t 4 | 2.3 to 2.9 | 0.8 to 1.1 | 0.28 to 0.36 |
| | S t 6 and later | 3.6 to 7.0 | 1.2 to 2.2 | 0.30 to 0.47 |
| *From isotropy, fast* (Lee, Kim & Moin) | S t 2 | 14 | 4.7 | 0.31 |
| | S t 8 to 16 | 16 to 18 | 3.4 to 3.8 | 0.55 to 0.63 |

- **Nearest steady state to each early state** (distance = root of the sum of squares over all components of b; T-ID's chosen errors between papers are 0.026, 0.025, 0.010):

  | Early state | Curved channel | Mixing layer, within one thickness of the centre | Channel, pipe (above y⁺ 30) |
  |---|---|---|---|
  | slow run X, S t 2; 4 | 0.048 (r_c/H 20); 0.023 | 0.069; 0.003 | 0.16, 0.14; 0.13, 0.10 |
  | slow run U, S t 2; 4 | 0.040; **0.007** | 0.023; 0.028 | 0.16, 0.13; 0.13, 0.10 |
  | slow run W, S t 2; 4 | 0.014; 0.034 | 0.008; 0.098 | 0.15, 0.12; 0.11, 0.10 |
  | fast run, S t 2; 4 | 0.029; 0.035 (r_c/H 3) | 0.067; 0.220 | 0.15, 0.13; 0.10, 0.09 |

  - Found by the judge, reproduced here. Where no ratio is given it is r_c/H 6. It is a layer, not a point: 4 to 6% of the gap at r_c/H 6 lies within 0.04 of a slow early state.
  - *What still differs* in the curved channel: R about −0.3 to −0.8 where the match is, 0 in the runs. The match for run X at S t 2 is on the other side of the velocity peak and means little.
  - The mixing-layer column takes the best of all heights and times from 64 on, the time before 105 not self-similar. At the centre itself and from 105 the distances are 0.02 to 0.08 for runs X and U and S t 2 of W (last line of the log).
  - *One number of the ruling differs slightly here:* P/ε reaches 1.8, not 1.7, in the mixing layer from time 105 (1.5 thicknesses out). Before that, while the layer isn't self-similar, it is up to 3.3. The gap to the fast runs' 4.5 to 4.7 stays.
- "No counterpart" and "small |b| occurs only near a velocity peak or centre" are **withdrawn.** So is "by theory only" for free shear.
- **Slow runs near S t 4 share x, P/ε and |b| with the channel at y/h 0.5 to 0.8, but not the stresses.** So x, P/ε and |b| don't fix the state.
- **Late fast shear: half a counterpart.** From S t 8 its x and |b| are those of y⁺ 5 to 15, where the channel gathers 44% of its bulk velocity. But there −b₁₂ is 0.03 to 0.06 against 0.10, and P/ε at most 1.7 against 3.5. No homogeneous run has the wall and viscosity that act there.
- **Late slow shear: x and |b| fit, P/ε doesn't** (1.2 to 2.2, against at most 1.1 above y⁺ 60). For the mapped *wall* flows the steady runs are thus used by extrapolation; the mixing layer does reach 1.2 to 1.7.
- **"How fast the state changes along the path":** in channel, pipe, Couette flow and annulus the mean state of a fluid element doesn't change at all; rotating and curved flows are steady in their own frame. In free shear it changes slowly: k by about 0.3 to 0.4 in one eddy lifetime, b hardly, by similarity
  (order only, from memory). In the sink flow the streamwise strain in one lifetime is about 0.03 at y⁺ 15, 0.2 at 100, 0.5 at 300 (K 2·10⁻⁶; order only).

**Independent support, published.** Sekimoto, Dong & Jiménez 2016 (arXiv:1601.01646, read in part) compare *stationary* uniform shear with channels: the two are close in the log layer (the wall-normal velocity is stronger without a wall, 1.2 to 1.3 u_τ against 1.1), while "nonequilibrium flows, such as the initial shearing of isotropic turbulence, do not agree either with the channels or with" it, and most "do not even fall within the ranges".

**The other side.** The same paper says that a burst grows much like the weak shearing of isotropic turbulence. An eddy in the log layer lives about 4 to 5 shear times by k/ε; the same paper gives bursts a width of about 20. So early-time physics is *inside* every steady flow, averaged over eddies of all ages. A steady coefficient is such an average.
One set can hold wherever the mix of ages is alike, and drift where it isn't: strong rotation, the wall layer. **That limits the class; a term fitted to the early times wouldn't repair it.**

**By row family.** *Open:* curvature (10 rows) and free shear (5). *No direct effect found:* channel, pipe, open channel, annulus (35 rows), Couette (6), Couette-Poiseuille (16), supersonic (7): they need the right state in one small patch, and a wall layer. *Not mapped, so not known:* rotation (17); they need the right steady state at R far outside the list. *Weakly, by theory:* sink (6). Rough walls (13): no.
*Not mapped:* Couette, Couette-Poiseuille and rotating channel (no committed profiles of a non-row case); sink by theory only. x and P/ε in curved flow need a dissipation the files don't give. The round jet is held and not done.

## 2. If it did matter: two forms, neither proposed

| | A. g4, g5 vary with \|b\| | B. One more quantity: a lagged anisotropy |
|---|---|---|
| Exact limits | onset from isotropy (0.8 and the first-order values); zero trace; frame rule | the same, and A's state in steady shear |
| Constants, set by | 3 more: two steady values (steady shear), one scale (early times) | 1 or 2, the lag: early times only, **nothing in a steady flow** |
| Realizable | only with a limiter or a cubic term | the same |
| Published *(known second-hand)* | Girimaji 2000; Ristorcelli, Lumley & Abid 1995; Fu, Launder & Tselepidakis 1987; SSG's g1\*, g3\* are such terms | Speziale & Xu 1996 |
| **Cheapest kill** (data only, no fit) | times of equal \|b\| in slow and fast runs: if the pressure term over kS differs beyond its error, \|b\| isn't the variable | times of equal b and x but different S t: if they agree, nothing is lagged |
| Could gain | wall layer, some rotation rows, by luck of the steady values | **almost none:** in steady parallel flow a lag acts only through transport. In curved flow the stress axes turn along the path, so its effect depends on the objective derivative chosen; not worked out |
| Couldn't | rolls, transitional roughness, rotation in a contraction | the same |

**B has little to act on here.** A is a published idea with three more constants, whose steady values decide the rows, and those are what the list sets poorly.

## 3. Restricting the list: what it would take
**It has a price.** On the judge's made-up data, scoring only from S t 4.5 widens the lower end of the rotation window from 0.14 to 0.17 up to 0.40 to 0.85. Dropping only the fast runs' early times costs little. "Rotation is probably left open again" is not the only reading.

**An honest argument for restricting the list would have to show all of this, judged before any refit:**
0. "The assumption that broke is named first, in a judged derivation. T-ID's leave-out and window numbers may not choose the data. Both trend forms must pass." Also: a rehearsal with false-alarm and miss rates, and a new judged test before the rotation exception can open.
1. **A rule about states, not runs:** which (x, P/ε, |b|, R) count, taken from non-row flows as in section 1, the same for every paper, and with its margins given beforehand.
2. **That it cuts both ways.** It must also remove what fitted well, and it raises questions for steady runs with P/ε above 1.1. If only the misfitting points go, it is a rescue.
3. **What it costs:** on made-up data, how wide each constant becomes and how wrong a law it would still accept.
4. **New evidence.** Everything held has been seen, and everyone now knows where the misfit sits, me included. The fair test is a source nobody here has used: *stationary* uniform shear (Sekimoto et al.). It is uniform shear without rotation, already on the list, so it adds a source and not a flow. Its numbers aren't held yet.
5. **The record:** T-ID's MISFIT stays, and the law's claim shrinks to "calibrated for developed shear; fails from isotropy". "Run everywhere by one code path, such a law has a limited calibration range and a known failure on a calibration flow, which is reported beside every score. Declared valid for developed shear only, it would have a validity window, which the goal excludes."

**Why it wouldn't then be fitting the list to the answer:** only because the ground can be checked without any model and could come out the other way. **For the slow runs it did:** their states occur in curved flow and mixing layers. So this ground doesn't support dropping them. **Why it still looks bad:** nobody asked until the test had failed. The first line of such an argument would have to say so.

## 4. The strongest case against a third stress-only version
1. **Precision: withdrawn as an argument.** "The unrotated level of b12 is known to about 6% between sources; a fit to channel and pipe friction absorbs it. How well its change with rotation is known, and what that means for friction, was not worked out. This would concern any law calibrated on such data."
2. **It is hard to tell apart** from the published blend except by rotation, where its constants are weakest.
3. **Known gaps no constant closes:** rolls, transitional roughness, rotation in a contraction (exactly zero for the class), the slope at y⁺ 60 to 100 as a declared miss.
4. **The record:** each earlier form was stopped by its own line. Another try with the same state adds a try, not evidence.

*Speaking for such a version, and first overlooked:* varying coefficients escape the exactness result; constants alone remove most of the unstable-wall error at one Reynolds number (rotation audit); a set fitted without rotation is "a fair control" (options gate); the slow runs alone gave FIXED; terms quadratic in the stress are untested in the pipe.

**What a report could claim now** (sentences as ruled)
- "For homogeneous pressure-strain models linear in b with fixed constants, g3 = 0.8 and the exact symmetries, no plain-shear state within the range of seven sources gives an equilibrium with finite ε/(S k) at zero absolute vorticity."
- "In a rapid term linear in the stress, no constant g4 and g5 (g5 < 2) meet both exact onset and measured steady shear. Coefficients that vary with P/ε or |b| are not excluded."
- "One constant set of this linear form didn't follow the list's own shear flows within errors chosen by us (five bounded constants, ε/k prescribed, a 1/Re or 1/Re² trend, histories from S t 0). Without HOM25 the result sits on both limits. No cause is identified."
- "None of the six models run (five published and our version 1) meets line 15a as frozen; five miss by 5 points or more, S-A narrowly. For equations without y at constant total stress, a displaced log layer leaves P/ε unchanged. That this is the cause isn't shown."
- The state map: only the mapped values; no counterpart for the fast runs' early P/ε in the flows mapped; plain channel and pipe don't share the early stress components.

**It may not claim** that no stress-only law can work, that varying coefficients are excluded, anything about friction limits in general, "or that any named benchmark row is out of reach for the class"; nor that early shear is irrelevant to steady flows or to the benchmark, or that restricting the list by itself creates a validity window.

## 5. Recommendation and odds
1. **Write up what was tried:** "a record of judged negatives, not an impossibility result in the sense of goal.md".
2. **One small job beside it:** obtain the stationary-shear data and put them on the map. Data only. *Partly answered already by that paper's Table II* (judge): with P = ε it gives −b₁₂ 0.130 to 0.147, against 0.100 to 0.107 in the channel at y⁺ 100 to 300 and 0.129 to 0.134 in the pipe.
3. **Don't restrict the list and refit now,** from T-ID's own page and audit: the assumption that broke has to be named first.

| If a third stress-only version were built anyway | My odds |
|---|---|
| a restricted list gives a fit inside its errors | 65% *(bare guess; ignores that from S t 4.5 the 1/Re² form fails, which counts as MISFIT)* |
| ... and then leaves a constant for rotation open | 70% |
| wall rows gained over the published SSG/LRR-ω, outside the list | median +1; 80% between −6 and +8 |
| at least 5 wall rows gained | 15% |
| free-shear rows gained, of 5 | median 0; at most 1 with 90% |
| full pass | 0 as things stand (six transitional rough rows have no form); below 0.5% even with one |

Bare guesses, not results; only the zero is argued. **What would change my mind:** one set that also gives the steady state under rotation without being fitted to it.

## Assumed, not checked
- Mean states only. Flows with the same means can differ in structure: the argument for carrying more than the stress.
- Rogers & Moin's strongest run (C128W) overshoots: b₁₁ is 0.335 at S t 16 and 0.182 at 26, with P/ε near 1.9 both times. Either the state isn't set by P/ε, or the box is too small late in the run. Not resolved.
- Not read, to stay independent: `prior_art_reports/pressure_strain_high_shear_before.md` (search lines from it seen).
