# Version 6: one fluid particle and its chances (Tyra)
**Status, 29 December 2026.** *Question now:* is "the rest of the fluid is no more organised than the followed places force it to be" any good (section 5)? *Judged:* nothing yet; sections 1 to 6 are at the judge, all `HINT`. *Failed:* demands alone. The brief's stop line is met for them (section 3): something stays free, and more particles don't remove it. *Next:* act on the verdict; then the plan for a small test ([plan_strangers.md](plan_strangers.md)) to a gate; read Lundgren 1972. The candidate as written is far too dear for a channel. No flow solved, no benchmark row, score or measured number used.

## 1. The exact equation
f(v; x, t) = the chance that the fluid at x has velocity v. U the mean, G the drive, Omega the rotation.

    df/dt + v.grad_x f = - d/dv_i ( f a_i ),    a_i(v; x) = < -d_i p + nu lap u_i | u = v > + G_i - 2 (Omega x v)_i        (1)

*Exact without any model:* carrying by the particle's own motion (so all of d<uv>/dy), the work of shear, the drive, rotation.
*Not known:* two averages, taken over all moments at which the fluid here has velocity v. They can be written (one integration by parts each)

    pressure:   f <d_i p | v> = d/dx_i ( f <p|v> ) + d/dv_j ( f P_ij ),     P_ij = <p d_i u_j | v>,  P_ii = 0                (2)
    viscosity:  - d/dv_i ( f <nu lap u_i | v> ) = nu lap f - d2/dv_i dv_j ( f D_ij ),   D_ij = nu <d_k u_i d_k u_j | v>        (3)

