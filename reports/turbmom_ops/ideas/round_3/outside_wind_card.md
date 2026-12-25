# Card: every new size is an outside wind on the smaller ones (Runa, 2026-12-25; screen-grade, unjudged)
**Core.** Add swirls from small to large. Each new slice a acts on all that is there like a weak changing wind, and pays what the old answer costs it. Nature would need: the old swirls' answer to a flow is their answer to a wind they didn't help make. **Everyday picture:** differential effective-medium building of a composite, each new inclusion sitting in the mix made so far. **Carried:** the answer itself, growing with size.

**Weak side.** "Weak" needs only a thin slice: its variance is O(dK) whatever its size, and the old answer is asked for any U(t,x), fast and fine included. So for a passive linear quantity stirred by independent Gaussian slices, G_new = E_a G_old[U+a] is an identity **with no gap**. In momentum the gap objection becomes an **independence** objection: a is not independent of the old. That error is (i) the old pairs' random beating into a, (ii) three-way dependence among like sizes. I have no bound on (ii): no small parameter.

## Forms
**A. Size flow of the functional.** N_new[U] = E_a N_old[U+a] - div<aa>; da = (L_U a + P N_old[U+a]) dt + noise. Unknown: mean force N_K[U] **and** its scatter S_K[U]; N alone lacks the feed into a.
Assumptions 4: order by size (Stokes eigenvalue between walls); Gaussian slice; a independent of old except through N, S; a's two-time correlation = slice of the final R. Numbers: none (½ from Taylor).
Proof: uniform carrying; main flow, rotation, larger swirls enter alike. Hope: the rest. Limit: an equation for a functional; its Taylor form needs δ³N to move δN, so **the ladder returns** as soon as it is truncated.

**B. Private crowds (a system, not a truncation).** Each swirl has its own crowd of smaller ones, living in the sum P of all its parents:
∂t a + P·∇a + a·∇P + a·∇a = -∇π + ν∇²a - ∇·E[ww | parents].
Each level repeats this. Constants: none. Starting amplitudes are data.
Assumptions 2: private crowds; Gaussian starting fields. No expansion, no ladder, no gap.
Proof (formal; well-posedness unproved): carrying; larger swirls *are* main flow to their descendants (meets the counting demand by construction); conditional averages are real covariances, never negative; energy passes exactly parent to crowd; viscosity limit. Hope: settles; box cascade; still fluid.
Limit: **nothing returns upward**: a private infinite crowd has no scatter. Walls: fields, so operator form is automatic; cost is unbounded.

**D. Linear medium (the reduction I'd keep).** Replace "all smaller" by a linear random field in whatever U: ∂t w = L_U w - Γ_K w + f, <ff> = Φ_K; N_K[U] = -div<ww>. Defined for every history, covariant, a covariance. Unknowns: two two-time operators per size. **One open choice:** which U they are matched at. Energy exact only at second order.

**S. Stage rule (D read in box turbulence).** A size's grip is ended only by pairs both smaller than it:
dG_k/dt = -∫η_k(t-s)G_k(s)ds, η_k = ½∬_{p,q>k} (kp/q) b_kpq E(q) G_p G_q; b = (p/k)(xy+z³);
all triads transfer, with θ = ∫G_k G_p G_q dt.
**S-M:** same with G = e^{-ηt}.
Assumptions 4: correlation = energy × response; second-order (direct-interaction) vertex; **larger swirls don't end a smaller triad's grip**; memory curve (S) or exponential (S-M). Numbers: geometry only.
Proof: energy (θ symmetric); no sweeping divergence; S-M averages non-negative (known for this Markov class, from memory). Numerical only: S has θ>0. Not met: **the core's "one and the same way" and the counting demand** (main flow is in the grip, larger swirls are not). Per wave only: no wall form.

## Box constant (forms written first: `forms_written_before_computing.md`)
| | C_Kolmogorov | mark 1.45-1.79 |
|---|---|---|
| S | **1.190** | misses |
| S-M | **1.41** | misses, by 0.04 |
| control: EDQNM, λ=0.36 | 1.389 | (known about 1.39) |

Broken assumption: the third. To reach 1.45 S's triad time would have to be 26% shorter. Size of what is left out, same spectrum, S-M times: **0.46 to 0.48** of a size's payment goes to pairs both within 2x of it; **0.18** of what it pays to smaller pairs comes back as their beating (B drops this); 36% of the flux is in triads whose two largest members differ by under 2x.

## Solvable cases
- Scalar, white in time (hand): each slice adds 2[D_a(0)-D_a(r)]:∇∇ to the two-point generator. A reproduces it exactly, any size ratio (also Ebba's check).
- One oscillator, stirrers exp(-|t|), all slices one size (worst case), ∫G dt:

| σ | exact = A | stage-rule kernels | all-at-once (DIA) | stage min G |
|---|---|---|---|---|
| 0.5 | 4.89 | 4.24 | 4.48 | 0.00 |
| 1 | 1.72 | 1.22 | 1.43 | -0.08 |
| 2 | 0.73 | 0.43 | 0.58 | -0.22 |

So the core's full flow is exact here; **cutting it to a kernel paid by the old only is worse than DIA** and gives negative response.

## Surprising prediction (S)
Followed with the fluid, the time a swirl keeps a poke doesn't change if every larger swirl is removed (smaller ones held fixed). Usual closures let comparable and larger strain shorten it. **My own C = 1.19 counts against it**, within S's other assumptions.

## Reach, limits, kills
Reach: A and B take shear, rotation, walls and 2-D/3-D unchanged in principle (operators on fields); none has been solved for any flow. S reaches box turbulence only. Exact limits: no viscosity and zero stress untested; without shear only S has been worked (box); frame change exact in A, B.
Terms vanishing in plain shear: not worked out.
- Kills S: grip time changing when larger swirls are removed; its box constant already misses.
- Kills B: a DNS shell budget with sizeable upward return (EDQNM-type estimate here: 0.18); a decaying box where crowds die.
- Kills D: no matching U gives non-negative averages and energy together.
- Kills the core: in a solvable momentum model with independent-looking slices, the old's dependence on a changes the answer at leading order with no size-ordering that removes it.

**PARKED on a derivation:** how a larger slice ends the grip of an already built triad (its strain, not its carrying) without expanding N once more. Without it S stays short and A stays a ladder. I did not try a repair after seeing the numbers.

## Forms tried: 6
A-differential (seed F1, noise added); A-finite slice (seed F2); B (kept, weak: no upward return); D (not computed, choice open); S (1.19); S-M (1.41). All-pairs damping was not computed as a form (sweeping); it appears only as the oscillator comparison. Prior art from memory, unsearched: DEM, quasilinear and generalised-quasilinear hierarchies, McKean mean-field, EDQNM, backscatter (Leslie and Quarini). No novelty claimed.

## Scripts (this directory)
`box.py` (control), `formS.py` (constants), `extra.py` (shares, oscillator), `chk.py` (cutoffs). The like-size share drifts with the cutoff (rounding at very large wavenumbers); the rest to the digits shown. One code each, not replayed.
