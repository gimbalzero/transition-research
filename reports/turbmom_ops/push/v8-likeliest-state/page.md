# Version 8: the likeliest state under the exact laws (Eydis)
**Status, 29 December 2026.** *Question now:* can the likeliest state do real work without an answer that hangs on what we measure disorder against? *Judged:* nothing yet; two judges at work (the test, the hand results). *Failed:* steady laws up to degree six on three variables, by the line written before ([report](report.md), screen). *Next:* the judges' findings; then histories instead of states ([planes.md](planes.md), hint). No equation is proposed.

## 1. In five lines
1. "Likeliest" needs three things: entropy *of what*, measured *against what* (the reference), under *which conditions*.
2. With a finite list of steady laws as conditions, the reference seems to decide the answer: plain disorder floods the smallest swirls, thermal rest gives quiet flow. In a three-variable test this still holds with all laws up to degree six (screen, unjudged).
3. With all laws, the reference no longer matters, but then only the exact motion is left and the principle does no work.
4. One principle has nothing chosen: entropy of *whole histories*, against how fast neighbouring histories spread apart. It gives the exact flow's own averages where its theorems hold. It isn't a short equation, and a stable laminar flow scores just as well.
5. So the first question reads: is there anything between "idle" and "decided by our choice"? One candidate, a hint only: conditions that are whole joint laws of neighbouring layers' histories instead of lists of averages ([planes.md](planes.md)).

## 2. The record
| Known | Label | Source |
|---|---|---|
| Only energies given: Gaussian, nothing handed on | textbook | `ideas/scout_2026-12-13_maths_search.md` |
| One-time laws up to degree three limit pairs only by the mean balance and the total energy balance; rare strong events supply the rest at vanishing cost | JUDGED, finite nets | `judge/push_exact_laws_pairs_derivation.md` |
| Plain disorder with those laws: half the laminar slope at high speed. Thermal rest as reference: laminar flow | JUDGED | same |
| Laws of degree four, laws at two times, bounded strength: *left open* | JUDGED | same |
| Nine waves, averages up to six: lists with almost no swirls are still allowed | JUDGED, screen | `push/what-is-possible/page.md` |
| A push that depends only on the shared swirl's present strength overfeeds a swirl by the number of its pushers | hand, unjudged | `push/edge-of-the-possible/page.md` |

