# Ignatius: every motion that lasts neither grows nor fades, per unit of its own strength

Card, 2026-12-25, paper, unjudged. Checks: `check.py`, `check.log` (random waves, no walls, nothing stepped in time, 14 s). No slope, box or weak-shear number computed. No benchmark solve. Read in repo at e2544b9.
**First core, written before reading** (`first_core.txt`): use the exact statements that zero doesn't satisfy: probability adds to one, equal-time response is one. Dropped as the closure: nothing in them sets a size. The two results in section 1 came out of that attempt.

## 1. What the exact equations do and don't force
**R1. Mixtures.** Every steady identity of the ordinary kind says "the average of (the rate of change of A) is zero", for some A. That is linear in the probability of states. The laminar flow satisfies all of them. The turbulent state does too. So does **any mixture** of the two, with any share p.
- Hence no list of such identities fixes the transport, however long: balances of energy, momentum, helicity and vorticity, two-point laws of Karman-Howarth-Monin type, the full Hopf equation. Adding "energies can't be negative" doesn't help, since a mixture is a possible state. Severin's point about conservation laws holds for this whole class, and not only for zero.
- Conditions: same geometry and driving, both states exist, and the averages are raw (not taken about an assumed sharp mean).
- Two exact statements do exclude mixtures. **(a) Far places are independent:** in an endless plane the plane average doesn't fluctuate. Closures that split off a sharp mean already use this, form 1c included. **(b) Division by strength:** the next one.

**R2. Growth per strength.** For any motion X that lasts (its strength E stays between two positive bounds), the average of d ln E/dt is zero. This is exact. Divide by E and the strength drops out of the loss side, so zero is no solution. For a small disturbance of a stable laminar flow the same average is a negative number, so a mixture fails too (hand example, section 4).

**R3. A limit I found in my own statement.** Applied to one Fourier wave in an endless plane, R2 adds nothing to the energy balance. Such a wave is a sum over many unrelated patches, so its value at one time is Gaussian. A Gaussian wave fed by random births at rate F gives 2(growth) + F/E = 0 from both. Applied to all the disturbance energy at once it is also no news, because that sum is sharp. **R2 is new information only for a motion that keeps its identity.** That is where a physical assumption must enter.

## 2. Three candidates

### Candidate 1 (best). Lasting waves and the beats they make
**Core.** Stress is carried by a few motions that keep their identity. They live on what they already are, not on random births. Two of them make a beat, locked in phase to its parents. The beats are what a pair average can't see, and they carry the hand-over.
**Forms.** 1A: beats of two waves, each answering with the mean flow alone. 1C: the same waves with all beats up to order N, all answering one another. 1D (parked): long partners enter only through their local gradient. Forms tried: 3.

### Candidate 2. Speed is time away from the wall, less what pressure took
**Core.** Fluid gains streamwise speed only from the drive and pressure, and loses it only by touching the wall through viscosity.
- **Form 2A, exact** (Feynman-Kac; for vorticity: Constantin & Iyer): follow a point backward with the flow plus viscous random steps until it meets the wall. Then U(y) = F T(y) - <sum of dp/dx along the path>, T the mean time since the wall. T obeys a steady scalar equation with source 1.
- **Form 2B:** the same as two operators. K_s carries any scalar, K_m carries momentum. Their difference is the pressure term alone.
- *Mechanism:* the average of momentum minus the average of time-since-wall removes all carrying and leaves pressure. *Numbers:* none, exact.
- *Missing:* how fast v moves the paths. It turns one unknown (stress) into two (T and pressure along paths). **PARKED**: exact, but it adds unknowns.
- *Kills:* form: an equation for T that needs a clock from outside. Core: can't fail for a Newtonian fluid at a no-slip wall; only its usefulness can.

### Candidate 3. Sort the fluid at each height by its wall-normal speed
**Core.** What pair averages lose is the difference between fluid going out and fluid coming in. Unknowns depend on height and one variable, as the brief asks.
- **Form 3A, exact** (one-point equation of Lundgren type), f(y,s) the share of fluid with v = s, m(y,s) its mean u, a and b its mean accelerations along y and x:
  s df/dy + d(a f)/ds = 0;  s d(f m)/dy + d(f <u a_inst | s>)/ds = f b;  sum of f = 1;  sum of s f = 0;  -uv = -sum of s m f.
