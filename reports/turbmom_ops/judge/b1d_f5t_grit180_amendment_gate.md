JUDGE REPORT  mode=GATE  item=B1D amendment, row rough_channel.dU_trans.grit.Retau180.kplus15  commit=8c0df40
VERDICT: FROZEN WITH LIMITS. The amended row and the amended generator may stand. The other five transitional rows are unchanged and stay frozen as before.

One-sentence reason: k_s/δ = k_s⁺/Re_τ is an identity and gives 13.05/180 = 0.0725. The old 0.145 implied k_s⁺ = 26.1 and contradicted the row's own k_s⁺, and the change touches nothing else in the frozen set.

FINDINGS (most serious first)

1. [decides, in favour] The corrected number is right, and the error was in k_s/δ, not in Re_τ.
 - The rival reading is that k = δ/6 holds and Re_τ should be 90, as in the graphite k⁺ 15 row. Committed data exclude it.
 - `data/rough_wall_transitional/dns_points.dat` gives the grit k⁺ 3.75, 7.5, 15 and 30 rows the same Re_τ 180 and the same smooth U_b0⁺ of 15.77. Graphite at Re_τ 180 also has 15.77.
 - With k = δ/6, k⁺ 3.75 would need Re_τ 22.5.
 - So k/δ = 15/180 = 1/12, and k_s/δ = 0.87/12 = 0.0725.

2. [decides, in favour] The old row was not testable as written. An implementer using k_s/δ would have run k_s⁺ 26.1, and one using k_s⁺ would have run 13.05. The source's own ΔU⁺ at those two values is 4.36 and 2.12, against a band of 0.3. The fork is now closed. The previous gate (`judge/b1d_f7_f5t_gate.md`) missed it.

3. [decides, in favour] The change is confined to this row.
 - I compared the JSON at 934fed8 and 8c0df40 field by field. Only this row differs: k_s/δ in `parameters` and in `case_inputs`, and one limit removed.
 - Centre 2.12, band 0.3, definition, the six-row selection and the exclusions are unchanged. Selection uses k_s⁺ only.
 - For all six rows (k_s/δ)·Re_τ/k_s⁺ = 1 within 0.007%. The largest residual is graphite Re_τ 240, from the rounded 53.33.
 - Removing the "outer-layer similarity doubtful" limit follows from the generator's existing 0.14 threshold.

4. [limits] The new assertion is weaker than "asserts for every candidate" suggests.
 - For the Barros and sinusoid candidates it is true by construction: Re_τ is computed from k_s⁺/(k_s/δ), or k_s/δ from k_s⁺/Re_τ. It cannot detect a wrong Barros half-height, which remains a stated limit.
 - For grit and graphite, k/δ is now k⁺/Re_τ, so the assertion tests only that k_s⁺/k⁺ equals 0.87 or 4/3. It cannot detect a mistranscribed Re_τ or k⁺.
 - It is a real check for the G24 points, and it would have caught the old error (ratio 2).

5. [limits] "No model has been run on the row" (commit message) is too strong.
 - `validation/turbmom_transitional_roughness.log:10` (Result 49) holds earlier values from our own rules at this same data point: Re_τ 180, k_s⁺ 13.1, data 2.12, model values 0.16 to 3.98.
 - That script takes k_s⁺, not k_s/δ, so those values do not depend on the error and give no sign that the correction favours a model.
 - What holds is "no model has been scored under SPEC". The row says `seen: true`, but SPEC section 9 does not list these known values. That omission predates this commit.
 - On the four other B1D branches I searched (`b1d-solver-1d`, `b1d-su2-setups`, `b1d-su2-f1f2f6`, `b1d-su2-patches`) I found no run of this row. `b1d-solver-1d` carries a copy of the row file and generator from before this commit.

6. [minor] The disclosure is incomplete. The old generator also gave wrong k_s/δ to two unselected grit candidates: k⁺ 7.5 (4 times too large) and k⁺ 3.75 (8 times). Neither is a frozen row, so "one frozen row" is true.

7. [minor] The rounding is inconsistent. SPEC section 13 and `rows_f7_f5t.md` say k_s/δ is "0.15 to 0.22 on three rows". The grit Re_τ 240 row holds 0.145, and its stored limit prints 0.14. The count of three is correct.

8. [minor] Labels lag the amendment. The JSON `version` still reads "as judged (judge/b1d_f7_f5t_gate.md)", and that report judged the old value. The SPEC status line does not mention a post-freeze change; section 12 does.

9. [minor] No committed log shows the corrected input. `validation/turbmom_b1d_targets_f7f5t.log` prints only centre and band for these rows, so its replay cannot detect a k_s/δ error. The generator's `--check` can. I found no call to it by name in `.github`, `tools` or `validation`.

10. [minor] "Owner's approval" (SPEC section 12) rests on that line alone. I found no separate committed record in the files I read and do not rule on it.

GATE ITEMS
- Rule: Re_τ, k_s⁺ and k_s/δ now agree, so either input gives the same case.
- Criterion: unchanged, 2.12 ± 0.3. The band is the chosen floor, not a measured uncertainty.
- Freeze order: the change came after the freeze (934fed8), is declared in SPEC section 12, and rests on source data alone.
- Scope: a seen row, not held out.
- Ingredients: no new constant. A hard-coded 1/6 was replaced by the tabulated k⁺/Re_τ. The 1% assertion tolerance is a check, not a rule input.

WHAT THE RESULT MAY CLAIM: a model scored on this row is tested at Re_τ 180, k_s⁺ 13.05, k_s/δ 0.0725, for the shape of the transition at a given k_s. The other five transitional rows are unaffected.

WHAT IT MAY NOT CLAIM: that the row is blind or never touched by a model; that the assertion independently verifies the geometry of every candidate; drag prediction from roughness geometry; that 0.3 is a measurement uncertainty. Any run made with 0.145 as input is not a run of this row.

WHAT I RAN
- `tools/b1d_rows_f7_f5t.py --check` in the repository and in scratch exports of 934fed8 and 8c0df40: all match.
- `tools/verify_logs.py --jobs 2 validation/turbmom_b1d_targets_f7f5t.py`: OK. A direct replay is byte-identical to the log.
- `tools/check_repo.py`: the part of the output I viewed (last lines) was all ok.
- My own field comparison, the k_s⁺ identity on every candidate that passes the filters, and a check of the rough rows in `rows.json`. The two fully rough channel rows store k/H 0.1 and k_s/k 1.05, which agree with their Re_τ and k⁺.

NOT CHECKED
- Thakkar 2018 and Busse 2017 themselves. That the authors rescaled the surface is inferred from the committed table; the data README does not state it.
- The transcription of ΔU⁺, k⁺ and Re_τ from the papers.
- Any solve of the row, and branches other than the four named.
- The F7 rows, beyond confirming that this commit does not change them.

FINAL: amended row FROZEN WITH LIMITS; amended generator accepted; no other transitional-roughness row affected. Findings 4 to 10 do not block.
