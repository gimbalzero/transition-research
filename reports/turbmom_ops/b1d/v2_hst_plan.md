# Plan: our own simulation of stationary uniform shear, to read the pressure split

**Status:** plan, 2026-12-23, for the judge. **Nothing simulated.** Identifiability and rehearsal: `validation/turbmom_v2_hst_rehearsal.py` / `.log` (made-up numbers only). The code is another session's (`claude/v2-hst-dns`). Decision behind it: [third decision](version2_direction.md).
S = 1; axes 1 stream, 2 gradient, 3 span; R = 2Ω/S, R = -1 is zero absolute vorticity; b_ij = u_i u_j/2k - δ_ij/3; x = ε/(S k).

## 1. Questions
- **Q1.** Does **one constant set** (g1\*, g3\*, g4, g5) describe the measured **rapid** part over the steady states, without and with rotation?
- **Q2.** Does **one constant g1** describe **slow part plus uneven dissipation,** L = -g1 x b?
- **Q3.** If Q1 is no: do the coefficients follow a measured one-point quantity, or none of those tested?

**The rapid part includes the pressure of the Coriolis force.** Rapid, slow and dissipation tensor are printed apart; L is their measured sum, not a remainder.

## 2. What the states can tell (paper)
**A stationary state has production equal to dissipation. Exactly.** Two consequences:
- **P/ε is 1 in every state, so these runs can't say whether coefficients follow P/ε.** That needs growing states: another plan.
- x = 2|b_12|, so S k/ε = 1/(2|b_12|). They are one quantity, not two.

**One state, three numbers, four coefficients:**

    φ_11 - φ_22 = 2 (1+R) g5 b_12 + 2 g1* b_12 (b_11 - b_22)          φ_33 = -(2/3) g4 b_12 + 2 g1* b_12 b_33
    φ_12 = 0.4 - g3* |b|/2 + g4 (b_11+b_22)/2 + g5 (1+R)(b_22-b_11)/2 + 2 g1* b_12²

- One state leaves one combination open (smallest singular value 0). Two rates of rotation determine all four, with 2 checks; the seven states below leave 17 checks. **At R = -1 the g5 terms vanish** and the first line gives g1\* alone.
- L has one constant and three numbers: **one state already tests Q2** (are the three ratios equal?).

**The states lie on one line, R. So Q3 can only refute.** Any quantity that runs smoothly along R could pose as the cause. What helps is that the candidates run differently:

