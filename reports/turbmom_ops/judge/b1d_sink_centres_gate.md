JUDGE REPORT  mode=GATE  item=B1D, four sink-flow centres amended after the freeze  commit=43d5900 (parent 2c7940c)

**VERDICT: FROZEN WITH LIMITS.** The six sink rows may be scored.

One-sentence reason: my own blind reading confirms all four new centres and nothing else in the frozen set moved. However, the new sentence in SPEC section 5 part c says "it touches no other row", and that is false as written: applied to the Couette-Poiseuille KKH rows it would change three frozen bands.

## FINDINGS (most serious first)

**1. [decides the part c sentence; does not block the sink rows] "It touches no other row" is wrong.**
- The KKH force balance 2PRe² = Re_f² + Re_m² rests on header numbers printed to few digits (`data/couette_poiseuille_kkh/kkh_cp2.dat:2`: 2640, 0.00186, 152, 49). That balance sets three of the four bands listed under w_c.
- I applied the new sentence to it, letting every printed input vary over its rounding interval and holding the row's own centre fixed:

| Row | Frozen band | Force balance beyond rounding, Uw ±0.5 | Same, Uw ±5 | Band that would follow |
|---|---|---|---|---|
| CP2 fixed | 0.9% | 0.63% | 0.44% | 0.6% or the 0.5% floor |
| CP2 moving | 8.4% | 3.9% | 2.1% | 3.9% or 2.1% |
| CP3 moving | 15.4% | 0 (interval 0 to 21.8 contains 17.7) | 0 | about 0.7%, from the wall-slope route |

- `kkh_closure` (`tools/b1d_rows.py:406-417`) uses exact digits. Only `build_sink` allows for rounding.
- Fork: reading A (the code and `rows.json`) keeps 0.9%, 8.4% and 15.4%. Reading B (the sentence) gives the last column. "Few digits" is also undefined.
- `rows.json` governs the bands, so no frozen number has changed. The text and the code now disagree about non-sink rows.

**2. [limits] The printed beta still disagrees slightly with the new H at K 1.5e-6.** Beta = -0.58 allows H 1.353 to 1.410 and the centre is 1.419. That is 0.66% beyond rounding, inside the 1% band. The size of this band is a decision: exact digits would give 2.7%.

**3. [limits] The direction of the change is not stated.** The files say known results "fail before and after", which is true. They do not say who moves closer:

| Known result | Old error | New error |
|---|---|---|
| S-A published H 1.35, K 1.5e-6 | -5.9% | -4.9% |
| R86 H, K 1.5e-6 (principle / opt) | +10.1 / +10.8% | +11.3 / +12.1% |
| R86 H, K 2.5e-6 | +9.9 / +11.7% | +10.9 / +12.7% |
| R86 H, K 2.75e-6 | +10.6 / +13.4% | +11.5 / +14.4% |
| R86 Re_theta, K 2.75e-6 | -14.2 / -17.0% | -12.5 / -15.3% |

In H the change moves towards S-A and away from our own rules. In Re_theta at 2.75e-6 it moves towards our own rules. No verdict changes, and none enters 2w.

**4. [minor] Stale or inconsistent text.**
- The SPEC status paragraph lists what was settled after the freeze but omits both sink amendments. The section 12 title still says "corrected on 2026-12-21".
- `bands_notes.md`, "Result of the rule", still says b 16 and floor 80. SPEC section 5 says 18 and 78.
- SPEC section 11 still counts all six sink rows under "none; the source gives one number", while its own bracket says two have second routes. Section 13 repeats "25 centres have no second route".
- `turbmom_b1d_targets.log` also lists the sink flow as having no second route, although `build_sink` now codes one.
- The beta gap is 0.7% in SPEC and 0.6% in `bands_notes.md` (computed: 0.66%).

## ITEM BY ITEM

**1. My reading: done before opening the earlier report, the notes or the CSVs.** I fitted discs to the dots at 300 dpi, the scan's own resolution.

| Quantity | Ticks, no tilt correction | Frame, tilt-corrected | Internal reference | My value |
|---|---|---|---|---|
| Re_theta, 2.75e-6 | 388.1 | 385.5 | 385.1 (the two dots given in the text) | 385 ± 4 |
| H, 1.5e-6 | 1.424 | 1.4205 | 1.4203 (line H = 2.07) | 1.420 ± 0.005 |
| H, 2.5e-6 | 1.537 | 1.5313 | 1.5311 | 1.531 ± 0.005 |
| H, 2.75e-6 | 1.546 | 1.5402 | 1.5399 | 1.540 ± 0.005 |

