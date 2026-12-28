# What "being carried does no harm" can write, and where it stops (Ingrith, rival 1, 28 December 2026)
**JUDGED (Wiborgis, [report](../../judge/push_rivals_comparison.md), whose wordings bind): SOUND WITH LIMITS; form (2) is no candidate. The streak table has no log and may not be quoted; the ring's "wrong sign" holds with a made-up loss; the cost isn't a floor (about 16 to 200 core hours a round with products taken first, counted, not run).**
Read at f0565c91. **HINT: one hand, screen-grade, unjudged.** No number from an experiment or simulation enters an equation. Programs and logs beside this page.

## Findings
1. The identity writes the coupling to a **slow** carrier from pairs alone, without a dividing size. The error of the block it writes falls with the carrier's wave.
2. **It mends each swirl's answer, not the exchange.** Harmless exchange needs the same rule one coupling higher, at the cost of storing whole trios.
3. **It doesn't tell flow from twin.** The coupling is blind to ring signs, and for like-sized swirls symmetry says nothing.
4. Energy is kept trio by trio under one simple condition, whatever the dressing.
5. A slow gradient gives a true relation but no closed one: strain isn't a symmetry.

As it stands this is no candidate for the final equation. It leaves a test for any dressed coupling.

## 1. Identities
du = L u + N(u,u) + f. G: average answer. C: two-time average. Sig, N: memory and push in dG/dt = L G + int Sig G and in the law of C. H_d: the part of N in which swirl d *carries* the other (u_d.grad u).

**Ride V(t) along x, any time course.** Then Sig(t,s) and N(t,s) of wave k gain the factor exp(-i k int_s^t V). So the coupling with a carrier at zero wave, met at time tau, is

    answer type:   H_d [ delta delta + 1(s < tau < t) Sig_k(t,s) ]                                   (1)
    noise type:    H_d [1(tau < t) - 1(tau < s)] N_k(t,s)
    carrier as the swirl that is pushed:  no dressing                                               (published, see 7)

*Four legs:* the coupling of a trio to a ride is the same phase rule acting on the trio's own coupling.
**Check by hand.** One frozen Gaussian ride: (1) in the exact equation gives 1 = (z+nu) G - k²V² dG/dz, whose solution is exp(-nu t - k²V²t²/2), the exact answer. Bare pairs give a Bessel function.

**Gradient.** For any mean change, coupling = -d(G^-1)/dU. Exact, for every d, strain included. But the right side is how pairs *respond* to a changed mean, not a pair average. Solved inside a closure, it gives another coupling than the one put in (`push/between-nets/prior_art.md`). Exception: a turning frame, closed in 2-D only; in 3-D the Coriolis force is left over.

**Between walls.** Only speeds along the wall, uniform in height, *with the walls moving along*. A carrier obeying no slip is never uniform, so near the wall (1) is only an approximation.

## 2. The least coupling
*Assumed in words: a swirl of any size carries another's memory as a uniform wind does.*

    Gamma_k,p;d(t,s;tau) = (bare) + 1(s<tau<t) 1/2 [ H_d Sig_p(t,s) + Sig_k(t,s) H_d ]               (2)

and likewise for N. Each swirl of a trio takes its turn as carrier: when the slow one is carried instead, H vanishes with its wave, so no dividing size is needed. (2) goes into the exact equations with one bare coupling.

**Free, forced by nothing:** the order of H and Sig (middle, left, right); carrying only or the whole coupling; the split of a net's coupling into carriers up to one constant per trio; every term that vanishes with d. That last one is *all* of the like-sized coupling.

## 3. Demand by demand

| | (2) |
|---|---|
| **Energy, trio by trio** | **yes, proof.** Take all exchange from one three-time average T = D D D Gamma, with the *same* Gamma for the three legs, noise types included, and the bare coupling at the later time. At equal times each leg gets A·T with one T, and sum A = 0. Checked: 4e-16. *But* a bare coupling at the earlier time gives another Sig unless the matrices commute (by hand): one more free choice, avoided only by couplings from one functional |
| Uniform ride | answers: exact for a Gaussian ride. **Exchange: no** (section 5) |
| Slow carrier, finite size | its block right to first order in d/k; strain missing |
| First slope | exact; the drain of a slow swirl starts right, its bare coupling being whole |
| Weak exchange | each foursome dies at its own four losses, but the crossed term is wrong |
| Equal energies | held at the order tried, for carrying-only in all three orders. **Broken** without the noise types, and by the whole coupling in two of three orders |
| Slaved, unstirred swirls | leading order, by hand; not run |
| Covariance; linear motion, no slip | yes; L exact |
| Possible averages | **no proof** |

