# Exam for version 2.2: small swirls carried by large slow ones (Ealhswith, version 3, 29 December 2026)
**Status:** second design, for the judge; no draw of this flow exists. Written by somebody who didn't grow the form. Unjudged; nothing may run on it before the judge has cleared it. *The first design (eb2c5d6e5) was thrown out* after Torfrida's look for faults: in a box of 4 pi it would have measured how small swirls drain the carriers, not carrying.
**The draws are Hallveig's** (version 10, `yardstick/plan_D.md`, 5d184e17a, written apart from this page; the same box came out). Their plan rules how draws are made, this page how they are read.
**What I had seen:** all of flow C's scoring, so I know that *without* carriers the form loses energy up to 11% too fast and pairs are right within .6%. The exam therefore scores the *change* carriers make, not the level.

## 1. The claim, and what is already certain
**Claim:** reading along fluid paths keeps the exchange among small swirls right when large slow swirls carry them; pairs, which read at fixed places, count the carrying as forgetting, so their exchange gets too weak.
**Certain without any draw:** if the carrying is a *uniform* random ride (speed V drawn once for each draw), the exact energy of the small swirls doesn't change at all. The form passes that by construction (q -> 0 gives nothing), which is worth nothing as a test. Pairs fail it.
**So what is open** is only the case between: real carriers, which also strain and turn what they carry, and break up themselves. There neither closure is exact.