- **Form 3B, exact:** the same for the length w of the vorticity, direction n: d<v ln w>/dy = <n.S.n> + nu <ln w>'' + nu <|grad ln w|²> - nu <|grad n|²>. Division by strength again, now in space. It needs no pressure.
- *Missing:* a, b and <u a_inst | s> (pressure and viscosity at given s), or <n.S.n>. No identity I know supplies them, and published closures use constants. **PARKED.** By R1, 3A with nothing added is satisfied by mixtures.
- *Kills:* form: any closure of a that needs a clock. Core: exact flows where m(y,s) is a straight line in s at all heights that carry stress; then sorting adds nothing to pair averages.

## 3. Candidate 1 worked out
**Mechanism.** The mean flow of steady wall turbulence is, as published, stable: each wave alone on it fades. So each lasting wave must be kept going by the others. That happens through beats: two waves k and q force motion at k+q and k-q, at the sum and difference of their frequencies.
The beat takes energy from the mean flow (streaks by lift-up are one kind), and acts back on its parents: it reshapes them so that they no longer fade. The size of all this follows from one demand: what the beats add to the growth per unit strength equals the fading without them.

### Form 1A, complete (plane walls; U the mean, L_k[U] the exact linear operator: carrying, shear, pressure, rotation, viscosity, no-slip; B the exact quadratic term)
1. Waves: velocity = sqrt(E_k) phi_k(y) exp(i(kx x + kz z - w_k t)), phi_k of unit energy.
2. Beats: r_kq = (-i(w_k + w_q) - L_{k+q})^(-1) B(phi_k, phi_q), and the same with q reversed.
3. Wave: -i w_k phi_k = L_k phi_k + sum over q of E_q [B(r_kq, phi_q*) + B(r_k,-q, phi_q)].
4. Mean: nu U' - <uv>[waves] - <uv>[beats] = total stress line set by the drive.
5. Which waves exist: E_k >= 0; growth g_k <= 0 for every k; E_k g_k = 0. **Nobody picks waves**: every k is tested, and an absent wave must be one that couldn't grow.

**Count.** For each present wave: phi_k and w_k from (3) as an eigenvalue problem, E_k from g_k = 0. For each absent one: E_k = 0. U from (4). As many conditions as unknowns. Not shown: that a solution exists, or that it is the only one.
Laminar flow is always a solution of (1) to (5) while it is stable, as in Navier-Stokes. The turbulent one is a second branch with at least one E_k > 0.

**Why no time-following is needed.** By (2) and (3), d ln E_k/dt = s_k + sum over q of M_kq E_q, **linear in the strengths**. Average it over a long time. If every wave lasts, the left side is zero, so
sum over q of M_kq <E_q> = -s_k. **The averages obey the steady equation exactly, even if the strengths wander for ever** (a classical property of Lotka-Volterra systems, here with U as one more linear partner). Assumed: shapes and beats keep to their average form while the strengths wander, and M can be inverted.
A pair closure has a clock because it multiplies strengths by strengths. Here the clock is the beat's own answer in (2), and no memory function is unknown.

**Layer with no size of its own.** If one wave length is neutral, all are, each peaking at its own height (Severin's correction to Rosalind). Then the unknowns are the strength per doubling and the slope constant. The conditions are neutrality and "stresses add up to the wall stress". Two and two, if direction kx/kz follows from (5). So the constant would follow. I expect it to exist, and I don't say which value.

### What holds and what doesn't
| Demand | Form 1A | Form 1C |
|---|---|---|
| Energy | exact, waves plus beats: 7e-17; control, one partner silent: 0.3 to 0.5 | exact by the known rule that any fixed set of waves with all its triads conserves it; not run here |
| Possible averages | yes: all stresses are sums over real motion | yes |
| **Uniform carrying** | **fails.** Carrier 30, then 300 times longer: effect 1.000 and 1.000, ratio 1.00 (needs 10) | holds when all beats of the long carrier are kept: 0.00236 and 0.00024, ratio 9.99 (one wave, no walls, all its beats fed like the wave itself) |
| Added uniform speed | exact: all w_k shift together | exact |
| Turning | no special direction; every k in the plane is tested, so spiral or reversed means need no rule | same |
| No-slip, y³ | every wave and beat has no slip and no divergence, so uv falls as y³ | same |
| Laminar limit | no lasting wave possible, all E_k = 0 | same |
| Rotation | Coriolis in L for waves **and** beats; streaks feel 2 Omega (S - 2 Omega) through the exact operator | same |
| Streaks can't feed themselves | a kx = 0 motion on plane shear has g < 0, so it lives only as a beat of shorter waves | same |

**Why 1A fails uniform carrying.** The wave is held neutral by its feeders. Its side-beats aren't: they fade at the bare rate. A long carrier therefore leaks energy from wave to side-beat to viscosity. It is the old fault, absent motion not treated like present motion, and I haven't escaped it in 1A.
**Form 1C** repairs this inside the core. Labels n = (n_1..n_m), whole numbers, |n| <= N; motion a_n(y) with wave number sum n_i k_i and frequency sum n_i w_i; for every label
-i w_n a_n = L_n a_n + sum over n' + n'' = n of B(a_n', a_n''), with the mean from (4) and wave choice from (5), where an absent wave is tested on the whole pattern. Steady and algebraic. **But the count N is a choice**, and a long carrier needs many beats (about qV over its frequency mismatch).
With N without limit it is the full equations for a quasi-periodic state. That alone is no reason to trust N = 2. The linear property above holds exactly for 1A and only to leading order for 1C.
**Form 1D, parked:** a long partner enters only as a local gradient acting on the wave. The last check supports it (its effect vanishes like the gradient). Missing: where in the long partner the wave sits, and a border between long and short that isn't a cut chosen by hand.

