JUDGE REPORT  mode=GATE  item=b1d/v2_hst_plan.md + turbmom_v2_hst_rehearsal  commit=99600705

**VERDICT: pilot GO WITH CONDITIONS. Production NO GO (NOT TESTABLE as written).**

The algebra is right and the rehearsal reproduces. Three things block production:
- the acceptance rule throws out most truly stationary campaigns;
- in states B, C and D the box admits an exact runaway solution, which the plan mentions for C only;
- a wrong Q3 name is far more likely than the rehearsal shows.

## FINDINGS

**1. (decides) "Both halves agree within two standard errors in every number" rejects good states.** It is not in the rehearsal, and "standard error" has two readings:
- Reading A: two errors of the difference between the halves.
- Reading B: two errors of the full-record mean. The difference of the halves has twice that spread.

If every state is truly stationary (numbers treated as independent):

| Numbers per state | A: one state passes / all seven | B: one state passes / all seven |
|---|---|---|
| 6 (b and rapid) | 76% / 14% | 10% / 1e-7 |
| 9 (with L) | 66% / 5% | 3% / 4e-11 |

- Q3 needs all seven states, so it would almost never be read. The section 6 odds of 35% ignore this.
- The plan's own odds for C (40% not stationary) and F (50%) already give 30% if independent, before B, D and E.

**2. (decides) B, C and D contain an exact runaway solution.**
- For u(z,t), v(z,t), w = 0 with no x or y dependence, the nonlinear and pressure terms vanish. The mode is an exact nonlinear solution. It is not sheared, and remeshing doesn't remove it.
- It grows at S sqrt(-R(1+R)) - 4π²ν/Lz². At S Lz²/ν = 1000 the net rate is:

| R | -0.25 | -0.5 | -0.75 | 0, -1, +0.1 |
|---|---|---|---|---|
| net rate / S | 0.39 | 0.46 | 0.39 | -0.04 |

- Only secondary instability limits it. The table calls B and D merely "long-lived eddies" and gives only C the highest risk. B and D grow at 85% of C's rate.
- **It also biases the reading.** This mode has zero rapid and slow pressure but a large b_12. If it holds a share of the energy that varies with R, the coefficients vary with R because of the box.
- Its energy is reported only for states that fail. The one box check (A2) is at R = 0, where the mode doesn't grow.

**3. (decides) The "wrong name at most 5%" acceptance was met on a favourable world.** The "none" world is a full sine along R, nearly orthogonal to monotonic candidates. My runs use the committed `read()`, my seeds, 300 sets, target errors, seven states, half size:

| True cause (not a candidate) | Wrong single name |
|---|---|
| b_11 - b_22, a measured one-point quantity | vorticity 87% |
| (1+R)² ; sqrt(1+R) ; \|R\| | vorticity 76% ; 79% ; 81% |
| a step along R | vorticity 51% |
| b_12² | S k/ε 45% |
| b_33 | 11% (mostly \|b\|) |

- "Compatible with, along R" is honest wording. But "one candidate survives" doesn't distinguish the candidate from other smooth causes.
- Vorticity is a proxy for almost anything monotonic in R.

**4. (decides) The sign of rotation is a live fork.**
- The plan has R = 2Ω/S, "R = -1 is zero absolute vorticity", axes 1 stream and 2 gradient. It never gives Ω's direction.
- The code (`hst_dns.py`, header, claude/v2-hst-dns) puts zero absolute vorticity at **2Ω = +S**.
- *Reading A* (Ω = R S/2 typed into the code) runs B to E on the stabilised side and F on the destabilised side. *Reading B* (Ω₃ = -R S/2) is what is meant.
- The repository was already warned (`judge/v2_p1_carrier.md`).

**5. (decides) Other forks:**
- Are averages ratios of means or means of ratios? P = ε and x = 2|b_12| hold only for ratios of means. |b| and b·b_12 are nonlinear, so bursts shift them.
- What is "the resolution check"?
- How do the large A1 and E enter the readings? What if they differ from the small ones?
- What if A1 and A2 differ by more than 0.005? The larger value is taken from R = 0 only.
- "The grid follows from the speed table", so S Lz²/ν could still change.
- Is the discard inside the pilot's S t 300? Does the pilot count towards A1?

