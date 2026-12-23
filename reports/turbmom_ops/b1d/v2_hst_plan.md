# Plan, revision 2: stationary uniform shear at R = 0 and R = -1, our own simulation

**Status:** 2026-12-23, for the [same judge](../judge/v2_hst_plan_gate.md) (revision 1, 99600705: pilot go with conditions, production no go). **Nothing simulated.** Rehearsal: `validation/turbmom_v2_hst_rehearsal.py` / `.log`, made-up numbers. Code: `hst_dns.md` on `claude/v2-hst-dns`.
**Signs.** S = 1; axes 1 stream, 2 gradient, 3 span; **Ω₃ = -R S/2.** Code input: `Omega` = 0 at R = 0, **`Omega` = +0.5 S at R = -1** (zero absolute vorticity). b_ij = u_i u_j/2k - δ_ij/3, p = P/(S k). The rapid part includes the Coriolis part; L = slow part minus the deviator of the dissipation.

## 1. What is run, and what was dropped

| Run | R | Box Lx:Ly:Lz | Grid | Record |
|---|---|---|---|---|
| A1 | 0 | 3:2:1 | 160 × 112 × 56 | S t 1500 or more (section 5) |
| A2 | 0 | 4.5:3:1 | 240 × 160 × 56 | same |
| E | -1 | 3:2:1 | 160 × 112 × 56 | same |

S Lz²/ν = 1000 for all, Re_λ about 35. **Size and grids are frozen** and don't follow the speed table. By my estimate they give k_max η of 1.8.
- **Dropped: R = -0.25, -0.5, -0.75.** The box admits an exact runaway mode there, uniform along x and y, with no pressure strain and a large b_12.
- **Dropped: R = +0.1.** It may decay, and with R = 0 it hardly separates the coefficients.
- **Dropped: "which quantity do the coefficients follow".** Two rates can't tell.
- **No larger size.** It would have no role in a reading, and it costs about eight small runs.

**The mode at R = 0 and -1.** One velocity component stays constant and drives the other in proportion to time; viscosity ends it at a rate 0.04 S. So it decays, **but only after growing to 9 times its driving component at S t 25.** It is therefore watched (section 4).

## 2. First reading: stresses only, no pressure split
In a stationary state P = ε, and the budget of a model linear in b with constant g1, g1\*, g3\*, g4, g5 (l = g1 + g1\*) gives, for every R:

    b_33 = (g4 - 2)/(3 l)        |b|² = [4/15 + g3* |b|/2]/l + (4/3) [(g4/2 - 1)/l]²        and at R = -1:  b_11 - b_22 = -2/l

**Blind prediction of "every part is constant": b_33 and |b| are the same at R = 0 and R = -1.** Nothing is fitted.

*Already known* ([what_a_rule_needs.md](what_a_rule_needs.md)): with the exact symmetries, no constant set within the range of the plain-shear sources has a state at R = -1 at all. Without the symmetries it needs l of at least 3.2 to 4.9. So a stationary E already speaks against the first kind, in that range.

## 3. Second reading: which part varies
- **Independent per state: six numbers,** three of b and three of the rapid part. L then follows exactly from the budget. It is no separate measurement.
- **Rapid part:** six numbers in two states, four coefficients, **two checks.** R = -1 alone gives g1\*, g4 and g3\*; R = 0 then gives g5 and tests φ_33 and φ_12.
- **L = -g1 p b:** six numbers, one coefficient, **five checks.** These share their errors with the rapid checks.

## 4. Rules
**A state counts if all hold:**
1. *No drift:* the two halves are compared in seven numbers together (b, rapid part, ln k) by one Hotelling test on blocks of 40 shear times, p > 0.01. If a record is split over sessions, the first halves of all pieces are compared with the second halves.
2. *Resolution:* k_max η of at least 1.5 in the record's mean; remeshing loss at most 0.002 S k per component, booked apart.
3. *Not box-made:* the mode uniform along x and y holds at most 20% of k and of -uv. *(My choice, not derived.)* Its share is printed always.

