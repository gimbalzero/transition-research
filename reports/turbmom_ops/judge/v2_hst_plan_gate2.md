JUDGE REPORT  mode=GATE, second round  item=b1d/v2_hst_plan.md, revision 2  commit=97fe8efb

**VERDICT**
- **Pilots: GO WITH CONDITIONS** (P1 to P4). No new gate.
- **Production: GO WITH CONDITIONS, by the rule at the end.** No new gate if every line is met without a judgement call. As the page stands now: not yet.

The cut fixes the main faults of revision 1. Two rules still don't do what they say: the 20% mode limit doesn't protect the readings, and the enlarged box error fires on noise alone. The split can say that a part varies. It can't say that *only* that part does.

## 1. CONDITIONS OF THE FIRST ROUND

| Pilot | Ruling |
|---|---|
| 1 code checks 1 to 4 | **Not met.** The code branch (5937796) says "not yet run" |
| 2 sign | **Met.** Code input +0.5 S at R = -1 agrees with the module header |
| 3 discard, averages, pilot not counted | **Met** |
| 4 what is printed | **Met in wording, with a leak.** P/(S k) or ε/(S k) gives b_12 at once (it is 2\|b_12\|). So do k and -uv printed together |
| 5 no averaging time for rotating states from R = 0 | **Met** |

| Production | Ruling |
|---|---|
| 1 acceptance rule | **Met.** Good states pass in 94 to 98%. Its weakness to slow drift does little harm: the budget error of such a drift over 1500 shear times is tiny |
| 2 runaway mode | **Partly met.** Stated, printed and ruled; the rule fails (finding 1) |
| 3 box effect where the mode acts | **Met in form,** since B to D are gone. Equality at R = -1 is still only assumed (finding 3) |
| 4 tied errors in the rehearsal | **Partly met.** Ties and shared error are in, and naming a quantity is withdrawn. The enlarged box error and errors estimated from blocks are not rehearsed (findings 2, 6) |
| 5 forks | **Partly met.** Still open: finding 7 |
| 6 b-only reading first | **Met** |
| 7 averaging from rotating fluctuations | **Met.** The factor 1.25 is reasonable: in my test, 300 shear times leave it too small in 8% of cases if samples decorrelate in 20 |
| 8 "constant" with what it can't exclude | **Met,** if section 6's numbers go with every quotation |
| 9 outcomes tied to decisions | **Partly met.** The page doesn't have the coordinator's tie yet, and one row contradicts itself (finding 5) |
| 10 check 5, cost | **Not met** |

## 2. FINDINGS

`verify_logs` on the rehearsal: OK. My runs use the committed `read()` with my own seeds, 200 sets per line, target errors.

**1. (decides) The 20% limit on the x-y uniform mode does not protect the readings.** I mixed such a mode, with no pressure strain, into states whose coefficients are all constant. Ranges cover growth times of 10 and 25 shear times.

| Share of k at R = 0 / R = -1 | False "varies": reading 1 | Rapid | L |
|---|---|---|---|
| 5% / 5%; 10% / 10% | 0% | 0% | 0 to 2% |
| 5% / 10%; 10% / 5% | 0 to 8% | 0 to 4% | 0 to 5% |
| 0% / 10% | 80 to 88% | 6 to 24% | 1 to 6% |
| 10% / 20% | 98% | 21 to 49% | 1 to 12% |
| 20% / 10% | 29 to 46% | 0% | 14 to 48% |
| 20% / 20% | 0% | 4% | 2 to 26% |

- What matters is the **difference** in share between the two rates.
- The repeat with the mode removed covers the rapid part only, not reading 1 or L.
- From memory, not checked: this mode can hold a large share of the energy at R = 0 in published runs. A1 may fail the 20% limit itself. The pilots will show it.

**2. (decides) The enlarged box error fires on noise alone.** The rule takes the A1 to A2 difference over √2 "if larger". That difference already holds the statistical error of both runs. With a true box error of exactly 0.005:
- the enlarged value is used in about 80% of sets, median 0.008 to 0.010;
- "both constant" falls from 95% to 61%;
- "only the rapid part varies", true at the full gap, falls from 79% to 35%;
- "only L varies", true at 30%, falls from 62% to 31%.

The page's table does not describe the rule as written.

**3. (limits) Box effect at R = 0 only: enough for "a part varies" up to about twice the assumed error, not beyond.** World: everything constant, box error larger at R = -1:

