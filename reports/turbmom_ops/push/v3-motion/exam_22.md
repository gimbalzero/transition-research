# Exam for version 2.2: small swirls carried by large slow ones (Ealhswith, version 3, 29 December 2026)
**Status: CLEARED WITH CONDITIONS at the second gate** ([report](../../judge/v3_exam_22_gate_2.md)), up to 15 core hours; conditions CA1 to CA6 met in this text and in `exam_22/score.py`, CB1 and CB2 met by Hallveig (8a42dfebe, claude/v10-gas-of-swirls). **From here on nothing on this page changes** except by a judge. (Done after the gate, narrowing only: the coder writes method and grid down before comparing; the 1% sentence says less. `score.py` was compared with a second scorer, written by Torfrida from this page alone, on 300 000 made-up cases: the same verdicts and first sentences; three slips beside them mended.) (First gate: [not testable as written](../../judge/v3_exam_22_gate.md), the error had no formula.) No draw of this flow exists. Written by somebody who didn't grow the form. *The first design (eb2c5d6e5) was thrown out* after Torfrida's look for faults: in a box of 4 pi it would have measured how small swirls drain the carriers, not carrying.
**The draws are Hallveig's** (version 10, `yardstick/plan_D.md`, a1a10f873, with `flow_D.py.txt`, `bed_D.py.txt`, `make_D.sh.txt`; first written apart from this page, and the same box came out). Its last section rules how draws are made, this page how they are read.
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
| [Zhou's review](https://www.osti.gov/servlets/purl/1832324); [Kohler & Fuchs 2026](https://arxiv.org/abs/2609.15641) (part read), Taylor number 210 to 260 | at high speed pairs' spectrum goes to slope 3/2, because (carrying speed x wave) sets the forgetting | the fault is real and grows with carrying |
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

(Upper figures; the energy handed over is partly lost again.) Carriers alone also feed the band there: 32% of it by t = 1.6 at V = 1, several times all of it at V = 3; in 12 pi 2% at V = 3 (Hallveig's pilot, committed with `plan_D.md`). **So in the box of 4 pi draining swamps carrying. In 12 pi at V = 1 the small swirls are carried, plus a drain of up to 6% that both closures contain too.** It is about 2% at t = .8, beside 5% looked for, and 6% at 1.2, beside 12%. Hallveig's "spill" (carriers alone feeding the band; .13% at V = 3, t = 1.2) doesn't contain this drain. "Several times" would need a box of 36 pi. The deciding strength is therefore *equal*, V = 1, where the hand estimate of teeth is already 5% and 12%. The estimate is rough: it is for all energy, equal-sided trios and a uniform ride, and pairs' weaker drain takes back up to 2%.

## 4. The flow and the runs
**No shear.** Decaying, viscosity .03, box of **12 pi**, to t = 1.2. *Small swirls:* flow C's start, E ~ k⁴ exp(-2k²/9), 1 a component. *Carriers:* independent Gaussian, the 32 waves with 1/6 <= |k| <= 1/3, mean k² .0678, strength V a component *exact in every draw*. Their sum at t = 0; nothing is held or forced afterwards.
**For each draw** the same small and the same large swirls at V = 0, 1 and 3. **V = 1 decides; V = 3 is beside only,** since there the drain is no longer small.
**Deciding quantity:** energy of the band 1.5 <= k <= 10, at t = .8 and 1.2 (1.5 leaves out 4% of the small swirls' start and all carriers; above 10 the draws' grid isn't good enough):

    rho(V,t) = < E_band, with carriers > / < E_band, without >

*Why:* draws, form and pairs all give it; the same small start above and below takes out most scatter; the form's known fault at V = 0 falls out to first order (what is left: about .6% at t = 1.2 through the drain, .06 x .09, and an unknown part because the fault itself depends on how fast energy falls); a uniform ride gives exactly 1.
**Band, the same for all:** waves with 1.5 <= |k| <= 10, a wave exactly on a border with half weight; closures: trapezoid between 1.5 and 10. *(Closures: `round.cpp` and `exam_start.py` as of b6af0e005; that commit is the one to be run.)*
**Draws:** 6, cut 14.2, step .02 (.01 at V = 3), seeds 40001 to 40006 for the small swirls, 10⁷ + the same for the carriers. No more and no fewer. A run that is interrupted is made again from its seed. A run that fails by its numbers (energy not finite, or rising) stops the exam, and that is reported; no seed is replaced.

    rho_draws = sum over draws of E_band(V) / sum over draws of E_band(0)
    J = sqrt( 5/6 sum_i [ rho_(i) - mean rho_(i) ]² ) / rho_draws          rho_(i): the same with draw i left out
    H = | rho(step .02) / rho(step .01) - 1 |      seed 40001, V = 1
    G = | rho(cut 14.2) / rho(cut 21.3) - 1 |      box 4 pi, one seed 40101, V = 1 (the finer cut is out of reach in 12 pi)
    e = sqrt( J² + H² + G² ),  at each time

H and G are printed as differences only, never the values behind them. *Pass:* each at most .5% at both times; else the step is halved or the cut raised for all draws, and the cost goes back to the judge. For V = 3 the same two checks are made at steps .01 and .005, G in a box of 8 pi (in 4 pi the flow is far rougher there); not passed: V = 3 isn't shown. **Not in e, and said beside every result:** what the box does to the carriers; nothing here measures it.
**Cost,** timed by Hallveig: draws 6.3, checks 2.6, about 9 core hours; closures about 2. Over 15 in all it needs its own clearance.
**The closures** (Ermengild's answer, `push/kaneda-shear/exam_answer.md`, 9ba06670c) solve V = 0, 1 and 3 in the endless box with `programs/round.cpp`, about 2 core hours in all. *The form that is scored:* the page's equations with its viscous terms (`form`). Beside it, no verdict: Kaneda's published step alone (`bare`). *Carriers:* E ~ sin²(pi (k - a)/(b - a)), V² exact on the grid, mean k² .0677 (this replaces the .0577 of Ermengild's answer): broad a = .126, b = .386; narrow a = .189, b = .329.
| Run | dk | sizes | step | hump |
|---|---|---|---|---|
| R0, scored | .025 | 560 | .025 | broad |
| R1 | .05 | 280 | .025 | broad |
| R2 | .05 | 280 | .0125 | broad |
| R3 | .05 | 420 | .025 | broad |
| R4 | .025 | 560 | .025 | narrow |

n = ( |R0-R1| + |R1-R2| + |R1-R3| + |R0-R4| ) / R0, of rho. n over 2% at either time: "not converged", NO WORD. Nothing is refined afterwards.
**Checks on the closures' programs, no evidence:** (i) *Uniform ride* in pairs: a loss V² k² times the memory in the equations of G and C, and the matching source. **rho_ride = E_band of pairs with a ride of V = 1 / E_band of pairs without,** flow C's small swirls alone, dk .025, 560 sizes, step .025, band 1.5 to 10, t = .8 and 1.2. This one enters the verdicts. The form has no such term by its equations, so nothing is tested there. (ii) *Carriers twice as long:* hump a = .063, b = .193, dk .0125, 560 sizes to k = 7, step .025, against the broad hump, dk .025, 280 sizes to 7, same step; V = 1, band 1.5 to 7, t = 1.2, and a ride made with the second setting. *Pass, for each of the two quantities by itself,* |rho_form - 1| and |rho_pairs - ride|: with the longer carriers at most half of what it is with the shorter ones, or under .2%. (By hand a quarter is expected.)
**Before any of this, a second coder** (Ada's order) writes form and pairs from the pages' equations. (Done so far, by Birger: Kaneda's published step alone, on another flow, agreeing to 1e-4. Our viscous terms and pairs are still to do.) *Pass:* flow C without carriers, <u'^2> at t = .4, .8, 1.2, 1.6 and band energy at .8 and 1.2, within .1% for both: `round.cpp` at dk .025, 560 sizes, step .025, against the coder's own finest run, whose own change from the next coarser one is under .05%; its method, grid and step are written down before the two are compared. The result is committed before any closure run. *Not covered:* carriers. **Outcome (29 December, 23:49 UTC): NOT PASSED at the page's setting;** 3 of 12 numbers over (.152, .144, .109%). *Cause: resolution of `round.cpp`,* shown by a judge's own runs ([report](../../judge/v3_exam_22_second_coder.md): GO WITH CONDITIONS). Runs, settings, n, limits and both programs stay as they are. That finer runs agree within .02% isn't this check passing. *Said beside every result:* n is no bound: its step part holds about 3/4 of the step error (seen without carriers) and nothing beyond size 21; rho_ride and the raw misses have no measured resolution error (without carriers the levels carry .1 to .15%). Not passed: no closure run until the cause is found.

## 5. Order, so that nobody can choose
1. The judge clears this page and Hallveig's plan (done).
2. Second coder. *Fails:* no closure run and no draw until the cause is found.
3. Checks (i) and (ii). *(ii) fails:* stop, no draw, report.
4. **The closures' rho, n and rho_ride are pushed before any production draw is made.** One not converged: the draws are made for the other. Both: no draws. Otherwise the draws are made whatever the closures say: if form and pairs lie close together, a miss of both can still be seen. (H and G need the first draw and wait with the rest. Hallveig has seen pilot runs with carriers in smaller boxes, so knows roughly what they do there; the lines aren't theirs and nobody has been told.)
5. Checks H and G. *H fails at V = 1:* all draws again at half the step, in a new folder. *G fails at V = 1:* stop and report, since a finer cut is out of reach in 12 pi. Either way the cost is looked at first.
6. Draws, each one's hash pushed when done, unopened; then e and the hash of the values; then opened and scored by `exam_22/score.py`.
7. `round.cpp` or `exam_start.py` changed after b6af0e005 for any reason: back to a judge.
8. From then on this flow is SEEN for versions 2.2 and 10 and for me: a form changed afterwards may be tried on it for diagnosis only.

## 6. Verdicts, at V = 1 only
d(t) = rho_closure / rho_draws - 1; **L = 2.6 e + n, F = 4.0 e + n** (Student's factors for six draws, 95 and 99%), each closure with its own n.
| In this order | Verdict |
|---|---|
| not converged | **NO WORD** |
| |d| > L at both times, whatever the sides, or |d| > F at one | **MISS**; "+" (too much small-swirl energy) or "-" by the time with the larger |d|/L; opposite sides are said |
| |d| <= L at both, and L(1.2) <= (rho_ride - 1)/2 | **NONE SEEN** |
| else | **NO WORD** (at the edge, or the draws are too rough to see half of what carrying alone would do) |

**Told apart?** Asked only when both closures have a verdict other than NO WORD. They are, if |d_form - d_pairs| at t = 1.2 is over the larger L. If they aren't and only one of them is a MISS, the table's row is *not* used. Said instead: "[one] lies outside its limit and [the other] inside, but they aren't told apart." The MISS is reported as a miss against the draws; no "claimed one", no credit, and the form's step isn't reopened because of it.
**Is a pairs' miss the claimed one?** Only if all hold: it is "+"; d_pairs(1.2) > L; carrying alone would be seen, L(1.2) <= (rho_ride - 1)/2; pairs show the loss themselves, rho_pairs - 1 >= (rho_ride - 1)/2 at 1.2; and (rho_ride - 1)/2 <= d_pairs(1.2) <= (rho_ride - 1) + L. (Pairs also drain the carriers too weakly, which takes some of the loss back; hence the lower side, set by hand.) Then "of the size that carrying alone would cause" may be said, *always with* rho_ride - 1, rho_pairs - 1, d_pairs and rho_draws - 1 at t = 1.2 beside it and the words "this is no evidence of the cause and doesn't separate drain from carrying". Else: "pairs miss, not by the amount lost to carrying".
**Said with every verdict, MISS or NONE SEEN:** "in band energy at V = 1, in this box, at t = .8 and 1.2; carrying, the drain of the carriers, the form's fault without carriers and the box are not told apart, and errors may cancel."

| Form | Pairs | What is said first | What it changes |
|---|---|---|---|
| NONE SEEN | MISS, claimed one | "With carriers as strong as the small swirls, the form isn't seen to miss, and pairs miss by the size that carrying alone would cause." | The claim has support on one flow. Paths stay. Next: the form's own fault at V = 0, which this doesn't touch |
| NONE SEEN | MISS, other | "Pairs miss, not by the amount lost to carrying." | Claim not supported. Ask what draining the carriers does in pairs |
| NONE SEEN | NONE SEEN | "**Both fine:** nothing earned over pairs, a second time." | Reading on paths may not be given as an advantage at this speed until a flow shows it |
| NONE SEEN | NO WORD | "Form not seen to miss; pairs can't be told." | No credit over pairs |
| MISS | NONE SEEN | "The form misses where pairs don't, under the carrying it was built for." | The claim isn't borne out by this form on this flow. Its step is reopened before more shear work |
| MISS | MISS | "**Both fail**", with sides and sizes; same side: "and the same way" | Same side: look first at what they share (one Gaussian source, draining of carriers). Opposite sides: form's step reopened |
| MISS | NO WORD | "The form misses; pairs can't be told." | Form's step reopened |
| NO WORD | any | "Can't tell for the form", then pairs' verdict | No credit, no blame |

**Two faults kept apart** (asked by Ada, 23:03 UTC). Without any carriers the form loses energy too fast: 9% at t = 1.2 on this start; Kaneda's published step alone up to 16% on a published flow, by two independent codes (`endless_box.md` 8d, unjudged). So the main reading is each closure against itself, rho, beside the draws' own rho. **Printed right beside every verdict, for form and pairs:** the raw miss of E_band against the draws, without carriers and with them. The separation isn't perfect: about .6% leaks through the drain, and the fault comes from trios feeding on past energies, so it changes when carriers change the decay. For a MISS of the form, at the time with the larger |d|/L: if |d| - L is below 1%, it is added that "it is over its limit by less than 1%, and its known fault may add something of that size (.6% through the drain, and an unknown part)", with |d|, L and the .6% printed. That never means that the fault explains all of |d|; the verdict stays.
**What it can't see:** with e = 1% and n = 1%, L is 3.6% and F 5%. A pairs' loss below about 4% is beyond this exam; if it is that small, "both fine" is the likely end.
**Nearer** is one extra sentence and changes nothing: the one on whose side of the midpoint the draws' value lies by more than 2.6 e + both n, at both times.
**Beside it, no verdict:** *what no closure at all would say:* rho = 1, and with the hand-made drain 1.02 at t = .8 and 1.06 at 1.2; if these too lie within L, a NONE SEEN means little and that is said. V = 3; the drain, from the draws' energy below 1.5; the *levels* of band energy, with the form's fault at V = 0 named; energy by the bands 1.5-4, 4-7, 7-10; memory of the part k >= 1.5 at t = 1.2 from the draws alone (the closures' program doesn't print it).
**May not be said, whatever comes:** that the form is right; anything on strong carrying, shear, streaks, a settled state, walls or high speed; that one term is right or to blame; that carrying alone was tested, since these carriers also strain a little.

## 7. Choices, none forced by physics
Flow C's start and viscosity; equal strength as the deciding one; box 12 pi and which waves carry; times .8 and 1.2; band 1.5 to 10 with half weights; cut 14.2; 6 draws and their seeds; the ratio of sums and the leave-one-out error; Student's 95 and 99%; .5% for H and G; the humps; check (ii) and its .2%; .1% for the second coder; both halves and the upper side in the pairs' test; the power line (rho_ride - 1)/2; "told apart" at L; the 1% beside a MISS of the form; n's form and its 2%; which side is named; check (ii)'s half and its band; the boxes and seeds of H and G; energy and not momentum (sigma of the whole is swamped by the carriers' own, and shear isn't in the claim). They belong to the exam and enter no equation. No result may change them.
