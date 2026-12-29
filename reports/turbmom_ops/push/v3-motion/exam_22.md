# Exam for version 2.2: small swirls carried by large slow ones (Ealhswith, version 3, 29 December 2026)
**Status:** DRAFT, no draw of this flow exists. Written by somebody who didn't grow the form. Unjudged; nothing may run on it before the judge has cleared it.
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
*Disagreement, open:* Aslaug, comparing carrying with the smallest swirls' own rate, expects a visible loss only at V of about 3. Mine compares memories in the energy-holding sizes. Neither is a computation of the closure; the teeth test in section 5 settles it before anything is opened.
**(b) For being carriers at all.** Large swirls carry with V k_s but strain with V k_b, and hand energy down themselves. With k_b = .5 to .87 (the largest waves of the box of 4 pi) and t = 1.2, V k_b t is .9 at V = 1, 1.7 at 2 and 2.6 at 3. At 3 they have probably broken up by then and fed the small sizes; their energy is nine times that of the small swirls. **So "several times" may be out of reach in this box**, and an entry test decides (section 4). Keeping V = 3 as slow as V = 1 needs a box three times as long: 27 times the cost.

## 4. The flow and the runs
**No shear.** Decaying, viscosity .03, box of 4 pi, to t = 1.2. *Small swirls:* flow C's start, E ~ k⁴ exp(-2k²/9), 1 a component. *Carriers:* independent Gaussian, the 26 waves with |k| = .5, .707, .866, equal energy a wave, V² a component over all draws. Sum of the two at t = 0; nothing is held or forced afterwards.
**For each draw** (same small start, same carriers' phases): N none; B1, B2, B3 with carriers of V = 1, 2, 3; A1, A2, A3 *carriers alone*. The draws' maker sets grid and step by checks like flow C's (half the step, finer grid) at the strongest admitted V.
**Deciding quantity:** energy of the band k >= 1.5,

    rho(V,t) = < E_band, with carriers > / < E_band, without >       at t = .8 and 1.2

*Why:* it exists for draws, form and pairs alike; the same small start above and below takes out most scatter; it takes out the form's known fault at V = 0 to first order; exact = 1 in the limit of a uniform ride. The band holds 96% of the small swirls' starting energy and none of the carriers'.
**Entry test, on A-runs, before any closure's answer is asked for:** a level is *admitted* if carriers alone put at most 5% of < E_band, without > into the band at t = 1.2. Its number isn't secret: it says nothing about rho. V = 1 not admitted: the exam can't be held in this box; stop and tell Ada.
**Draws:** 12; no more after a look at rho. **Error e(V,t)** of the draws' rho: scatter by leaving out one draw at a time, plus grid, step, and the box: rho in the box of 2 pi can't be had for these carriers, so the box's effect is *not measured* and that is said beside every result.

**The closures** solve N, B and A in the endless box with the carriers as a smooth hump with the same V² and the same mean k² (.519). Two humps, a narrow and a broad one, each within .35 to 1.05; their difference counts as error. n = that difference + grid + step, fixed runs as in lines C2 of `push/kaneda-shear/lines.md`; n over 2% at a level: "not converged", NO WORD.
**Program check, no evidence:** a uniform ride of V = 1 and 3 put in by its exact factor. Form 1 within .2%; pairs above 1.

## 5. Order, so that nobody can choose
1. Judge clears this page. 2. Draws' maker runs the A-runs and says which V are admitted. 3. Runs N and B; publishes e and the hash of the values, no value. 4. Form's and pairs' rho and n are pushed. 5. **Teeth, before opening:** a level has teeth if |rho_pairs - rho_form| >= 2 L at t = 1.2, L = 2 e + n the larger of the two closures'. **The deciding level is the highest admitted one with teeth.** None: values stay closed, verdict "no teeth", next work as in the table. 6. Values opened, hash checked, scored by a script committed in step 4.

## 6. Verdicts
d(t) = rho_closure / rho_draws - 1 at the deciding level, L(t) = 2 e + n, F(t) = 3 e + n.
| In this order | Verdict |
|---|---|
| |d| > L at both times on the same side, or |d| > F at one | **MISS**, "+" (too much energy left: exchange too weak) or "-" |
| |d| <= L at both | **NONE SEEN** |
| else | **NO WORD** |

| Form | Pairs | What is said first | What it changes |
|---|---|---|---|
| NONE SEEN | MISS + | "Under real carriers of strength V pairs lose exchange and the form doesn't, in this quantity." | The claim is supported on one flow. Following paths stays; next, repair the form's own fault at V = 0, which this doesn't touch |
| NONE SEEN | MISS - | "Pairs miss, but not by lost memory." | Claim not supported. Look at what carriers' straining does in pairs |
| NONE SEEN | NONE SEEN | "**Both fine**: nothing earned over pairs, a second time." (Teeth make this rare.) | Paths have no visible advantage at this speed; they may not be given as a reason for the form until a flow shows it |
| NONE SEEN | NO WORD | "Form not seen to miss; pairs can't be told." | No credit over pairs |
| MISS | NONE SEEN | "The form misses where pairs don't, under the very carrying it was built for." | The claim is refuted for this form on this flow. Its step is reopened before any more shear work |
| MISS | MISS, same side | "**Both fail**, the same way", sizes given | The fault is in what they share: one Gaussian source, second order in the carriers' straining. Not a matter of paths |
| MISS | MISS, opposite sides | "Both fail, on opposite sides" | Claim half right at best: pairs' side as expected or not is said; form's step reopened |
| MISS | NO WORD | "The form misses; pairs can't be told." | Form's step reopened |
| NO WORD | any | "Can't tell for the form", and pairs' verdict | No credit, no blame |
| no teeth | | "This exam can't tell form from pairs." | A longer box, new plan and cost, Ada's decision |

**Nearer** is one extra sentence and changes nothing: the one on whose side of the midpoint the draws' value lies by more than 2 e + both n, at both times.
**Beside it, no verdict:** rho at the other admitted levels (a loss by carrying should grow with V; if it doesn't, that is said right after the first sentence); the *levels* of E_band against the draws, with the form's fault at V = 0 named; energy by size; memory on bare paths for the form.
**May not be said, whatever comes:** that the form is right; anything on shear, streaks, a settled state, walls or high speed; that one term is right or to blame; that "carrying" alone was tested, since real carriers strain too.

## 7. Choices, none forced by physics
Times .8 and 1.2; band edge 1.5; carriers' waves and equal energy a wave; levels 1, 2, 3; 5% for entry; 12 draws; 2 e and 3 e; teeth at 2 L; energy and not sigma (sigma of the whole flow is swamped by the carriers' own, and shear isn't in the claim). They belong to the exam and enter no equation. No result may change them.