| Box error at R = -1 over R = 0 | Some "varies" in the split | Both read constant |
|---|---|---|
| 1 | 0.5% | 95% |
| 2 | 1.5% | 84% |
| 3 | 10% | 66% |
| 4 | 26% | 40% |

Nothing on the page shows that the error at R = -1 is below three times that at R = 0. No extra run is needed if the reading must survive doubling, and says so.

**4. (limits) Grids are sound; resolution is not tested.**
- The kept modes match in all three directions. My k_max η is 1.8 to 1.9 at the plan's -uv, and falls to 1.5 only if -uv is twice that.
- Revision 1 had a finer grid as a check; revision 2 has none. AGENTS rule 7 asks for two resolutions for every reported number. The 0.005 "for box and resolution" now rests on the box alone.
- 70 steps per shear time looks optimistic. My rough stability estimate gives up to about 130 at peak velocities. The pilots will measure it.

**5. (limits) One outcome row contradicts itself.** "Both constant → coefficients that change only with S k/ε". S k/ε is *not* equal in the two states: with SSG's linear part it is 3.3 and 5.1. Constant coefficients in both would speak *against* that. The quantity these states leave untested is P/ε, which is 1 in both.

**6. (limits) The tests treat block errors as exact.** With about 37 blocks, a stated p of 0.001 is really 0.010 for L (five checks) and 0.003 for the rapid part (two). The minimum misfit of 0.010 softens this.

**7. (limits) Forks left:**
- rapid varies and L is open, or the reverse: the page says "no conclusion"; the coordinator's tie could be read as naming the varying part;
- the "misfit" in the A1 to A2 difference: with which coefficients, per number or rms;
- how the mode is taken out of b and k;
- whether a run may be extended if its errors come out too large.

**8. (limits) Re_λ may differ between A1 and E** at the same S Lz²/ν. A difference between the rates could be partly a Reynolds-number effect. It must be printed.

**9. (accepted, with its label) Missed variation.** The rapid part misses half the gap in 20% of cases. L misses a 15% change of g1 in 61%, and I got 66% "neither". This is acceptable because it is stated. So "constant" may mean only "no large change seen", never "kept because shown constant".

## 3. DO TWO RATES SUPPORT NAMING THE PART THAT VARIES?

**"This part varies": yes, at the stated errors. "Only this part": no.**

| True world | Rapid only | L only | Both | Neither | One varies, other open |
|---|---|---|---|---|---|
| rapid, full / half / quarter gap | 79 / 61 / 39 | 0 | 0 | 1 / 21 / 49 | 6 / 3 / 0 |
| L, 60 / 30 / 15% | 0 | 97 / 63 / 3 | 0 | 1 / 6 / 67 | 3 / 0 / 0 |
| both, full | 1 | 1 | 86 | 0 | 13 |
| **both, half** | **6** | **14** | 41 | 3 | 25 |
| **both, quarter** | **29** | 1 | 3 | 26 | 18 |

- **The usual wrong name is "only".** When both vary modestly, one part passes for constant. That happens in 20% of sets at half size and 30% at quarter size.
- **Naming the wrong part outright is rare.** Rapid named when only L varies: 0% as written, 1.5% with three times the box error at R = -1. The reverse: 0% and 1%.
- An unequal mode share is the other route to a wrong name (finding 1).
- **Errors in the rapid part move L by the same amount the other way,** because L comes from the budget. A fault in the split could therefore make both vary. The code's rapid-distortion checks guard against that.
- Two checks on four coefficients can't say *which* coefficient varies, or on what.

## 4. THE DECISION TIE

**Consistent with the outcomes, with these limits:**

| Outcome | Tie | Ruling |
|---|---|---|
| rapid varies (L constant **or open**) | derive its coefficients as functions of the state | Consistent. P/ε alone is excluded, for box-limited states at these Re_λ. The data don't say which quantity |
| L varies (rapid constant **or open**) | derive slow part plus dissipation | Consistent. The reading can't say which of the two |
| both | rapid first | A choice of order, not evidence. Allowed if written so |
| neither | constant sets stay open for slow near-balanced shear | Consistent as "not refuted". It applies only when **both** read "constant", not when either is open |
| R = -1 not stationary | R = 0 split is data only | Consistent. Nothing is read |

