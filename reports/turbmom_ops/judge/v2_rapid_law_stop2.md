JUDGE REPORT AUDIT  item=v2_rapid_law.md  commit=776c81d9

**VERDICT: UPHELD WITH LIMITS.**
Yes: the second reason carries the stop on its own, whatever is said about the two solutions. This version still contains the errors from my audit of be148050, which it was written without.

## 1. THE SECOND REASON
- **Reproduced.** The new log replays identically. My own code, with different directions and a different solver, gives the same g1 and misfit at all seven c_D tried.
- **What it means at R = 0** (page's stand-in stresses, my run):

| c_D | g1 | Misfit in plain shear | Rapid 11-22 at R = 0 | rms from SSG |
|---|---|---|---|---|
| 5 | 6.7 | 0.052 | -0.10 | 0.12 |
| 6 | 6.3 | 0.020 | -0.17 | 0.07 |
| 8 | 5.1 | 0.008 | -0.24 | 0.03 |
| 11 | 4.1 | 0.019 | -0.30 | 0.03 |
| 20 | 3.0 | 0.030 | -0.35 | 0.05 |
| 1000 | 2.1 | 0.041 | -0.40 | 0.07 |

- **`decides`:** along the allowed interval the prediction runs from -0.10 to -0.40. That spans SSG (-0.29), T-ID's set (-0.31) and LRR (-0.39). A law that can give any of these predicts nothing testable at R = 0.
- **It doesn't hang on the tolerance.** At 0.02 instead of 0.05, c_D still runs from 6 to 11 and the prediction from -0.17 to -0.30, which still contains SSG.
- **It explains the two solutions.** They are two points in one shallow valley. This is the better reason, and should be the main one.

**Limits on it:**
1. **`limits`: "to infinity" does hang on the tolerance.** The misfit at the far end is 0.039 to 0.045, just under the 0.05 used. At 0.02 the main case has an upper end near 11. That tolerance was not fixed beforehand.
2. **`limits`: "The stop rule fires here" is too strong.** The fourth decision's rule needs the date, or up to three forms, to have run out. One form was tried, on 23 December. Correct: this form fails that rule's test (every constant fixed by theory or the calibration list), and the author ends the study without proposing another.
3. **`limits`: "no other source on the calibration list measures D without a pressure split" isn't shown.** The Rogers & Moin README says spectra files exist and were not downloaded. I don't know whether they give D. Supported: "none held here that I know of".
4. **Development in time doesn't rescue it.** I marched Rogers & Moin u and x from isotropy along the valley. The rms stress error is 0.023 to 0.043, lowest near c_D 20 and highest at 1000. That is too flat to fix c_D, though it leans against infinity.

## 2. STILL WRONG ON THE PAGE
From my audit of be148050:
- **"With Q\* = 0 no solution was found"** is a numerical failure. The solution is g1 4.36, c_D 17.0.
- **"4 to 7 times its uncertainty"** for the larger-g1 solution falls to 1.8 (SSG), 3.0 (LRR) and 2.0 (T-ID) once that term is counted. It doesn't differ from all three sets either.
- **"Only LRR's is just above 2"** becomes 1.8.
- **"Both solutions carry that error"** isn't shown for the smaller g1.

`minor`: the known-forms table says "five = 0" is worse than SSG in 2 shear states; the new log says 3 (R = -1, S t 4 is added).

## 3. REPAIRS MADE AFTER MY FIRST REPORT
- **Linear theory on finer grids: done properly.** The log replays identically, the counts are unchanged (10 of 12, 6 of 6), and the remaining 0.002 to 0.007 at late times is stated.
- **My sentence is quoted word for word.** The entropy table, the "three of five" remark, the inner-estimate wording and the withdrawal of "Q\* could be left out" are right.
- **The slow-strain warning** is stated, with "I have none" as the answer. That is honest.

## 4. WORDING, WORD FOR WORD
> "Plain-shear stresses leave the rate c_D undetermined: within the closure's own error it can take values from about 5 upward, with g1 between 2 and 7, and the rapid part predicted at R = 0 then covers SSG, LRR and T-ID's set. The study ends because this form gives no testable prediction; neither the closure nor the law is refuted."

**Not allowed:** "plain shear excludes the law", "no calibration source can fix c_D", "the stop rule fired".

**NOT CHECKED:** the papers behind the prior-art report; the four page states other than (0.20, -0.15, -0.15) and the stand-in with my own code; Rogers & Moin's spectra files; time marching for run w along the valley. No sealed, injection, stationary-shear or split data opened. Nothing committed. Scripts: /tmp/claude-0/s/755704392552/scratchpad/judgelic0 (b1.py, b2.py)
