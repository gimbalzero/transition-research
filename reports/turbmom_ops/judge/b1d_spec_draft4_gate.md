# Judge GATE: 1-D benchmark SPEC draft 4, bands and new rows

JUDGE REPORT  mode=GATE  item=B1D SPEC draft 4 + bands_proposal + rows_f7_f5t  commit=a9dfb75

## VERDICT, by group

| Group | Verdict |
|---|---|
| 108 wall-bounded rows: definitions, inputs, centres | **FROZEN WITH LIMITS** |
| Bands of 106 of them, with part b read as the largest difference | **FROZEN WITH LIMITS**; no row is scored until must-fix 1 and 2 are committed |
| Bands of Superpipe 4af and 8f | **NOT FROZEN** (finding 1) |
| F5 transitional, 6 rows | **NOT FROZEN yet**; no value needs to change, only labels and text (must-fix 4) |
| F7, all 7 rows | **NOT FROZEN** (findings 3-6) |

One-sentence reason: the 108 centres and almost all bands follow from committed data, but SPEC still states two band rules, `rows.json` holds the old bands, two Superpipe bands rest on contradictory committed records, and F7 has procedure forks and does not apply SPEC's own rule c.

The solver can be built and verified now. Nothing here blocks that.

Paths are relative to `/tmp/claude-0/s/755704392552/scratchpad/b1d_spec4/`.

## Earlier must-fix items (draft 3 gate)

| # | Item | Status |
|---|---|---|
| 1 | w_c and the KKH moving wall | Closed. I get 8.431% and 15.443%. |
| 2 | Supersonic CH3 band | Closed: 2.34%. It replays, and matches the last gate's own fit of 1.023. |
| 3 | Disclosure of known results | Closed for section 12. The band changes now need the same (question 1). |
| 4 | Owner decision on bands | Recorded in 62ce7f5, 20:30, before the bands proposal (52c5c45, 20:41). The reading of b was left to this gate. |

- The count in section 11 item 5 now adds up to 108, and the one-start-fails status is named.
- Couette Re 509: the input 10000 is right.

## FINDINGS (most serious first)

**1. Superpipe part a: two committed records contradict each other, and known results depend on it.**
- The proposal takes "±1.1%, no level" from McKeon 2005 and doubles it to 2.2%.
- `data/superpipe_mckeon2004/README.md:50` gives, for the row's own primary paper, "U+ ±0.57% (95%)". Since λ ∝ 1/U_b⁺², that is 1.14% on λ, already at 95%. It matches the 1.1%.
- `tools/b1d_rows.py:929` says of the same paper "no level given at that passage".
- `bands_notes.md` cites neither.
- Under the 95% reading, 4af goes from 2.2% to 1.14% and 8f from 2.2% to 1.42%. The other four Superpipe rows are set by b and do not move.
- Known SU2 values that pass at 2.2% and fail at the tighter band:
  - 4af: S-A +2.01%, k-ω −1.95%, SST +1.34%;
  - 8f: S-A +1.97%.

**2. SPEC contains two band rules, and `rows.json` holds the old bands.**
- Section 5 says w comes from `rows.json` "by the rule of design section 4.1". Section 11 item 3 replaces that rule.
- `bands_proposal` takes w_c from a log rounded to 0.01%. For the two KKH moving walls it gives 8.43% and 15.44%; the exact values are 8.4308% and 15.4428%.
- A rule that hits the fixed-wall centre exactly therefore passes with `rows.json` and fails with the proposal.

**3. F7 does not apply SPEC section 5 rule c as written.** The rule uses the largest difference from the centre "over all the routes that script prints". The F7 log prints these routes:

| Row | Printed route | Difference from centre | Proposed w |
|---|---|---|---|
| plane jet | 0.0818 | 22.1% | 12.4% |
| round jet | 0.1028 (thin layer) | 13.0% | 5.5% |
| plane wake | 0.0566 | 30.4% | 26.2% |
| mixing r = 0 | 0.1025 | 19.2% | 17.1% |

- For r = 0, the log also prints 0.1123, which is 30.5% from the centre. `rows_f7_f5t.md` section 5 reports 0.103 and 0.101 and **leaves out 0.1123**. That file is unlabelled, but the disagreement must be disclosed.
- The jet routes depend on the averaging window (0.04-0.12). Moving it gives 0.071-0.088 for the plane jet (full balance) and 0.098-0.104 for the round jet (thin layer).

**4. Two people would solve F7 differently (`rows_f7_f5t.md` section 3).**
- y_1/2 is undefined for a mixing layer, yet it sets ω∞, both starts and the laminar test.
- When ω∞ is reduced tenfold, the text does not say whether k∞ is reset to keep the ratio at 10⁻³. If it is not, ν_t∞ rises tenfold.
- "Eight reductions" could be per loop or in total.
- S-A has no starting value for ν̃∞.

