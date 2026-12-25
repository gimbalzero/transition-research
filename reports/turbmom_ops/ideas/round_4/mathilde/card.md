INVENTOR REPORT  blocker=what fixes the number  commit=e2544b9b (wt_launch)

# What stays the same, and what sets the size: Mathilde's card (2026-12-25, paper only, unjudged)

First core, noted before reading (`first_core.txt`): larger wall eddies act on smaller ones only as a change of frame and of local friction speed. It is now candidate 2.
Algebra: `check.py`, `check.log`, 1 second, random fields. No flow was solved or stepped; no box, weak-shear or slope number of any form was computed.

**Answer in three lines**
1. **A proof under stated conditions:** symmetry, energy, helicity, momentum, no slip, the laminar limit and exact answers to shear and rotation can't fix the log slope. I write down a family of motions that keeps them and has slope constant kappa/c, for any c. (It gives up one other demand, whole carrying by slow long swirls; form 1B keeps that one too, but only without walls.)
2. **What does single out the real equations** is the rule that fluid particles can be renamed without changing anything (Kelvin's circulation theorem). In the three-wave couplings it is one exact identity, with no free number. Averages built from *squared* couplings can't see it.
3. **I have no complete closed steady equation.** The best steady two-variable equation I found is exact but lacks three relations (candidate 3). I say what they are and fill in nothing.

## Candidate 1 (best): the number sits in the renaming rule, not in the other laws
**Core.** Swirls act on each other as parts of one moving fluid. That one flow carries everything together ties the strength of different exchanges to each other, and this tie sets how much momentum turbulence carries.

### Form 1A: a family that keeps the laws and moves the slope (with walls)
Split u = U + u', U the average over the wall-parallel plane. Take the exact equations, but multiply the action of fluctuation on fluctuation by a fixed c in the fluctuation equation only:

    dU/dt   = G + nu U'' - d<u'v'>/dy                                                          (exact, untouched)
    du'/dt  = -(U.grad)u' - (u'.grad)U - 2 Omega x u' - grad p' + nu lap u' - c [ (u'.grad)u' - <(u'.grad)u'> ],   div u' = 0,  u' = 0 on walls

| Kept for every c | Why |
|---|---|
| momentum balance, straight total stress | mean equation untouched |
| energy | u' on u' does no net work for any c; mean and u' exchange as in the real equations |
| uniform carrying along the walls, scaling, mirror images, turning | uniform speed belongs to U; c is a pure number |
| no slip, no divergence, stress falling as y³ at least | conditions on u' unchanged |
| laminar flow, its linear stability, exact answer to shear and rotation | these involve U and u' only |
| possible averages; streaks can't feed themselves | they are averages of real fields; u still gives nothing back to rolls |

**Exact rescaling.** Put w = c u'. Then w obeys the *real* fluctuation equation in the same U. The mean equation becomes  -<w_x w_y> + c² nu U' = c² (total stress).
In the log layer nu U' is negligible, so U is the profile of a real flow with friction speed c u_tau:  U' = c u_tau/(kappa y). Hence

    kappa(c) = kappa / c ,   and without walls  Ko(c) = Ko c^(-2/3) ,   while -uv/k at given S k/eps is unchanged up to the rescaling k -> k/c².

*Assumed only here:* the real log slope doesn't depend on the viscous layer below.
**So:** a derivation that uses only the laws in the table gives one answer for all c. It is wrong for all c but one, or it has used something else. Being right at c = 1 is then luck.

**The objection:** in 1A long swirls carry small ones c times too fast. That is the one demand of the marks (1.3, slow large swirl) I see it break. Form 1B mends it.

### Form 1B: weights by triad shape (no walls)
Multiply each three-wave exchange by W(k,p,q), symmetric in the three waves, a pure function of the triangle's shape, going to 1 when the triangle is very oblong.
- Energy and helicity hold triad by triad (log 1: 1e-11 and 1e-17). Turning, scaling and uniform shear are untouched.
- A long swirl's false effect falls 92 times between 30 and 300 times longer (log 4; ten asked). So line 1.3 passes as well.
- From a Gaussian start the first energy transfer is each triad's true share times W². That is exact, so the motions differ. *Not shown:* the size of the change in the settled constant.
- **Published support:** Sahoo, Alexakis & Biferale 2017 weighted triads by helicity, with the same invariants and symmetries, and the cascade *reversed*. This box half of the argument is theirs in substance. The restricted model is a relative (weight 0 on some triads, but a special direction); its published slope constant is 0.71 to 0.77.

### Form 1C: what the family breaks
In waves of definite spin (Waleffe) the exact equations read  du_a/dt = sum f_abc u_b m_c u_c,  with m the signed wave number and f_abc = ∫ phi_a . (phi_b x phi_c).
- *Energy and helicity need only* that f changes sign when two labels are swapped.
- *Renaming particles* needs one thing more. For every four waves a, b, c, d (Jacobi):

      sum over m of  m_m [ f_abm f_mcd + f_bcm f_mad + f_cam f_mbd ] = 0

  In words: a fourth swirl meeting a group of three can be let in by three doors, and the three contributions cancel exactly.
- Log 1: exact equations 1e-10, weighted family 0.17. So the identity tells them apart where energy and helicity can't.
- *Known theorem (Arnold 1966, from memory):* renaming symmetry plus kinetic energy gives the ideal fluid equations. The leftover common factor c is fixed by uniform carrying. **Not proved here:** that no shape weight other than 1 satisfies the identity. I tried one weight.

### What averages of pairs lose, by hand
Eight unknowns with the couplings of su(3) and unequal inertias. Change the *sign* of one coupling. Pair averages, every squared coupling, energy: all the same.
| | renaming miss | energy miss | 2nd derivative of <u1²> | 4th |
|---|---|---|---|---|
| true | 2e-16 | 6e-17 | -0.8437 | **10.332** |
| sign 1 / sign 4 changed | 1.3 / 1.3 | 3e-16 / 1e-16 | -0.8437 | **10.565 / 10.962** |
| 256 sign choices (first sign fixed) | - | - | same | 7.24 to 11.19, mean **9.250** |

The mean over signs is the answer of a theory of strangers (only squares survive). The rest comes from **rings**: products of couplings that close around four waves.
And the renaming rule gives rings their size with nothing free. With all inertias equal, a ring of three couplings is exactly **3/2** of the single coupling in size, half of the sum of squares, 3 (log 5). With one sign changed the ratio is no longer one number (-1.5 to 0.5).
This is the only place I found where a symmetry fixes a *number*.

### The impossibility, with its conditions
*A steady equation for averages can't be shown to give the right slope if (i) it is derived from only the laws of the table, or (ii) the couplings between fluctuations enter it only as squares.* (i): form 1A. (ii): a right answer for the true signs is the same answer for every sign choice, and those are different motions.
**Not excluded:** few variables as such; an equation that carries rings; one that uses an exact local fact beyond the table. In (ii), that the *settled* answers differ is shown for the 4th derivative only.

### What an inventor can do with it: two free tests for any form, no solve needed
1. **Weight test.** Multiply the fluctuation couplings by c. The form must give kappa/c and Ko c^(-2/3). Any other power means a size has entered by hand.
2. **Sign test.** Change signs of couplings, triad by triad, keeping energy. If no term of the form changes, it can't know the renaming rule. Forms 5 to 8 and 1c have squares only, as I read them; the trio form's shared terms (M T M^H) do feel signs, so that is the smallest known step beyond.

**Surprising predictions.** (a) Exact: a simulation with fluctuation couplings times 1.2 has a clean log law, right stress line and energy budget, and slope constant kappa/1.2. (b) Let kappa's sensitivity to the weight of each triad shape be s = d ln kappa/d ln W. Summed over all shapes, s is exactly **-1** (Ko: -2/3).
(c) A simulation with shape-dependent signs keeps every law and changes the slope, though all squares-only theories say it can't.
**Kills the forms:** 1A, an error in the rescaling; 1B, a published settled constant that doesn't move with W. **Kills the core:** a derivation of the slope from the table's laws alone, that gives kappa/c for the family.
**Weakest point:** it is a no-go plus two tests, not an equation. And 1A with walls breaks slow carrying by a factor c; the version that keeps it (1B) has no wall form and its changed constant is not computed.

**Count.** Exact steps: rescaling, energy, momentum, identity. Assumptions: 1 (log slope free of the viscous layer). Choices: 0 (W is an example). Missing numbers: 0, because it predicts no slope. Cost: none; the two tests are algebra.

## Candidate 2: larger eddies are only a local change of friction speed
**Core.** For an eddy at height y, everything much larger is a change of frame and of the friction speed it feels. The scaling symmetry then holds place by place.
Let q(y) be the friction speed from the wall stress averaged over a tile of side y, taken positive.
- **Exact:** <q²> = u_tau² at every y. Four tiles of side y make one of side 2y, and a root of an average is at least the average of roots. So **<q> never falls with height.**
- **Form 2A (steps in height):** q(y) = W q(2y), W independent of q(2y), one law for W at all heights (hidden scaling, Mailybaev). Flux of momentum forces <W²> = 1. Then <q^p> goes as y^zeta(p), zeta(0) = zeta(2) = 0, concave, so zeta(1) >= 0.
- **Form 2B (steady equation for the density P(ln q, ln y)), small steps:**  dP/ds = mu [ dP/d ln q + (1/2) d²P/d(ln q)² ],  s = -ln y. This drift is the only one that keeps <q²>. One free number, mu.
- **Mean flow for both:** dU/dy = <q>/(kappa_0 y).
- **What it says:** if mu > 0 there is no exact log law. The local slope constant kappa_0 u_tau/<q> falls with height inside the layer, and at fixed wall units rises slowly with speed. If W has no scatter at large ratio, the log law returns.
- **What it carries beyond pairs:** the whole distribution of friction speed; pairs know only <q²>, which is fixed anyway.
- **Missing:** kappa_0 and mu (2A: the law of W, a function), plus the near-wall profile. Candidate 1 says no law in the table will supply them. **PARKED** on that.
- *Demands:* carrying, scaling, momentum hold. Energy isn't addressed. No meaning in a jet or a box without walls, so it can't serve every flow alone (R10). Reversed wall stress breaks the root. Cost: seconds.
- **Weakest point:** published tests of the quasi-steady idea dispute how far above the wall it holds. **Kills it:** the mean shear at y, sorted by q(y) in existing simulation data, is not proportional to q.

## Candidate 3: stirring can't change how much fluid has which momentum
**Core.** In a channel turning about the span, M = u - 2 Omega y changes along a path only through drive, viscosity and the streamwise pressure pull. Stirring only moves it. So each *level* of momentum has its own budget, with no stirring in it.
**Form 3A, exact law for every level m** (steady; per wall area; for m above both wall values). F = depth of fluid with M > m, Chi = nu |grad M|² per unit of M, summed over height:

    G F(m) - ∫ over {M > m} of dp'/dx  =  Chi(m)

*Proof:* integrate the M equation over the fluid with M > m. The carrying term vanishes as nothing crosses a surface that moves with its own M except by viscosity. Laminar check: 2 G Y on both sides, Y the half-depth of that fluid.
Integrated over m it is the ordinary energy law of u, pressure exchange included. So it is one energy law *per speed*.
**Form 3B, steady equation in height and momentum** (P(y,m) density, V mean wall-normal speed at given m, Pi the pull -dp'/dx at given m, chi the loss at given m):

    d(V P)/dy = nu d²P/dy² - d[ (G + Pi) P ]/dm - d²( chi P )/dm² ,     U(y) = ∫ m P dm + 2 Omega y ,     -<uv> = -∫ m V P dm
    walls: P is a spike at the wall value of M, V P = 0.     Solvability over y at each m is 3A.

- **Unknowns 4** (P, V, Pi, chi), each of two variables. **Equations 1.** Given P, Pi and chi, it returns V. **Missing: three relations** (Pi, chi, and what drives V). That is the closure problem, only moved. No number is filled in.
- **What it carries beyond pairs:** same mean, same variance, other share of fast fluid: 0.115 against 0 above 1.2 deviations for a bell curve and a two-valued field (log 6). Those need different losses by 3A, and pairs can't tell.
- **Equivalence of flows:** rotation is a shift of the label only. Couette flow: with no x-variation, Chi(m) is the same at all speeds between the walls, equal to the wall stress. Curved channel: angular momentum r u takes the place of M, with extra viscous terms I did not work out. Jet: G = 0 and the growing width enters; not done. Box: no special direction, no answer.
- **A consequence:** motion that doesn't vary along the stream (Pi = 0) can't hold any fluid moving backwards in a steady channel without rotation: for m < 0 the drive only takes from it, and Chi can't be negative. Backflow is the work of streamwise pressure alone.
- *Demands:* exact, so energy of u, momentum, no slip, laminar limit hold. y³ and possible averages depend on the missing relations.
- **Cost if closed:** 100 heights by 60 levels, 6000 unknowns, banded solve about 1e8 operations, 50 rounds: seconds at 180. Heights assumed to grow no faster than the root of the speed: p about 0.5, allowed 13 core hours.
- **Kills the core:** nothing can kill 3A. As a route it dies if Pi at given m can't be tied to P without a new number. **Weakest point:** all the difficulty sits in Pi and V, the same place as in every closure here.
- *Kin:* Winters & D'Asaro 1996 (flux across scalar surfaces), Nakamura's area coordinate, distribution equations of Lundgren and Pope. Our idea 1 of the ten (mixing of circulation, dead) assumed a mixing law; 3A assumes none.

## Reductio and failed tries
1. **A fourth swirl acts on all three members together, so carrying cancels** (log 3: effect falls 100 times against 1.0 for strangers). I found it, then found it here already: `judge/version2_shared_stirring_derivation.md`, the trio form (emptied-wave mark failed). Not claimed.
2. **Rings closed by "all members alike"** (3/2 used in a fluid): in a fluid the wave numbers weight the identity, so 3/2 holds only for equal inertias. PARKED: needs the ring sum with real wave numbers.
3. **Mean velocity = drive times mean time since a fluid line last touched the wall.** Exact without x-variation; otherwise pressure pulls broken lines. Needs an exchange rate between heights, which is missing.
4. **Swapping two fluid lines releases 2 Omega (y2-y1)(M1-M2):** zero in plane shear without rotation. So energy of swaps can't feed the exchange there; the rest must come from x-variation.
5. **Statistical scaling symmetries** (Oberlack & Rosteck): not used. They scale averages without scaling any flow, and Frewer et al. argue no real flow has them. Even accepted, they leave the slope free, as candidate 1 says any of them must.

## Our earlier work in other words
Searched in reports: Mailybaev, hidden symmetry, multiplier, quasi-steady, relabel, Jacobi, commutator, circulation, Kelvin, absolute momentum, level surface, shared push, vertex, ring. Hits: shared stirring and trio form (above); idea 1 of the ten; Severin (c)1, *every listed law is met by N = 0 and by any multiple of N*.
**Form 1A is the living version of that remark:** it keeps the turbulence, adds walls, and gives the exact price, kappa/c. No hit for the renaming identity as a test, for hidden scaling at a wall, or for 3A.

## Disagreement with the brief
Few variables aren't the obstacle. The missing piece is ring information. A steady equation that carries it has at least a trio's shape as unknown (three sizes besides height), unless the renaming identity sums the rings first. That sum, with real wave numbers, is the next step I would take on paper.

## Papers (search summaries and memory only; none read in full)
[Sahoo, Alexakis & Biferale 2017](https://arxiv.org/abs/1701.07699); [Mailybaev & Thalabard, hidden scaling](https://arxiv.org/abs/2105.09403); [Mailybaev, shell model](https://arxiv.org/abs/2005.00156); [Frewer, Khujadze & Foysi](https://arxiv.org/abs/1412.3061), [log law](https://arxiv.org/abs/1412.3069);
[Winters & D'Asaro 1996](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/diascalar-flux-and-the-rate-of-fluid-mixing/56C6519F711ACAED7FEEAAF9B97BC8ED); [Zhang & Chernyshenko, quasi-steady theory](https://spiral.imperial.ac.uk/entities/publication/e18b5c46-ba05-483b-a9ca-16329042f279); [Kraichnan review](https://arxiv.org/abs/1011.2383).
From memory: Arnold 1966, Waleffe 1992, Lundgren 1967, Nakamura 1996. The search found nobody tying the renaming identity to closures; that is one search, not a novelty claim.
