# Route 1 by hand: what three swirls share (2026-12-25, paper, unjudged)

Claim and outline: [routes.md](routes.md). **Statements 1 to 4 were written before the check was run.** Results go below the line.

## The operator
T_abc(k,p,q) = <u_a(k) u_b(p) u_c(q)>, k + p + q = 0. A stirring wave a(m) acts on one member by the exact linear motion with pressure:
 L(k;m) u = -i P(k) [ (a.k) u + a (m.u) ], u taken at k - m.
To second order, with <a a*> = r(m) P(m) and w_m the time for which this stirring lasts:
 dT/dt = source + sum over m of w_m [ sum_i L_i(m) L_i(-m) T(k,p,q) + sum_(i not j) L_i(m) L_j(-m) T(shifted) ],
shifted: member i at its wave minus m, member j plus m, the third unchanged. The i = j part is the loss of the older theories in fixed axes.

## Statements to check
1. **Carrying.** For m to zero the i = j and i not j parts cancel. Without the shared part the loss stays finite there, (a.k)² + (a.p)² + (a.q)²; with it, what remains falls at least as m² (a gradient).
2. **Turning by a large swirl** costs nothing: for a uniform turning gradient the summed first-order action on the isotropic source is zero.
3. **Straining by a large swirl** isn't zero on the source, as said beforehand: it spreads T.
4. **The source is exactly zero for three equal sizes,** since b_k + b_p + b_q = 0 there meets equal energies. Then form (b) of the outline, the operator's mean value on the source divided by the source's own size, has no value at the equal triad and none to trust near it.

If 4 holds, form (b) is out as written, by its own definition, whatever its Ko would be. Equal triads are then fed only by their neighbours, and only form (a), T solved over all shapes, is left.

---
## Result

Screen-grade, unjudged, by the maker. Script and log: `validation/turbmom_v2_memory_route1.py`.

| Statement | Result |
|---|---|
| 1. Carrying cancels | holds: without the shared part the loss stays at 0.66; with it, it falls as m² |
| 2. Turning by a large swirl costs nothing | **FAILS.** It moves the source at about a fifth of the rate of straining |
| 3. Straining spreads T | holds |
| 4. Source zero for three equal sizes | holds, to rounding. One side 10% longer: already 10% of its parts |

**Why 2 is wrong.** I mixed up an observer who turns with a swirl that turns. An observer changes nothing (control added afterwards: zero to rounding, see the log). Fluid that really turns acts on the small swirls inside it through the Coriolis part, and that is
exact motion, not an illusion. Their round two-point average doesn't notice at first order; their joint correlation does. The sentence "turning by a large swirl costs nothing" in [routes.md](routes.md) is withdrawn. The claim of the route changes with it:
what is shared *moves* the correlation without ending it in one single flow, but only plain carrying drops out altogether.

**Form (b) is out as written**, by statement 4. Left is form (a): T over all triad shapes, with equal triads fed by their neighbours. So on this route no triad has a time of its own. That matters for piece 2 and for cost between walls.

**Open before form (a) can be computed**
1. The time w_m for which a stirring wave lasts, *as felt by the triad*. In fixed axes the stirring wave is itself swept along by larger ones, together with the triad. Counting that as loss would bring the old error back by the side door. It needs the shared terms of four swirls, or a stated choice.
2. Energy: form (a) gives T, and any T of a real triad conserves. That the averages stay possible isn't shown.
3. Four functions of the triad's shape (mirror symmetry, round state), solved together. Size of the job: about a minute, by estimate only.
Predictions of [routes.md](routes.md) for Ko, C1 and C2 stand and will be tested on form (a), not on a repair of (b).

---
# The weakest point: does an average over many large swirls act as a loss? (written before the number below was computed)

**By hand.** Let a very large swirl have the gradient g, constant over the time in question. In one flow the joint correlation is moved: T becomes exp(t Λ_g) T, Λ_g the exact linear action on waves and amplitudes. Nothing is lost there.
Averaged over Gaussian g with zero mean: dT/dt grows from the start as t <Λ_g²> T. So everything hangs on the sign of <Λ²> on T.
- *A scalar on one wave, only moved about* (no pressure, no stretching of amplitudes): Λ = k.g.d/dk, and <Λ²> is spreading in k, proportional to k^-2 d/dk (k^4 d/dk). On a power law k^n it gives n(n+3) times a positive number.
 **So the average is a loss for -3 < n < 0, a gain for n < -3, and nothing at n = 0 and n = -3.** The sign isn't fixed by averaging. It depends on how T falls off with size.