For n places the same equation holds with one more place inside the averages (Lundgren, Monin). By Poisson's equation the push at one place is an integral over a *single* other place x' of u_i u_j(x'). So n places need n + 1, not n + 2.

## 2. The demands on the two unknowns, for one particle
| Demand | What it fixes | What it leaves |
|---|---|---|
| Uniform ride | a depends on v - U, never on v | everything else |
| No divergence | P_ii = 0; the average wall-normal push sets the mean pressure | P's other parts, functions of v and place |
| Momentum | the average of a over v | how a varies with v |
| Energy | pressure only moves energy about; the average of D_ii is the loss | the loss itself, a number at each place |
| Rapid shear | the push made by the mean shear, *if the particle also carries the direction of its wave* (Van Slooten & Pope 1997); f alone doesn't hold it | the push swirls make on each other |
| Stillness at a wall | f sharpens to v = 0; leading powers of y | the numbers before them |
| No size put in | all rates scale as a velocity over a length | f has no length: no rate at all in a box |

*Plain box, round, no mean flow:* the demands leave two functions of speed from viscosity, one from pressure with one condition on it, and the loss.
*No clock:* stretch every field, u(x) -> u(s x). f is the same, the push is s times larger, the viscous force s² times. So in a box the push and the loss aren't functions of f at all.

## 3. More particles don't remove it
> **T1.** For every n there are two random velocity fields, smooth, without divergence, zero outside a bounded region, with equal energy, that have the *same* chances for velocity **and all its gradients** at every n places, but in which the chances at n places change at different rates.

**Proof.** Take n + 1 patches of swirling fluid that don't touch. Patch j has one of two shapes, t_j = +1 or -1: the same swirl about z, or about x. Each shape has chance one half.
*Rule A:* the product of all t_j is +1. *Rule B:* it is -1. Under both, any n of the t's are independent and fair. n places touch at most n patches, so whatever is seen there, gradients included, has the same chances under A and B.
Patches don't overlap, so u_i u_j is a sum over patches, and so is the pressure: the push at x is the sum of a_j(x; t_j). With one place in each of patches 1 to n, what is seen there gives t_1 .. t_n, and then t_(n+1) = ± their product. So the average push at place 1, given what is seen, differs between A and B by
(a_(n+1)(x; +) - a_(n+1)(x; -)) times that product. It isn't zero, since the two shapes have different sums of u_i u_j and so different far pressure. ∎
**Checked by number** (`lines.md`, `patches.py.txt`): counted case by case, no sampling. n = 1: d<ww>/dt at one place 0.69136 against 0.67797. n = 2: d<u u v'>/dt at two places 0.02723 against 0.02959. The differences stand still within 0.8% and 0.03% between nets 192 and 256.
*A line was missed first:* at n = 1 the first run (nets 64 to 128) still moved by 11%, 2% allowed; the finer nets were declared before they were run (`patches.log.txt`, `patches2.log.txt`).

*What it means.* No identity that holds for every flow can give the unknown push from the chances at n places, for any n, with gradients or without. *Only the pressure is left:* once gradients are carried, viscosity is known.
*What it doesn't mean.* These are made-up starts, not settled flow. In settled flow the chances at n places may well fix the push. That would be a fact about which states turbulence visits, and using it is a physical assumption.

## 4. A free number that passes every demand on the list
> **T2.** Take any closure at n >= 2 places that meets the demands. Add on the right of its equation c w (g_n - f_n), where g_n are the chances of a Gaussian field with the same mean and pair averages, and w = loss/energy of the whole flow. It meets them too, for every c >= 0.

*Why.* Mean and pair averages don't change, so momentum, energy, no divergence, no slip and y³ stay. It is a mixture of possible laws, so averages stay possible. A uniform ride changes nothing. In rapid shear w/S goes to 0. No size is put in. *What it does change:* each average of three velocities is damped at rate c w, so the hand-over between sizes changes.
**This c is the constant of the usual eddy damping,** which others take from experiment. A further exact demand, "right at first from a Gaussian start", removes this one: the new term must then vanish at first order there. Multiply w by the square of the lopsidedness and it passes again. So a function is free, not only a number.
The random walks of the usual one-particle models are the same thing at n = 1: the strength of their noise drops out of f (judged earlier, `judge/round_4_proofs_derivation.md`, F1).

## 5. What could fix it without a number: one physical assumption
**Claim in words (could be wrong):** *the rest of the fluid is no more organised than the followed places force it to be.*
As an equation: at each instant take, among all fields with the chances f_n, the one with the greatest disorder; use its exact push.

| Choice | What forces it |
|---|---|
| Disorder counted with equal weight for equal volumes of velocity amplitudes | exact motion without viscosity keeps that volume (Liouville); no other weight built from amplitudes alone is known to me to be kept except functions of the invariants |
| Followed: n places | **nothing forces n**; section 6 shows that one place isn't enough. Two and three must agree |
| Asked anew at every instant | **not forced**: it is the assumption that the rest forgets at once |
| The rest given f_n, not f_n plus something | not forced, part of "which places" |

**What holds**
- *No number and no function.* f_n fixes the rest, since the greatest disorder is reached by one field only (where it is reached at all).
- **T3. Averages stay possible.** The rate is the exact rate of a real random field that has these f_n. So it always points along or into the set of possible f_n, which is closed and convex. On a finite net, where the rate is a continuous function of f_n and has one solution, that set is never left (Nagumo's theorem). No cap is needed. *This holds for any closure whose rate is that of a real field.*
- All exact demands of section 2 hold, since a real field meets them. A uniform ride is exact.

**What speaks against it**
- **T4. It doesn't forget.** Without viscosity the disorder of the assumed field stays exactly constant: its rate is the average of ln P* times the exact change of P*, which is zero for motion that keeps volume. True flow on a net loses track of its start, and then the disorder belonging to f_n grows. So the closed equation can approach the settled state only through ever finer wrinkles in f_n, never outright. Whether averages settle that way is open.
- **T5.** For small departures from Gaussian it is the old quasi-normal closure (fourth-order rest of second order in the departure). That one gave negative energies. T3 forbids that here, but not a hand-over that is too strong.

## 6. Which places have to be followed
- **One place plus pair averages: out, by hand.** In uniform shear, turning space upside down (x -> -x, u -> -u) changes nothing, so f_1(v) = f_1(-v) about the mean. Pair averages don't change under u -> -u either. The most disordered field is unique, so it too is unchanged by u -> -u, and every average of three velocities is zero. Swirls then feel shear and viscosity only, and die. *Broken assumption: that one place holds something of the direction in which energy is handed on. It holds nothing odd.*
- **One place with gradient, plus pair averages: probably out** (rough, first order in the lopsidedness). The gradient's lopsidedness has one strength for all sizes. A steady hand-over through all sizes then needs energy per wave number as k^(-4/3), so viscosity's size would reach into the large swirls.
- **Two places: the least that can work.** They hold the average of three velocities by which energy is handed on.

**Cost of two places between plane walls:** two heights, two separations, six velocities: ten variables. With 48 heights, 256 separations and 12 cells per velocity that is about 10^12 numbers, at each step, and each step asks for the most disordered field. The budget is 30 core hours. **Out of reach by many powers of ten.** Following samples in place of f_2 costs more than simulating the flow.

## 7. Who had it before, and our own record
*In print* ([report](../../prior_art_reports/v6_one_particle_before.md)): the rule of section 5 is a known construction ("quasi-equilibrium", Gorban 2006), and so is T4: Turkington (2013) calls such closures "memoryless, and consequently ... entropy conserving" and, for lack of dissipation, "clearly deficient"; he then adds a time. Its use on chances at n places in a fluid wasn't found.
Closures without constants: Tatsumi's (sum and difference of two velocities independent) has a zero lopsidedness that he concedes is wrong; a two-place Gaussian one in two dimensions hands nothing on (Friedrich et al. 2012); Lundgren's of 1972 is said to determine Kolmogorov's constant and is **not read yet: wanted first**. T1 wasn't found in print (shallow search).
*In our record* (searched: quasi-normal, maximum entropy, least committed, distribution, Langevin): most disorder with pair averages alone gives a Gaussian and no hand-over (`ideas/scout_2026-12-13_maths_search.md`), and in shear small swirls flood it (`push/other-foundations/page.md`, judged). Section 5 differs: it follows two places, and it asks only for the rest.

## 8. Where this leaves version 6
1. Demands alone: **no**. (T1, T2)
2. One assumption that leaves nothing free exists (section 5). As written it can't be the final equation, because of cost.
3. *Is the assumption itself any good?* That can be found out cheaply in a one-dimensional model flow (Burgers on a net with 12 or more amplitudes: at two places a net with few amplitudes is seen whole, and the test would be blind). If two places with the most disordered rest miss the exact averages there, the claim is dead in its simplest form, and no cheaper version of it is worth deriving. If they agree, the question is what smaller set to follow. First in line: pair averages plus the chance of the speed at which two places move apart, five variables between walls.
4. The plan and its lines come next, with the exact run first, and go to a judge before the run.

## Lab book entry (29 December 2026, for the theory book)
**Question.** Do exact demands, with gradients or more particles, fix the pressure's push and the viscous loss for a followed particle?
**Reasoning.** Sections 1 to 4. **Outcome.** `HINT`: no. A free function remains at every number of places. With gradients carried, only the pressure is unknown.
**What broke.** The hope that more particles use up the freedom: patches tied together by one rule over n + 1 of them look alike at any n places. **What it taught.** For chances at one instant, the closure *must* be a claim about which states turbulence visits. "Rate of a real field with these chances" keeps averages possible without a cap; that may help other versions.
