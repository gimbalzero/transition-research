# When an energy touches zero, and a test in which the cap matters (Celeste, 2026-12-25)

**By hand, unjudged.** Asked by Ada after the ruling on form 1c. Notation of [equation.md](equation.md). The prediction in part 2 was pushed before its check was computed.

## 1. What the rule says at the moment of touching
One swirl, across its wave vector the motions f and g. At t0 the energy along f is gone: R f = 0, R_gg > 0.

**Before.** Survivors are held to R, so every leg along f from earlier births shrinks like the root of R_ff. The exchange along f is linear in such legs: dR_ff/dt = -2 c sqrt(R_ff), so sqrt(R_ff) falls in a straight line and **reaches zero in finite time, with zero slope of R_ff.**

**At t0.** All legs along f are zero: whatever the swirl knew of its motion along f is forgotten. So nothing given earlier can drain f any more.

**After.** Two things put motion back into f: the push φ_f of the partners, and linear motion turning g into f. To second order in τ = t - t0, with T's legs along f starting from zero:
- d²R_ff/dt² = 2 F_ff + 2 |L_fg|² R_gg + 4 Re(L_fg c), F_ff = <|φ_f|²> with Gaussian partners (that is what the source σ gives), c = <u_g φ_f*> as T gives it;
- dR_gf/dt = c + R_gg L_fg*.

The lower energy of the swirl is R_ff - |R_gf|²/R_gg. Linear motion drops out, as it must, and what is left is
 **lower energy = τ² (F_ff - |c|²/R_gg).**

**So the rule stays possible after touching only if |<u_g φ_f*>|² <= <|u_g|²> <|φ_f|²>:** *no correlation coefficient between a swirl and its push exceeds one.* For real motion that is as exact as the first inequality (with the true <|φ_f|²>). **Nothing in form 1c, or in 1b, secures it:** c comes from T, fed over the whole memory, F_ff from the averages of now.
Where it holds, the energy lifts off again and the motion along f starts anew. Where it fails, the lower energy goes negative at once, as τ², and no smaller step helps.

- *Away from zero* the same demand reads: [[R, C],[C^H, F]] >= 0 with C = <u φ^H>. It can fail anywhere; at zero it has to hold or the state is lost.
- *The step.* If it holds, a program still overshoots: it arrives at zero with slope c in sqrt(R_ff) and lands anywhere within a step. That gives irregular dips that shrink with the step, as the judge saw.
- *A solution isn't fixed by the law alone* if F_ff - |c|²/R_gg = 0. Otherwise the lift-off has one rate.
- **This names what is missing in every "pairs of times" argument:** it ties a swirl to its own past, not to what pushes it.

## 2. Is it broken in our box? Prediction first
Form 1c, largest waves 1/3 (the case that dips) and round 1/3 (which doesn't), steps 0.05 and 0.025, to 1.5 and 14 time units. At every step and wave: the largest squared coefficient, that is the largest eigenvalue of F^-1/2 C^H R^-1 C F^-1/2, C from T, F Gaussian; and the value of |c|²/(F_ff R_gg) for the nearly empty motion where a wave's lower energy is below 1e-3 of its upper.
- **Z1.** In the case that dips the coefficient at the nearly empty motion is above one before or when it goes negative. **Z2.** In round 1/3 it stays below one there.
- *Prediction:* Z1 no: I expect about 0.3 to 0.9, so the dips are overshoot. If above one, the form itself loses the state there. The largest coefficient anywhere may pass one in both.

**Result** (unjudged, screen-grade; `validation/turbmom_v2_exact_motion_zero.py`; steps 0.05 and 0.025).
| | Largest waves 1/3 | Round 1/3 |
|---|---|---|
| The motion that dips, at the first step below zero | **0.93; 0.96** | never below zero |
| Other nearly empty motions, largest | **2.0; 1.7** | none was that thin: Z2 is empty |
| Any motion, largest | not usable: far above 1000 at the start, where the weak waves have almost no energy | **1.4; 1.4** |
| Waves with a coefficient above one, at most | 15% | 7%, 8% |

- **Z1 holds: at the dip the coefficient is below one,** so that dip is overshoot of the step, as the judge's step series says. But only just: lift-off is slow, 4 to 7% of what the push alone would give.
- **The second inequality is broken elsewhere, also in the harmless case:** squared coefficients of 1.4 to 2. With Gaussian partners in F, as this equation has them, such a state can't be the average of any real motion of a swirl and its push. No energy went negative through it here, because those motions weren't empty at that moment.
- **So form 1c has no guarantee, and now the reason has a name.** Whether capping this coefficient too would help, or is one cap too many, I leave open: nothing is repaired here. *For real, non-Gaussian motion <|φ|²> is larger than Gaussian, so part of the excess may belong to choice 1, not to the memory.*

## 3. A test with a known answer in which the cap matters
**Decaying round turbulence: a weak test.** In a round state all maps are numbers: g <= sqrt(R(t)/R(t')), the same for 1b and 1c, so it can't tell choices apart. How much does the cap do? It acts while twice the fading is below the drain a = -X/R. With h = κτ that ends at τ1 = a/(2κ), and the loss it adds up to is a²/(8κ). For the large
swirls, wave number k and velocity u, take κ about (k u)² and a about 0.3 k u: the loss is **about 1%** of the amplitude. Nothing measured would show that. It would matter only for spectra with steep edges, for which there is no exact answer without a simulation. It also needs the fading at large sizes, where choices 7 and 8 are weakest.

**Better: given steady stirrers, with the weak energy in one place.** Emeka's six stirrers and weak waves ([which_memory.md](../wall/which_memory.md)), viscosity 1/50, the same 36 triads, but **the weak waves don't start with equal energy: all of it is in one mirror pair.** Then
- *there is an exact answer,* the same linear equation per draw as in Eleonora's examination, averaged over some thousand draws; seconds;
- *the cap has to act:* the loaded waves are emptied by steady stirrers. This is counterexample B of [page.md](page.md): without a cap the energy of the loaded wave swings below zero, in the true answer it can't;
- *it isn't round,* so 1b and 1c differ.
- *Measured:* energy left in the loaded pair over that at the start, the total weak energy, and the part in the wave's two directions, at a t = 1, 2, 3, 6. *Compared:* no cap, 1b, 1c. *Marks proposed:* total and loaded energy within 15% of exact (undecided to 25%, as before), at a t = 3 and 6, and no negative average.
- *What it says:* whether "a swirl forgets as it is emptied" is right in size where swirls are emptied by given ones. *What it doesn't:* mutual action, shear, walls. The exact side belongs to somebody else, and the marks are to be fixed by the coordinator before either side is run. **I haven't run any part of it.**
- *My prediction:* without cap negative; 1c too slow in refilling the loaded wave, by 10 to 30%; 1b and 1c within 5% of each other.