### Other flows
- **Box, no mean flow:** no supply, so no lasting wave, and all strengths are zero. Decay has no answer here. That is a gap.
- **Jet, wake:** strengths fall as known powers along the stream, fixed by the momentum integral. Then g_k equals that known negative rate and not zero. Local parallel flow is an added assumption; the edge needs a decaying condition.
- **Curved or turning channel, pipe:** the exact operator in those coordinates; whole-number waves around a pipe.
- **Unequal walls:** each wave spans the depth and feels both walls. No wall distance appears anywhere. No symmetry about the zero-stress height is assumed, so stress there needn't vanish with the shear.
- **2-D, 3-D (R10, R11):** the same equations with shapes in (y,z) or all space, at much higher cost. Non-local quantity needed: the beat's answer over the whole section.

### Exact, assumed, chosen, missing
- **Exact:** L, B, no-slip, energy of waves plus beats, R1, R2, the averaging step for fixed M.
- **Assumptions, 3:** (i) stress carriers keep their identity, so the spectrum may be replaced by lines; (ii) shapes hold while strengths wander; (iii) no lasting group of waves is locked in frequency by accident (exact mirror pairs +kz, -kz are allowed: their beat is steady).
- **Choices, 1 in 1A:** beats of beats are dropped. **In 1C:** N. In both, the grid of tested k is numerics if the answer settles, and otherwise a choice.
- **Missing numbers:** none in the equations. **Not known:** how many waves the solution selects (m). It sets the cost and I can't derive it.

## 4. What pair averages lose, by hand
**Mixtures.** One strength E on a mean U: dU/dt = F - nu U - E, dE/dt = 2(U - c)E. Pair averages give two equations for three unknowns <U>, <E>, <UE>. With F = 2, nu = 1, c = 0.5 both are met by every share p:

| Turbulent share p | 0 | 0.3 | 0.7 | 1 |
|---|---|---|---|---|
| Miss in mean and energy equations | 0 | 0 | 0 | 0 |
| Transport <E> | 0 | 0.45 | 1.05 | 1.50 |
| Growth per strength | 3.0 | 2.1 | 0.9 | **0** |

