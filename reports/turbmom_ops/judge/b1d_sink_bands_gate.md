JUDGE REPORT  mode=GATE  item=B1D sink-flow bands after the freeze  commit=2f470e8 (parent fd10fe6)

**VERDICT: FROZEN WITH LIMITS** for the band amendment. The three H centres do not stand, so those rows should stay pending until the centre is decided.

One-sentence reason: the source is admissible, the four differences are right and nothing else moved. But the disclosure omits that the wider Re_theta band turns a known fail of our own rule into a pass, and the paper itself contradicts the frozen H centres.

## FINDINGS (most serious first)

**1. [decides the disclosure; must be fixed in the file] The change moves a known result of our own rules, and this is not stated.**
- `validation/turbmom_selfsimilar_r86.log:23-24` gives, at K 2.5e-6, Re_theta 369 (principle) and 359 (opt) against 415. That is -11.1% and -13.5%.
- Both fail at the old 3% and both pass at the new 17.9%.
- `bands_notes.md` says only that older results "are in Result 86". SPEC section 9, which lists the known results moved by the band rule, was not updated.
- H at the same K (1.697 and 1.724, about +10% and +12%) fails before and after. The K 1.5e-6 and 2.75e-6 rows fail before and after.
- Those runs are not B1D scores, and R86 itself calls them start- and machine-dependent.

**2. [decides the three H rows] The frozen H centres are high by about the width of the band.** See item 6.

**3. [limits] The H band at K 2.5e-6 depends on one of two possible readings.**
- Reading A (committed) takes cross against dot in the figure: +1.32%, so the band is 1.32%.
- Reading B follows SPEC's wording, reference against centre: 1.549 against 1.544 is 0.3%, so the band stays at 1%.
- `bands.md` prints a "corrected" Jones & Launder value of 1.564, which the figure does not show. The gap is the centre's own reading error.
- A is the better measure of the disagreement. The two readings agree once the centre is about 1.53.

**4. [limits] SPEC section 11 is wrong for this source.** It says of the six sink rows "none; the source gives one number". Figure 3, figure 4 and the printed beta all give H (item 6).

## ITEM BY ITEM

**1. Admissibility: upheld.**
- SPEC part b asks for another group and another facility within 2% of the parameter. It does not ask for the primary paper. K is identical, and the text (section 3) says the authors were "confident that their first two cases had reached the asymptotic state".
- A second check supports the outlying point. I integrated the Jones & Launder "+" symbols of figure 3b, using the DNS curve below yU/nu = 500, and got Re_theta about 333 and H about 1.59. The 341 is therefore not a plotting slip.
- One inconsistency stays open. In figure 4 their K 2.5e-6 points level off near U+ 19.6. The sink-flow momentum balance with their own Re_theta and H needs about 21.5. The primary paper is needed to resolve it.
- No other point counts. From symbol positions, the nearest "+" points are at:

| Row K | Nearest "+" K | Distance |
|---|---|---|
| 1.5e-6 | 1.44e-6 | 4.2% |
| 2.5e-6 | 2.59e-6 | 3.6% |
| 2.75e-6 | 2.84e-6 | 3.2% |

- The K 3.0e-6 cross is 9% from 2.75e-6, and the text doubts that case was asymptotic. Leaving out the unsourced Spalart & Allmaras range is consistent with the rule.

**2. The four differences: right.** My method was connected-component extents and centroids at 600 dpi, with overlapped symbols placed from their free edges. The scan is 300 dpi, so 600 dpi adds no information.

| Row | Mine | Committed |
|---|---|---|
| Re_theta, 1.5e-6 | -1.4% (±0.3) | -1.46% |
| Re_theta, 2.5e-6 | -18.0% (±0.3) | -17.87% |
| H, 1.5e-6 | +0.69% (±0.15) | +0.68% |
| H, 2.5e-6 | +1.33% (±0.15) | +1.32% |

The committed script reproduces `digitized.csv` exactly.

**3. The floor clause: justified, with one gap.**
- Agreement seen only through overlapping symbols in a second-hand figure does not justify a band tighter than the floor. The clause also works against the project's interest, because it refuses two narrower bands (1.46% and 0.68%) without loosening any.
- It is an after-the-fact rule, written when its only effect was known. That must stay declared.
- It changes no other row. The other 18 part-b rows use profile files, tables, an abstract or a published fit. The figure reading in Couette Re_tau 509 is in part a, which is partial and keeps the floor anyway.
- [minor] The code sets `from_figure` by hand for the sink flow only. It would keep the floor even if a tabulated reference were also present, and the text does not settle that case. No present row is affected.