**Papers, read as files** (full texts unless said):
- [Turkington 2012](https://arxiv.org/abs/1207.2692), sections 1 to 3: least misfit of a path of trial densities to the exact law of chances. "The weights assigned by W to the unresolved subspace constitute the adjustable parameters in the closure theory." Every density relaxes to an equilibrium; there is no driving.
- [Kleeman & Turkington](https://arxiv.org/abs/1206.6545), in part: the weights "must be tuned empirically"; one number, gamma, fitted to simulations.
- [Thalabard & Turkington 2015](https://arxiv.org/abs/1509.09156), in part: one shell relaxing to equilibrium, no driving. [2016](https://arxiv.org/abs/1610.05085), in part: near equilibrium.
- [Verkley & Severijns 2014](https://doi.org/10.1140/epjb/e2013-40681-2), in part: greatest plain entropy with <dE/dt> = 0 and <d²E/dt²> = 0 in a driven, damped model of Lorenz, after Burgers. Without a measured energy it is "acceptable" at moderate forcing and too energetic (25.0 against 12.92 at F = 10, first law only). All its states are Gaussian.
- [Kraichnan & Chen 1989](https://digital.library.unt.edu/ark:/67531/metadc1184741/) (scan, rough text): follow a few swirls, let the many alike ones be a random push tied by symmetry. "Converging approximations are expected as more such constraints are systematically imposed"; the pair closure follows "with a particular choice of constraints". Which constraints: chosen.
- Entropy of histories: [Young's survey](https://cims.nyu.edu/~lsy/papers/SRBsurvey.pdf), search summary only.
- *Not read:* Edwards & McComb 1969; Junk; Eyink's action.

## 3. The candidates, every choice listed
| | Entropy of | Against | Conditions | Hands energy on? | Left to choice |
|---|---|---|---|---|---|
| **S1** likeliest state | the state now | plain volume | steady laws up to degree n | if laws demand it | reference, n |
| **S2** same | the state now | thermal rest | same | prefers quiet flow | n; the reference has a physical reason |
| **S3** all laws | the state now | any with finite distance | n -> infinity | exactly | nothing, but idle |
| **P1** likeliest history | histories | linear motion + molecular agitation | exact laws at several times | not with pair laws (4.3) | reference, list |
| **P2** histories, exact reference | histories | exact motion + agitation | none | exactly | nothing, but idle |
| **P3** histories against spreading | rate of new history | growth of small volumes | motion exact and steady | exactly, where the theorems hold | nothing; ties with stable laminar flow |
| **T1** least misfit | - | - | trial family | yes, relaxing only | weight, family, equilibrium |
| **T2** least misfit, weight from molecular agitation | histories | exact motion + agitation | Gaussian trial histories | no (4.4) | family |
| **T3** least information lost along a path | histories | exact motion + agitation | trial family | half the exact loss (4.8) | family |
| **M** most entropy made | - | - | mean balance | - | a hypothesis, not derived |
| **K** few followed, likeliest push from the rest | the push | plain | symmetry between alike swirls | yes | which symmetries, how many followed |

## 4. By hand (HINTS)
**4.1 A ladder of laws forgets its reference, and says how far it has come.** Let C_n be the states that obey the laws up to degree n, p* the true one, r the reference, D(p|r) the information p adds to r, and suppose D(p*|r) is finite and the least p_n in C_n exists. C_n is convex and holds p*, so (Csiszar)

    D(p*|p_n) <= D(p*|r) - D(p_n|r),     D(p_n|r) never falls with n

If all laws together admit only p*, p_n goes to p* whatever r. *So the reference is a numerical starting point, not physics, and only the limit has meaning.* At finite n the answer owes something to r, and how much is the question of the test. It is a road to the exact averages, not a closure. *Weak:* existence of p_n (rare far events) and "polynomial laws determine p*" are assumed.

**4.2 Plain disorder depends on how many swirls we count.** Stirred box, supply P, losses nu_i, only the energy law binding: greatest sum of ln R_i/2 with sum nu_i R_i = P gives **nu_i R_i = P/N**. Every swirl burns the same share, so each given swirl starves as N grows. The number of swirls is ours, not the fluid's. With thermal rest instead the price is about R_i/(2 theta) a swirl, theta tiny: least energy wins, that is quiet flow wherever the laws allow it.

**4.3 Pair laws at any number of times don't help.** Take a Gaussian history with linear motion about its own mean, molecular agitation, and all three-swirl averages zero. Where laminar flow is linearly stable it exists, lies near thermal rest, and obeys the mean law and every pair law <u(t')(du/dt - Lu - B(u,u))(t)> = 0, t' <= t, since <u B(u,u)> = 0. Its cost against thermal rest is tiny; living turbulence costs about E/theta. So P1 with pair laws answers "quiet". This is the two-time case the judge left open, for pairs only.

**4.4 Least misfit always finds rest first.** Laminar flow has no misfit at all. Any least-misfit principle whose family holds it picks it, unless something else is imposed (a start, a flux, a weight). With the weight that molecular agitation forces, 1/(nu_k theta), and Gaussian trial histories, the cubic cross terms vanish, and what remains is |A u - L u|² + |B(u,u)|²: B isn't expressed at all and only costs, so activity is punished.

**4.5 Turkington's weight is a memory time in disguise.** A swirl turned by a disturber of strength c that forgets at rate n >> c loses at rate c²/n, exactly. Least misfit with weight W gives v = W c. So W = c/n: not 1, and not one number. Weight one misses by any factor. Following the disturber too moves the same gap one rung up.

**4.6 The forced one.** For an invariant measure m, h(m) <= sum of its positive growth rates (Ruelle), with equality for the measure typical starts settle on (theorems for hyperbolic systems and some others; not known for fluids). Read as a likelihood: a history is as likely as the volume of starts that stay with it. Entropy, reference and conditions are all given by the motion, and energy flows as in the flow. *Against it:* (a) unstable laminar flow loses, but stable laminar flow has 0 = 0 and ties; which one lasts isn't answered; (b) its sums run over exact histories, so as it stands it costs what following the motion costs, and that is version 3's ground.

**4.7 Tyra's find (version 6, `push/v6-one-particle/page.md` section 5) and this page.** Without random stirring a state reset to greatest disorder at every instant loses disorder at the fixed rate sum of nu k², so such a closure has no settled smooth state. *It doesn't hit the test here:* S1 asks for a density under steady laws and never follows a closed rate, and agitation is present. With agitation the same law reads, for any settled density p,

    sum_i nu_i theta <(d ln p/du_i)²> = sum_i nu_i        (from <L ln p> = 0)

A Gaussian with each energy R_i > theta gives sum nu_i theta/R_i < sum nu_i: *no uncorrelated Gaussian of living swirls can be settled.* The true density must be far thinner than thermal in some directions. *What I take from it:* this is the one law a list of averages can't hold, since it contains p itself. As an extra condition it seems to cost nothing (fine ripples of tiny height supply it; by hand, not shown), so it rules states out but picks none.

**4.8 The weight that agitation forces, worked out: out by a factor of two** (HINT, after the judges' commit, not with them). The information by which a trial path of densities p(t) departs from the exact motion with agitation is, at least,

    I = 1/4 ∫ dt || dp/dt - L^+ p ||²,     norm: inverse of -div(p D grad)

so a misfit that agitation wipes out at rate n is priced 1/n, not at a weight W. *Nothing is chosen but the family.* Test: a swirl with own loss nu, turned at strength c by a disturber that forgets at rate n >> c, nu. Family: the swirl's average l only. Then I = 1/4 ∫ [(l' + nu l)²/nu + c² l²/n] dt, whose least path decays at

    sqrt(nu² + nu c²/n) = nu + c²/(2n) - ...     exact: nu + c²/n

Half the exact extra loss at weak exchange, and far too little at strong. With the swirl's own *full* loss as its price the answer is exact (g² = g c²/n), but that is a guess put in, and it is the pair closure again. *What broke:* "a forced weight mends least misfit". A family that also follows the pair (swirl x disturber) is exact here; that is a ladder of families, with its own error measured by I, and I grows like 1/theta for walls, so it says nothing there.

## 5. The pattern
The strength of swirl on swirl must sit in the conditions or in the reference. In finitely many conditions: the reference fills the gap. In the reference: we have the exact motion, or somebody else's closure as reference. *Not a proof.* What would break it: a finite list of laws after which two honest references agree. That can be tested on three variables, cheaply.

## 6. Choices made so far
Which candidates to list (from the brief, the papers and my own field; others may exist). "Forced" is used only for P2, P3 and the thermal weight.

## 7. Lab book entries
### Does a finite list of steady laws forget its reference? (Eydis, 29 December 2026)
**Question.** If turbulence is "as disordered as its exact laws allow", does it matter against what disorder is measured?
**Reasoning.** Least D(p|r) under <L phi> = 0, deg phi <= n. By Csiszar's inequality D(p*|p_n) <= D(p*|r) - D(p_n|r): r is forgotten as n grows, if all laws fix p* and the least states exist.
**Outcome.** Lorenz's three variables, no stirring, theta 4, n = 6: plain disorder hands over 58.1, thermal rest 19.0 (and has no true state: rare far events), draws 65.2. Stirred trio: 1.56 (no state) and .13, draws .53. By the line written before: REFERENCE DECIDES.
**Label.** SCREEN, one hand, unjudged (`push/v8-likeliest-state/report.md`).
**What broke.** "Laws of degree four and up bound the strength, so the answer settles." In principle; not by degree six, on three variables.
**What it taught.** (1) A finite list of averages leaves the answer to the reference; the full list leaves the principle idle. (2) Plain disorder's 11% in one system is luck: it is three times too high in the other. (3) To lose the reference, conditions must be whole joint laws, not lists.
