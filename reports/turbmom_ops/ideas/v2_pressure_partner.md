# Version 2: pressure as a partner of the swirl (2026-12-24, paper, unjudged)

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