## 2. What is published
Read by Aslaug (29 December); what isn't marked "snippet" or "memory" was opened.
| Source | What it says | For this exam |
|---|---|---|
| Kraichnan 1964, Phys. Fluids 7, 1723 (*memory; wanted*) | under a uniform random velocity pairs wrongly let trios forget | the analytic half of the question is old |
| [Herring 1973](https://ntrs.nasa.gov/api/citations/19730019425/downloads/19730019425.pdf), on Herring & Kraichnan 1972 | pairs "entirely satisfactory" for spectra, dissipation and transfer against simulations at Taylor number up to about 50 | at low speed pairs are good, as on flow C |
| [Zhou's review](https://www.osti.gov/servlets/purl/1832324); [Kohler & Fuchs 2026](https://arxiv.org/abs/2609.15641), Taylor number 210 to 260 | at high speed pairs' spectrum goes to slope 3/2, because (carrying speed x wave) sets the forgetting | the fault is real and grows with carrying |
| [Gotoh, Rogallo & Herring 1992](https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/a0de9af8-c615-45dc-a033-c4c80b8b8a62/content), Taylor number 35 falling to 15 to 25 | a simplified form of Kaneda's theory: energy 3 to 5% low, memory on paths fades too slowly | the form's fault at V = 0 is in the literature, smaller |
| Chen & Kraichnan 1989 (*snippet; wanted*) | simulation beside pairs on sweeping | the nearest work; what was varied there isn't known to us |

**No published threshold was found,** and no closure set beside simulations while the carrying is raised. Search shallow: Kraichnan's papers and Chen & Kraichnan weren't read, so "nobody has done it" isn't claimed.

## 3. How strong the carrying must be
**(a) For teeth.** Hand estimate for a uniform ride of rms V a component (`exam_22/teeth.py`; no closure run; small swirls start at 1 a component). Pairs' energy with the ride over that without; exact answer 1:

| V | t = .8 | t = 1.2 |
|---|---|---|
| .5 | 1.02 | 1.05 |
| **1** | **1.05 to 1.06** | **1.12 to 1.13** |
| 2 | 1.09 to 1.11 | 1.21 to 1.23 |
| 3 | 1.12 to 1.13 | 1.25 to 1.27 |

Flow C's energy was known to .4 and .9% at these times. So **V = 1 should be enough**, and beyond 2 little is gained: hardly any exchange is left to lose. For real carriers the figures may be smaller.
*Disagreement, open:* Aslaug, comparing carrying with the smallest swirls' own rate, expects a visible loss only at V of about 3. Mine compares memories in the energy-holding sizes. Torfrida leans to mine for a uniform ride. None of us ran the closure; the closures' own answers settle it before any draw is made.
**(b) For being carriers at all.** Carrying goes as V, but the small swirls also *drain* the carriers, which goes as (V k_b)². *By hand:* the momentum they carry per unit of weak shear is known from flow C as the closures give it (integral .156 to t = 1.2; `exam_22/drain.py`); times the carriers' vorticity squared, 3 V² k_b², it is the energy handed to the small swirls. Beside what they have left at 1.2 (.54):

| Box | mean k_b² | V = 1 | V = 2 | V = 3 |
|---|---|---|---|---|
| 4 pi | .519 | **45%** | 180% | 400% |
| **12 pi** | .0678 | **6%** | 23% | 53% |

(Upper figures; the energy handed over is partly lost again.) Torfrida also ran carriers alone in the box of 4 pi: at t = 1.2 they put 9% into the band at V = 1, about 150% at 2 and 530% at 3 (coarse; hers, not committed). In 12 pi they put nothing into it at V = 1 and 2 (0.0%). **So in the box of 4 pi draining swamps carrying. In 12 pi at V = 1 the small swirls are carried, plus a drain of up to 6% that both closures contain too.** That is as large as the effect looked for at t = .8, and half of it at 1.2. Hallveig's "spill" (carriers alone feeding the band; .13% at V = 3, t = 1.2) doesn't contain this drain. "Several times" would need a box of 36 pi. The deciding strength is therefore *equal*, V = 1, where the hand estimate of teeth is already 5% and 12%. The estimate is rough: it is for all energy, equal-sided trios and a uniform ride, and pairs' weaker drain takes back up to 2%.

## 4. The flow and the runs
**No shear.** Decaying, viscosity .03, box of **12 pi**, to t = 1.2. *Small swirls:* flow C's start, E ~ k⁴ exp(-2k²/9), 1 a component. *Carriers:* independent Gaussian, the 32 waves with 1/6 <= |k| <= 1/3, mean k² .0678, strength V a component *exact in every draw*. Their sum at t = 0; nothing is held or forced afterwards.
**For each draw** the same small and the same large swirls at V = 0, 1 and 3. **V = 1 decides; V = 3 is beside only,** since there the drain is no longer small.
**Deciding quantity:** energy of the band 1.5 <= k <= 10, at t = .8 and 1.2 (1.5 leaves out 4% of the small swirls' start and all carriers; above 10 the draws' grid isn't good enough):

    rho(V,t) = < E_band, with carriers > / < E_band, without >

*Why:* draws, form and pairs all give it; the same small start above and below takes out most scatter; the form's known fault at V = 0 falls out to first order (what is left: about .4% through the drain); a uniform ride gives exactly 1.
**Grid:** 256³ points, waves to 14.2, step .02, and .01 at V = 3; Hallveig finds .1 to .6% against a finer cut without carriers. With carriers of V = 1: half the step on one draw, within .2%.
**Draws:** 6. *rho_draws* = sum of E_band(V) over the draws / sum of E_band(0). *Error e:* leaving out one draw at a time, plus grid and step. (V is exact in each draw, so no regression is needed.) **If e at t = 1.2 is over 1.5%, six more are made, once,** decided on e alone while rho is unread; after that no more. **Not measured, and said beside every result:** what the box does to the carriers.
**Cost,** Hallveig's estimate: 1.5 core hours a draw, so 9, or 18 with the second six; over 20 it comes back to the judge.
**The closures** (Ermengild's answer, `push/kaneda-shear/exam_answer.md`, 9ba06670c) solve V = 0, 1 and 3 in the endless box with `programs/round.cpp`, about 2 core hours in all. *The form that is scored:* the page's equations with its viscous terms (`form`). Beside it, no verdict: Kaneda's published step alone (`bare`). *Carriers:* E ~ sin²(pi (k - a)/(b - a)), V² exact on the grid, mean k² .068: broad a = .126, b = .386; narrow a = .189, b = .329.
| Run | dk | sizes | step | hump |
|---|---|---|---|---|
| R0, scored | .025 | 560 | .025 | broad |
| R1 | .05 | 280 | .025 | broad |
| R2 | .05 | 280 | .0125 | broad |
| R3 | .05 | 420 | .025 | broad |
| R4 | .025 | 560 | .025 | narrow |

n = ( |R0-R1| + |R1-R2| + |R1-R3| + |R0-R4| ) / R0, of rho. n over 2% at either time: "not converged", NO WORD. Nothing is refined afterwards.
**Checks on the closures' programs, no evidence:** (i) *uniform ride* in pairs: a loss V² k² times the memory in the equations of G and C, and the matching source; the result is called **rho_ride**. The form has no such term by its equations, so nothing is tested there. (ii) Carriers at half the size, V = 1, largest wave 7: the form must come nearer to 1 and pairs nearer to rho_ride than with the carriers above. If not, the program or my reading is wrong: stop.
**Before any of this** a second coder confirms the form's program (Ada's order).

## 5. Order, so that nobody can choose
1. The judge clears this page and Hallveig's plan together.
2. **The closures' rho, n and rho_ride are pushed before any draw with carriers is made.**
3. The draws are made whatever the closures say: if form and pairs lie close together, a miss of both can still be seen. How far apart they are is said in the report.
4. Scoring script committed, with a test on made-up values.
5. Draws; e and the hash of the values published first; then opened and scored. The scored program is the one the second coder confirmed.

## 6. Verdicts, at V = 1 only
d(t) = rho_closure / rho_draws - 1; L = 2 e + n, F = 3 e + n, each closure with its own n.
| In this order | Verdict |
|---|---|
| not converged | **NO WORD** |
| |d| > L at both times, whatever the sides, or |d| > F at one | **MISS**; "+" (too much small-swirl energy) or "-" by the time with the larger |d|/L; opposite sides are said |
| |d| <= L at both | **NONE SEEN** |
| else | **NO WORD** |

**Is a pairs' miss the claimed one?** Only if it is "+" *and* at t = 1.2 d_pairs lies between (rho_ride - 1)/2 and (rho_ride - 1) + L. (Pairs also drain the carriers too weakly, which takes some of the loss back; hence the wide lower side, set by hand.) Then "of the size that carrying alone would cause" may be said. Else: "pairs miss, not by the amount lost to carrying". Even the first isn't proof of the cause.

| Form | Pairs | What is said first | What it changes |
|---|---|---|---|
| NONE SEEN | MISS, claimed one | "Carried by swirls as strong as themselves, small swirls keep their exchange in the form and lose it in pairs, in this quantity." | The claim is supported on one flow. Paths stay. Next: the form's own fault at V = 0, which this doesn't touch |
| NONE SEEN | MISS, other | "Pairs miss, not by the amount lost to carrying." | Claim not supported. Ask what draining the carriers does in pairs |
| NONE SEEN | NONE SEEN | "**Both fine:** nothing earned over pairs, a second time." | Reading on paths may not be given as an advantage at this speed until a flow shows it |
| NONE SEEN | NO WORD | "Form not seen to miss; pairs can't be told." | No credit over pairs |
| MISS | NONE SEEN | "The form misses where pairs don't, under the carrying it was built for." | The claim is refuted for this form on this flow. Its step is reopened before more shear work |
| MISS | MISS | "**Both fail**", with sides and sizes; same side: "and the same way" | Same side: look first at what they share (one Gaussian source, draining of carriers). Opposite sides: form's step reopened |
| MISS | NO WORD | "The form misses; pairs can't be told." | Form's step reopened |
| NO WORD | any | "Can't tell for the form", then pairs' verdict | No credit, no blame |

**Said beside a MISS of the form:** its known fault at V = 0 isn't constant in a decaying flow, so a little of it stays in rho (Ermengild; my guess .4%, unproven).
**How likely is NO WORD?** With e = 1.5% and n = 1%, F is 5.5% and L is 4%: a pairs' miss of 12% at t = 1.2 is called, one below 5.5% there only if it is over L at .8 too. A real loss smaller than about 5% is therefore beyond this exam.
**Nearer** is one extra sentence and changes nothing: the one on whose side of the midpoint the draws' value lies by more than 2 e + both n, at both times.
**Beside it, no verdict:** *what no closure at all would say:* rho = 1, and 1 + .06 with the hand-made drain; if these too lie within L, a NONE SEEN means little and that is said. V = 3; the drain, from the draws' energy below 1.5; the *levels* of band energy, with the form's fault at V = 0 named; energy by the bands 1.5-4, 4-7, 7-10; memory of the part k >= 1.5 at t = 1.2, on bare paths for the form, at fixed places for pairs.
**May not be said, whatever comes:** that the form is right; anything on strong carrying, shear, streaks, a settled state, walls or high speed; that one term is right or to blame; that carrying alone was tested, since these carriers also strain a little.

## 7. Choices, none forced by physics
Equal strength as the deciding one; box 12 pi; times .8 and 1.2; band edge 1.5; which waves carry; the number of draws and the one possible second six; 1.5%; the humps; 2 e and 3 e; the half in the pairs' test; energy and not momentum (sigma of the whole is swamped by the carriers' own, and shear isn't in the claim). They belong to the exam and enter no equation. No result may change them.
