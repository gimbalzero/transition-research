JUDGE REPORT  mode=DERIVATION  item=b1d/v2_third_direction.md  commit=20464b2a

**VERDICT: UNSOUND as written.** The log reproduces and the arithmetic is right. But the headline of the state map ("no steady wall flow ... not the components of b") is contradicted by non-row data in directories the author opened, and by one line of its own log. Two arguments built on the map or on the goal also fail: precision, and "validity window".
**The recommendation** (no third stress-only version built from this failure, no refit now) **survives on other, committed grounds.** Its deliverable needs re-scoping.

## FINDINGS

**1. (decides) The curved channel has the stress components of the early slow shear times.**
- The page maps one curved case (r_c/H 10, Re_b 20000) and reports only |b|. Its own log at y/H 0.698 gives b11 +0.044, b22 +0.036, |b12| 0.216. That is large shear stress with nearly equal normal stresses, the mark of early shear. The table omits this and its R of −1.13.
- I ran the author's own functions on the other non-row curved cases. Distance is sqrt(Σ(Δb_ij)²):

| Early state (b11, b22, −b12) | Nearest steady state | Distance | Channel / pipe |
|---|---|---|---|
| R&M u, S t 4 (.123, −.118, .174) | r_c/H 6, Re_b 10000, y/H 0.89 (.129, −.122, .174) | **0.007** | 0.125 / 0.101 |
| R&M w, S t 2 (.100, −.084, .183) | same case, y/H 0.86 (.092, −.088, .184) | **0.014** | 0.145 / 0.116 |
| R&M x, S t 4 | same case, y/H 0.87 | 0.023 | 0.129 / 0.099 |
| R&M u, S t 2 | r_c/H 6, Re_b 5000, y/H 0.81 | 0.040 | 0.159 / 0.128 |
| R&M x, S t 2 | r_c/H 20, Re_b 5000 | 0.048 | 0.163 / 0.135 |
| Fast run, S t 2 | r_c/H 3, Re_b 5000, y/H 0.90 | 0.029 | 0.148 / 0.131 |

- T-ID's chosen paper errors are 0.026, 0.025 and 0.010, so the closest matches lie inside them.
- It is a layer, not a point. At r_c/H 6 (Re_b 10000 to 40000), 5 to 6% of the gap lies within 0.04 of an early state.
- S k/P there is 2.6 to 2.8, against 2.9 to 3.0 for runs x and u at S t 4.
- **What still differs:** R is about −0.35 to −0.55 there and 0 in the early runs. No dissipation is given, so x and P/ε are unknown.
- The ten curved rows are the same flow at Re_b 87000. They were not read.

**2. (decides) Free shear is not "by theory only".**
- `data/free_shear_r85/rogers_moser1994_shl05` holds stresses and dissipation for a mixing-layer simulation. It evolves in time but is nearly self-similar.
- At its centre: b = (.074 to .092, −.04 to −.08, −.157 to −.175), x 3.8 to 5.0, P/ε 1.2 to 1.7. That is 0.03 to 0.04 from an early slow state.
- At three momentum thicknesses from the centre (t 141): |b| 0.18, x 1.8, P/ε 0.37, with shear present. So "small |b| occurs only near a velocity peak or centre" is false.
- "Even the accepted steady runs are used by extrapolation" (P/ε above 1.1) holds for the mapped wall flows, not for this flow.
- Round-jet stresses are also held.

**3. (limits) What survives of "directly, no".**
- *Fast runs: yes, through P/ε.* It is 4.5 to 4.7 at S t 2 to 4. The largest in any steady flow mapped with a dissipation is 1.73.
- *Slow runs: no.* But T-ID's slow runs with the steady states reach chi2/dof 1.05, so the slow early times are not shown to be where the law fails. The page never separates the two.
- The map also mixes S k/ε with S k/P.
- "Below 0.2" is the value before S t 2. At S t 2, |b| is 0.20 to 0.31.

**4. (supports) The flows used are not rows, by equations and viscosity.** I ran the row guard's comparison; all are clear:

| Flow | Distance from nearest row |
|---|---|
| Channel 5186 | 24% |
| Pipe 999 (Re_b 37700, from memory) | 14% |
| Rotating pipe N 1, Re_b 44000 | 67% |
| Curved r_c/H 10, Re_b 20000 | 77% |

S k/ε, P/ε, |b| and the printed components are the right quantities. `verify_logs`: OK. Channel and pipe are calibration flows.

