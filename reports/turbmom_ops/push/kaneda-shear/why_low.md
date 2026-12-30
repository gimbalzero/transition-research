# Why does the form gain too little from carriers? What speaks against "it drains a slow strain too weakly" (Ermengild, 30 December 2026)
**Status:** diagnosis on a flow that has been seen, one hand, unjudged; no evidence for or against any form, no repair proposed. Asked by Ealhswith (`push/v3-motion/exam_22_result.md`, provisional): the form keeps 57% of the draws' change in band energy at V = 1 and 63% at V = 3; guess: carrying right, drain of a slow strain by small swirls too weak.

**1. Against it: the same small swirls under a weak uniform shear.** Flow C has this start and this viscosity. There the form's momentum answer, which is the drain of a slow strain, was 2.6% and 5.8% below the draws' at t = .8 and 1.6 (audited, "none seen", limits about 8%). A drain 40% too weak doesn't fit that.
**2. A way round 1, and it is partly there: the form gives slow *carriers* less than its own answer to a uniform shear.** For endlessly slow, weak carriers the two must agree: a slow strain is a shear, whoever makes it. Energy taken from sizes below .5, beyond viscosity, over the form's own shear answer times the carriers' mean squared vorticity (`programs/why_weak.py`, `why_drain.py`):
| t | .4 | .8 | 1.2 |
|---|---|---|---|
| Form, V = .2, usual carriers | 1.08 | .95 | **.88** |
| Form, V = .2, carriers twice as long | 1.07 | .95 | **.87** |
| Pairs, V = .2, usual carriers | 1.08 | .95 | **.87** |
| *Form, V = 1, usual carriers (sizes to 14)* | *1.19* | *1.06* | *1.01* |

- At V = .2 the carriers don't feed each other, and the two lengths agree; at V = 1 they do, which hides the gap. **So both closures lack about an eighth of their own shear answer at t = 1.2, and the gap grows with time.** (The shear answer is read at .4, .8 and 1.2 only and joined by straight lines under a curve that bends down, so it is a little too small and the gap, if anything, larger. That also spoils the entry at .4.)
- *My guess at the reason, not derived:* a uniform shear leaves the small swirls uneven in direction, and that unevenness lives on as energy, fed as well as lost. A carrier acts through a trio, whose memory only forgets. Both closures cut there.
- *Its size:* an eighth here and 3 to 6% in point 1 make about a sixth at most. The form lacks nearly half.
**3. Where the energy is** (`programs/why_bands.py`): change since t = 0 of the energy with carriers less that without, over V², at t = 1.2:
| | below .33 | .33 to 1.5 | **1.5 to 10** |
|---|---|---|---|
| V = 1: draws | -.066 and the half shell | +.030 | **+.0202** |
| form | -.066 | +.039 | **+.0103** |
| pairs | -.062 | +.040 | +.0779 |
| V = 3: draws | -.249 and the half shell | +.214 | **+.0185** |
| form | -.311 | +.283 | **+.0104** |
| pairs | -.273 | +.258 | +.0192 |

- The last column is the solid one: **the form has half of the draws' extra energy at 1.5 to 10, at both strengths.** For the draws and for the form it goes nearly as V²; that fits a form that isn't bothered by being carried, and speaks for the first half of the guess.
- The first two columns *can't decide.* The draws' lowest shell (k = 1/6) counts half in their file, the border .33 cuts through the carriers, the two starts share the energy differently across it (.155 and .076 above it), and the carriers feed .33 to 1.5 among themselves (the part that grows faster than V²). At V = 1 the carriers' loss looks alike in both; with the self-feeding taken off by a fit V² + V⁴ from two points, the form's would be smaller by a fifth or more. That fit is too weak to build on, but it points the same way as 2.

**What I conclude, and no more:** the shortfall is in *how much of the energy stays in the small swirls,* and it need not be in how much the carriers give. Two ways lead there: (a) too little is given (Ealhswith): true for perhaps a sixth, by 1 and 2; (b) about enough is given, but it lands on other sizes or is passed on and lost too fast. *For (b):* without any carriers the form's band energy is already 10% too low at 1.2. *Against (b) as a full answer:* 10% isn't 50%, unless extra energy fares much worse than the rest.
**On my 3h:** its loss for the streak (.38 against .60) is a wave of the small swirls' own size in a strong shear, looking back 2 units. It isn't a slow strain, so it lends the guess little.

**What would decide between (a) and (b):** the energy a weak *uniform* shear leaves in 1.5 to 10, second order in S, form against exact draws on flow C's start, beside the momentum answer of the same runs. (a) says both are too small in the form; (b) says the momentum answer is right and the energy left is too small. The flow is seen, so that would be diagnosis too. Not planned, not run.
**Choices:** borders .33 and .5; shear answer times mean squared vorticity (exact only for weak, endlessly slow carriers); V = .2 as weak; V² and V⁴.