**Possible averages.** True for the uniform Gaussian ride, where (2) is exact. One frozen carrier with size 4's own couplings: no violation up to age 12, two carriers (`froz.py`); there (2) lies *farther* from the exact answers than pairs (rms .080 against .055, and .063 against .061). On a made-up row of three waves the answer grew to 1.7, at a step too coarse to count (`chain.log`; its "uniform ride" row is mislabelled, one standing wave isn't a ride). So: hope, with a warning.

## 4. Flow and twin
**By hand, early.** (2) holds a trio's own coupling once and pairs besides, so in the exchange each coupling is squared: flow and twin get the same rule. Fatal? For slow carriers not quite: a ride is harmless only because neighbouring trios have matching signs. The twin breaks that, so by using the identity one *assumes* the flow's signs. For like-sized swirls nothing plays that part. Exactness at weak exchange on all nets asks for a term with the ring's sign, so **no coupling linear in its own bare one, with pairs besides, can have it.**

**By program** (`ord4.py`: every fourth-order term exactly, C = e^{La}R, size 4). With equal energies the exact terms vanish (2e-11). The slow-carrier block against the exact one, streak of wave d added, waves 1 to 2:

| d | 1/4 | 1/8 | 1/16 |
|---|---|---|---|
| miss, all waves | .129 | .063 | .036 |
| miss, waves away from the net's edge | .082 | .035 | .017 |

*Like-sized, size 4,* same block: miss 1.3 to 3.6 times the exact block itself. Slope on it, for carriers of smaller, like and larger wave than their partner: +1.9, -.6, -.3 (added loss .5, explained below), +3.6, +.3, -.3 (1.5). Symmetry has nothing left there.

*The crossed term,* on the flows' own averages from fresh draws, middle order. A loss of .5 or 1.5 per swirl was added to L, since bare lines live far too long; it is a made-up knob, so both are shown:

| (2) against the exact ring term | S .5 | S 1.5 | U .5 | U 1.5 |
|---|---|---|---|---|
| energy: size, correlation | 1.75, +.50 | 1.85, +.23 | 1.73, +.48 | 1.84, +.20 |
| stress: size, correlation | 2.9, **-.26** | 7.6, **-.35** | 2.8, **-.29** | 7.4, **-.37** |

All six forms of (2) (three orders, carrying or whole) are in `t3.log`, `t5.log`; on these averages none follows the ring's stress (correlations -.08 to -.38).

**A trap.** (2)'s stress correlates +.74 to +.90 with the drawn gap between flow and twins. That isn't evidence: (2) is mostly a flat cut of the whole transfer (correlation -.94 to -.99 with it), the same for flow and twin. With the transfer taken out .36 to .50 is left, no better than the ring term's own .45 to .50. A cut lowers the pairs' excess for the wrong reason.

## 5. The ride
Uniform Gaussian ride of the run's strength (V = 1.38 in S, 1.25 in U), first exchange, share kept:

| | exact | (2) | pairs |
|---|---|---|---|
| S, loss .5: energy, stress | 1, 1 | .49, .67 | .48, .65 |
| S, loss 1.5 | 1, 1 | .81, .85 | .81, .85 |
| U, loss .5 | 1, 1 | .53, .70 | .52, .69 |

Right answers, wrong exchange: each leg is averaged alone. For T to be harmless, T's own law needs the four-leg rule of section 1; then the ride drops out exactly, for a Gaussian ride (by hand). With finite carriers that is Walrada's W1: nothing new, and it stores trios.

**No short cut through a trio's own legs.** A ride white in time and a sea of fine fast swirls can give the same G and C = G R to all three legs, exp(-kappa k² a). In the first the trio lives on, in the second it dies. So a rule using only a trio's own G and C can't be right in both. It must look at the carriers, with a weight going from 1 to 0 as d/k grows; symmetry fixes only the 1.

