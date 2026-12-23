# Plan, revision 3: stationary uniform shear at R = 0 and R = -1, our own simulation

**Status:** 2026-12-23. [Gate 1](../judge/v2_hst_plan_gate.md), [gate 2](../judge/v2_hst_plan_gate2.md) (on 97fe8efb): pilots go with conditions P1 to P4, production by a fixed rule (section 8). This revision puts in rules 1 to 7 and P2, **before any pilot.** Nothing simulated for this plan. Rehearsal: `validation/turbmom_v2_hst_rehearsal.py` / `.log`, made-up numbers. Code: `hst_dns.md` on `claude/v2-hst-dns`.
**Signs.** S = 1; axes 1 stream, 2 gradient, 3 span; **Ω₃ = -R S/2.** Code input: `Omega` = 0 at R = 0, **`Omega` = +0.5 S at R = -1** (zero absolute vorticity). b_ij = u_i u_j/2k - δ_ij/3, p = P/(S k). The rapid part includes the Coriolis part; L = slow part minus the deviator of the dissipation.

## 1. What is run, and what was dropped

| Run | R | Box Lx:Ly:Lz | Grid (dealiasing) | Role |
|---|---|---|---|---|
| A1 | 0 | 3:2:1 | 160 × 112 × 56 | reading |
| A2 | 0 | 4.5:3:1 | 240 × 160 × 56 | reading, box |
| E | -1 | 3:2:1 | 160 × 112 × 56 | reading |
| A1c, Ec | 0, -1 | 3:2:1 | 108 × 76 × 38 | resolution only |

All the same length (section 5). S Lz²/ν = 1000, Re_λ about 35. **Size and grids are frozen** and don't follow the speed table. Expected k_max η, scaled from the code session's table: about 2.0, and 1.35 on the coarse grid.
- **Dropped: R = -0.25, -0.5, -0.75.** The box admits an exact runaway mode there, uniform along x and y, with no pressure strain and a large b_12.
- **Dropped: R = +0.1.** It may decay, and with R = 0 it hardly separates the coefficients.
- **Dropped: "which quantity do the coefficients follow".** Two rates can't tell.
- **No larger size.** It would have no role in a reading, and it costs about eight small runs.

**The mode at R = 0 and -1.** One velocity component stays constant and drives the other in proportion to time; viscosity ends it at a rate 0.04 S. So it decays, **but only after growing to 9 times its driving component at S t 25.** It is therefore watched (section 4).

## 2. First reading: stresses only, no pressure split
In a stationary state P = ε, and the budget of a model linear in b with constant g1, g1\*, g3\*, g4, g5 (l = g1 + g1\*) gives, for every R:

    b_33 = (g4 - 2)/(3 l)        |b|² = [4/15 + g3* |b|/2]/l + (4/3) [(g4/2 - 1)/l]²        and at R = -1:  b_11 - b_22 = -2/l

**Prediction of "every part is constant": b_33 and |b| are the same at R = 0 and R = -1.** Nothing is fitted. *Blind at R = -1; b_12 at R = 0 is roughly known.*

*Already known* ([what_a_rule_needs.md](what_a_rule_needs.md)): with the exact symmetries, no constant set within the range of the plain-shear sources has a state at R = -1 at all. Without the symmetries it needs l of at least 3.2 to 4.9. So a stationary E already speaks against the first kind, in that range.

## 3. Second reading: which part varies
- **Independent per state: six numbers,** three of b and three of the rapid part. L then follows exactly from the budget. It is no separate measurement.
- **Rapid part:** six numbers in two states, four coefficients, **two checks.** R = -1 alone gives g1\*, g4 and g3\*; R = 0 then gives g5 and tests φ_33 and φ_12.
- **L = -g1 p b:** six numbers, one coefficient, **five checks.** These share their errors with the rapid checks.

## 4. Rules
**A state counts if all hold:**
- *No drift:* the two halves are compared in seven numbers together (b, rapid part, ln k) by one Hotelling test on block means, pooled covariance, p > 0.01. For a record split over sessions: first halves of all pieces against second halves, no block across pieces.
  **Block length = the larger of 40 and 2 × the longest independence time of the seven numbers, measured in the pilot at the same R** (as the run driver does: 1 + 2 × the autocorrelation summed to its first zero), rounded up to a whole shear time. At least 8 whole blocks per half.
