# What an exact motion must have at the wall to keep its friction (Wulfhere's argument, checked and written up by Ealhswith, 29 December 2026)
**Status:** waits for a judge. Paper only; arithmetic in `programs/check_bound.py`. Likely textbook in kind (bounds of this sort are old, from memory); no search made, nothing claimed as new.

## Statement
**Setting.** Plane Couette flow: still wall at y = 0, the other wall moving along x; no slip, no flow through the walls, constant density and viscosity, no pressure gradient. A smooth motion, steady or not, with averages < > over x, z and time that exist and don't drift. u is the speed along x measured from the lower wall, v the speed away from it.
Suppose for 0 <= y <= d0, with M and B numbers that may depend on viscosity,

    <u²>^(1/2) <= M,      <v²>^(1/2) <= B y².

Then the wall stress per density, t, obeys

    t <= 1.32 M B^(1/3) nu^(2/3),      provided (3 nu / (2 B))^(1/3) <= d0.

**Proof.** The mean stress t = nu d<u>/dy - <u v> doesn't depend on y. Average it over 0 < y < d: the first part gives nu <u>(d)/d <= nu M/d, the second at most the average of M B y², that is M B d²/3. The least of nu M/d + M B d²/3 lies at d³ = 3 nu/(2 B) and equals 1.3104 M B^(1/3) nu^(2/3).

## In exponents
Hold the walls' speed U and the gap fixed and lower nu, Re ~ 1/nu; let M stay of the order of U and B grow no faster than Re^a. Then C_f = t/U² falls at least as Re^(-p) with **p >= (2 - a)/3.**
| Cross-flow at the wall | a | Friction fades at least as |
|---|---|---|
| no sharpening, B bounded | 0 | Re^(-2/3) |
| a wall layer of thickness Re^(-1/2) under a roll of the gap's size | 1/2 | Re^(-1/2) |
| friction not fading at all | needs a >= 2 | |

B is half the size of d²v/dy² at the wall. By continuity that is the rate at which the wall's own shear changes along the wall, d/dx of du/dy plus d/dz of dw/dy. So a >= 2 asks for shear and pattern at the wall of the size viscosity sets there.

## What may be drawn from it (to be judged)
1. An exact motion in a fixed box whose friction doesn't fade with speed must have a wall pattern that sharpens without end, in the measure B. Whether it is steady, repeats or is chaotic plays no part in this.
2. It is a condition a motion must meet, not a proof that some do or don't.
3. A real turbulent wall layer meets it: there B is of the order u*³/nu². (Its friction fades slowly all the same, as a logarithm; the bound is silent on that.)

## What it replaces
Three sentences of mine that never went on a page or to a judge; Wulfhere broke all three: that steady motions must fade as Re^(-1/2) because heat sits in layers; that repeating motions can keep their friction with a smooth large part, since rolls stir the averaged speed like a dye; and so that the door is open for repeating motions and shut for steady ones. Between walls the supply has to come through the wall layer, however well the middle is stirred.

## Decision that hangs on it (mine)
I don't build a solver to follow one upper family. If it fades, that speaks for one family only. For it to keep its friction its wall pattern would have to sharpen by itself as Re² in a fixed box; then its net grows as a simulation's does near the wall, and it is no longer an object much smaller than the flow.
