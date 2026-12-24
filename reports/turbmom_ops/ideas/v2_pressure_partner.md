# Version 2: pressure as a partner of the swirl (2026-12-24, paper, unjudged)

> **Judge: UNSOUND as a rule with mean flow or walls; Ko without walls is right and misses** ([report](../judge/version2_rotation_and_shear_derivation.md)). What decides: the partner isn't carried by the flow, so the exchange depends on a uniform velocity, which breaks
> requirement R1; "same proof" fails; the return of motion is assumed, not derived from the pressure rule. Refuted: this closed combination without walls. The idea that pressure holds and returns motion is neither
> dead nor supported. May be said: "Without walls and mean flow, this memory with return gives Ko 1.81 to 1.82, outside 1.5 to 1.7." The choice against Kaneda's rule isn't justified as written.

**Pushed before the checks are computed.** Results go below the line.

**In words.** *Pressure takes motion out of a swirl and holds it for as long as the swirl that stirs keeps its own grip. Until then it can give it back. Only what outlives that is lost.*

## The rule
Beside each swirl v stands its pressure part w (one for each stirring wave a):
 dv/ds = L v - C^H w - V v,  dw/ds = C v - (loss of the stirrer) w,  C = the pressure operator of the [seventh form](v2_equation_7.md), with its factor 1/2 in C^H C.
- The coupling C, -C^H conserves; only V and the stirrer's loss take away. So the pair decays, and M^(-1)(2H)^(1/2) from [the structure between walls](v2_linear_motion_between_walls.md) can be used on swirl and
  partner together, reading only the swirl. Energy, positivity, walls, shear and rotation: same proof.
- The swirl's memory follows: dG/ds = - ∫_0^s K(s-r) G(r) dr, K(s) = mean of C^H C times the stirrer's memory G_a(s). It starts flat.
- Against the seventh form (dG/ds = -[∫_0^s K dr] G(s)) both agree at short lags and differ later: here the partner gives back. Both are used in the literature for memory equations; here the choice is made by the
  demand that operators, shear and positivity go together, not by data.
- "Loss of the stirrer" is again a memory with its own partner. Exactly kept, that is a ladder without end; the checks below use the full G_a.

## Checks, fixed now
1. A made-up pair with shear: exchange read on the swirl never negative (above -1e-10 of its largest value); without shear equal to the real part of the read M^(-1) within 1e-10.
2. The program gives Kaneda's 1.72 within 1% when his rule for G is put in.
3. **Ko between 1.5 and 1.7.** Not known beforehand.
4. Only if 3 holds: the box.

## Said beforehand
If 3 fails, this rule is out as it stands. No factor will be put on K. Without walls it is close to known ground (a memory function of Mori's kind); no novelty is claimed there.

---
## Result

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_pressure_partner.py`.

| Check | Result |
|---|---|
| 1. Never negative with shear; exact without | holds: 36 cases with shear, 1e-15 without |
| 2. Kaneda's rule in the same program | holds: 1.731 |
| 3. Ko 1.5 to 1.7 | **1.82 (both time grids): FAILS** |
| 4. Box | not run, as fixed beforehand |

The rule as it stands misses its mark by 7% of the upper end. No factor is put on it. What it has that Kaneda's rule hasn't: shear, rotation, walls and operators inside the exchange with averages that can't go
negative. What it lacks: the right constant, and a finite way to write the ladder of partners between walls.