**The missing statement in words:** *what a swirl of like size does to a memory it meets.* "It carries it like a wind" is (2), and on size 4 that is wrong. Symmetry supports no other sentence I know.

## 6. Cost at Re_tau 180 (counts)
Per trio: 60³/6 ages x (64 heights)³ x about 240 (components, types) = 2e12 operations. With 2e6 trios 4.5e18, or **1e5 core hours a round** at 1e10 a second. Waves spaced evenly in logarithm, about 1e5 trios: **6e3.** The line is 30 for a whole solve. The four-leg rule stores what W stores, 4e13 numbers.

## 7. Known elsewhere
*Read by a web tool's summary:* identities at zero wave, [Canet, Delamotte, Wschebor](https://arxiv.org/abs/1411.7778); large-wave closure, its leading term vanishing at equal times, [Tarpin, Canet, Wschebor](https://arxiv.org/abs/1707.06809); turning frame, 2-D only, [Tarpin and co-workers](https://arxiv.org/abs/1809.00909). *Search summary only:* only the zero wave is constrained, [0902.1611](https://arxiv.org/abs/0902.1611); [review](https://arxiv.org/abs/2205.01427); Ball-Chiu for gluons, [1903.01184](https://arxiv.org/abs/1903.01184). Three searches found no Ball-Chiu coupling for a fluid: thin, no novelty claimed. *Ours:* `push/riding-pairs` 7; T1 to T3; three-swirl answer 6 (its ride fails at V^4 because the four-leg part is dropped: my reading).

## 8. What would kill it
- *(1):* an exact block that doesn't approach it as d falls.
- *(2):* dead for the flow-twin half by section 4, in my reading; a judge decides.
- *Core* ("symmetry fixes the slow part of the coupling"): a uniform ride that changes an exact exchange.
- **PARKED:** the derivative with respect to the mean, solved as a linear problem for the slowest carriers only. Missing: where "slowest" ends, and its cost.

## 9. Not checked, and slips
- No loop closed, no wall run, no second hand. The largest gap.
- The fourth-order program was checked against draws only roughly: at an added loss of 1.5 and weak stirring, stress correlation .99, slope .66 with higher orders present; energy lost in noise; twin run stopped.
- **The rivals' brief reached me midway.** Before it I had computed the streak table (larger boxes), the block at size 10 (couplings only) and the damped size 4 net just named. After it I computed on size 4 only, but for one rerun of the made-up rows. I don't know the exam flow; the streak boxes have a slow wave too, so the judge should know.
- `t4`, `t6` and size 10 have typed-over output (`t4_t6_printed.txt`), no log. Waves with equal decay were split by 1e-4 (moves results .2%).
- Nothing refused, no closed file opened, repository unchanged.

---
## Lab book entry
### Can the rule "carried does no harm" write the coupling? (Ingrith, 28 December 2026)
**Question.** Does the symmetry of a moving frame give the dressed three-swirl coupling from pairs alone, and does that mend the ride and tell flow from twin?
**Reasoning.** A ride multiplies a memory by a phase, so the coupling to a slow carrier is H_d Sig between the memory's two ends. In the exact equation for one frozen ride:

    1 = (z+nu) G - k²V² dG/dz     ->     G = exp(-nu t - k²V²t²/2)

Exchange is a product of three legs: exact share 1, by single legs exp(-(k²+p²+q²)V²a²/2).
**Outcome.** Slow carriers: the block is right to .13, .06, .04 at d = 1/4, 1/8, 1/16. Exchange under a ride: no gain over pairs. Like-sized: no information; the ring's stress is missed with the wrong sign.
**Label.** HINT, one hand, unjudged.
**What broke.** "Being carried harmlessly fixes the three-swirl coupling." It fixes the zero-wave edge of it, and the exchange needs the rule one coupling higher.
**What it taught.** (1) Harmless n-swirl averages need the identity for n+1 legs. (2) One T for three legs keeps energy, whatever the dressing. (3) Leaving out the noise types breaks equal energies. (4) A sign-blind cut can look like the flow-twin gap: take out the overall transfer before believing a correlation. (5) Strain isn't a symmetry; its identity asks how pairs respond to the mean.
**Files.** `ord4.py`, `t1` to `t6`, `froz.py`, `gap.py`, `gap2.py`, `ride.py`, `chain.py`, logs.