**6. (supports, with limits) Identifiability is right.**
- My own tensor form matches `design()` to 4e-16. The made-up states close the stress budget to 1e-16.
- One state gives three numbers and leaves one combination open. R = 0 alone can't fail.
- Two *distinct* rates give rank 4 in all 15 pairs, but unevenly. The smallest singular value is 0.009 for (+0.1, 0) and 0.116 for (-0.25, -0.75).
- **P = ε and S k/ε = 1/(2|b_12|) are right in every stationary state, rotation included,** because the Coriolis force does no work. They hold up to the remeshing loss. The two quantities can't be separated.
- **17 checks is a count of numbers, not of independent evidence.** Three are the A1/A2 repeat and test only the box, which leaves 14.

**7. (limits) An exact identity is missing.**
- In a stationary state L = (2/3)ε δ - P - C - rapid, exactly. So L follows from b, R and the rapid part, and Q1 and Q2 are not separate measurements.
- The errors of b, rapid and L are tied. The rehearsal draws them independently, so its p-values are not calibrated for real records.

**8. (limits) A cheaper, sharper test of the joint question is missing.**
- If Q1 and Q2 are both "constant", b_33 and |b| must both be the same at every R. I checked three constant sets wherever they have a state. The plan notes this for |b| only, as a remark.
- This needs b alone: no pressure split and no fitted constants.
- The judged result in `what_a_rule_needs.md` already says no such constant set within the plain-shear range has a state at R = -1 with finite ε/(S k). So a stationary E would by itself speak against joint constancy in that range.
- The split is needed only to say *which part* varies.

**9. (supports) The rehearsal reproduces** (`verify_logs`: OK). With my seeds at target errors: constant world 99% right, 0% false alarm; right names 92 to 95%; sine world 2.6% wrong.
- **Missed variation:**

| Size, share of the LRR to SSG gap | Read "constant" | Read "not constant" |
|---|---|---|
| 0.25 | 10 to 20% | 52 to 72% |
| 0.15 | 59 to 78% | 6 to 19% |

- So "constant" can't exclude variation of about a quarter of the gap or less.
- **Box error twice the assumed size, not noticed:** false "not constant" 16%, against 0%.
- **Box error raised to 0.010 as the rule asks:** "constant" becomes impossible.

**10. (supports) The disclosed change of criterion is acceptable.** Only made-up numbers existed, it is stated in both files, and rms is the better measure. The first version isn't in git, so its look can't be checked.

**11. (limits) The error targets are plausible at R = 0 and unsupported elsewhere.**
- The formula is right, and 20 shear times matches the burst width quoted in the third-direction audit. The fluctuation sizes are "from memory". I had no published levels to check them against.
- "Constant" becomes impossible at about 1.4 times the target errors, not only at twice. At 1500 shear times that is a variance or decorrelation time twice the assumed one.
- A pilot at R = 0 can't set averaging times for B to D. After a discard of 100 it has about 10 independent samples, so its fluctuation level is known to about 25% and its decorrelation time worse.

**12. (limits) Literature on rotating stationary shear.** The plan cites none. From memory, not checked:
- Shearing-box studies found sustained turbulence near R = 0 and R = -1, with the needed Reynolds number rising quickly on the cyclonic side. That makes F doubtful at S Lz²/ν = 1000.
- Homogeneous convection in periodic boxes has the same kind of exact runaway mode and shows violent bursts.
- The repository's rotating runs are all transients.

**13. (limits) Box-limited statistics.** The width Lz sets the length scale; in open space the scale grows. Section 7 says "the state is partly the box's", which is honest. The outcome table doesn't carry it. A reading here is about box-limited states at Re_λ 35 to 50, not about homogeneous shear in general.

**14. (limits) The outcomes don't connect to the decision.**
- `version2_direction.md` ends this line "if the coefficients follow no measured one-point quantity". The plan's "none" says only "none of these three, taken alone and linearly", so it can't trigger that stop.
- No outcome is tied to a next step.

**15. (minor)**
- "What refutes it" in section 2 is not the rule used; the rule is a straight-line fit.
- "Its pressure split isn't printed" conflicts with the pilot measuring the pressure numbers' fluctuations.
- My arithmetic from the plan's step counts: A2 costs 2.25 times a small run and each large run about 8 times. With discards the campaign is about 30 times one small run of S t 1500. The two large runs, which enter no reading, are most of it.

## LIKELY OUTCOME AND WORTH
- **Most likely as written:** some states rejected, Q1 "not constant" or "no conclusion", Q3 not read. Requiring all seven for Q3 is statistically right, since five give 23 to 27% wrong names. With this acceptance rule it amounts to no Q3.
- **Worth:** A1, A2 and E with the split would be new and useful data; nothing held has them. The full campaign is not worth its cost for Q3 as written.

## RELEVANCE

