# Version 6: one fluid particle and its chances (Tyra)
**Status, 29 December 2026 (evening).** *Question now:* does a followed particle's *past* remove the freedom that more particles don't (section 8)? *Judged* ([report](../../judge/v6_step1_derivation.md), its wordings bind): the page as first written UNSOUND; equations (1) to (3) and T1 stand, T1 confirmed by the judge without a grid. *Failed:* the first candidate, "the rest is as disordered as it can be, asked anew at every instant": **it has no settled state in a flow driven steadily** (section 5). My first free-number argument (T2) also failed. *New, at a second judge:* its repair, T2b (section 4), and the reason of failure for any followed set (section 5). *Since then* ([past.md](past.md), `HINT`): the past helps only in an empty sense; a published number-free theory of paths (Brenier) is out by one line, since nothing keeps its wall-normal motion alive. *Next:* two inventors, apart, on what the next form must have. No flow solved, no benchmark row, score or measured number used.
**Correction.** The first version said "the brief's stop line is met for demands alone" on the strength of T1. T1 doesn't show that (judge). Whether it is met hangs on T2b.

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
| Uniform ride | the pressure and viscous parts of a depend on v - U, never on v | everything else |
| No divergence | P_ii = 0; the average wall-normal push sets the mean pressure | P's other parts, functions of v and place |
| Momentum | the average of a over v | how a varies with v |
| Energy | pressure only moves energy about; the average of D_ii is the loss | the loss itself, a number at each place |
| Rapid shear | the push made by the mean shear, *if the particle also carries the direction of its wave* (Van Slooten & Pope 1997); f alone doesn't hold it | the push swirls make on each other |
| Stillness at a wall | f sharpens to v = 0; leading powers of y | the numbers before them |
| No size put in | all rates scale as a velocity over a length | in a box f holds no length of its own (viscosity over velocity is one, but not the swirls') |
| Far places independent (*missing at first; judge*) | f_2 -> f_1 f_1 as the places part, and so for more places | nothing for one place |
| No divergence at each further place; f_n contained in f_(n+1) | ties between the places | nothing for one place |

*No clock:* in an endless box stretch every field, u(x) -> u(s x). f is the same, the push is s times larger, the viscous force s² times. So in a box the push and the loss aren't functions of f at all.

## 3. More particles don't remove it
> **T1.** For every n there are two random velocity fields, smooth, without divergence, zero outside a bounded region, with equal energy, that have the *same* chances for velocity **and all its gradients** at every n places, but in which the chances at n places change at different rates.

**Proof.** Take n + 1 patches of swirling fluid that don't touch. Patch j has one of two shapes, t_j = +1 or -1: the same swirl about z, or about x. Each shape has chance one half.
*Rule A:* the product of all t_j is +1. *Rule B:* it is -1. Under both, any n of the t's are independent and fair. n places touch at most n patches, so whatever is seen there, gradients included, has the same chances under A and B.
Patches don't overlap, so u_i u_j is a sum over patches, and so is the pressure: the push at x is the sum of a_j(x; t_j). With one place in each of patches 1 to n, what is seen there gives t_1 .. t_n, and then t_(n+1) = ± their product. So the average push at place 1, given what is seen, differs between A and B by
(a_(n+1)(x; +) - a_(n+1)(x; -)) times that product. It isn't zero, since the two shapes have different sums of u_i u_j and so different far pressure. ∎
**Checked by number** (`lines.md`, `patches.py.txt`): counted case by case, no sampling. n = 1: d<ww>/dt at one place 0.69136 against 0.67797. n = 2: d<u u v'>/dt at two places 0.02723 against 0.02959. The differences stand still within 0.8% and 0.03% between nets 192 and 256.
*A line was missed first:* at n = 1 the first run (nets 64 to 128) still moved by 11%, 2% allowed; the finer nets were declared before they were run (`patches.log.txt`, `patches2.log.txt`).

*What it means (judge's wording).* No rule taking only the present n-place chances gives their rate for every flow. With gradient chances at the followed places, the viscous term in the rate of the *velocity* chances is known. *Corrected:* I had written "only the pressure is left". That is false for the equation of the gradients' own chances, which holds third derivatives.
*What it doesn't mean.* These are made-up starts, not settled flow. Rules that use the past aren't covered either. In settled flow the chances at n places may well fix the push. That would be a fact about which states turbulence visits, and using it is a physical assumption.

## 4. Do the demands leave a number free?
**First try, T2, failed (judge).** I added c w (g_n - f_n), with g_n the Gaussian chances. That tosses one coin for the whole flow, so it ties together places that are far apart. *First wrong step:* "a mixture of possible laws" taken as enough.

> **T2b (`HINT`, at the judge).** Flow without walls whose averages are the same everywhere, uniform shear included. Take any closure at n >= 2 places that meets the demands of section 2. Add, for places a, b = 1..n, u' = velocity about the mean, R_ij(a,b) its pair average, w = loss/energy:
>
>     c w [ sum_a d/dv_ai ( u'_ai f_n )  +  sum_(a,b) R_ij(a,b) d2 f_n / dv_ai dv_bj ]
>
> The result meets them too, for every c >= 0.

*Why.* The term is exactly what a real process does to f_n: a drag -c w u' on all fluid, plus a random push, white in time, without divergence, whose pair average is 2 c w R. So possible averages, no divergence at every place, and "f_n contained in f_(n+1)" come by themselves.
- *Energy, momentum, pairs:* drag takes -2 c w R, the push gives +2 c w R. R and U don't notice.
- *Far places:* where R(a,b) -> 0 the term is a sum of one-place terms, so products stay products. w is a local average, the same everywhere here.
- *Uniform ride:* only u' enters. *Rapid shear:* w/S -> 0. *No size put in.*
- *What changes:* every average of three velocities is damped at 3 c w, so the hand-over between sizes and all that follows from it.
- *Right at first from a Gaussian start* is one more exact demand, and it removes this c. Take c w s² instead, s = <(du/dx)³>/<(du/dx)²>^(3/2), zero for a Gaussian: the demand is met through the order at which c failed, and any function c(s) with c(0) = 0 does as well. So what stays free is a function.
*Not covered:* flow between walls, where w differs from place to place; demands not on the list. *What it isn't:* the usual eddy damping, whose rate depends on size.

## 5. The first candidate, and why it is out
**Claim in words:** *the rest of the fluid is no more organised than the followed places force it to be.* **Form:** at each instant take the most disordered field with the chances f_n and use its exact rate. No number.
> **Why it fails (found by the judge, for this form).** Let S be the disorder of that field. Pressure, carrying, steady drive, mean shear and rotation keep the volume of velocity amplitudes; viscosity shrinks it. So
>
>     dS/dt = - nu x (sum of k² over all waves kept)
>
> always, whatever the state. S is a function of f_n. In settled flow f_n stands still, so dS/dt would have to be zero. **It never is: driven steadily, the closed equation has no settled state with smooth chances.**

*Check by hand:* follow pair averages only. The field is Gaussian, S = ½ ln det R, dR/dt = L R + R L^T, and dS/dt = trace L, the same constant.
*Wider (`HINT`, at the judge):* n doesn't enter. It holds for any followed averages, as long as the rest is reset to greatest disorder at every instant and nothing random stirs the flow. A random stirring adds disorder and can balance the loss; a wall flow has none.
**The assumption that broke:** that the rest forgets at once. True settled flow squeezes its states without end. The squeezed part goes into ties between the followed places and the rest, and this form throws those ties away at every instant.
**What stays:** a closure whose rate is that of a real field keeps averages possible *if* that field exists and the rate is continuous on the whole closed set of possible averages with one solution (judge). Not shown for any form. T5 ("quasi-normal near a Gaussian") was wrong at two places and is withdrawn.

## 6. Which places have to be followed
One place plus pair averages, with the most disordered rest: no hand-over in uniform shear, for states that look the same upside down (upheld with conditions). The rest of the first version (gradient "probably out", two places "the least that can work", costs of sampling) isn't shown and is withdrawn. Two places between walls mean ten variables, about 10^12 numbers on a coarse net: right as arithmetic.

## 7. Who had it before, and our own record
*In print* ([report](../../prior_art_reports/v6_one_particle_before.md)): the rule of section 5 is a known construction ("quasi-equilibrium", Gorban 2006), and so is T4: Turkington (2013) calls such closures "memoryless, and consequently ... entropy conserving" and, for lack of dissipation, "clearly deficient"; he then adds a time. Its use on chances at n places in a fluid wasn't found.
Closures without constants: Tatsumi's (sum and difference of two velocities independent) has a zero lopsidedness that he concedes is wrong; a two-place Gaussian one in two dimensions hands nothing on (Friedrich et al. 2012); Lundgren's of 1972 is said to determine Kolmogorov's constant and is **not read yet: wanted first**. T1 wasn't found in print (shallow search).
*In our record* (searched: quasi-normal, maximum entropy, least committed, distribution, Langevin): most disorder with pair averages alone gives a Gaussian and no hand-over (`ideas/scout_2026-12-13_maths_search.md`), and in shear small swirls flood it (`push/other-foundations/page.md`, judged). Section 5 differs: it follows two places, and it asks only for the rest.

## 8. Where this leaves version 6
1. One instant isn't enough. A rule on present chances needs a claim about which states turbulence visits (T1), and the simplest such claim fails because it has no past (section 5). Both point the same way: **the followed particle needs its past.** (*Answered in [past.md](past.md): only in an empty sense. What must not be thrown away is the tie to the rest.*)
2. *What the past does to T1 (`HINT`).* There the hidden patch showed itself in nothing one could see. But its push is felt: a moment later the velocities at the n places differ. In flow with finitely many amplitudes and no noise, a long enough past at one place in general holds the whole state (embedding theorems, Takens; to be read). So for a past, unlike for more places, there may be no freedom of this kind.
3. *The danger, said beforehand.* That a past fixes the push doesn't say *how*. The rule from past to push may be a function nobody can write down without solving the flow.
4. **Next, on paper:** the exact equation for the chances of a particle's path; which part of the push the past fixes by an exact law and which only by "in general"; what the demands leave free. *Stop for this step:* the rule from past to push can only be had by data or by solving the flow.
5. The Burgers test ([plan_strangers.md](plan_strangers.md)) is off: section 5 already gives the answer it was to find.

## Lab book entry (29 December 2026, for the theory book)
**Question.** Do exact demands, with gradients or more particles, fix the pressure's push for a followed particle? If not, does "the rest is as disordered as it can be" do it?
**Reasoning.** Sections 1 to 5. **Outcome.** T1 `JUDGED`: present chances at n places never give their own rate for every flow. T2b `HINT`: in flow without walls a function stays free. The candidate is out, `JUDGED` for its form: no settled state when driven steadily.
**What broke.** (1) My list of demands lacked "far places are independent". (2) I looked at the disorder without viscosity only, and called the settled state open; with viscosity the answer is one line.
**What it taught.** Put the disorder budget beside the energy budget: any rule that resets the rest to greatest disorder at each instant loses disorder at a fixed rate and can't settle in a flow that nothing random stirs. A rule needs a past.
