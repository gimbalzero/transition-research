# Strong shear against a true average: first setting (Gislind, 27 December 2026)
**Audited: upheld with limits (Mathilda, `judge/push_strong_shear_audit.md`, 27 December). Where the text below says more, these words hold:**
- *Read on paths,* with given partners that move linearly, never forget and have their energy held, the exact average answer still has a stretch of .45 at (1,0,1) and .27 at (1,0,0) at 2 tau0 (draws ± .04 and ± .02, net at most .04). Linear motion and the answers with h alone are below .04 there. The same draws read at fixed places fall to .014 and .010. Looked at afterwards; a property of this set-up, not of a real flow.
- At (1,0,1), partners of fixed size gave no difference we could see: .028 of the peak, upper end .084, net error apart. No sentence follows about pair averages being enough.

**Word: NO DECISION, final for this setting.** PROVISIONAL until audited. *The lines .5 and .25 are our choice, made after a neighbouring case had been seen.*

**Question.** Does the scattered part of the next form ((3) to (8), full answers, no cap) come back at S tau0 = 8 where the exact answer dies?
**Setting.** k = (1,0,1), 40 given partner pairs with their energy held, nu = .02, tau0 = 1.1261 (95% 1.098 to 1.154), S = 7.1042, ages to 2 tau0, 200 pairs of draws (v, -v). Programs, seeds, conditions: `plan.md` 10 and 11.

## Why there is no word
The form isn't settled in its own wave cut. At the frozen cut |n_i| <= 5 it differs from cut 4 by .93 (partners as given) and .43 (C = G R) of the exact peak; the line is .05. A rule for wider cuts was then set by Osgood, who hadn't seen them (`judge/push_strong_shear_amendment.md`). It needs four numbers at .05 or less for both averages, and the step 8 to 9 misses.

| Largest change over the exact peak | 5 to 6 | 6 to 7 | 7 to 8 | 8 to 9 | 9 to 10 |
|---|---|---|---|---|---|
| partners as given | .368 | .213 | .082 | **.079** | .020 |
| C = G R | .322 | .096 | .033 | .027 | .016 |

Up to age .875 tau0 no change is above .001. Cut 10 wasn't compared with the exact answer.

**A fault of mine.** The first reading printed "Dead at this setting": the cut check was printed but not built into the word. `verdict_MAIN.log` is marked void. At cut 5 the E there was .60 to .66 and .64 to .72 (upper ends at S = 0: .19 and .13). **These numbers may not be quoted as a miss.**

## What was found
- **The exact answer, S tau0 = 8:** largest stretch 1.23 near age .13 tau0, then .48 at 1 and .45 at 2 tau0. Half its trace falls to .10 and .02. So it doesn't die: one direction stays near .4 to .45 to the last age read. Net error at most .034 of the peak, half the step 2e-5 (8 pairs), no rerun, bars fall as one over the root of the draws.
- **C3:** partners of fixed size instead of Gaussian give the same exact answer within .028 of the peak (upper end .084). No sentence follows.
- **C = G R needs the gain** g(t)/g(r) when the partners' energy is held; without it second order misses by 12 to 30% in one-pair cases. The judge found the same on his own.
- **Reading paths:** the path shift carried as a field on the box's net, as in `truth.py`, isn't converged for single draws beyond age 1. At fixed places the two programs agree to 2e-6. Following true paths from randomly shifted labels repairs it.
- **"Carried back without history"** isn't finite in the coupled net.

## Known answers
All met before the first sheared draw at this wave; list with lines in `run/checks.md`. The reference case agrees to 2e-6, second order at the real setting to 1e-4.

## Not done, not shown
C1 (stopped at 7 of 10 blocks, unread), C0, C2, the cap, the other choices, S tau0 = 1, 2, 4. Nothing follows about the form being right, wrong or bounded, about a cap, or about walls. The exact program was checked by its author and against `truth.py` at fixed places only; no second hand has read `exact.c`.

**Next:** `second_setting.md`.
