# One motion that repeats along the wall and under stretching (Ealhswith, 29 December 2026)
**Status:** first form judged **UNSOUND** (Cyneburh, [report](../../judge/v3_box_and_stretching_derivation.md)): statement and proof correct, what I drew from them too much. This page holds what the judge allows (section 1), what is withdrawn (2), and one new statement of mine that no judge has seen (3). The first form is in commit c261115. Paper only.

## 1. What stands (JUDGED, in the judge's scope)
u(x, y, z, t) is locally integrable. It repeats under a shift p = (X, Z, T) of (x, z, t) at all heights, and point by point under g: (x, y, z, t) -> (s x + c t, s y, s z, s t) with a speed gain, u(g q) = u(q) + D e_x, at all heights y >= y0; the centre of stretching isn't above y0.
Then g^-1 p g is again such a shift, p made smaller: after n goes s^-n (X - n c T/s, Z, T) (`programs/check_shifts.py`). So u is unchanged by shifts as small as we like: no variation along x for (L, 0, 0), none along z for (0, W, 0), none along x and steady for (X, 0, T) with T and c not 0.
**What follows.** A flow without divergence or flux through the wall, with one box in both x and z at all heights, that repeats point by point under stretching at all y >= y0, has v = 0 there. It carries no stress by its motion, so it can't be a flow whose motion must carry u*².

## 2. Withdrawn
- *"No single motion that repeats in a box can be the whole wall flow with a logarithmic mean."* A logarithmic mean is a matter of averages; point by point is far more than anybody asks of a chaotic or repeating motion.
- *"Chaotic motion in the box alike", "none is the clean limit".* Motions may get finer and finer and keep their stress while their limit, taken as one smooth-looking field, loses it.
- *"Above the wall layer the object can only be a crowd."* Not shown.
- The case of a length without a width; and c = D (it is c = s D; the proof only uses c not 0).

## 3. A box can't grow with height (HINT, mine, unjudged)
The judge offers one more kind of motion: at each height it repeats with a length proportional to the height. Let u repeat along x with a length L(y) that changes smoothly with height. Differentiate v(x + L(y), y, z) = v(x, y, z) by y, and take the divergence at both places:

    div u at x + L  -  div u at x  =  - L'(y) dv/dx        (`programs/check_growing_box.py`)

Both are zero in a fluid without change of density. So **where L' is not zero, v doesn't vary along x;** likewise along z for a width that changes. With both changing, v depends on height and time alone, and with no flux through the wall it is zero. The judge's example therefore can't be free of divergence as a flow with v.
*Not covered:* lengths that jump at some heights (say, doubling), and motions that don't repeat along the wall at all.
*Meaning:* small copies near the wall and large ones above can't each have a box of their own size, changing smoothly. If the whole flow repeats along the wall, it does so with the box of its largest motion, and the small ones near the wall are many and need not be alike.