**5. (limits) Claim 2 is plausible, but its citation doesn't carry it.**
- `v2_tid.md` section 5 credits "the approach **and the fast runs**", not the early times.
- I checked it on made-up laws (T-ID's error model, linearised, histories still started at S t 0):

| Scored | 95% width, lower end of the rotation window | Width of b12(−1/2)/b12(0) | Width of g5 |
|---|---|---|---|
| all | 0.14 to 0.17 | 0.20 to 0.24 | 0.31 to 0.44 |
| from S t 4.5 | 0.40 to 0.85 | 0.26 to 0.49 | 0.69 to 2.4 |
| all but the fast runs' S t 2 and 4 | 0.17 to 0.24 | 0.20 to 0.32 | 0.42 to 0.60 |

- So early times do carry much of the power, **mostly those of the slow runs**. Dropping only the fast runs' early times costs little.
- "Rotation is probably left open again" is not the only reading. T-ID's committed side fit on shear numbers below 10 printed FIXED (no verdict).

**6. (decides section 3, point 5) "Validity window" is misread.**
- Goal: the rule "predicts the **benchmark quantities** of every flow family in coverage.md ... with no per-flow switch and no validity window". AGENTS.md: "A failing **row** is evidence of missing physics." SPEC section 3 lists homogeneous shear as "Reported, never scored".
- A law run by one code path everywhere, with its miss in early shear reported, has a limited calibration range and a known failure. It has a window only if it is *declared* valid for slow or developed shear only, or not run elsewhere. That second case is what the coordinator's 09:40 note excludes.
- The real price: it fails part of a flow on its own calibration list, and must say so.

**7. (decides section 3's completeness) The list omits conditions already on record.**
- T-ID page: "It may not be done: dropping the fast runs now and fitting again. The assumption that broke has to be named first, in a judged derivation."
- T-ID audit: the leave-out and window numbers "may not be used to choose data for a new fit".
- Also missing:
  - both Reynolds-trend forms must pass. Scored from S t 4.5, 1/Re passes and 1/Re² fails, which T-ID's rule calls MISFIT;
  - a rehearsal with false-alarm and miss rates;
  - a new judged test before SPEC's rotation exception can open.
- Points 1 to 4 are fair. Point 2 is good.

**8. (decides section 4, point 1) The precision argument does not follow.**
- "1% in b12 is about 1% in velocity" holds only with the other wall constants fixed. In the cited plan, κ and σ are fitted to channel and pipe friction and α follows, so the level of b12 is absorbed.
- What rotated friction needs is the *change* of b12 with R. The 6% scatter of the unrotated level says nothing about that. No calculation is shown.
- 0.156 ± 0.010 is scatter over sources with P/ε from 1.28 to 1.84. It is not purely measurement error.
- 25 of the 27 rotation and curvature limits are chosen floors (`bands.md`), not measured precision.
- As stated it bites on every law whose stress level is calibrated on such data, and on any class. It is about calibration data and the benchmark's limits, not about stress-only laws.

**9. (limits) The recommended small job is partly answered by the paper cited.**
- Table II of arXiv:1601.01646 prints S\* = S q²/ε of 6.82 to 7.70. With P = ε that gives −b12 = 0.130 to 0.147.
- The channel has 0.100 to 0.107 at y⁺ 100 to 300, the pipe 0.129 to 0.134. The text gives v′⁺ 1.2 to 1.3 against 1.1.
- So "agreeing in b within about 3%" already fails against the channel. "Its numbers aren't held yet" is true of the repository, not of the source.
- I could not rebuild all components consistently from the printed invariants.
- The quotations are accurate. But "an eddy lives about 4 to 5 shear times" is k/ε; the same paper gives bursts a width of about 20 shear times.

**10. (limits) "One of SPEC's three versions" is wrong.** SPEC sets no quota. Work goes back to the owner "after three versions **in a row that do not raise the best number of rows passed**".

**11. (limits) A "class-limit report" is not yet an impossibility result.** Goal.md requires a defined class, "the rows it cannot pass together", and an argument that covers the class. No judged argument names such a row. It can only be a record of negatives.

**12. (limits) Form B "almost none".** In curved flow the stress axes turn along the path, so a lag's effect depends on which objective derivative is used. The page doesn't say.

**13. (minor) Odds.** "Full pass 0" is argued (six rows have no form). 65%, 70%, the row gains and 15% are bare. 65% ignores finding 7's 1/Re² failure.

## UNMAPPED REGIONS

| Region | What mapping takes |
|---|---|
| Mixing layer, round jet | held; not done |
| Curved flow, x and P/ε | a dissipation; the files give none |
| Couette core | stresses and budgets are held, but only for flows that coincide with rows. It needs a disclosed reading of stresses and dissipation, or a non-row case |
| Rotating channel | profiles with stresses and dissipation; only a table is held |
| Couette-Poiseuille, sink flow | the same, off the rows |

Near-wall is mapped and doesn't overturn the fast-run statement. Curved flow and the mixing layer overturn the general one.

## CLASS-LIMIT SENTENCES

| Page's sentence | Ruling; exact text |
|---|---|
| 1 Zero absolute vorticity | Judged, but scope dropped. **"For homogeneous pressure-strain models linear in b with fixed constants, g3 = 0.8 and the exact symmetries, no plain-shear state within the range of seven sources gives an equilibrium with finite ε/(S k) at zero absolute vorticity."** |
| 2 g4, g5 | Judged. **"In a rapid term linear in the stress, no constant g4 and g5 (g5 < 2) meet both exact onset and measured steady shear. Coefficients that vary with P/ε or \|b\| are not excluded."** |
| 3 T-ID | Judged. **"One constant set of this linear form didn't follow the list's own shear flows within errors chosen by us (five bounded constants, ε/k prescribed, a 1/Re or 1/Re² trend, histories from S t 0). Without HOM25 the result sits on both limits. No cause is identified."** |
| 4 Slope | "Six published models" is wrong: one of the six is our version 1. **"None of the six models run (five published and our version 1) meets line 15a as frozen; five miss by 5 points or more, S-A narrowly. For equations without y at constant total stress, a displaced log layer leaves P/ε unchanged. That this is the cause isn't shown."** |
| 5 State map | Not as written. See the corrections. |

"May not claim" is right. Add: "or that any named benchmark row is out of reach for the class".

## DOES THE RECOMMENDATION FOLLOW?
- **"Don't restrict and refit now": yes,** from T-ID's page and audit, more firmly than from section 3.
- **"No third stress-only version now": yes as a choice,** because no broken assumption is identified and SPEC's Entry rule asks for one. Not from the state map or from precision.

**Overlooked, for a stress-only version:**
- Varying coefficients escape the exactness result (judged).
- The rotation audit found that constants alone remove most of the unstable-wall error at one Reynolds number.
- The options gate called a set fitted without rotation "a fair control".
- The slow runs alone gave FIXED.
- Terms quadratic in the stress are untested in the pipe.

**Overlooked, for carrying more than the stress:** rotation in a contraction is exactly zero for stress-only laws, but it is not a row. The one carrier tried (P1) failed.

**Later than the page's base** (branch `claude/v2-broken-assumption`, 71b680a, not audited): Test 1 "not decided"; Test 2 "holds", so constant rapid coefficients don't describe the fast runs' rapid part from S t 2 to 8. This strengthens "constant coefficients are inexact". It names no cause.

## CORRECTIONS (exact text)

**Answer 1:**
> "Directly: not for the fast runs, open for the slow ones. No steady flow mapped with its dissipation reaches the P/ε of the fast runs' first times (4.5 to 4.7, against at most 1.7). The slow runs' states at S t 2 to 4 do occur in b: in the outer layer of the concave wall of strongly curved channels (r_c/H 6, within 0.01 to 0.05 in b, at R about −0.35 to −0.55, dissipation not given) and roughly in the core of a mixing layer (within about 0.03 to 0.04, at higher x and P/ε). Plain channel and pipe don't have them. The slow runs are not shown to be where the law fails."

**Answer 2:**
> "Indirectly, probably: on made-up data the early times, mostly those of the slow runs, carry much of the list's power over the constants that decide rotation. T-ID's page credits the approach and the fast runs together."

**Section 1, S t 0 to 2:** delete "no counterpart" and "Small |b| occurs only near a velocity peak or centre". **By row family:** curvature and free shear become "open".

**Section 3, point 5, last sentence:**
> "Run everywhere by one code path, such a law has a limited calibration range and a known failure on a calibration flow, which is reported beside every score. Declared valid for developed shear only, it would have a validity window, which the goal excludes."

**Section 3, new point 0:**
> "The assumption that broke is named first, in a judged derivation. T-ID's leave-out and window numbers may not choose the data. Both trend forms must pass."

**Section 4, point 1:**
> "The unrotated level of b12 is known to about 6% between sources; a fit to channel and pipe friction absorbs it. How well its change with rotation is known, and what that means for friction, was not worked out. This would concern any law calibrated on such data."

**Section 4, point 4:** delete "and may spend one of SPEC's three versions for nothing".

**Section 5, point 1:** "a record of judged negatives, not an impossibility result in the sense of goal.md".

**WHAT IT MAY CLAIM:** the mapped values; no counterpart for the fast runs' early P/ε in the flows mapped; plain channel and pipe don't share the early stress components; no refit now.

**WHAT IT MAY NOT CLAIM:** that early shear is irrelevant to steady flows or to the benchmark; that rotated friction is out of reach by precision; that restricting the list by itself creates a validity window; that a class limit on rows exists.

**DISCLOSURES**
- I read non-row curved-channel cases (Re_b 5000 to 40000), the mixing-layer simulation and the round jet. No row's stresses were read, and no sealed, injection/suction or scores file was opened.
- Two scored open-channel values and some version 1 and screen errors stood in audit pages I read.
- I fetched arXiv:1601.01646. No model was solved on a flow; the width check integrates T-ID's homogeneous equations on made-up data.
- Nothing was committed. My worktree is removed. Scripts are in /tmp/claude-0/s/755704392552/scratchpad/tmp.55AqyaEZsa/s (they need a worktree of 20464b2a beside them as `wt`).

**NOT CHECKED**
- The second-hand papers of section 2, and the jet, wake and sink estimates (from memory on the page).
- Real-data widths for a restricted list; I did not run them, since that would be a refit.
- Whether the curved match holds at Re_b 87000.
- The Rogers & Moin C128W overshoot.
- The author's account of what was not read.