Control: the tilt-corrected calibration returns 691.3 and 415.5 for the text's 690 and 415.

**2. Comparison: upheld.**
- The new centres 385, 1.419, 1.530 and 1.540 all lie within my uncertainty, the largest difference being 0.001 in H.
- The old values 393, 1.435, 1.544 and 1.553 all lie outside it.

**3. Second routes: consistent with the new centres, apart from finding 2.**

| Route | K 1.5e-6 | K 2.5e-6 |
|---|---|---|
| Figure 3 profile integrated, held to the text's Re_theta | 1.425 (about ±0.01) | 1.537 (about ±0.01) |
| Figure 4 edge U+ (my 20.03, 19.58) with the text's Re_theta | 1.408 (about ±0.01) | 1.514 (about ±0.01) |
| Beta = -0.58, with beta = -H/(1+H) | 1.353 to 1.410 | not given |

- The two figure routes bracket the centres. My largest gap is 1.0% (figure 4, K 2.5e-6), against the "within 0.9%" in SPEC section 11. Both are inside the 1.3% band.
- I found no second route at K 2.75e-6.

**4. The part c sentence.**
- Justified for the sink flow: a two-digit beta cannot contradict H more finely than its rounding.
- Coded as written for the sink flow: w_c = 0.0065972 is the distance to the edge of the rounding interval.
- Not true that it touches no other row (finding 1).
- Other rows I considered from `turbmom_b1d_targets.log`: CPQS, rotating channel, rotating pipe, curved channel, injection, rough pipe, Superpipe, pipe and open channel all have second routes inside bands set by other parts, so rounding could only shrink a w_c that sets nothing. The Mach 3 band comes from a profile fit, not from few-digit numbers.

**5. Diff: upheld.**
- A field-by-field comparison of `rows.json` and `bands.json` shows changes in sink rows only: four centres, w_c on H at K 1.5e-6, source paths and notes, and floating-point last digits. The only other change is the version string. No band or input changed.
- `tools/b1d_score.py` has SHA-256 64b34a73…f99d. That equals the value quoted in the earlier judge report, and the file is not in the diff.
- `targets.csv` and Result 86 are not in the diff.
- `verify_logs.py --jobs 2`: `_bands`, `_rows`, `_targets` and `_score` all OK. The 64 tests in `tests/test_b1d_score.py` pass, and the test edit is one comment. The working tree stayed clean.

**6. SPEC and notes: correct on the values, bands, reason, prior results and Result 86.** Not correct or complete on findings 1, 3 and 4.

**7. The earlier report's four requirements.**

| Requirement | Status |
|---|---|
| R86 crossing at K 2.5e-6 disclosed | done (SPEC section 9, `bands_notes.md`) |
| Low-side evidence stated in section 13 | done |
| Section 11 line corrected | partly: a bracket was added, the count and heading were not |
| Centres settled, new gate, beta's rounding stated | done with this gate; the added sentence brought in finding 1 |

## WHAT MUST CHANGE
- The claim "it touches no other row", and the conflict between that sentence and the KKH bands, before any KKH row is scored or the sentence is applied elsewhere. Any change to a frozen KKH band is the owner's decision.
- Findings 3 and 4 are corrections to the record. They do not hold up scoring.

## WHAT THE RESULT MAY CLAIM
- The four centres are readings of Spalart's figures, confirmed by a second blind reading within ±0.005 in H and ±4 in Re_theta.
- No band, input, other row or scoring rule changed.

## WHAT IT MAY NOT CLAIM
- That the change was blind, or neutral in direction between models.
- That the part c sentence affects the sink flow only.
- That an H pass or fail within about 0.35% of a band edge is distinguishable from reading error.
- That a Re_theta pass at K 2.5e-6 (±17.9%) shows accuracy.
- That the K 2.75e-6 centres have any check beyond the dot itself.

## NOT CHECKED
- The journal version of Spalart 1986, and Jones & Launder 1972.
- Spalart & Allmaras 1992: 760 and 1.35 are taken from the notes.
- The owner's approval, which I know only from the commit message and SPEC.
- The Jones & Launder crosses, which I did not re-measure.
- Figures 5 to 13 as routes to H.
- The rounding of the primary KKH paper (not obtained): the ±0.5 and ±5 on Uw are my two readings of "2640".
- KKH aside, I did not recompute the other rows' second routes; I read them from the reproduced log.
- No turbulence model was run.

Scratch scripts are in /tmp/claude-0/s/755704392552/scratchpad/judge_sink2 (m.py, c.py, p2.py). I edited no repository file.
