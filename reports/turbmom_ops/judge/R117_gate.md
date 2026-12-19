# Judge report: R117 GATE
JUDGE REPORT  mode=GATE  item=R117  commit=46f98f72d14b255320edad531899d448a2da538e
VERDICT: FROZEN WITH LIMITS
The decisive P86b″ test can be run as written, and two implementers would reach the same PASS, FAIL or NO VERDICT. But the identity reference, one control, the held-out reading and the registry each leave a fork or a gap, so the result may not claim the items listed at the end.

What I checked and found sound
- **Rule committed before any solve.** The rule code was committed at 9d0b57b. `git diff 9d0b57b 46f98f7 -- src tests constants validation` is empty, so the code has not changed since.
- **No run of the new model in history.** `git log --all -S principle_lea` finds no run of `principle_lea` in any log.
- **Options off are identical.** By reading the code: in `edges` the new branch runs only when `anchor == 'lobe'`, `march` passes `None`, and `similarity` keeps the old `else` branch. `tests/test_d86_lobe_anchor.py` passes 9 of 9, and `test_scorecard` passes. `tools/constants.py` exits 0.
- **Predictions quoted as frozen.** P86a, P86b″, the NO VERDICT zone (D86 §14 item 3), P86c′ and P86d with rival U's numbers match D86 §12.4, §12.5, §13.3 and §14, and match claims D86.P86b3, P86c2 and P86d.
- **Grids fixed before the run.** R is read on FULL (`scorecard.py:212-214`: mix_n 801, mix_dx 0.01), as §14 item 2 requires. The refined levels match `turbmom_r106_common.py:113-116`.
- **e_R frozen before the run.** e_X is the larger of the R2x and R2y changes, and each must be ≤ 2%.
- **Discriminator design folded in.** D1-D4, the rival table A-H and the controls in R117.md:123-166 match `discriminator/R117_design.md`.
- **Calibration status stated honestly.** It agrees with `judge/principle-c1_calibration_audit.md` finding 1.

FINDINGS (most serious first)
1. **P86a's reference is a fork.** R117.md:66 says "gives the committed value bit for bit", and §4 step 1 (R117.md:110) says "a bit difference stops the run". No reference file is named for the 60+ identity rows.
   - Reading A: compare with a fresh `principle` run on the same machine.
   - Reading B: compare with the committed JSON from another machine. Bit differences across platforms are then possible, and the run would stop as an "implementation fault" before the decisive test.
   - The claim D86.P86d stores pass min = max = 0.18137 (5 digits), which no unrounded value can satisfy.
2. **The S_today control is vacuous.** It asks for agreement "to verify_logs tolerance" (R117.md:77, 156). `tools/verify_logs.py:29,53` uses max(abs 0.1, rel 1e-2). For S ≈ 0.058 that accepts any fresh value from −0.04 to 0.158. For R ≈ 1.62 the tolerance (0.1) is wider than the whole FAIL band, so a numeric replay alone cannot confirm the verdict. Only the printed PASS/FAIL words are protected, because the text is compared.
3. **The held-out reading has no frozen criterion and no defined procedure.** R117.md:116-118 plans `heldout.run` after a pass, "with no pass criterion of its own", and lists no held-out targets, which the skill's step 2 requires.
   - `heldout.run` on a sigma-path model needs `solve_sym` and `solve_ml` adapters (`heldout.py:150`), and the reservation does not specify them.
   - The standard set includes the Rogers & Moser mixing layer, which D86 §5 says moves under item 9′ with no prediction. Yet R117.md:118 says the Rogers & Moser rows "stay off".
4. **The rule's constants registry is not machine-checked.**
   - The option's numbers (dip 0.01, eps 1e-9, the 2.0 in `_vertex_y`) are kept out of the scan by exclusions in `principle.json` (const.out lines 359-360).
   - The only registry for them is `constants/drafts/d86_lobe_anchor.json`, which is not checked against the code.
   - Its note still says "item 9′ has no code path yet".
   - There is no `constants/principle_lea.json` and no path trace for it.
5. **The baseline is stated incompletely.**
   - R117.md:209 carries ladder steps 2 and 4 over without giving their verdicts. Step 4 is "does NOT beat" (13 vs 22, `turbmom_ladder.log:195`), so the candidate cannot beat the textbook baseline overall.
   - §6 names S-A, K1 and K2 as already passing the mixing rows. On the current bar k-ω also passes (F3 0.0684/0.0678, `turbmom_r113_rescore.log:168-169`).
   - The control values (S-A 0.0672/0.0666, k-ω 0.0458/0.0435) are the marched FULL values. They are not the bar's values, and R113 gives k-ω 0.0437, not 0.0435.
6. **The decisive grid is n 801.** The skill says mixing layers use "n 2401/4801 plus Richardson, never n 1201 alone". The 801 grid is set by D86 §14 item 2 and is declared (R117.md:97), but MIX_CONV is only a side reading.
7. **Minor.**
   - "zpg 3" (R117.md:101): there are 9 ZPG rows (9 + 25 = 34).
   - D4's "relative drift" has no stated denominator or sign.
   - The wiring test marches the scored r 0.6 tanh start under LEA, which R117.md:222 calls "synthetic profiles only".
   - The sentence at R117.md:34 is garbled.

Peeking: everything I found is declared. This covers the referee's R 1.6255, the R106 levels used for rival A and e_R, the Mehta profiles behind the 1% dip tolerance, and the free-shear bands. I found none that was undeclared.

Constant count: 6 fitted (principle-c1, unchanged). Added since `principle`: 4 chosen (the anchor, the sign object, the truncation at the other 1% point, the 1% dip tolerance) and 2 numerical (the 1e-9 threshold, the y-vertex). No new fitted constant.

WHAT THE RESULT MAY CLAIM:
- The PASS, FAIL or NO VERDICT of P86b″ on FULL with the frozen e_R. If it passes, that is calibration-row evidence for A86.2″ only.
- The sign from P86c′.
- Bit identity checked against a fresh same-machine run.

WHAT IT MAY NOT CLAIM:
- Any held-out reading as evidence.
- A replay by verify_logs as confirming R or S_today numerically.
- That the option's constants are machine-registered.
- That it beats the textbook baseline (step 4 is lost).
- Support for A86.1 over rival M.
- Blindness.
- Convergence at the skill's mixing-layer grids.

NOT CHECKED:
- No scored run, as instructed.
- `tests/test_constants_registry.py`: 3 failures, because the archive copy has no `.git`.
- Full-precision committed values for every identity row.
- How the D3 recorder will be implemented.

Scratch: /tmp/claude-0/s/755704392552/scratchpad/judge_r117/const.out
