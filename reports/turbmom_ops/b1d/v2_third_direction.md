# Third direction: does the failure in fast shear from isotropy matter for the benchmark?

**Status:** independent view on paper, 2026-12-23, not judged. No fit, no solve, no model evaluated on data. Numbers: [script](../../../validation/turbmom_v2_third_direction.py), `.log` beside it. Only simulations of flows that are not rows, and the calibration list.
**Not blind:** the coordinator told me T-ID's outcome (MISFIT), that the first four shear times carry much of it, and that the inferred rapid coefficients drift. I have not read the pages, audits or gates behind that. No scored row's value is used. x = S k/ε; |b| is the size of the anisotropy (b as in T-ID); R = 2Ω/S.

## Answer
1. **Directly, no.** No steady wall flow I could map has the state of the first shear times. The first two (|b| below 0.2 under strong shear) have no counterpart at all; around S t 4 the slow runs share x, P/ε and |b| with the outer channel, but not the components of b.
2. **Indirectly, yes, in one way:** the early times are what gave the list most of its power over the constants that decide rotation. Take them out and rotation is probably left open again.
3. **So no new term follows from this failure, and dropping the early times doesn't rescue version 2.**
4. **I recommend no third stress-only version now,** but the class-limit report. A full pass by such a version: below 0.5%.

## 1. Relevance

**Where flows lie**

| Flow (not a row) | Place | x | P/ε | \|b\| |
|---|---|---|---|---|
| Channel Re_τ 5186, pipe 999 | y⁺ 5 to 15 | 12 to 19 | 0.6 to 1.7 | 0.58 to 0.63 |
| | y⁺ 30 | 6 to 7 | 1.1 | 0.47 |
| | y⁺ 60 to y/h 0.8 | 1.9 to 5.1 | 0.35 to 1.1 | 0.21 to 0.38 |
| | y/h 0.95 | 0.5 to 0.7 | below 0.05 | 0.12 to 0.15 |
| Rotating pipe N = 1, y⁺ 60 to y/R 0.7 | | 5 to 6 (as k S/P) | not given | 0.34 to 0.18, with R from 0.9 to 3.7 (axial shear only) |
| Curved channel r_c/H 10, Re_b 20000 | either side of the peak | 2.3 to 5 (as k S/P) | not given | 0.32 to 0.40; 0.09 at the peak |
| *From isotropy, slow* (Rogers & Moin, 3 runs) | S t 0 to 2 | 1.2 to 2.4 | 0 to 0.8 | 0 to 0.29 |
| | S t 4 | 2.3 to 2.9 | 0.8 to 1.1 | 0.28 to 0.36 |
| | S t 6 and later | 3.6 to 7.0 | 1.2 to 2.2 | 0.30 to 0.47 |
| *From isotropy, fast* (Lee, Kim & Moin) | S t 2 | 14 | 4.7 | 0.31 |
| | S t 8 to 16 | 16 to 18 | 3.4 to 3.8 | 0.55 to 0.63 |