**4. Nothing else changed: upheld.**
- A field-by-field comparison of `rows.json` and `bands.json` shows changes in four sink rows only: w_ii on all four, and w and its label on the two K 2.5e-6 rows. No centre or input changed.
- `tools/b1d_score.py` has SHA-256 64b34a73…f99d, equal to the value in `scoring.md`. `rows_f7_f5t.json` is untouched.
- The test edit (80 to 78 floor bands) is a legitimate consequence. All 64 tests in that file pass.
- `verify_logs.py`: `_bands`, `_rows` and `_score` all OK.

**5. Disclosure: correct as far as it goes, not complete.**
- Correct: how it was found; S-A's 760 and 1.35 lie outside both K 1.5e-6 bands before and after.
- Missing: finding 1.
- Also missing: S-A's +10% in Re_theta at K 1.5e-6 makes a pass at K 2.5e-6 likely under ±17.9%, where 3% would probably have failed it. That is my inference; no value at that K was seen.
- [limits] Jones & Launder lie on the low side only. SPEC section 13 says this for the Superpipe rows but not here.

**6. Centres.** My reading of the DNS dots, using the laminar line and the axis ticks corrected for scan tilt:

| Row | Frozen | My reading | Stands? |
|---|---|---|---|
| Re_theta, 1.5e-6 | 690 | text | yes |
| Re_theta, 2.5e-6 | 415 | text | yes |
| Re_theta, 2.75e-6 | 393 | 385 ± 4 | no; 2.0% high, inside its 3% band |
| H, 1.5e-6 | 1.435 | 1.419 ± 0.005 | no; 1.1% high, band 1% |
| H, 2.5e-6 | 1.544 | 1.530 ± 0.005 | no; 0.9% high, band 1.3% |
| H, 2.75e-6 | 1.553 | 1.540 ± 0.005 | no; 0.8 to 1.0% high, band 1% |

The line gives 1.418, 1.529, 1.538; the ticks give 1.421, 1.532, 1.541. The author's re-reading is confirmed.

**Second routes to H exist in the paper:**

| Route | K 1.5e-6 | K 2.5e-6 |
|---|---|---|
| Figure 4: edge U+ (20.01, 19.57) with text Re_theta, 1 + H = 1/(K Re_theta U+²) | 1.413 ± 0.008 | 1.517 ± 0.008 |
| Figure 3: profile integrated, held to text Re_theta | about 1.425 ± 0.01 | about 1.520 ± 0.01 |
| Text, section 4.3: beta = -0.58. Exactly, beta = -H/(1+H) | 1.381 (1.353 to 1.410 from rounding) | not given |

- All of them lie below the frozen values. At 1.435, beta would print as -0.59. It would also do so at 1.419, so beta mildly disagrees with the dot as well.
- For K 2.75e-6 I found no second route.

**What band follows for a centre read off a figure:**
- Design A2.5 says our digitisation error is a flag, not w_i, and the band uses the floor. The reading error (about 0.35% in H, 1% in Re_theta) is below both floors.
- With corrected centres, 1% (H) and 3% (Re_theta) therefore stand at K 2.75e-6, and 1.3% at K 2.5e-6.
- At K 1.5e-6 there is a fork under part c. Taking beta at its printed digits gives w_c about 2.7%; allowing for its rounding gives about 0.6%, so the 1% floor holds. SPEC does not say which.
- The two Barros rows use digitisation error as w_i, against A2.5. The treatment is not uniform.

## WHAT MUST CHANGE
1. State in `bands_notes.md` and SPEC section 9 that the principle and opt results of R86 at K 2.5e-6 go from outside to inside the Re_theta band.
2. Add to SPEC section 13 that the evidence for ±17.9% is on the low side only.
3. Correct the SPEC section 11 line on the sink rows.
4. Settle the four centres, by the owner's decision and a new gate, before any sink H row is scored. State how beta's rounding enters part c.

## WHAT THE RESULT MAY CLAIM
- Part b of four sink rows now rests on an independent experiment at the same K, read correctly from Spalart's figures.
- Two bands widened, none narrowed, and no other row, input, centre or scoring rule changed.

## WHAT IT MAY NOT CLAIM
- That the change was blind or neutral towards our own rules.
- That a Re_theta pass at K 2.5e-6 shows accuracy.
- That Jones & Launder's paper was read.
- That an H pass or fail within about 1% of a band edge means anything with the present centres.

## NOT CHECKED
- Jones & Launder 1972, and the journal version of Spalart 1986, which may print H or other values.
- Spalart & Allmaras 1992: I took 760, 1.35 and the quoted ranges from the notes.
- The owner's approval, which I know only from the commit and SPEC.
- Figures 5 to 13 for further routes to H; figure 5's total stress was not digitised.
- `validation/turbmom_b1d_targets.py` was not re-run, and no turbulence model was run.

Scratch scripts are in /tmp/claude-0/s/755704392552/scratchpad/judge_sink. No tracked file was changed.