| Outcome | Lets the project decide | Doesn't decide |
|---|---|---|
| constant | a fixed linear rapid term isn't excluded for slow, near-balanced shear; T-ID's trouble isn't shown there | any constant (exception shut; R = 0 leaves one combination open); friction anywhere |
| not constant, follows \|b\| | a fixed set of this form is out for box-limited states taken together; \|b\| is a candidate to derive from | that \|b\| is the cause |

- **Steady wall flows:** relevant at most to a log layer, where P is near ε and S k/ε near 3. Not to the buffer layer (S k/ε up to 18, wall effects).
- **Rotating channel:** relevant to local states with R between 0 and -1. Transport, wall and scale equation stay open.
- **Curved channel:** weaker still. Curvature isn't frame rotation.
- No benchmark row is put in or out of reach by either outcome.

## POINT 5: BRETHOUWER'S ROTATING RUNS
**Allowed as a code check.** SPEC's exception governs setting constants; this sets none and the runs are not rows. Conditions:
- Limits are committed first, from the spread between his series A and B and the reading error. He states no uncertainty.
- Use R = 0 and -1, series B, where dissipation is given.
- Map the axes (his 1, 2, 3 are stream, span, gradient) and the sign explicitly.
- No model is compared. The exposure goes in the SEEN lists and the register.

**It is a weak check.** The runs are fast transients read from figures, and the two fast papers differ by up to 0.15 in b_11. A miss may not be tuned away; a pass can't support 0.005. The code's rapid-distortion check with rotation and its budget closure test the split better.

**Before any result is more than provisional:**
- the second, independently written code on A1 and E, split included, compared by one joint test. "Every number within two standard errors" fails correct codes more than half the time over 18 numbers;
- a box check at a rotating state in B to D, if those enter a reading;
- PASS in `verification.md`.

## CONDITIONS

**Before the pilot (GO once met; no new gate if these are committed):**
1. The code's checks 1 to 4 have passed and are committed.
2. Ω₃ = -R S/2 is written in the plan, with the code's input for each state.
3. The plan states: the discard, whether S t 300 includes it, ratio of means, and whether the pilot counts towards A1.
4. Only fluctuation levels, decorrelation times, budgets and speed are printed. Means of the pressure parts stay hidden.
5. The pilot sets no averaging time for rotating states.

**Before production (NO GO until met and gated again):**
1. The acceptance rule is replaced by one with a stated and rehearsed rate of rejecting good states, and it is included in the rehearsal.
2. The runaway mode is stated for B, C and D. Its energy share is printed for every state, with a frozen rule for when a state is box-made.
3. The box effect is measured where the mode acts, or B to D enter no reading.
4. The rehearsal uses errors tied by the exact budget, a shared box error, and smooth causes that aren't candidates. The 5% limit is met, or the single-name outcome is withdrawn.
5. All forks in findings 4 and 5 are closed.
6. The b-only prediction (b_33 and |b| independent of R) is stated and read first.
7. Averaging for rotating states rests on rotating fluctuation levels, by a rule fixed beforehand.
8. "Constant" is worded with the variation it can't exclude (finding 9).
9. Each outcome is tied to a decision, consistent with `version2_direction.md`.
10. Check 5 of the code page is reported, and the cost line is filled from the measured speed.

**WHAT THE RESULT MAY CLAIM (if production is later cleared):** whether one constant linear set describes the rapid part of our own box-limited states at Re_λ 35 to 50 with P = ε, within the stated errors.

**WHAT IT MAY NOT CLAIM:** a cause; anything on P/ε; friction or any row; T-ID's misfit explained; homogeneous shear free of the box; a class limit.

**DISCLOSURES**
- I read the code branch's page and module header, for the sign and the check list only.
- I read the READMEs of the stationary-shear and Brethouwer data, SPEC section 9 (it prints some reference and own-rule errors), four background audits, and a table in `ideas/v2_requirements_papers.md` with ratios of Brethouwer's slow term under rotation.
- No CSV, log or sealed file named in the task was opened. No row was solved.
- I fetched the three branches, because the commit was not held locally. Nothing was committed or pushed, and my worktree is removed.
- Scripts: /tmp/claude-0/s/755704392552/scratchpad/hstgate.qkIp/s (a.py, b.py, c.py; run them from a worktree of 99600705).

**NOT CHECKED**
- Any paper; literature statements marked "from memory" are that.
- Whether secondary instability tames the mode in B to D; no simulation was run.
- The code itself, its speed, and the grid's adequacy beyond the plan's arithmetic.
- Skewed statistics, and p-values under tied errors (argued, not computed).
- The wrong-name rate with five states was reproduced from the committed log only, not with my seeds.
- `judge/v2_options_gate.md` beyond its first 150 lines.