**5. F7 and F5-transitional rows have no calibration labels.**
- No row in `rows_f7_f5t.json` has a `cal` field. SPEC section 9 requires fitted rows to be marked and counted apart, for every column.
- `b1d/STATE.md` already records that k-ω 2006's constants were set on the far wake, mixing layer, plane jet and round jet.

**6. The F7 admission rule is not applied evenly.**
- Reichardt 1942 (S = 0.0671) is excluded for "very high value". That is exclusion by outcome. With it, r = 0 becomes 0.0839 ± 20.0%.
- Crane ("rather limited data") is kept while Tollmien ("only one profile") is dropped. Tollmien's value is interior, so this has no numerical effect.
- The text calls the plane-wake band "a range outside which no measurement lies". That is false: the forced cases in the same tables reach 0.145.

**7. Parts B and C contradict each other.** B treats Yang's ±5% minimal-channel statement as a full uncertainty. C says such statements "are not uncertainties of these values". No selected row is affected.

**8. Smaller errors, none changing a band.**
- The Pirozzoli Couette value is listed at Re_c 10000 with zero correction. It is at 10133. Corrected, b2 is 0.84%, still under the 1% floor.
- The Wu and Moin numbers are hard-coded in the script, not in a committed data file.
- Section 3 of C says ambient k "decays faster than u_s² allows". For the round wake with k-ω it decays slower (x^-1.27 against x^-1.33). The conclusion stands.
- `tools/verify_logs.py` has an absolute tolerance of 0.1. It cannot detect a change in a band of 0.005 or an S of 0.08.

## RULINGS

**1. Part b: the largest difference from the centre.**
- Half a range is the half-width of an interval centred on the mid-range. Placed at an end point, it excludes the other reference and covers a side with no data. Part c already uses the full difference.
- I fixed this before opening any per-row model value. I had read SPEC section 9's aggregate counts.
- The claim that the author raised it "before looking" cannot be verified. The SU2 values were committed at 20:24:48, before draft 4 (20:34:59).

Known values that move from outside (half range) to inside (largest difference):

| Source | S-A | k-ω | SST |
|---|---|---|---|
| SU2 a0a6629, finest grid | annulus α 0.99 inner −0.86% and outer −0.92%; open channel 541 −0.60% | channel 2004 +0.75%; pipe 1132 −0.50%; pipe 1972 −0.48%; Superpipe 21f −5.49% (band 5.50%) | none |
| Spectral 1-D | open channel 541 | channel 4179; open channel 541, 994 and 1996 | not available |

- None moves out. The three k-ω channel and pipe SU2 values are not mesh-settled.
- Against today's `rows.json` bands, using SU2:
  - S-A gains open channel 541 and, only if 2.2% stands, Superpipe 4af;
  - k-ω gains channel 2004 and Superpipe 21f, and loses open channel 6010 (+0.40% against 0.3%).
- The ruling helps the reference models. This must be disclosed in section 9.

**2. Open readings in `bands_notes.md`.**

| Reading | Primary correct? |
|---|---|
| Pipe U_b⁺: "well below 1%" is not w_i | Yes |
| Channel 2004: split-half 1% is not w_i | Yes |
| Open channel: 0.3% doubled | Yes. It covers sampling and grid, so the "sampling only" clause does not apply. Limit: independent DNS differs from this source by 0.5-1.2%, so 0.3% at Re_τ 3009 and 6010 is probably too tight. |
| Superpipe: 1.1% doubled | **Not settled** (finding 1) |
| Couette 1033 and 1975: standard error | Yes |
| Rough channel ΔU⁺: 5% doubled | Yes |
| CPQS: codes A, B, C not independent | Yes |
| Annulus α 0.5: Wang excluded at 2.2% | Yes; the row's input is 5010 |
| Half range includes the row's own value | Moot |

**3. Abstract and fit: both admissible.**
- Wu and Moin: Re_D 44000 and R⁺ 1142 fix U_b⁺ = 19.264 completely. Commit it as data.
- Furuichi: admissible inside its stated range, labelled "authors' fit". Excluding 4af is right. My own solve reproduces all five values.

**4. F7 centre rule: consistent under ruling 1.** With a mid-range centre, half the range is the largest difference. Design 4.1 set the mid-range centre for S in advance. SPEC section 11 must say so. It must also say that F7 counts every admitted realisation, including several from one group.

**5. Do free-shear rows belong? Yes, as solutions of the thin-shear-layer equations at infinite Reynolds number, and of the small-deficit limit for wakes.**
- "Exactly" must refer to those named equations. The sink flow already uses boundary-layer equations.
- The wording must say that S is measured in a flow that keeps the dropped terms.
- A rule with the source's exact shear stress would give 0.103 on the round jet and fail a 5.5% band.