- **S t 0 to 2: no counterpart** in a sheared part of a steady flow. Small |b| occurs only near a velocity peak or centre. There S vanishes, the rapid term with it, and transport rules (the log's "lag" is 0.2 to 1.8, against 0.05 or less from y⁺ 60 to y/h 0.5).
- **S t near 4, slow runs: the three numbers match the channel at y/h 0.5 to 0.8, the stresses don't.** −b₁₂ is 0.17 to 0.18 there against 0.09 to 0.13, and b still changes by 0.05 per shear time. So x, P/ε and |b| don't fix the state.
- **Late fast shear: half a counterpart.** From S t 8 its x and |b| are those of y⁺ 5 to 15, where the channel gathers 44% of its bulk velocity. But there −b₁₂ is 0.03 to 0.06 against 0.10, and P/ε at most 1.7 against 3.5. No homogeneous run has the wall and viscosity that act there.
- **Late slow shear: x and |b| fit, P/ε doesn't** (1.2 to 2.2, against at most 1.1 above y⁺ 60). So even the accepted steady runs are used by extrapolation.
- **"How fast the state changes along the path":** in channel, pipe, Couette flow and annulus the mean state of a fluid element doesn't change at all; rotating and curved flows are steady in their own frame. In free shear it changes slowly: k by about 0.3 to 0.4 in one eddy lifetime, b hardly, by similarity
  (order only, from memory). In the sink flow the streamwise strain in one lifetime is about 0.03 at y⁺ 15, 0.2 at 100, 0.5 at 300 (K 2·10⁻⁶; order only).

**Independent support, published.** Sekimoto, Dong & Jiménez 2016 (arXiv:1601.01646, read in part) compare *stationary* uniform shear with channels: the two are close in the log layer (the wall-normal velocity is stronger without a wall, 1.2 to 1.3 u_τ against 1.1), while "nonequilibrium flows, such as the initial shearing of isotropic turbulence, do not agree either with the channels or with" it, and most "do not even fall within the ranges".

**The other side.** The same paper says that a burst grows much like the weak shearing of isotropic turbulence. An eddy in the log layer lives about 4 to 5 shear times (x). So early-time physics is *inside* every steady flow, averaged over eddies of all ages. A steady coefficient is such an average.
One set can hold wherever the mix of ages is alike, and drift where it isn't: strong rotation, the wall layer. **That limits the class; a term fitted to the early times wouldn't repair it.**

**By row family**

| Family (rows) | Early-time failure matters? |
|---|---|
| channel, pipe, open channel, annulus (35), Couette (6), supersonic (7) | no; they need the right state in one small patch, and a wall layer |
| Couette-Poiseuille (16) | no by the same argument; zones of small stress not mapped |
| rotating channel, rotating pipe, curved (27) | not directly. They need the right *steady* state at R far outside the list (0, or ±0.5 to −1.5 by the exception) |
| sink (6), free shear (5) | weakly: mild, slow change |
| rough (13) | no |

*Not mapped:* Couette, Couette-Poiseuille and rotating channel (no committed profiles of a non-row case); sink and free shear by theory only.

## 2. If it did matter: two forms, neither proposed

| | A. Coefficients that vary with \|b\| | B. One more carried quantity: a lagged anisotropy |
|---|---|---|
| Form | g4, g5 run from their exact values at \|b\| = 0 to a steady value, over one scale | the rapid term sees an average of b over an eddy's life, with its own relaxation equation |
| Exact limits | onset from isotropy (0.8, and the first-order values); zero trace; frame rule | the same; must give A's steady state at steady shear |
| Constants | 3 more: two steady values, one scale. Steady shear and the early times | 1 or 2: the lag. Only the early times: **nothing in a steady flow** |
| Realizable | not by itself; a cubic term or a limiter near one vanishing component | not by itself |
| Published | variable coefficients: Girimaji 2000; Ristorcelli, Lumley & Abid 1995 and Fu, Launder & Tselepidakis 1987 (cubic). SSG's g1\*, g3\* are such terms too | relaxation at high shear: Speziale & Xu 1996. *(all known to me second-hand)* |
| **Cheapest kill** | data only: take pairs of times at **equal \|b\|** in slow and fast runs. If the pressure term over kS differs by more than its error, \|b\| can't be the variable. No fit | the same pairs at equal b and x but different S t: if they agree, nothing is lagged |
| Could gain | wall layer, some rotation rows, by luck of the steady values | **almost none:** in steady parallel and circular flow a lag acts only through transport |
| Couldn't | rolls, transitional roughness; no effect of rotation on a contraction | the same |

**B has almost nothing to act on here.** A is a published idea with three more constants, whose steady values decide the rows, and those are what the list sets poorly.

## 3. It doesn't matter directly: what follows
**Leaving the early times out has a price.** T-ID's plan says that steady states alone left one direction of the five constants weak and that the approach from isotropy mostly closed it. So the likely result of a restricted list is: it fits, and rotation is open. That leads to the exception (rotating shear as calibration), where 27 rows stop being a test, or to a guess.

**An honest argument for restricting the list would have to show all of this, judged before any refit:**
1. **A rule about states, not runs:** which (x, P/ε, |b|, R) count, taken from non-row flows as in section 1, the same for every paper, and with its margins given beforehand.
2. **That it cuts both ways.** It must also remove what fitted well, and it raises questions for steady runs with P/ε above 1.1. If only the misfitting points go, it is a rescue.
3. **What it costs:** on made-up data, how wide each constant becomes and how wrong a law it would still accept.
4. **New evidence.** Everything held has been seen, and everyone now knows where the misfit sits, me included. The fair test is a source nobody here has used: *stationary* uniform shear (Sekimoto et al.). It is uniform shear without rotation, already on the list, so it adds a source and not a flow. Its numbers aren't held yet.
5. **The record:** T-ID's MISFIT stays, and the law's claim shrinks to "calibrated for developed shear; fails from isotropy". Goal and requirements ask for no validity window, so this is itself a price: **the restricted law has one.**

**Why it wouldn't then be fitting the list to the answer:** only because the ground can be checked without any model and could have come out the other way; at S t 4 it nearly did. **Why it still looks bad:** nobody asked until the test had failed. The first line of such an argument would have to say so.

## 4. The strongest case against a third stress-only version
1. **Precision.** Friction limits are 0.5% (rotating channel, Re_τ), 1% (Couette, curved, rotating pipe, C_f or λ; medians of [bands](bands.md)). Steady b₁₂ differs by 6% between sources (0.156 ± 0.010). In such a law κ goes as (−uv/k)^1.5 ([plan](version2_fit_plan.md)), so 1% in b₁₂ is about 1% in velocity. **Plain friction can be fitted around that; rotated friction can't.** Passes there would be crossings.
2. **It is hard to tell apart** from the published blend except by rotation, where its constants are weakest.
3. **Known gaps no constant closes:** rolls, transitional roughness, rotation in a contraction (exactly zero for the class), the slope at y⁺ 60 to 100 as a declared miss.
4. **The record:** each earlier form was stopped by its own line. Another try with the same state adds a try, not evidence, and may spend one of SPEC's three versions for nothing.

**What a class-limit report could claim now** (each with its scope, from judged pages only)
- For linear pressure laws with the exact symmetries, no plain-shear state in the range of seven sources gives an equilibrium at zero absolute vorticity.
- No constants g4, g5 meet both exact onset and measured steady shear (as the coordinator states the judged proof; I haven't read it).
- One linear set didn't follow the list's own shear flows within the stated, chosen errors (T-ID, with its audit's limits).
- Six published models miss the slope at y⁺ 60 to 100; at constant stress a displaced log layer costs nothing in the energy balance. That this is the cause is not shown.
- **New here, if judged:** the state map: where steady flows lie against the calibration flows, and that the two overlap only in part.

**It may not claim** that no stress-only law can work, that varying coefficients are excluded, or anything about friction limits in general.

## 5. Recommendation and odds
1. **Write the class-limit report,** with the state map as its new part. It is the honest result of what was tried.
2. **One small job beside it:** obtain the stationary-shear data and put them on the map. Data only. It tells whether developed shear at P = ε and the log layer share one state, which any later one-point law needs.
3. **Don't restrict the list and refit now;** section 3 is the price.

| If a third stress-only version were built anyway | My odds |
|---|---|
| a restricted list gives a fit inside its errors | 65% |
| ... and then leaves a constant for rotation open | 70% |
| wall rows gained over the published SSG/LRR-ω, outside the list | median +1; 80% between −6 and +8 |
| at least 5 wall rows gained | 15% |
| free-shear rows gained, of 5 | median 0; at most 1 with 90% |
| full pass | 0 as things stand (six transitional rough rows have no form); below 0.5% even with one |

Judgements, not results. **What would change my mind:** stationary shear and the log layer agreeing in b within about 3%, together with one set that also gives the steady state under rotation without being fitted to it.

## Assumed, not checked
- Mean states only. Flows with the same means can differ in structure: the argument for carrying more than the stress.
- Rogers & Moin's strongest run (C128W) overshoots: b₁₁ is 0.335 at S t 16 and 0.182 at 26, with P/ε near 1.9 both times. Either the state isn't set by P/ε, or the box is too small late in the run. Not resolved.
- `prior_art_reports/pressure_strain_high_shear_before.md` exists; I saw search lines from it and didn't read it, since it may carry the view I was asked not to see.
