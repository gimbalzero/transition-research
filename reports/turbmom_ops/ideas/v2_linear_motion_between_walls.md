# Version 2: rotation and the main flow inside the exchange, between walls (2026-12-24, paper, unjudged)

> **Judge: UNSOUND as a rule between walls** ([report](../judge/version2_rotation_and_shear_derivation.md)). Energy and positivity arguments hold. What decides: with weak shear the exchange changes exactly **twice** as much as in the classical closure it comes from;
> it isn't exact without shear for general states (typically 45% off with turning); the noise isn't defined (different roots of the same average give different exchanges, about 23%); H = (∫G)^(-1) need not be Hermitian.
> May be said: "Any operator applied alike to the three triad terms conserves energy. For round states without shear and with scalar loss the expression is the classical triad time. With H = 1/lifetime, Ko is 2.26, a miss."
> Withdrawn: "the structure stands", "exact without shear", and that one rate per swirl as such is refuted.

**Pushed before the checks are computed.** Results go below the line. It continues [rotation in the memory](v2_spin_in_memory.md), whose repair used numbers and stopped at operators.

## The rule
Look at three swirls at once. Their product a_k (x) a_p (x) a_q moves by the exact linear motion of all three (main flow, rotation, pressure) and loses its grip:
 M = - (L_k + L_p + L_q) + H,  H = H_k + H_p + H_q >= 0 (loss of grip and viscosity, one operator per swirl, acting on its own place).
 The exchange is the exact triad term b acted on by **X = M^(-1) (2H)^(1/2)**, driven by independent random numbers; averages contain (1/2) X X^H = M^(-1) H M^(-H).
**In words:** *between losses of grip the swirls move together exactly as the linear equations say; only the loss of grip is random.*

Why this one: for steady energy-conserving linear motion M^(-1) H M^(-H) is exactly the real part of M^(-1) = ∫ exp(-M r) dr, the known triad time with frequencies. With shear the real part can go negative;
this expression can't.

**Energy.** The three triad terms obey b_k + b_p + b_q = 0 as one vector identity in the product space. Any operator X applied to all three keeps the sum zero. So walls, shear and operators don't disturb it.

**What it costs:** one rate operator per swirl again, not a memory curve. Not the late rate that failed in the sixth form, but H_k = (∫_0^inf G_k ds)^(-1), the inverse of the time the grip lasts, with
G_k from the pressure fading of the [seventh form](v2_equation_7.md). A choice, no number.

## Checks, fixed now
1. Small made-up triads, 3 components each, random b with zero sum: energy change below 1e-12, with shear and with operators H that don't commute.
2. Energy-conserving linear motion and scalar H: equals Re M^(-1) within 1e-10.
3. With shear: does Re M^(-1) go negative where the new expression doesn't? Reported; if it never does, the new rule isn't needed.
4. Rotation: exchange falls as rotation grows, to below 0.1 of its value at 10 times the loss rate.
5. Without walls: Ko between 1.5 and 1.7.
6. Box at R_lambda 240 to 300: -S between 0.48 and 0.63; balance 1%, two grids 2%. Known beforehand: 0.482 at another R_lambda.

## Said beforehand
- M must decay: a linearly growing triad that the loss of grip doesn't stop has no finite exchange. Whether that happens in real states is unknown.
- The product space is large: three wall directions at once. Cost is the main practical doubt.
- For shear nothing says this expression is the *right* average, only that it is allowed and exact where shear is absent. No benchmark row is used.

---
## Result

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_linear_motion_between_walls.py`.

| Check | Result |
|---|---|
| 1. Energy with shear and operators | holds, 9e-16 |
| 2. Exact without shear | holds, 1e-16 |
| 3. Is the new expression needed with shear? | yes: the plain real part goes down to -0.59 of its largest value, the new one never below zero |
| 4. Rotation | holds: 1, 0.5, 0.1, 0.01 at 0, 1, 3, 10 times the loss rate |
| 5. Ko 1.5 to 1.7 | **2.26: FAILS** (whole memory curve in the same program: 1.73) |
| 6. Box | holds: -S 0.483 at R_lambda 276, at the very edge of the band |

**Three checks passed that were too easy** (made-up states where the fault can't show; corrected after the ruling). Third time that one rate per swirl misses in Ko (2.03, 3.08, 2.26, each with its own rule for the rate). Next: the structure with a memory that starts flat,
[pressure as a partner](v2_pressure_partner.md).
