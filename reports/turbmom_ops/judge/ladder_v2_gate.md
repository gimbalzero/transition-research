# Judge GATE: ladder v2

JUDGE REPORT  mode=GATE  item=ladder v2 (validation/turbmom_ladder.py, MACHINE)  commit=4f36c9d + LADDER_V2.diff (uncommitted, read at /tmp/claude-0/s/755704392552/scratchpad/ladderv2)

VERDICT: FROZEN WITH LIMITS. The code change has one reading for the one row it lists, it applies to every rule, and it cannot help a candidate. But it was chosen after both classes' outcomes were known, it decides R117 step 3 against the candidate, and its entry criterion is not yet well defined. Findings 1-4 must be fixed in the file and logs before they are regenerated.

What I did: read the diff, turbmom_ladder.py, both ladder logs and the AVX2 reference, the step-3 log, nightly_drift.md and lines.md:121-158. I recomputed the v2 medians by hand from the logged z values. I re-read my own uncommitted outputs from the earlier ruling (scratchpad/judge_wj/s/*). I ran nothing new.

FINDINGS
1. **The outcome is known, and the change decides it. This must be declared.** Under v2, `principle_lea` step 3 gives the same result on both classes: (a) 4 vs 3, yes; (b) the same 9 rows, about 0.668 vs 0.628, no. So it "does NOT beat".
   - On AVX-512 nothing changes, because y_m was already †x.
   - On AVX2, dropping the candidate's z 0.39 and the textbook's z 1.93 turns the BEATS reading (0.528 vs 0.809) into a loss.
   - For the pilot `principle`, AVX-512 (b) flips from yes (0.648 vs 0.809) to no (0.668 vs 0.628). Its verdict is unchanged.
   - The direction is not neutral. The row the textbook fails (z 1.93) leaves, so the change can only hurt a candidate in (a) and (b). It favours the baseline, never a candidate.
   - Dropping the row for every rule, or only for the rules whose value moves, gives the same verdicts today. So that fork was not tuned.
   - Required: the legend and R117 must say that v2 was adopted on 2026-12-20, after the AVX-512 and AVX2 step-3 outcomes were both known, and what it does to each candidate.
2. **It is not versioned where a reader looks.** The printed header still reads "VERDICT RULE (frozen 2026-12-16 …)" (turbmom_ladder.py:65-66). "ladder v2" appears only in a legend line.
   - Excluding a reproducible textbook value (0.091, identical on both classes) is a new rule. It is not covered by "no value" in the frozen text.
   - Required: name the ladder version in the header or verdict line of every log.
3. **The entry criterion is ambiguous** (the code comment at diff lines 84-90). Concrete forks:
   - (a) Whose value? Reading A: any rule's value moving more than 2% admits the row. Then R53's wall-jet S, 0.1050 → 0.1354 in the regenerated unify inputs (nightly_drift.md:245-246, called "machine-dependent"), could already admit `S:wall_jet`. Reading B: only ladder-run rules on the ladder recipe count. Then S does not enter (principle 0.0694/0.0695; principle_lea 0.069055/0.069036, my scratch; R54 1.5%).
   - (b) A row whose value moves less than 2% but whose two-grid mark flips across 2% (the `principle` case at 0.52%/3.83%) can still flip a verdict between classes, and the criterion does not admit it.
   - (c) "Committed evidence": `principle_lea`'s AVX2 value is committed only as a quotation in judge/R117_ladder_step3.md. The raw outputs are in my scratch and are uncommitted. Say whether that counts.
   - (d) It covers only two classes (AVX-512 and emulated AVX2, plus the real AMD runner). Nothing is said about other classes.
   - (e) There is no exit rule.
4. **Other rows, by the stated criterion (reading B) on committed evidence.**
   - Wall-jet S, all mixing layers, jets, wakes and ratios: these lines are identical across classes in turbmom_ladder.x86v3-haswell.log, or differ by 0.14% for S. None qualifies.
   - Step 4: only the APG inflow annotation (0.3%→0.4%) moves. It does not qualify.
   - So nothing else enters under reading B. Under reading A, `S:wall_jet` is in question (3a).
5. **Withholding the value is defensible.** It makes the cell class-independent. But the ladder log then records no computed y_m for any rule, the reproducible textbook value included. R117 and lines.md must point to where the per-class values are recorded.

REQUIRED IN THE REGENERATED LOGS AND TEXT
- **turbmom_ladder.log and turbmom_ladder.x86v3-haswell.log**: regenerate both, the reference with the emulation recipe. They will still differ in the wall-jet S cell (z 0.89/0.86) and in the summary median (0.89/0.86), so the reference is still needed. The step-3 verdict line should become identical; show it.
- **turbmom_r117_ladder_step3.log**: regenerate it. Show by an emulated run, not by assertion, whether it now agrees across classes. If it does not, P0 now applies.
- **check_repo `inputs`**: consumers of turbmom_ladder.log (turbmom_oracle_baumert_inner, turbmom_sketch_stripped_rule) must be regenerated or listed in inputs_checked.txt.
- **R117** (index line, §11.7, §12, §13, §15, verification row): "step 3: not determined under ladder v1 (machine-dependent); under ladder v2 (added 2026-12-20, after both outcomes were known) does NOT beat on either class, (a) 4 vs 3, (b) 0.668 vs 0.628 on 9 rows".
- **lines.md** (test-ladder section): the v2 row exclusion with its criterion, version and date, and that step 3 now scores 10 of its 11 rows for every rule.

WHAT THE RESULT MAY CLAIM: under ladder v2, step 3 is "does not beat" on both tested classes.

WHAT IT MAY NOT CLAIM:
- That v1 or the frozen 2026-12-16 rule gives "does not beat".
- That v2 was outcome-blind.
- Reproducibility on any untested class.
- That the wall-jet y_m row is uninformative for a future candidate whose value reproduces.

NOT CHECKED: I did not re-run the ladder or the step-3 script (the steps are long, and I was told to run nothing long). The AVX2 values for the other step-3 rows come from nightly_drift.md and the committed reference. I did not examine the R53/R54 harness equivalence for fork 3a.
