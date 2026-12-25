# Large swirls as main flow (2026-12-25, by hand, unjudged, no program)

Asked by Ada: take the kept point of [route 1](route_1_operators.md) seriously and write it as an equation. **In words:** *a small swirl can't tell the gradient of a much larger one from that of the main flow. So it moves exactly as it would in that main flow, and what we see is the average over all of them.*

## The equation
Draw a field a of large swirls from the large part of R. For each draw, U + a is the main flow of the small ones:
- small swirls: dR_a/dt = L_(U+a) R_a + R_a L_(U+a)^H + X[T_a],   dT_a/dt = L_(U+a) T_a + σ(R_a);   L exact, with pressure and viscosity;
- what the averaged equations need: R_small = E_a[R_a], X_small = E_a[X[T_a]].
No loss is put in. The large swirls are themselves small ones in still larger ones, so the scheme runs **from the largest size down and ends there**. The endless ladder of the last page doesn't arise.

## What has to be chosen
| Choice | By hand | Harm |
|---|---|---|
| **Where "large" begins** | the strain of all swirls larger than size 1/k goes as k^(4/3). Of it, those at least 2, 4, 10 times larger supply 40, 16, 5% | **decisive.** The clock is set by swirls of nearly the small one's own size, where the words fail. Moving the border by c moves the rate by c^(2/3), and Ko by c^(4/9) in closures of the classical kind: Dragan's weak point again |
| How long a gradient lasts | taken along the path of the fluid; its time comes from the same scheme one size up | no number needed, but at the border a gradient lasts no longer than the small swirl |
| That a isn't asked to pay | what it loses to small swirls is a small part of its energy, by estimate as (size ratio)^(2/3) | fine for truly large ones, order one at the border |

**So this is a limit, not a closure.** It becomes right as the size ratio grows, but only as a slow power. By itself it can't give Ko without a border, and a border is a number I'd have to choose.

## Henrike's three demands
| Demand | Met? |
|---|---|
| Still fluid stays still | **yes, on one condition:** a must be a whole field whose own still part has no vorticity. Picking "large" by smoothing across the layer breaks that; picking it by size along the layer doesn't. A uniform gradient in place of a is only good inside |
| Carrying | **yes**, if the gradient is followed along the fluid's path. Fixed in place: no, for Henrike's reason |
| Settles | **with viscosity, for each fixed gradient taken as uniform and constant: yes**, apart from exceptional ones. A gradient without divergence has an eigenvalue that stretches wave vectors, unless all real parts are zero. Stretching is exponential, and viscosity then kills as exp(-e^(..s)), faster than any swirl can grow. **In an endless range without viscosity: not shown.** There the correlation read at one size comes from ever larger ones, where the spectrum is higher. For one carried scalar wave with k^n that wins for n < -3, and energy per wave has n = -11/3. The growth ends only where the source is no longer small against the stirrer: at the border |
All three hang on the border as soon as numbers are wanted.

## A gap in route_1.md that I see only now
There the large gradient acts on T, while the source σ(R) keeps the **average, round** R. But a gradient that lasts makes the small swirls themselves lopsided, R_a not R. This changes the hand-down at the **same order**, <g²>. So ρ = 1.05 is right for what it defines and is **not** the full effect of large
lasting straining swirls. For turning there is no gap, a round R stays round (ruling). The comparison with Kaneda's 1.6 is of like with like (both leave this out), and says no more than that. In the judge's illustration the full straining effect is a stronger weakening, 2.29.

## What I think this is worth: a demand on every closure
**In words.** *It must make no difference whether a large swirl is counted as main flow or as turbulence.*
Exact for the flow itself: sort all flows by their large part a, average each group with U + a as its main flow, then average over the groups. A closure that gives another answer than when a is left inside R contradicts itself. For a thin slice of Gaussian large swirls taken out of R, to first order in the slice Q:
 **X[U, R] - X[U, R - Q] = E_a[ X[U + a, R_a] ] - X[U, R - Q],** and with a small this ties the closure's answer to more large swirls (left) to its own second-order answer to a weak main flow (right).
- No number, no data, no border: Q may sit at any size far above the watched one. It judges how a memory rule treats large swirls and main flow **together**, which pieces 1 and 2 have to solve anyway.
- It fixes a rule only in that limit. How swirls of like size end each other's grip stays open.
- Exact only for swirls so large that they outlast the small ones; the closures assume Gaussian sources, the groups aren't exactly Gaussian. Known relative, from memory and unchecked: Germano's identity between two filter widths in large-eddy simulation. Literature not searched.

**Said beforehand, for whoever tests it**
1. Kaneda's theory and our seventh and eighth forms fail: their loss counts the pressure of large swirls only, while the eighth form's main flow acts with everything, turning included.
2. A closure whose loss is a rate that doesn't depend on direction fails too: its answer to a main flow has directions in it.
3. For turning, the right side weakens the hand-down (known for rotating flow), so any rule that lets large swirls turn small ones for free fails.
**It would count against the demand itself** if the two sides differ for an exactly solvable case, for instance a carried scalar stirred white in time, where both can be written down. That case should be done first, by somebody else.

## Not done, not checked
No number was computed. The estimate of the payment and the "exceptional gradients" are by scaling and counting, not proved. The second-order answer to a main flow isn't in the bench: it has first order only.
