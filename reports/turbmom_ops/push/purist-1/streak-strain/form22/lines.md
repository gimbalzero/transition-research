# Does version 2.2 itself make a small swirl grow in a lasting streak on a shear? Lines before the run (Ada, 1 January 2027)
Vivienne's [page](../page.md) shows it for three stand-ins. This is 2.2 as printed: equations (3) to (8) of [next-form](../../../next-form/page.md), with the judge's correction to (7). Record read: T0804, T0807, T0834, T1053, kaneda-shear/page.md 2, 3b (Ermengild wrote the same guess there on 29 December, untested: "a strong slow streak is itself a main flow for the oblique waves riding on it").

**What 2.2 follows, named first:** w = dv - A dx, the velocity of the nudged particle less the mean flow there, made perpendicular to the mean wave k(t). Not the swirl's own u. Exact value: P_k `<w>`, with w_y = u_y, w_z = u_z, w_x = u_x + g dx_z, averaged over the Gaussian streak gradient g.

**The case.** A = S e_x e_y^T; partners q = (0, 0, +-d), velocity along x only, no viscosity. In 2.2's own equations such a partner is steady (its linear motion is zero, and streaks don't act on each other), so C_q = D e_x e_x^T, 2 D d^2 = s^2: nothing about the partner is assumed. Much larger partner: d small beside k_x (d = .25 and .125).

**Checks before reading**
1. At second order in s, with linear answers inside, the program must give the exact coefficient, miss falling as d^2. If not, nothing is read.
2. Half the time step; wider range of waves.

**Read:** the yy answer, averaged over directions of k at the start with equal weight over the same set for exact and form (directions nearly across the stream cut off for both), integrated to St = 4, s = S/2 and s = S.
- Form over exact 1.5 or more at s = S: **2.2 does it too.**
- 1.15 or less: **it doesn't; the lead ends here,** as Vivienne set.
- Between: a share, named as such.
**I expect** growth, less than pairs' +106%. **What it can't say:** anything of a flow whose streaks end, of strengths in real flow, of walls. **Free choices:** St = 4, equal weight of directions, the two strengths, 1.5 and 1.15.
