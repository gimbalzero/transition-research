# Version 4: the mean flow and its swirls, followed together (Solvor)
**Status (29 December 2026, 14:57 UTC).** *Question now:* does the mean over copies (section 3) become the flow itself, or hold up as an equation of its own? *Judged:* nothing yet; a judge is reading sections 2 to 4 and the [lines](lines.md).
*Failed:* no form yet; at viscosity .08 the test flow dies, and fixed time steps broke down (both in the lines). *Next:* the net check of the full runs, then the runs with copies if the judge clears them. Nothing closed or sealed opened.
**HINT: one hand, unjudged.** Nothing fitted.

## 1. What is known
R = read by me in the paper today; C = read in full by Cyprian (`../large-exact/prior_art.md`), not re-read.

| Published run | Chosen | Miss | Cause the authors give |
|---|---|---|---|
| Channel, mean over x, swirls among themselves dropped ([2014](https://arxiv.org/abs/1401.7816), R in part) | nothing but box and averaging direction | slope constant .71 for .44 at Re_tau 350; .77 for .40 at 950 | - |
| Same model, own run ([2016](https://arxiv.org/abs/1512.06018), R in part) | same | .77 for .40; .53 with another set of waves | waves kept lose the drain by other swirls; the same stress then needs less shear and less loss |
| Half channel, waves picked ([2015](https://arxiv.org/abs/1412.2299), R) | wave length, "determined empirically" per speed against a friction law with .41 | near the usual profile up to z/delta .4 | - |
| Rotating Couette ([2017](https://arxiv.org/abs/1605.07410), R in part) | nothing for the plain model | dissipation 16.0, 29.4, 26.9 for 11.6, 17.7, 22.7: +38, +66, +18% | too much mixing in the core |
| Channel, border moved between long and short ([part 1](https://arxiv.org/abs/2108.12395), C) | the border | friction -20, +10, +15, +7%: not steady | the pressure part made by swirls on swirls is damaged, so energy stays in u |

**Correction to our record.** The brief's "19 to 66%" is 18 to 66% from the printed table (26.9/22.7 = 1.185).
**Also known.** The equations for averages needn't agree with the restricted runs they come from: the averages can gain independent motions which a single run can't
([Nivarti et al.](https://arxiv.org/abs/2202.04127), abstract). So "restricted run" and "its averages" are two models.

## 2. What exactly is lost
Mean over x: U(y,z,t), three components, with streaks and rolls; u_k the part with wave k != 0 along x.

    dU/dt   = F(U) - sum_k div <u_k u_k*>                    exact
    du_k/dt = L_k[U] u_k + N_k,   N_k = -P sum_{p+q=k; p,q != 0} (u_p.grad) u_q
    dE_k/dt = P_k - D_k + T_k,    T_k = <u_k.N_k>,   sum_k T_k = 0

P_k: taken from U. D_k: viscosity. The restricted model sets N_k = 0. What that removes, all of it:
1. **Payments between lengths,** T_k. The flow needs P_k - D_k + T_k = 0 on average for each k; the model needs P_k = D_k for each k that lives. Only one number per k, and the sum is zero.
2. **Exchange at fixed k** between heights, spans and components: N_k can have T_k = 0 and still turn u into v and w. This is the pressure part of the last row above.
3. **Loss of step.** With N_k = 0 each u_k runs on the one motion that grows fastest on U(t), its rate being exactly zero. The flow keeps many motions per k.

*Is what's missing fixed by the parts that are kept?* No. U(t) and the u_k's second averages fix sum_k T_k = 0 and nothing else about N. Any rule for T_k, for the
pressure part or for the loss of step is a closure of the swirls' exchange, that is version 2. **So nothing puts N_k back as long as the mean is the mean over x.**

**The averaging direction is itself a choice.** In an endless channel whose swirls forget over a finite length l, the mean over a length L loses its streaks:
their share of the energy falls like l/L. So the thing the model treats exactly, motion uniform along the whole stream, holds an ever smaller share of the real flow as the box
grows, while the model goes on making such motion in any box. The box, or the direction, stands for a statement about the flow which isn't true at large L.

## 3. A candidate without that choice: the mean over copies
Take the mean over many copies of the flow. It may vary in all three directions and in time. C(x,x') is the spread around it.

    dU/dt = F(U) - div C(x,x)
    dC/dt = L[U] C + C L[U]^T              L[U]: the flow's equations made linear about U, whole

One claim: **the spread around the common motion carries no three-way averages.** No wave set, direction, border, stirring or number. What we compare is <U U> + C, averaged over time.

*Known.* It has been written down and solved for two-dimensional flow on a sphere, where it was more accurate than the mean along latitude and often settled to a fixed
state ([Allawala, Tobias & Marston](https://arxiv.org/abs/1708.07805), read in part; Bakas & Ioannou before them). No claim to novelty. In three dimensions with shear: none found, searched only briefly.

**What holds, by hand:**
- *Averages stay possible:* C = sum_m c_m c_m^T with each c_m moving by a real linear equation.
- *Energy:* |U|^2/2 + tr C/2 changes only by the force and viscosity. The quadratic terms cancel, as in the flow.
- *Carrying, linear motion, no slip, turning the axes:* exact, since U and c_m obey the flow's own linear operator.
- *Size of the exchange:* multiply swirl on swirl by c and it scales as the flow does. No size is hidden.
- *The number of motions M can only fall.* The equation is linear in each c_m, so C keeps the rank it starts with; motions that shrink for ever drop out.
- **With one motion it is the flow itself.** Put a = U + c, b = U - c. Then

      da/dt = F(U) - P(c.grad)c - P(U.grad)c - P(c.grad)U + nu lap c = F(a),   and the same for b.

  Two ordinary flows, no error. The dropped three-way average is zero for two equally likely copies.

**So there are three ends, and the equation picks one:**
- *(i)* all but one motion die: version 4 without a choice is the full simulation, and holds no theory;
- *(ii)* several motions live and U moves for ever: a new system, dearer than the flow, that has to be right to be worth anything;
- *(iii)* several live and **U settles**: mean and swirls truly hold each other up, and an answer is a steady state, not a run. This is the only end that would give a usable equation.

Which one is decided by a sign: whether a second motion grows on the half-sum of two flows. I don't know it.

## 4. Choices
| Choice | Forced by |
|---|---|
| mean over copies | the only mean that needs no direction, box or border |
| no three-way averages of the spread | nothing: this is the one physical claim |
| start of C | must be full rank or the end depends on it; in a run, M is raised until nothing moves (numerical) |
| which lasting state counts | **open.** Laminar flow with C = 0 solves it too, as in every version |

## 5. Not checked
Cyprian's rows; whether the claim about l/L has been printed; walls; three dimensions in print beyond a short search.

## 6. Searched in our own record
*Words:* statistical state, quasilinear, restricted, RNL, S3T, CE2, Farrell, Malkus; ensemble mean, Gaussian closure, third cumulant, two copies, copies of the flow, spread around.
*Hits that bear on section 3:* `../few-and-rest/page.md` section 1 (mean and spread of the *small* swirls under a *given* history of the large ones: the spread dies; here nothing is given and nothing is
divided by size); `../walls-by-copies/page.md` (many copies tied by random signs: that limit is the pair closure; here the tie is the common motion, without signs); `../large-exact/report.md` and
`../average-last/page.md` (chosen sets followed). `../../ideas/v2_foundation.md` (closures by averages of three). None holds this form.