**6. The eight questions (`rows_f7_f5t.md` section 9).**
1. Keep Wygnanski and Fiedler. The rule has no reliability test.
2. Yes, rule c widens the plane jet, to 22.1%. The averaging window must be fixed in the text.
3. Plane wake: scored and flagged.
4. Nikuradse's transitional points are not needed for the freeze. They may not be added after a model is scored.
5. Keep Yule.
6. Yes, see question 7.
7. Acceptable as a stated limit.
8. Yes. The round jet is scored only with a band of at least 13.0%; otherwise it is reported only.

**Scored:** plane jet, round jet (as above), plane wake (flagged), mixing r = 0 and 0.6. **Reported:** round wake and r = 0.9. Reporting the round wake departs from design 4.1, which keeps it in the score with a flag, so record the departure.

**Section 3 rules:** not freezable until finding 4 is closed. Their numbers have never been tested by a solve.

**7. F5 transitional.**
- **k_s is not circular for the six selected points.** It comes from the same surface at higher k_s⁺. It does supply the rough asymptote, so the rows test the shape of the transition only.
- **Mixing definitions is acceptable** when each is applied identically to the model. The six rows use two definitions, not four: bulk (2 rows) and centre line (4 rows).
- Limits:
  - the two Barros bands (0.15) equal our own digitisation error (0.15);
  - graphite at Re_τ 90 also tests the model's smooth channel near relaminarisation;
  - k_s/δ is 0.15-0.22 on four rows.

## Similarity equations
I re-derived the momentum, k, ω and ν̃ forms for jets, wakes and mixing layers, plus χ_ω and the Görtler factor 1.8124. **All are correct.** All F7 centres and half ranges reproduce from `sources.csv`. The Weygandt and Mehta value is 0.085 by the author's fit and 0.089 by an exact self-similar fit; it is interior and has no effect.

## MUST FIX

**Before any wall-bounded row is scored**
1. One band rule in SPEC (section 5 against section 11), with b as the largest difference. `rows.json` must carry the unrounded bands. A mechanical comparison is enough; no new gate is needed for the 106 rows.
2. Section 9: the known results that move, listed under ruling 1.
3. Superpipe 4af and 8f: settle the level of the ±0.57% from the page itself. Only these two rows wait.

**Before F5 transitional is scored**
4. Calibration labels, the per-row definitions in SPEC section 4, and the limits above.

**Before F7 is frozen**
5. Findings 3, 4, 5 and 6, the wording of ruling 5, and the round-wake departure. This needs a new gate.

**Text only, not blocking:** findings 7 and 8.

## WHAT A RESULT MAY CLAIM
Converged 1-D scores on "wall-bounded 1-D" rows, against bands built by a stated rule, with the source of each band shown.

## WHAT IT MAY NOT CLAIM
- Blindness, or that the bands were set without knowledge of model results.
- That the bands are measurement uncertainty: most still rest on the chosen floor.
- That KKH CP2's two walls are independent tests. A rule obeying the force balance passes both only if its fixed wall lands between 0 and +0.91%.
- Discrimination at Superpipe 18f and 21f (±5.5%). The independent evidence lies on the low side only.
- Free-shear or transitional-roughness performance, or completeness in 1-D.
- Comparability with SU2 or v7 scores.

## WHAT I RAN
- `tools/b1d_rows.py --check` and `tools/b1d_rows_f7_f5t.py --check`: both match.
- The bands, targets and F7/F5 validation scripts in a scratch copy: output byte-identical to the committed logs, and to the committed bands `.json` and `.md`. I did this instead of `verify_logs.py` because of its tolerance.
- My own recomputation of:
  - the channel, pipe and Superpipe independent values;
  - the KKH balance and the Couette correction;
  - the F7 conversions, and the jet routes over four windows.
- All 198 SU2 row values at a0a6629 and the committed spectral values, against each band reading.

## NOT CHECKED
- Any primary paper or quoted wording, including McKeon 2004, Birch and Eggers, and Barros (whose quote has lost a symbol: "U +").
- The hand-transcribed Yao and Wang tables against their papers.
- Any turbulence-model solve, so the two-start, sink-flow and F7 edge rules are judged on paper only.
- The SU2 runs themselves (read, not re-run).
- The Barros digitisation and the sealed vault.

FINAL: **FROZEN WITH LIMITS** for the 108 wall-bounded centres and 106 bands, with scoring only after must-fix 1 and 2. **NOT FROZEN** for the bands of Superpipe 4af and 8f, for F5 transitional until must-fix 4, and for F7.