**Averages are ratios of means.** Errors come from the blocks, with the measured covariance.
**Box error:** 0.005 on each rapid number, or the A1 to A2 difference of the rapid misfit over √2 if larger, used at both rates.

| | constant | varies | open |
|---|---|---|---|
| Reading 1 (b_33, \|b\|) | p > 0.01 and rms error ≤ 0.015 | p < 0.001 and rms difference ≥ 0.020 | else |
| Reading 2 (rapid; L; over S k) | p > 0.01 and rms error ≤ 0.015 | p < 0.001 and rms misfit beyond errors ≥ 0.010 | else |

- **Each reading is made with A1 and E, and with A2 and E. If they disagree, it is open.** The rapid reading is repeated with the mode of rule 3 taken out of b and k; if that changes it, it is open.
- Reading 1 is written down and committed before the split is printed.

## 5. Pilots and averaging
Two pilots, small box, at R = 0 and R = -1: S t 100 discarded, **then** 300 recorded. **They don't count towards A1 or E.**
The judge's conditions, word for word, and where they stand:

| Condition before the pilot | Here |
|---|---|
| "1. The code's checks 1 to 4 have passed and are committed." | **open,** code session |
| "2. Ω₃ = -R S/2 is written in the plan, with the code's input for each state." | top of the page |
| "3. The plan states: the discard, whether S t 300 includes it, ratio of means, and whether the pilot counts towards A1." | above; section 4 |
| "4. Only fluctuation levels, decorrelation times, budgets and speed are printed. Means of the pressure parts stay hidden." | yes; **the means of b too,** because reading 1 is blind |
| "5. The pilot sets no averaging time for rotating states." | the R = 0 pilot serves A1 and A2 only; R = -1 has its own |

**Averaging time per state,** from its own pilot: the largest of (time per independent sample, at least 20) × (1.25 × fluctuation / target)². Targets: 0.006, 0.005, 0.003 for b_11, b_22, b_12; 0.005 S k per pressure number, 0.007 for φ_11 - φ_22. At least 1500. **Above 4000 the state isn't run** and is reported "not measurable at this cost". With the levels I assume from memory, b_11 needs 1400 without that factor and 2200 with it.

**Cost:** A1, A2, E and both pilots equal about 7400 shear times of a small run at S t 1500. At my guess of 70 steps per shear time that is **6 machine-days times the seconds per step.** *To fill from the speed table.*

## 6. Rehearsal
Stresses solved from the full budget; L tied to b and the rapid part exactly; box error own to each state or shared. 300 sets per line; shares in % (constant / varies / open). The limits were set before the first run of this version and not changed.

| World | Reading 1 | Rapid | L |
|---|---|---|---|
| all constant (box error own; shared the same within 1) | 100/0/0 | 98/0/2 | 98/0/2 |
| the same, errors 1.4 times the targets | 99/0/1 | 98/0/2 | **1/0/99** |
| the same, box error twice as assumed, shared | 100/0/0 | 94/1/5 | 77/5/18 |
| rapid part changes by the LRR to SSG gap; half; a quarter | 58, 50, 33 varies | 87, 60, 50 varies | 0 varies |
| g1 changes by 60%; 30%; 15% | 100, 68, 3 varies | 0 varies | 99, 62, 3 varies |
| b_12 lost 60%; 30% faster | 0 varies | 0 varies | 76; 12 varies |

- **False "varies": at most 1%,** 5% if the box error is twice the assumed one. **A change in one part never showed up as a change in the other.**
- **"Constant" can't exclude much.** Reading 1 says "constant" in 36% of sets when the rapid part changes by half the gap, and never sees a loss that isn't along b. The rapid reading misses half the gap in 20%. L misses a change of g1 by 15% in 61%.
- **Drift rule:** a good state passes in 94 to 98%, so all three pass in 83 to 94%. It is weak against slow drift: at S t 1500 a drift by one full fluctuation still passes in about 70%.
- *Not rehearsed:* the mode rule, the enlarged box error, and a box error that depends on R.