| Candidate | Along R from 0.1 to -1 (illustration: SSG's linear part) | What refutes it |
|---|---|---|
| 1 + R, absolute vorticity over strain | falls steadily, 1.10 to 0 | equal coefficients at -0.25 and -0.75 with others between |
| S k/ε = 1/(2\|b_12\|) | smallest near -0.5, equal at pairs either side | different coefficients at such a pair |
| \|b\| | **constant:** in the linear model \|b\| doesn't depend on R at all | coefficients that change while \|b\| doesn't |

## 3. Runs
| State | R | Box | Expected | Risk |
|---|---|---|---|---|
| A1 | 0 | standard | stationary by box limitation (published) | - |
| A2 | 0 | 1.5 times longer and higher over the span | the same | shows the box's own effect |
| B | -0.25 | standard | stationary | long-lived eddies uniform along the stream |
| C | -0.5 | standard | **may burst or run away:** such eddies grow fastest here, at up to S/2 | highest |
| D | -0.75 | standard | as B | as B |
| E | -1 | standard | stationary if it grows in open space; one source saw growth to S t 14 | slow drift |
| F | +0.10 | standard | near the end of growth; **may decay** | high |

- **Box** Lx:Ly:Lz = 3:2:1 It lies in the region the published runs call acceptable, 2 < Lx/Lz < 5 and Lx/Lz < 2 Ly/Lz (that data's README); so does A2. That region is for R = 0; with rotation it is an assumption.
- **Size.** Small: S Lz²/ν = 1000, Re_λ about 35, about 96 × 96 × 48 points. Large: 2000, about 49, 160 × 160 × 80. Rough estimates. All seven states on the small size; A1 and E again on the large one, for the Reynolds number.
- **Discard** the first S t 100, longer if k or b_12 still drifts.
- **Averaging,** from the error targets below and assumed fluctuations, with 20 shear times between independent samples: **S t of about 1400 for b_11, 900 or less for the rest.** So 1500 per state, split over up to four sessions with different starts (each with its own discard).
- **Cost line:** days = S t × steps per shear time × seconds per step / 86400. For one day on one machine the small size (about 60 steps per shear time) needs 0.96 s per step for S t 1500. The large one (about 100) needs 0.58, and 2.3 if split over four sessions. *The code session's speed table fills this in; the grid follows from it, not the other way round.*
- **Pilot first: A1, S t 300.** It measures fluctuations and decorrelation times and replaces my assumptions. It may change the averaging time only, never a rule. Its pressure split isn't printed.

**Remeshing loss.** The code drops some modes at each remeshing and books the loss per stress component. It isn't dissipation, so it is printed apart, never added to L.

**A state counts only if** that loss is at most 0.002 S k in every component, production and dissipation agree within 2%, both halves of the record agree within two standard errors in every number, and the resolution check passes. Otherwise it is reported as "not stationary" with its growth rate and the energy in eddies uniform along the stream, and enters no reading.

## 4. Errors and reading rules
**Targets (one standard error):** b_11, b_22, b_12: 0.006, 0.005, 0.003. Every pressure and dissipation number: 0.005 of S k. From block averages, blocks at least two decorrelation times long. A further 0.005 per number stands for box and resolution; A1 against A2 and a finer grid check it. **If it is larger, the larger value is used.**

The model is fitted to the pressure numbers by least squares, with the errors of b carried through it. "Miss" is the rms misfit beyond the errors.

| Reading (Q1 and Q2 alike) | When |
|---|---|
| **constant** | p > 0.01, and the rms error itself is at most 0.012 |
| **not constant** | p < 0.001 and a miss of at least 0.010 |
| **no conclusion** | anything else |

**Q3,** only after "not constant", **only if all seven states count and the targets are met:** each coefficient a straight line in one candidate. A candidate survives if p > 0.01.

| Outcome | May say | May not say |
|---|---|---|
| constant | one linear set describes the rapid part (or L) of these stationary states within 0.012 | that it holds in growth, near walls or elsewhere; that T-ID's MISFIT is explained |
| not constant | no constant set of this linear form does, for rotating and plain shear together | that stress-only laws fail; what the cause is |
| one candidate survives | the coefficients are *compatible* with following it, along R | that they follow it: the states lie on one line |
| several, or none | not told apart; or none of these three, taken alone and linearly | that eddy direction is needed |
| no conclusion | the errors, and what would be needed | anything else |

With fewer than seven states: "constant" or "not constant" only, and only with at least five that include R = 0 and one of -0.75 and -1. **Q1 is also printed for R = 0 alone,** where it can't fail (three numbers, four constants).

## 5. Rehearsal
Acceptance was written before the final version was run: constant world called "not constant" at most 5%; a variation half the LRR to SSG difference called "not constant" in at least 80% at the target errors; a wrong single candidate named at most 5%. **Met at the target errors.** 200 sets per line, f = errors over targets:

| World | f = 1 | f = 2 |
|---|---|---|
| constant | "constant" 99.5%, false alarm 0% | no conclusion 100% |
| follows one candidate, half size | "not constant" 100%; right name 94 to 97%, wrong 0% | "not constant" 78 to 92%; right name 58 to 69% |
| follows something else, half size | "not constant" 100%; **wrong name 3.5%** | **wrong name 31%** |
| L with one g1 | "constant" 67%, else no conclusion; false alarm 0% | no conclusion |
| L, b_12 lost 30% faster | "not constant" 100% | 88% |
| L, g1 changes by 30% along R | "not constant" 88% | 7% |

- **So the error targets are binding:** at twice the errors no "constant" is possible and names are worthless.
- **With five states a wrong name comes in 23 to 27%.** That is why Q3 needs all seven.
- *One change was made after a first look:* the criterion first used the largest miss, which measured noise. *Not rehearsed:* skewed statistics, a shared error of all states, coefficients that bend with a candidate.

## 6. Predictions
| | Odds |
|---|---|
| Q1 not constant / constant / no conclusion | 65 / 10 / 25% |
| Q2 not constant / constant / no conclusion | 70 / 5 / 25% |
| Q3 can be read at all (all seven states count) | 35% |
| if read: none survives / vorticity / S k/ε / \|b\| / several | 50 / 25 / 5 / 5 / 15% |
| state C not stationary; state F not stationary | 40%; 50% |

**Seen already:** rapid and slow parts and b of HOM25 and of Brethouwer's runs at R = 0; from his rotating runs only energy growth, the screen's errors by rotation rate, and ratios of the slow term's size. The audit's table of a channel at Re_τ 179, where X and Y vary strongly. Linear theory's drift. From published stationary runs: a page that quotes S q²/ε of 6.8 to 7.7 and -b_12 of 0.130 to 0.147. `data/homogeneous_shear_stationary/*.csv` and its logs were **not opened**.

## 7. Limits and checks
- **Diagnosis only.** Rotating runs set no constant; SPEC's second exception stays shut. The plain runs set none either without a new judged step.
- Uniform shear isn't a wall layer: no blocking, no gradients of the stress, Re_λ 35 to 50. A box holds the largest eddies back, so the state is partly the box's.
- **It is our own simulation, and is called that everywhere.** Checks, weakest first:
  1. exact budgets: rapid + slow = total pressure term; each stress budget closes; each part has no trace;
  2. b, S k/ε and P/ε against one published stationary run, same box, S Lz²/ν = 2000 (the code session's check 5; no pressure split there);
  3. **the split itself:** the same code run from isotropy at R = 0 and -1 against Brethouwer's printed rapid and slow parts, and HOM25's. It tests the Coriolis part too. This uses rotating data to check a code, not to set a constant; *the judge should say whether that is allowed;*
  4. **a second code, written by a session that hasn't seen the first,** for A1 and E, split included, within two standard errors. **Without this one a result stays PROVISIONAL.**
- **Order:** code verified (its page `hst_dns.md`), pilot, plan frozen with the pilot's averaging time, judge's yes, then the runs. All states are reported.
