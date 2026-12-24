# Version 2, second form of the equation (2026-12-24, screen-grade, not solved)

> **Status 2026-12-24, about 02:15 UTC. Judge: UNSOUND as a derivation** ([report](../judge/version2_equation_2_derivation.md)); an unsolved candidate family. Parts have different fates:
> - **Stands (judge: sound with conditions):** the same smoothing on all three swirls conserves energy and keeps it positive, walls included, *for any fading operator H*. Conditions the page left out: noise in the Stratonovich sense, the same noise on all three members of a triad, infinitely many copies, integrals that converge.
> - **Wrong and repaired:** the memory with L had the wrong sign, so viscosity strengthened it. Repair: viscous decay V counts as fading, A = exp(s(W − H − V)), W the rest of L. The strength is then the exact Re 1/(m + a + iw) (`turbmom_v2_same_smoothing`, demand 5). Not judged. The plain form also needs twice the strength stated below; without it Ko would be 2.13.
> - **Closed by geometry (not judged):** squeezing motions at the wall need no choice; Q gives gradients with no flow through the wall (`turbmom_v2_wall_squeezing`).
> - **Withdrawn:** "H vanishes at the wall" (it stays finite, same script); "exact linear motion in the memory"; "every choice, counted".
> - **Broken: the fading rate of step 4.** Rigid turning of a small swirl by a large one counts as tearing (5/8 of the rate when sizes are far apart, judge's number), and turning tears nothing. *The obvious cure fails on paper:* subtracting the turning, M u = Q[(a·grad)u − ½(curl a)×u], leaves pure straining for large a-swirls, but for small ones the conversion grows like p a, and the rate integral, p² · p^(−11/3) · p² · p^(−2/3), diverges as p^(2/3). H also lets fluid slip at the wall.
> - **Ko = 1.343** is correct arithmetic, free of data, and is Kraichnan's known model with g = 1. It tests nothing about walls or shear.
>
> **So one object is missing: the fading operator H.** The rest is exact or safe for any H. What H has to satisfy, all at once:
> 1. positive, and acting inside no-slip solenoidal fields;
> 2. zero when a swirl is carried whole;
> 3. zero when it's turned rigidly;
> 4. finite: neither the largest nor the smallest swirls make it diverge;
> 5. without walls, proportional to e^(1/3)k^(2/3), with the factor an output;
> 6. compatible with the y² law for the source of wall-normal vorticity;
> 7. no number from data, no choice made by looking at data.
>
> **Candidate for H: [size change](v2_size_change.md).** **Continued in [the third form](v2_equation_3.md)**, which drops shear and turning from the memory: with them, streaks would feed the cross-flow motion, which is exactly impossible.
>
> The test-field rate meets 2, 4, 5 and 7. The cube root of the first form meets 1, 2, 3 and 4, misses 6, and its number is borrowed.

Replaces [the first form](v2_equation.md) (judged UNSOUND, closed). Target: one equation for 1-D flows, nothing fitted to a flow or an experiment. **No velocity profile has been computed.** Built from known parts (Kraichnan's random-coupling and test-field models, 1961 and 1971, from memory, not re-read). What may be new is only the combination next to a wall; not searched.

## The equation
P and Q: projection on solenoidal fields without flow through the wall, and on gradient fields. L: the exact linear operator on no-slip fields (carrying and stretching by U, turning by the frame, viscosity, pressure). B(a,b): the exact nonlinear term with pressure, symmetrised.

1. **Mean flow, exact.** Viscous stress − <uv> = the total stress required by the driving and the shape.
2. **Fluctuations, a model motion.** Many copies of
 du/dt = L u + sum over r of xi_r(t) J_r(u,u), xi_r white noise, independent for each r and triad.
 J_r is the exchange B with all three swirls, receiver included, passed through the same operation. Plain form: J_s = A^T B(A u, A u) with A = exp(−sH).
 With the exact linear motion in the memory: J_r is the same three-swirl product with A = exp(−rH), times the factor K = −(integral over s of d/dh, at h = s, of the product with A = exp(−(sL + hH))), times √2.
3. **Averages, exact for the model motion.** One equation for R(y,y') of each wave along the wall, quadratic in R, instantaneous in time.
4. **Fading rate, from the motion itself.** H = <M^T M> x (time), M u = Q (a·grad) u, a = the surrounding velocity with the statistics of u. Carrying a swirl whole keeps it solenoidal and counts for nothing; tearing makes squeezing motion, and that conversion rate is H. The time is the joint memory of the three partners, from the same H and its counterpart for squeezing motions.

**The idea in words:** *what three swirls do to each other is remembered until they're torn, and tearing is the part of the motion that pressure has to undo.*

## Every choice, counted (none is a number taken from data)

| | Choice | Status |
|---|---|---|
| a | The true motion replaced by the random-coupling one | assumption, the main one |
| b | White noise in time | assumption; makes the equation instantaneous |
| c | Memory fades exponentially at H, rates of three swirls add | assumption |
| d | H from the conversion to squeezing motion | assumption; Kraichnan's |
| e | Factor g in front of d set to 1 | the bare definition. Kraichnan used 1.064 to match another theory |
| f | The receiver gets the transposed operation, not the forward motion in time | needed for conservation; differs from the exact third-moment equation when there is shear, equal for spin alone |
| g | Order of L and H in the exponent (sum) | choice; matters only where they don't commute |
| h | How squeezing motions move under L and at the wall | **not yet specified** |

## Checked on paper (demands written before each run)

| Check | Script | Result |
|---|---|---|
| Between walls with no slip, a triad neither makes nor loses energy, for smoothing by H, by H + L and by random operators | `turbmom_v2_same_smoothing` | holds to 1e-10; smoothing giver and receiver differently breaks it, so the check can fail |
| Energies can't go negative | none needed | the averages belong to a real random motion |
| Without walls and spin: the classical closure | same | exact identity; 16 terms of the sum give 0.1% |
| Spin alone: the strength m/(m² + drift²) of [the first form](v2_equation.md) comes back | same | holds to 1e-6 |
| Carrying doesn't count: largest swirls cut at 0.01 or 0.001 of k | `turbmom_v2_tearing_rate` | changes Ko by 0.1% |
| **Kolmogorov constant as an output, nothing put in** | same | **1.343**. Not blind: measured values of about 1.5 to 1.7 and Kraichnan's about 1.4 were known to me. 10 to 20% low; it stays as it is |

Disclosed: two demands of the first script missed at first, both numerics of the check (12 terms too few; unresolved oscillation), corrected as noted in the script. H in that script is the first form's cube root, used only as an example of a positive operator; H of step 4 has not been built between walls.

## What this repairs, and what is open
Repaired against the first form: positivity and conservation by construction; no dissipation field, no wave number normal to the wall, no borrowed constant; the unknown depends on two heights, not three.

Open, in the order it can kill the idea:
1. **Shear.** Choices f and h under strong mean shear. The nearest test on file, uniform shear with a similar closure and no shear in the memory, was good for the shear stress and bad for one normal stress.
2. **At the wall.** Exact: the source of wall-normal vorticity vanishes as y². By my estimate this form gives y. H itself vanishes at the wall here, which the first form's didn't.
3. **1.34 is low.** It says the exchange is somewhat too strong. What that does to wall flows isn't known.
4. **The slope constant and the layer y+ 5 to 20:** nothing shown.
5. **Cost:** two heights and about 16 terms (plain form), many more with L in the memory. Not measured.
6. Rough walls and supersonic heat flux: not contained.