Division by strength gives <U> = c at once, then <E> = F - nu c = 1.5, with no path followed. (Here the laminar state is unstable, so its growth is +3; in a pipe it would be negative. Either way it isn't zero.)
**Phase.** Take waves k, q and k+q with given energies. If the third is the beat of the other two, the three exchange energy. If its phase is random, the average exchange is zero. All pair averages are the same. In 1A the phase is fixed by (2), and nothing has to be guessed.

## 5. Cost (counted, not timed; good to a factor of 3)
Re_tau 180, 100 heights, m = 10 lasting waves, 900 tested k. One beat solve is about 1e5 operations (banded).
- Balance of waves and beats, N = 2: about 110 labels, 5e7 per residual, 1e5 residuals: 5e12.
- Testing absent waves: 900 x 50 iterations x 40 solves x 1e5 = 2e11 per pass, 30 passes: 6e12.
- **Together about 1e13, near 3 core hours (1 to 9).** With m = 30 the first part grows about 27 times: near 40 core hours, **over the stop line**. So the cost rests on m.
- **Growth p about 1 to 1.5** (heights and lasting sizes), if m grows only with the logarithm of speed. At p = 1 the pass line is 2.4 hours. Rating: between, not a pass.

## 6. Prediction, kills, weakest point
**Surprising prediction.** Take a real turbulent flow, keep its mean profile, and silence only the beats of one lasting wave. That wave dies, even if it is a strong carrier whose energy budget shows it taking more from the mean flow than it loses. The budget doesn't tell who keeps whom alive: a wave can gain energy for a while from its tilted shape and still fade (the operator isn't symmetric).
I first wrote "every lasting wave is a net receiver of energy". That doesn't follow, for this very reason, and is withdrawn.
Second: a mirror pair (kx, +kz), (kx, -kz) drives a steady streak at 2 kz, so streaks are spaced at half the spanwise wave length of the waves that feed them.
**Kills 1A:** uniform carrying, by my own check, unless repaired. **Kills 1C:** answer moves by more than the choice line between N and 1.5 N, or m so large that it is a simulation.
**Kills the core:** in exact turbulence the stress carriers get most of their energy from kicks unrelated to their own present motion. Then there is nothing for division by strength to hold on to, and pair averages with births are the right language.
**Weakest point.** Real turbulence has a continuous spectrum, no lines. By my own R3 the central identity then says nothing new wave by wave. All the added information sits in assumption (i), which is physics I assert and haven't derived. Next: no form is both cheap and right under uniform carrying.

## 7. Earlier work
**Ours.** Searched ideas, ledger, derivations and prior-art reports for: Lyapunov, marginal, persisten*, Lotka, Landau, beat, quasi-periodic, self-consistent mean, mixture of laminar, Hopf, Lundgren, helicity.
- D78 (judged negative): the mean flow marginal under viscosity or an eddy viscosity gives a slope constant of 0.012 to 0.018 or 0.56 to 1.06. It names nonlinear marginality as outside its scope. Here the mean is not marginal; waves plus beats are. It can still fail the same way, if the solver finds the nearly laminar branch.
- D83: marginal under an unknown feedback. Backlog I22: a Landau amplitude with a fitted constant. Scout 2026-12-16, Charter 2, and scout 2026-12-12c: one global mode with a self-consistent mean. Nearest of ours; one mode, no beats between modes.
- Rosalind's R4: energy exact for any kept set. I use the same fact in 1C.

**Others.**
- *Farrell, Ioannou & Nikolaidis* ([1801.02093](https://arxiv.org/abs/1801.02093), [1808.07948](https://arxiv.org/abs/1808.07948), search summary only): in Couette flow the waves that vary along the stream have growth rate near zero on the wandering streaky mean. This is R2 for one group of waves, so **R2 isn't new**. One summary gives about 0.02 U_w/h for the longest wave, not zero.
- *Meliga 2017*, [cavity flow](https://hal.archives-ouvertes.fr/hal-01585331) (summary only), and *Mantic-Lugo, Arratia & Gallaire 2014* (from memory): mean plus one mode plus harmonics, steady. Form 1A with one wave. *Bengana & Tuckerman 2021* ([2102.07255](https://arxiv.org/abs/2102.07255v1), summary only): the plain version **fails** for a travelling wave, and higher harmonics are needed. A direct warning for 1A.
- From memory, unread: harmonic balance and harmonic resolvent (Rigas, Sipp & Colonius; Padovan & Rowley); oblique-wave transition (Schmid & Henningson 1992); Hofbauer & Sigmund for the averaging property; Lundgren 1967; Constantin & Iyer 2008, 2011.
- I found nobody who uses the averaging property to get mean strengths in a wall flow. One short search, so this shows little.

## 8. Tries that failed, one line each
1. Normalised probability and unit equal-time response as closure: true, but neither sets a size.
2. Growth per strength for the whole disturbance, or for one Fourier wave in an endless plane: repeats the energy balance (R3).
3. Response of the mean to a small force: scaling gives sum of G F = (U - nu dU/dnu)/2 exactly, but every law with the right dimensions obeys it.
4. Third-order two-point laws between walls: exact, but one new unknown function for each new equation, and mixtures satisfy them.
5. Bounds from the energy of the disturbance: they give a side, not a value; the published ones are far too high (from memory).
6. Beats that fade at the dressed rate instead of the bare one: mends carrying at first order, but the energy lost by a beat then has no named receiver.

**Not checked:** walls, existence, m, any solve, form 1C's energy by computation, novelty in depth.
