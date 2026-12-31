JUDGE REPORT  mode=AUDIT  item=exact small-box run  commit=5a2b7b9  (Hedvig)
**VERDICT: UPHELD WITH LIMITS.** The mark "between" stands. The size of the gap belongs to this window, and the run does not show that the memory causes it.

**1. Same test: UPHELD.** The three files hash to the log's values and match the committed copies. The plan is unchanged since 1288a00, seven hours before the start. Seeds, step, window and decision rules are in the code as frozen. All ten record hashes match the log.
- [minor] The two resume-check files are sealed, but their hashes are not in the log, as the plan asks.
- [minor] "Run once" and the owner's yes rest on the write-up; I saw no sign of another run.

**2. Mark: UPHELD.** Living shares are 0.58 and 0.69, so the one-word rule does not apply. Pass fails: both all-draw intervals lie above 1.25. Stop fails on three of four intervals. It is not close: a pass needs the exact average 2.26 and 1.75 times higher, a stop needs the living average 29% and 33% lower.

**3. Checks: UPHELD WITH LIMITS.** I reran every check that steps nothing: output identical. They cover triads, coefficients and put-back. Start energy and the -uv sum are defined alike in both codes. Ottmar's saved series give 0.9195 and 0.9797 again, and his program replays identically on net 2.5 to S t = 30.
- [limits] **The late step check is weak.** From the printed intervals, if the two step sizes give unrelated late states, its 99% half-width is about 59% and 45% of the exact average. Alone it would miss a 30% error. The step is really supported by the 1e-6 agreement at S t = 2 and the whole-run budget miss below 1e-7. I find no error that would produce these ratios.
- [limits] The form's program and series are not committed, so 0.920 and 0.980 cannot be reproduced from the repository.
- [limits] The intervals hold sampling error only.

**4. Averages: UPHELD WITH LIMITS.** All draws is the right partner: the form computes the average over the whole ensemble, from the same start.
- [limits] The form is steady in the window; the exact ensemble is still dying (0.76 to 0.58; 0.77 to 0.69). So 2.49 and 1.99 are not settled values.
- [limits] The first gate warned that this box may be too small for lasting turbulence. Deaths may belong to the box.
- [limits] Living draws are chosen by their outcome, and the form has no matching quantity. Read only: dropping the dead draws does not remove the gap. It is not "the error without deaths".
- Arithmetic, not cause: 2.49 = 1.52 x 1.64 and 1.99 = 1.40 x 1.42, the second factor from including dead draws.

**5. Sentences: UPHELD WITH LIMITS.** All are earned but one.
- [limits] "How much of the gap is that and how much is the memory" is **not earned as worded**: it assumes deaths and memory are the only causes. No test here isolates the memory.
- [minor] The page omits that the intervals are sampling only, that the late check is weak, and that the ratio depends on the window.

**MAY BE CLAIMED:** "In two coarse boxes at viscosity 1/20, averaged over S t = 60 to 120 and all 256 draws, form 1c's -uv is 2.49 (2.26 to 2.83) and 1.99 (1.84 to 2.18) times that of the exact equations on the same waves; sampling error only. By the frozen rule: between. Among draws alive at S t = 120 it is also higher, 1.52 and 1.40 times."

**MAY NOT:**
- that form 1c passed, nearly passed, was stopped or is refuted;
- that the memory is wrong, too long, or off by some factor;
- that deaths explain the gap, or that 1.4 to 1.5 is the "true" error;
- that net 3 being nearer 1 shows convergence;
- anything on real shear flow, walls, rows or other closures with memory;
- any number of a form chosen from these ratios.

**6. What it decides: UPHELD.** No coarse channel is planned from this, and nothing is rerun with other steps, seeds or draws. The route is not closed. Open: the cause of the gap, whether the exact box has a lasting state, larger nets, other viscosities. The plan names no next step for "between"; that is for the coordinator and owner.

**NOT CHECKED:** the sealed contents, so the score was not recomputed from records; the stepping itself; the form's replay beyond S t = 30 or on net 3; that Ottmar's binary is built from his source.
