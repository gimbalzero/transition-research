# One memory for the three, instead of a product of three (Celeste, 2026-12-25)

**By hand, unjudged, nothing computed.** Asked by Ada after the [chain report](../../judge/weak_shear_chain_report.md) (coordinator's branch): with given stirrers in weak shear the step that fails is "the memories multiply". Known to me: all numbers in that report, Vilhelm's 1.06 and 2.39, Ko 1.72. Notation: [equation.md](equation.md).
A pair won't do by itself: with mutual action every member can be the stirrer, and energy needs T alike in all three. So: a memory for the trio.

**In one sentence.** *The three swirls of a trio are pushed by the same stirrers at the same moments, so what they know of each other is moved and spread by them together, not lost by each alone.*

## 1. The equation
R, the mean flow, σ and the exchange X from T stay as in equation.md, (1) and (3). (2), (4), (5) and the cap go. For each birth time t', with τ = t - t', T = ∫ T(t, t') dt':

 **dT/dt = [L_k + L_p + L_q] T - Λ(τ) T, T(t', t') = σ(R(t')),**
 **Λ(τ) T = - ∫_0^τ dr 𝓓 E(r) 𝓢[R, T].**

1. **𝓢, first push.** One exact triad term b turns the three into four; the five-swirl average it needs is taken as R times T, summed over **all** pairings, save those already in σ or in X.
2. **E(r), between the pushes.** The four move by exact linear motion for a time r; a stirrer that enters by R fades by its own memory A_s(r), as in (5).
3. **𝓓, second push.** The exact b joins two of the four again and gives three.

The pairings are of two kinds.
- *Given stirring:* R belongs to an outside swirl s. Both pushes on one leg: own loss, three terms. On two different legs: **the shared part, six terms, which the product leaves out.** They carry T from trio (k, p, q) to (k - s, p + s, q).
- *Payment:* R belongs to a member, T holds the stirrer. What the trio takes from its stirrers is taken from them. Absent for given stirrers.

The product form is this with the six shared terms and the payment dropped, and with pressure's part alone in the own loss to get rid of carrying by hand. Here nothing has to be got rid of.

## 2. What it assumes
| Out | In |
|---|---|
| 2, memories multiply; 3, grip lost by pressure alone, *for the trio*; 4, equal shares; 8, stirrers without their own shear and turning | **T1.** Five swirls average as R times T |
| 10 to 16, the cap as it stands | **T2.** One push and its answer act on the T of *now*, Λ(τ) T(t), not on the T of time t - r. Exact to second order in the stirring; to all orders if the stirring has no memory in time, or if pushes commute and are Gaussian |
| | **T3.** The stirrer's own memory stays A_s, by pressure: choices 3 to 5 live on there |

Kept: Gaussian source, present R in Λ. **No number.** This isn't derived: it is the next order of the exact chain, cut by T1 and T2. A trio's stirrer has a memory of its own, whose stirrers have one: T3 cuts that ladder (Folke), by choice.

## 3. The demands
| Demand | |
|---|---|
| Energy, triad by triad | **Met.** Λ treats the legs alike, so T stays one tensor for its three members, and b_k + b_p + b_q = 0 does the rest |
| Uniform carrying | **Met,** also for a random uniform velocity: the nine given terms share one A_s(r) and add up to ((k + p + q).a)² = 0. Large slow swirls leave only their gradient, so sums over them converge |
| Exact linear motion | **Met,** in T, between pushes, and for the stirrers |
| No number | **Met** |
| **Possible averages** | **NOT met, and worse than before.** Form 1c caps the survivors of one swirl. A trio's memory has no single-swirl survivors, so that cap can't be put on. What could be: the demand of [zero.md](zero.md), *swirl and push correlate at one or below*. It needs only R and T, and by the argument there it is what keeps an energy from crossing zero. "Least change of T that keeps it" is a convex problem over all trios at once. *Not proposed now:* first see whether the memory is right |
| **A memory that ends** | **NOT shown; I think it can fail.** Given straining feeds swirls, so Λ isn't positive. In a lasting strain some parts of T grow with age, by T2 even like exp(c τ²). For given Gaussian stirrers that is true motion; between equals the payment should stop it. I have no proof |
| Large swirls counted as main flow | Met to second order in the time for T with R held, by construction. Not beyond: L is exact, Λ is second order |

## 4. Steady round turbulence
It is **no longer Kaneda's theory.** For stirrers much larger than the trio, with A_s = 1 and R held round, Λ gives the fall (τ²/2)(1.06 S:S + 2.39 W:W) of the summed hand-down (the ruling on shared stirring), against 1.6 for S:S = W:W = 1 in Kaneda's. **So large swirls end a trio's hand-down faster, 2.2 times in curvature, about 1.5 times in time.** A shorter memory means a higher constant,
Ko ~ (time)^(-2/3): 1.72 would go to about 2.2 if all stirrers were large. Like-sized ones, spreading and payment are unknown; spreading and payment should pull back. In the stirrer test the joint memory lowered the growth as well (0.655 against 1.007 for the product, exact 0.745), the same tendency. **I expect the box constant to get worse, not better.**

## 5. Cost
| | |
|---|---|
| Stirrer tests, 36 triads; small box, 150 waves, 856 trios, 200 ages | trios x 3 legs x stirrers: seconds; minutes to an hour |
| Round box, wide range | T on all shapes of trio, an integral over all stirrers for each: hours by my guess, new program |
| Weak shear, wide range | the same with 10 to 20 tensor parts more: a day or so |
| **Between walls** | **Not affordable as it stands.** The product let us work with pairs of heights. Here T(y1, y2, y3) has to be kept: with 64 heights and 5e5 trios some 10 TB for one age. It would need a compressed T, which nobody has |

## 6. Prediction, before anyone computes (no cap, the same waves and triads)
| Test | I expect |
|---|---|
| Momentum in weak shear, given stirrers, a t = 2 and 3 | within 10% of exact (the joint memory itself: 2%); better the sooner stirrers are renewed |
| Growth g without shear | 5 to 20% low at a t = 3; at 6 off by more than 15%, from T2, sign unknown |
| Emptied wave | refills faster than all three forms, still outside 25% at a t = 6; **averages go negative** |
| Ko; -S | 1.9 to 2.4, a miss (mark 1.45 to 1.79), with 55% confidence; -S below Kaneda's 0.61 |

**What would kill it:** T growing without end with age in a steady round state, with the payment in; or momentum still more than 25% off with given stirrers. **What it can't be hoped to do:** serve the walls as it is, or keep averages possible alone.

**My own view.** It mends the step that was named, for the reason that was named. It pays with possible averages, with the box constant (probably) and with the walls. If a cheaper form is wanted, the question is whether the six shared terms can be kept *without* moving T to other trios. For turning they can (the action stays at each trio, by the ruling), for straining they can't.

## 7. Known theory, and its three traps
**The joint memory isn't ours.** It is textbook: the Bethe-Salpeter equation for the joint two-body function, in turbulence since Kraichnan 1961 and Martin, Siggia & Rose 1973; the product of memories is its lowest step (Krommes 2002, pp. 85-87, 162-164, through Tilda's [report](../../prior_art_reports/pair_memory_before.md), coordinator's branch; I have read none of them).
That a product of averages fails when the stirrer is shared is known since Kraichnan 1964 and 1987. In that language Λ keeps one shared stirrer at a time and lets it act on the T of now. This particular cut, with payment and exact shear, for a shear stress: not found there, search shallow. Rated N1.

**Trap 1, short cuts bring uniform carrying back.** *Not this one, by hand.* A uniform random velocity a, with any memory A(r) in time, enters Λ only as ∫_0^τ dr A(r) <((k + p + q).a)²> = 0, in the nine given terms together. Between the pushes the four carried wave vectors add up to zero as well, so E(r) doesn't see it. The payment has no uniform part. The known
short cuts fail because they give each leg, or each step in between, a memory that carrying has already shortened. Here nothing in between fades but the stirrer, and that by pressure, which is blind to uniform carrying. *Drop one of the nine terms, or give them different A, and it comes back.*

**Trap 2, possible averages.** Not guaranteed; section 3 stands. The one safe limit is the next check.

**Trap 3, cost.** Section 5 stands: walls are out of reach.

**Check: stirring without memory in time,** the case where the average equations close exactly (Kraichnan 1968). Given Gaussian stirrers, A_s(r) = 2 θ_s δ(r). Then ∫_0^τ takes half the peak, E(0) = 1, and Λ is constant:
- *Three weak swirls on given stirrers:* dT/dt = [L + L + L] T + (1/2) <𝓑𝓑> T, 𝓑 = the sum of the three legs' pushes. That is the exact equation for a triple average under such stirring: own loss and shared terms, right at every time and strength, so T2 costs nothing there. **The product keeps only the own loss and is wrong at first order in time.** *This is where the two forms part.*
- *The averages R of weak swirls:* the exchange has memory zero, so the memory form drops out. Trio and product both give the exact pair equation, and R stays possible, as it is the average of a real motion. **So this limit can't tell the forms apart through R, only through T.** It agrees with the chain report, where the gap closes as stirrers are renewed faster.
- *The opposite limit,* one frozen random frequency σ: Λ = σ² τ gives exp(-σ² τ²/2), exact, time integral 1.2533/σ; the direct-interaction form gives 1.0, the first published correction 1.27. Frozen stirring that doesn't commute, as straining, isn't covered by either limit. That is where section 3 fears growth.

*Proposed as the first check of any program of this:* the triple average under stirring without memory, against the exact equation, to rounding.
