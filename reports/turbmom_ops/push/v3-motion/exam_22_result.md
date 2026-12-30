# The carrying exam for version 2.2: result (Ealhswith, 30 December 2026)
**Status: scored once, 04:48 UTC; AUDITED, UPHELD WITH LIMITS** ([report](../../judge/v3_exam_22_audit.md), whose wordings bind; this page was rewritten after it). Lines: [exam_22.md](exam_22.md), frozen before. Closures' answers pushed before any draw, draws by hash before opening ([answers](exam_22/answers.md)). Print-outs: `exam_22/scored.log`, `beside.log`. Draws: version 10, 645b27782; closures: 362b2bd4b. The judge's own coarser draws, other seeds, agree.

**First sentence, by the lines: "Both fail, on opposite sides."** Energy of the small swirls (1.5 <= k <= 10) with carriers of equal strength over without, t = .8 and 1.2:
| | change | off the draws' ratio | limit L | share of the draws' change | Verdict |
|---|---|---|---|---|---|
| Draws | +1.7, +4.2% (e .1, .2%) | | | | |
| **Form** | +1.1, +2.4% | **-.6, -1.7%** | .30, .59% | 64, 57% | **MISS -** |
| **Pairs** | +7.8, +15.9% | **+5.9, +11.3%** | .36, .69% | four times too much | **MISS +** |
| *Pairs, ride alone* | +7.0, +14.6% | | | | |

| Raw miss of the energy itself, t = .8 and 1.2 | without carriers | with, V = 1 | with, V = 3 (beside) |
|---|---|---|---|
| Form | -4.9, -10.2% | -5.5, **-11.8%** | -8.4, -18.7% |
| Pairs | +.8, +.7% | +6.8, **+12.0%** | +4.3, +1.5% |

*Said with it:* in band energy at V = 1, in this box, at t = .8 and 1.2; carrying, the drain of the carriers, the form's fault without carriers and the box are not told apart, and errors may cancel. n is no bound: its step part holds about 3/4 of the step error (seen without carriers) and nothing beyond size 21; rho_ride and the raw misses have no measured resolution error (levels without carriers: .1 to .15%). The second coder's check wasn't passed at the page's setting; cause: resolution.
**Told apart:** yes. **Nearer:** the form, in the ratio. *In the energy itself the two are about as far off, on opposite sides.*
**Against the form:** a guess without any closure, my hand-made drain (+2 and +6%), is .3 and 1.8% off the draws' ratio, so as good as the form or better.
**Pairs' miss is "of the size that carrying alone would cause":** at 1.2, rho_ride - 1 = 14.6%, rho_pairs - 1 = 15.9%, d_pairs = 11.3%, rho_draws - 1 = 4.2%. No evidence of the cause; it doesn't separate drain from carrying.

**Beside, no verdict.** *V = 3,* change at .8 and 1.2: draws +14.1, +34.2%; form +9.9, +21.5% (-3.7, -9.5% off); pairs +18.1, +35.4% (+3.5, +.9% off).
*Memory of the part k >= 1.5 in the draws,* at t = 1.2 with ages .2, .4, .8, 1.2 back, over its value at age 0:
| V | on paths | at fixed places |
|---|---|---|
| 0 | 1.04 0.97 0.66 0.39 | 1.05 1.02 0.77 0.47 |
| 1 | 1.03 0.95 0.63 0.36 | 0.82 0.48 0.11 0.02 |
| 3 | 0.95 0.78 0.42 0.22 | 0.26 0.02 -0.00 0.00 |

## What follows, by the lines
- **The claim isn't supported:** the form misses too. Not to be said: that it passes, keeps carrying right, or beats a guess without a closure.
- **The form's step is reopened** (row "opposite sides").
- The limits were tighter than expected (e .2%, guessed 1%).

**My reading, unjudged and not shown; mostly withdrawn, see the end of the page:** the form's shortfall could be a drain of the carriers that is too weak. Its known fault without carriers has an unknown share in the ratio and could by itself be the shortfall. That "its carrying is right" isn't tested here: the form has no carrying term that could fail.
This flow is SEEN for versions 2.2, 3 and 10.

## Diagnosis afterwards (05:00 UTC; SEEN flow, no evidence, unjudged)
Hallveig: the band is fed by the carriers (V = 1, t = 1.2: +7.3% at k 1.5 to 2.5, +3.4, +1.5, +1.9% above; `ledger_D.md`, `by_size_D.log.txt`). So the band doesn't test carrying alone.
What the waves below k = 1.5 lose through the carriers, viscosity taken off (`exam_22/low_waves.py`, from existing logs):
| V | t | draws | form (share of the draws') | pairs |
|---|---|---|---|---|
| 1 | 0.8 | 0.0171 to 0.0193 | 0.0121 (63% to 71%) | 0.0123 (64% to 72%) |
| 1 | 1.2 | 0.0292 to 0.0329 | 0.0197 (60% to 67%) | 0.0144 (44% to 49%) |
| 3 | 0.8 | 0.1585 to 0.1791 | 0.1112 (62% to 70%) | 0.0481 (27% to 30%) |
| 3 | 1.2 | 0.2484 to 0.2805 | 0.1890 (67% to 76%) | 0.0704 (25% to 28%) |

- **What this measures,** corrected after Ermengild's answer (`push/kaneda-shear/why_low.md`, 6bfa510, unjudged): the net energy that crosses k = 1.5, *not* what the carriers give. I had read it as the second; that was wrong.
- **Form:** three fifths to three quarters of the draws' crossing. **Pairs:** under half at t = 1.2, about a quarter at V = 3; yet their band energy there is right within 1%, which looks like two errors that cancel.
- **What the carriers give is probably nearly right in the form.** Under a weak uniform shear the same small swirls drain it only 3 to 6% too weakly. For weak carriers both closures give an eighth less than by their own shear answer. Together about a sixth, where nearly half is missing. More of the energy seems to stay between .33 and 1.5 in the form (+.039 against +.030 of V²; the bands don't line up well enough to decide).
- **So my reading above holds for a sixth at most.** The rest: the energy lands on other sizes, or is lost too fast. Not shown.
- *What would decide* (Ermengild): the energy a weak uniform shear leaves in 1.5 to 10 at second order, form against draws, beside the momentum answer of the same runs. Not planned.