## 7. Outcomes, decisions, odds

| Outcome | Odds | What we do next | What it would change |
|---|---|---|---|
| E doesn't count (decays, drifts, box-made, too costly) | 30% | no reading, **no second try** at another size or box; A1 and A2 are kept as data | nothing; the question stays unanswered |
| both parts constant | 3% | the fixed form is not refuted for slow, balanced shear; next derivation: coefficients that are constant there and change only with S k/ε | **yes** |
| only the rapid part varies | 17% | **P/ε alone can't set the rapid coefficients** (it is 1 in both states). Next derivation concerns the rapid part; the loss term is kept | **yes** |
| only L varies | 8% | the same the other way round: the loss term, rapid form kept | **yes** |
| both vary, or reading 1 varies and the split is open | 27% | the fixed linear form is out for these states together; that goes to the coordinator with T-ID's MISFIT | **no:** the fixed set is already stopped by T-ID |
| anything else | 15% | "no conclusion", no further runs | nothing |

**Is it worth running? Plainly:**
- **Reading 1 alone would change almost nothing.** Its likely answer, "not the same", closes a form we have already stopped.
- **The split changes the next step in about 28% of cases,** and only by choosing which term to derive next. No benchmark row comes into or out of reach, and no constant is set.
- **My recommendation:** run the pilots. Go on only if the coordinator confirms that a derivation of that term *would* be opened, and the cost is at most about 10 machine-days. **If no such derivation would be opened, don't run production.** This doesn't test the end condition of [the third decision](version2_direction.md); that question stays open.

**Decision of the coordinator, 2026-12-23, before any run** (it replaces the "next" column above where they differ):
- *Split names the rapid part:* a derivation of its coefficients as functions of the state is opened. *It names slow part plus dissipation:* a derivation of that. *Both vary:* the rapid part first, since theory (ledger 140, 141) already says it can't stay constant.
- *Neither is shown to vary:* constant linear sets stay open for slow, near-balanced shear; the T-ID route may be reopened only by a new judged plan.
- *R = -1 doesn't become stationary:* no production there; the R = 0 split is reported as data only.
- *Pilots first.* Production only if the measured cost is at most 10 machine-days in all and the pilots' errors reach the targets.

## 8. Before production: the judge's ten

| | Here | | Here |
|---|---|---|---|
| 1 acceptance rule rehearsed | sections 4, 6 | 6 b-only prediction first | section 2 |
| 2 runaway mode, share printed, rule | sections 1, 4 | 7 averaging from rotating fluctuations | own pilot, section 5 |
| 3 box effect where the mode acts | those states are out | 8 "constant" with what it can't exclude | section 6 |
| 4 tied and shared errors; single name | rehearsed; naming withdrawn | 9 outcomes tied to decisions | section 7 |
| 5 forks closed | sign, averages, resolution, sizes, A2, pilot | 10 check 5 and cost line | **open,** code session |

## 9. Limits
- **May be said:** whether one constant linear set describes the rapid part, and L, of our own box-limited states at Re_λ about 35 with P = ε, within the stated errors. **Not:** a cause, friction or any row, T-ID explained, shear free of the box, a limit on the class.
- **The box's effect is measured at R = 0 only.** At R = -1 it is assumed to be of the same size.
- Diagnosis only: SPEC's exception stays shut. Our own data, named so everywhere.
- **Code check on Brethouwer's runs** (R = 0 and -1, series B) as the judge allows: limits first, axes and sign mapped, no model compared, entered in the SEEN lists.
- **PROVISIONAL until** a second, independently written code repeats A1 and E, split included, by one joint test, and `verification.md` says PASS.
- **Seen before:** as listed in revision 1; since then the judge's report and the code page. The stationary-shear CSVs and their log were not opened.