- *It isn't forgetting.* Spreading moves correlation to other sizes and shapes; the scalar's total is kept. An additive loss destroys it. The words of the claim survive for one flow, and for the average they must read: *what large swirls do to T is spreading, not ending.*
- *For three real swirls* both parts, wave vectors and amplitudes, act, and the sign isn't readable by hand.

**Number to compute, fixed now.** T = θσ in the k^(-5/3) range, θ = 1/(sum of k^(2/3)). Effect on the energy handed down: ρ = -F[<Λ²> T] / (F[T] <S:S>), F = flux to small sizes through one size, for straining and for turning gradients apart, each with <S:S> or <W:W> = 1.
ρ > 0: many large swirls weaken the hand-down, as a loss would. ρ < 0: they strengthen it. **My guess: ρ positive for straining and for turning, turning smaller.** Two grids within 5%, and the total transfer over all sizes must cancel.
If ρ comes out negative, the older theories have the wrong sign for the largest swirls' part, and a positive loss rate can't stand for them at all.

## Result: yes, on the average it acts as a loss, and a strong one

Unjudged, screen-grade, by the maker. Script and log: `validation/turbmom_v2_memory_large_swirls.py`. Step sizes 0.04 and 0.01 were tried by hand, not in the log.

| Gradient of the large swirls | ρ | Guess |
|---|---|---|
| straining, <S:S> = 1 | **1.05** (1.03 to 1.09 over grids and steps) | positive: holds |
| turning, <W:W> = 1 | **2.39** (2.38 to 2.39) | positive: holds; **"turning smaller": wrong**, it is more than twice as large |

**One fixed check FAILS as written:** the whole transfer should cancel within 2%, it is off by 3 to 29%, for the plain case too. Added afterwards: each triad cancels to rounding; the flux is the same through sizes 100 times apart (1.2% at worst); the bench's own balance gives the same plain flux to four digits.
So the fault sits at the cut upper edge, which the flux doesn't use. The mark stays failed.

**What it means**
1. In round turbulence <S:S> = <W:W>, so large lasting swirls bend the hand-down by **3.4 <S:S>** in all. By hand, Kaneda's theory has 3 x 8/15 = **1.6** for the same swirls. **The exact shared motion, averaged, weakens the hand-down about twice as fast as his theory, not more slowly.** (Same start, first bend only, stirring constant in time.)
2. **My prediction "longer memory, so a lower Ko" has lost its ground for this part of the stirring.** The shared terms remove carrying, and only that. The three swirls stay together in each single flow, but each flow moves them differently, and the hand-down is an average.
3. **What may still be said:** *what three swirls share doesn't end their correlation in one flow; averaged over many large swirls it weakens what they hand down.* The short form "can't end their grip" is wrong for averages and shouldn't be used, here or in other pieces.
4. **Turning counts, and most.** Kaneda's loss counts pressure only; here the Coriolis part of large swirls does more than their straining. It is the same effect by which rotation of the whole flow slows the hand-down, so main-flow turning and the turning of large swirls would enter in one and the same way.
   That sameness is what I would keep of the route.

**Not shown:** anything about swirls of the triad's own size; later times; that spreading may be replaced by a loss rate (it moves correlation, and an equation should keep that); walls. ρ weighs T = θσ, a choice.
**State of the route:** the claim in its first words is withdrawn by its maker as too broad; whether what is left is worth form (a) is for Ada and someone other than me.

**Continued on fields:** [route_1_operators.md](route_1_operators.md): a carried stirrer, settling, temperature. Statement 1 above holds to second order only; form (a) isn't ready to compute.

**Gap found later by the maker, 2026-12-25:** the large gradient acts on T here, but the source keeps the round average R. A lasting gradient also makes the small swirls lopsided, which counts at the same order. So 1.05 and 2.39 aren't the full effect of large lasting swirls; its sign is open ([page](large_as_main_flow.md)).