- *Resolved:* k_max η of at least 1.5 in the mean (not asked of A1c, Ec); remeshing loss at most 0.002 S k per component.
- *Not box-made:* the mode uniform along x and y holds at most 20% of k and of -uv.

**The two readings.** Ratios of means; errors from the blocks, with the measured covariance.

| | constant | varies | open |
|---|---|---|---|
| 1: b_33 and \|b\| | p > 0.01, rms error ≤ 0.015 | p < 0.001, rms difference ≥ 0.020 | else |
| 2: rapid part; L (over S k) | p > 0.01, rms error ≤ 0.015 | p < 0.001, rms misfit beyond errors ≥ 0.010 | else |

Each is made with A1 and E and with A2 and E; **if they disagree it is open.** Reading 1 is committed before the split is opened.

**Rules of the second gate, by its numbers:**
1. **Mode.** If its share of k is above 10% at either rate, or the two differ by more than 5 points, the rapid and L readings are repeated without it; an answer that doesn't survive is open.
   *Recipe:* R'_ij = R_ij less the mode's stresses; k' and b' from R'. The rapid part stays as it is and is divided by S k' (the mode has no pressure strain in these components). L' = [slow part - deviator of (ε_ij less the mode's own dissipation)]/(S k'), measured directly, not from the budget, because the rest gives energy to the mode. In the models, p is replaced by P'/(S k') in the rapid part and ε'/(S k') in L.
   *Reading 1 has no recipe:* it needs the balance of the whole. **It is then open.**
2. **Box error:** 0.005 on each rapid number (0.003 on b in reading 1). Enlarged only if A1 and A2 differ beyond their *statistical* errors: one coefficient set fitted to A1, A2, E; the three differences of the rapid misfits tested jointly, p < 0.01. Then its size is sqrt[(mean square difference - its mean statistical variance)/2], if above 0.005, for all rapid numbers at both rates; b's in proportion.
3. **Every "varies" is repeated with the box error at R = -1 doubled.** If it doesn't survive, it is open.
4. **Finite blocks:** p-values from the F form of Hotelling's test, k checks and N - 1 degrees of freedom, N the smallest number of blocks of any state read. The errors come from the same blocks as the drift test.
5. **Length fixed from the pilots.** No extension, no second try.
6. **Outcomes** as in section 7. The word "only" isn't used.
7. **Second grid:** A1c against A1 and Ec against E, **same length.** Allowed difference, for b and the rapid part together: the statistical errors of both runs plus a numerical part of **0.003** per number, joint test p > 0.01. *Why a coarser one is fair:* at k_max η of 1.35 it is mildly under-resolved, so the difference should overstate the error of the grid that is read. A pass is safe; a miss may be the coarse grid's own fault, and counts as a miss all the same. **A miss at either rate makes every reading open,** and the numbers are published as "not converged". **This doesn't meet the project's 2% rule,** and no exception is recorded: the statistics alone allow about 0.006. Numbers are quoted only as "two grids agree within X", never as converged.

Re_λ of each state is printed: it may differ between the rates, and that could be part of a difference.

## 5. Pilots and length
**Two pilots,** grids of A1 and E, R = 0 and -1: S t 100 discarded, then 300 recorded. They don't count towards the runs.
- *Start (the page had left it open; fixed here before the start):* random isotropic field, k = 0.05 (S Lz)², spectrum peak at wavenumber 12/Lz, seed 1 at R = 0 and 2 at R = -1; CFL 0.8, a sample every 0.25. The energy is my own estimate for the stationary state from before any run; the discard is there to forget it. Runs use the same start with seeds from 11 on.
- **P1:** code checks 1 to 4 passed with committed logs (reported at 55f7811e; the code session's to show).
- **P2, not printed until reading 1 is committed:** P/(S k), ε/(S k), S k/ε, k and -uv together, any mean of b or of a pressure part, or anything else that gives b. Budgets appear as relative residuals, fluctuation levels as absolute deviations without means. *I apply this at R = 0 too.*
- **P3, printed:** the mode's share of k and of -uv, k_max η, steps per shear time, seconds per step; also decorrelation times and remeshing loss.
- *Drift test at R = -1 (line 11), for the pilot only,* `validation/turbmom_v2_hst_drift.py` / `.log`:
  (a) a block's value is the **mean of ln k** over the block; (b) two-sample t test with **pooled variance, 8 degrees of freedom,** two-sided, pass if p > 0.01;
  (c) the pilot's record is exactly 300 shear times, five blocks of 30 per half; (d) counted from the first used sample: **S t 100 to 250 against 250 to 400.**
  *It isn't used on the runs of 3000 or more.* They have section 4's joint test: the whole record after the discard, its two halves, blocks by section 4's formula, block means (of ln k for the seventh number), pooled covariance.
  *What it can do, on made-up records:* a steady state fails in 2% if samples are independent every 20 shear times, 5% at 40, 11% at 80. A drift of ln k over the pilot by 2, 3, 5 times its own fluctuation is caught in 22, 42, 74% (at 20). **So it stops only a fast growth or decay.**
  *Not in the earlier rehearsal:* that one tested the joint test only, on general numbers. This t test is new here.

**Length:** for each state (time per independent sample, at least 20) × (1.25 × fluctuation/target)², the largest over the numbers; targets 0.006, 0.005, 0.003 for b_11, b_22, b_12; 0.005 S k per pressure number, 0.007 for φ_11 - φ_22. All runs take the largest of these, **at least 3000, and at least 16 blocks of section 4's length.** Above 4000: not run. *So too few blocks shows before a run starts, and no run is extended* (rule 5). If a finished record still holds fewer than 8 whole blocks per half, it is "not decided": unmet, never steady.
*Raised from 1500 now,* because all rules together need it (section 6). The reason is power, not the low cost. The pilots can only lengthen it. **Decided by the coordinator, 2026-12-23: minimum 3000, cap 4000,** for the power with all rules together, on made-up data and before any pilot; the judge checks it.

**Cost.** In shear times of a small run: 4.6 × (length + 100) + 800, with A2 and both coarse runs in it: **15 000 at 3000, 19 500 at 4000.** Ten machine-days then allow 58 or 44 for steps per shear time × seconds per step. From the code session's measured speeds (55f7811e; my grids interpolated, about 0.6 machine-hours per 100 shear times for A1): **about 2.1 days at 1500, 3.8 at 3000, 5.0 at 4000,** everything included. The pilots measure it.

## 6. Rehearsal of all rules together
Errors estimated from the blocks, stresses from the full budget, 300 sets per line. Shares in %: constant / varies / open.

| Everything constant, length 1500 | Reading 1 | Rapid | L |
|---|---|---|---|
| as assumed | 97/0/3 | 96/0/4 | 95/0/5 |
| box error twice as large, own to each state | 78/0/22 | 71/0/29 | 72/0/28 |
| box error three times as large at R = -1 only | 97/0/3 | 75/0/25 | 81/1/18 |
| coarse grid shifts every number by 0.010 | 66/0/34 | 64/0/36 | 65/0/35 |
| mode share 10% at R = 0, 20% at R = -1 | open | 26/0/74 | 59/0/41 |
| mode share 20% and 10% | open | 91/0/9 | 25/0/75 |

**False "varies": 0 to 1% in every line at 1500, at most 3% at 3000** (limit 5%).

| "Varies" when it does | Length 1500 | **Length 3000** |
|---|---|---|
| rapid part, full LRR to SSG gap; half; a quarter | 62; 52; 28 | **85; 54; 34** |
| g1 changes by 60%; 30%; 15% | 79; 13; 0 | **91; 54; 0** |
| b_12 lost 60%; 30% faster | 42; 1 | **81; 14** |
| both, full; half: rapid / L | 74 / 89; 44 / 19 | 86 / 90; 49 / 55 |

**Is it still worth it? At 1500, no; at 3000, for large variations, yes.**
- At 1500 a full-size change of the rapid part is found in 62%. At 3000 it is 85%.
- **Half-size changes are found about half the time** even then. "Varies" can be trusted; "constant" and "open" say little.
- **Read as "constant" at 3000 although it varies:** rapid part by half the gap 18%, by a quarter 45%; g1 by 15% 51%; b_12 lost 30% faster 18%. These go with every "constant".
- **A large mode share takes much of the power.** At 1500 with shares of 10% and 20%, a full change is found in 44% (rapid) and 24% (L). The pilots show the shares.
- **Drift rule of the runs** (`turbmom_v2_hst_drift.log`, 600 records per line, S t 3000, block by the formula):

  | Samples independent every | Steady state thrown out | Drift of ln k by 1 / 2 of its fluctuations caught |
  |---|---|---|
  | 20 | 3.5% | 39 / 93% |
  | 40: ln k alone; all seven | 1.8; 3.7% | 22 / 72%; 17 / 60% |
  | 80: ln k alone; all seven | 2.7; 5.0% (2% more: too few blocks) | 14 / 44%; 8 / 26% |

  With blocks of 40 throughout it was 12% at 40 and 40% at 80. *Why the pilot's time:* the record's own time grows when the record drifts, so the test then hides the drift behind "too few blocks" (and does the same to 25 to 84% of steady records at 80). The pilot reads long times too short (median 40 to 66 for a true 80); the factor 2 covers that in these records. Factors 3 and 4 cost more power and aren't needed. **A drift by one fluctuation mostly passes; at slow variation, so does one by two.**
- **Fewer blocks weaken the readings:** a full-size change is found in 85 / 91% (rapid / L) with 75 blocks, 75 / 88% with 37, 64 / 53% with 16. False "varies" stays at 0%.
- *Not rehearsed:* L' measured directly with its own errors (I gave it the budget's), and a box or grid error that favours one part.
- *Fixed beforehand:* the limits are those of revision 2. The minimum length was raised after seeing the 1500 lines.

## 7. Outcomes, next step, odds

| Outcome | Odds | Next (the coordinator's decision, 2026-12-23, before any run) |
|---|---|---|
| **rapid part varies,** L constant or open | 22% | derive its coefficients as functions of the state. P/ε alone is excluded as their variable, for these box-limited states; the data don't say which quantity it is |
| **L varies,** rapid part constant or open | 8% | derive slow part plus dissipation; the reading can't say which of the two |
| **both vary** | 15% | the rapid part first: **an order of work, not evidence** (theory, ledger 140 and 141, says it can't stay constant) |
| **neither: both read constant** | 5% | constant sets are *not refuted* for slow, near-balanced shear. P/ε is what these states leave untested. The T-ID route reopens only by a new judged plan |
| none varies, at least one open | 20% | "no conclusion", no further runs |
| R = -1 not stationary, or a line of section 8 not met | 30% | no production there; an R = 0 split is data only |

- The other term is then "not shown to vary; a change up to section 6's size isn't excluded", never "kept" or "constant".
- **Reading 1 decides nothing alone.** Its likely answer, "not the same", closes a form already stopped.
- A later derivation has seen these states: they are no blind test of it. R = -1 sets no constant.

## 8. Production starts without a new gate only if
- the rules above are committed before the pilots, and
- **8** each state needs at most 4000 shear times by section 5's rule, with the measured decorrelation time;
- **9** the total cost, from measured steps and seconds, is at most 10 machine-days, everything included;
- **10** in both pilots the mode holds at most 20% of k and of -uv, and k_max η is at least 1.5;
- **11** the R = -1 pilot passes the drift test in ln k;
- **12** the code's check 5 passes. If it misses, production waits for the judge.

Any line not met: no production. Lines 8 to 11 then end the campaign as "not measurable at this cost" or "R = -1 not stationary". **They are not loosened.**
**Needed from the code session:** the mode's stresses *and its own dissipation tensor,* per component; the coarse grid.

## 9. Limits
- **May be said:** that the rapid part, or slow part plus dissipation, of our own box-limited states at R = 0 and -1 can't (or can, within the stated errors) be described by one constant linear set. **Not:** that only one part varies; what it varies with; constancy beyond the stated size; any constant; friction, a row or T-ID's misfit.
- The box's effect is measured at R = 0 only; at R = -1 it is assumed, and covered up to about twice.
- A fault in the split moves the rapid part and L by equal and opposite amounts, so it could make both vary. The code's rapid-distortion checks guard against that.
- Diagnosis only: SPEC's exception stays shut. Our own data, named so everywhere.
- **Code check on Brethouwer's runs** (R = 0 and -1, series B) as the first gate allows: limits first, axes and sign mapped, no model compared, entered in the SEEN lists.
- **PROVISIONAL until** a second, independently written code repeats A1 and E, split included, by one joint test, and `verification.md` says PASS.
- **Seen before:** as in revision 1, plus the two gate reports and the code page. The code session's earlier speed runs printed mean k and ε of short R = 0 spin-ups on coarse grids, which give b_12 there; I haven't seen those lines. I did see its page's range of Re_λ (31 to 36) beside k_max η for such runs, which gives b_12 roughly; I didn't work it out. On the code page's note on check 5 I also read the dissipation of the published R = 0 run and of a coarse spin-up, and that check's starting k; both came after my own estimate, which stays as it was. Nothing of R = -1 was seen. The stationary-shear CSVs and their log were not opened.