- "The other term is kept" may be written only as "not shown to vary; a change of up to about [section 6's number] isn't excluded".
- A later derivation has seen these two states. They are no blind test of it. R = -1 sets no constant, because SPEC's exception is shut.
- With this order the common wrong name ("only") rarely sends work to the wrong term. The tie is sturdier than the name.

## 5. CONDITIONS

**Pilots: GO once these are committed**
- **P1.** Code checks 1 to 4 passed, with their log committed.
- **P2.** Until reading 1 is committed, nothing is printed for R = -1 that gives b: no P/(S k), ε/(S k), S k/ε, or k and -uv together. Budgets appear as relative residuals, fluctuation levels as absolute deviations without means.
- **P3.** Each pilot also prints the mode's share of k and of -uv, k_max η, steps per shear time and seconds per step.
- **P4.** The changes of rules 1 to 7 below are committed **before the pilots start.** They depend on no pilot number.

**Production: GO without a new gate if all hold**

*Rules:*
1. **Mode.** The 20% limit stays. In addition, if either share of k is above 10%, or the two rates differ by more than 5 points, every reading (1, rapid, L) is repeated with the mode taken out by a written recipe. A "varies" or "constant" that doesn't survive is "open". If no recipe exists for a reading, that reading is "open".
2. **Box error.** It is enlarged only if A1 and A2 differ beyond their statistical errors (joint test, p < 0.01). The recipe fixes coefficients and rms. The rehearsal is rerun with this rule, and false "varies" stays at most 5%.
3. **R = -1.** Each "varies" is repeated with the box error at R = -1 doubled. If it doesn't survive, it is "open".
4. **Tests** allow for errors estimated from a finite number of blocks.
5. **Run length is fixed from the pilots.** No extension and no second try. Errors that miss the targets go through the existing "rms error" limits.
6. **Outcomes** follow section 4, mixed cases included. "Only" is not used. The S k/ε row is corrected.
7. **Resolution.** Either a second-grid comparison is planned, or the coordinator records the exception to rule 7 with its reason before the runs.

*Numbers from the pilots:*

8. Each state needs at most 4000 shear times by section 5's rule, using the measured decorrelation time.
9. Total cost, from measured steps and seconds, at the lengths of line 8, discards and A2 included, is **at most 10 machine-days.** At my count of equivalent small-run shear times this is:

| Shear times per state | Total, pilots included | Largest (steps per shear time × seconds per step) for 10 days |
|---|---|---|
| 1500 | 7400 | 116 |
| 2200 | 10300 | 84 |
| 4000 | 17800 | 49 |

10. In both pilots the mode's share is at most 20% of k and of -uv, and k_max η is at least 1.5.
11. The R = -1 pilot has the same ln k in both halves within the acceptance test, on blocks the author fixes beforehand.
12. Code check 5 passes. If it misses, production waits and comes back to the judge.

**Any line not met: production is NO GO.** Lines 8 to 11 then end the campaign as "not measurable at this cost" or "R = -1 not stationary". They are not loosened.

**WHAT THE RESULT MAY CLAIM:** that the rapid part, or slow part plus dissipation, of our own box-limited states at R = 0 and -1 can't (or can, within stated errors) be described by one constant linear set. PROVISIONAL until the second code agrees.

**WHAT IT MAY NOT CLAIM:** that only one part varies; what it varies with; that a part is constant beyond the stated size; which of slow part or dissipation; any constant; anything on friction, a row or T-ID's misfit.

**DISCLOSURES**
- I read the plan, script, log and the code page. I did not re-read the code beyond the header seen in round one.
- The coordinator's decision tie is from the message; it is not in the commit I judged.
- No sealed file was opened, nor any CSV or log of the stationary-shear data. No row was solved. Nothing was committed and my worktree is removed.
- Scripts: /tmp/claude-0/s/755704392552/scratchpad/hstgate2.CMkx or similar suffix; the exact path is in /tmp/claude-0/s/755704392552/scratchpad/hstgate2.path (s/a.py, s/m.py, s/m2.py).

**NOT CHECKED**
- How large the mode's share really is; my mixture is a simple picture, not a simulation.
- The box error at R = -1.
- Code speed and steps per shear time; my step figure is a rough estimate.
- The mode-removal repeat, which has no recipe yet, and the rules I ask for in lines 1 to 4. I have not rehearsed them as a set.
- Any paper.
