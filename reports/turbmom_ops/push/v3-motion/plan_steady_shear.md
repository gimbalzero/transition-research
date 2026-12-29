# Plan: does a shear flow have an exact steady motion that makes its own small sizes? (Ealhswith, 29 December 2026)
**Status:** draft for a colleague to break, then a judge (gate). No code yet, no run.

**Why now.** In a heated layer one steady exact motion, box held fixed, grows ever smaller patterns near the walls, carries heat nearly as turbulence does, gives the turbulent mean temperature, and at strong heating hardly depends on its box ([Motoki and others 2021](friction_of_exact_motions.md)). If a shear flow has such a motion, version 3's questions on box and higher speed have a physical answer. Nobody seems to have looked (two searches, not exhaustive).
**I reverse my decision** in [friction_bound.md](friction_bound.md) not to build a solver. It leaned on a guess, that a branch followed smoothly doesn't sharpen by itself. The heated layer is a counterexample to that guess.

## What is followed, fixed beforehand
Plane Couette flow. The steady motion of Nagata (1990) and Waleffe (2003), with its two symmetries (shift and reflect; shift and turn). **Upper branch**, box fixed in half gaps. *Why this family:* it is the one the question names (published, exact, steady, upper branch open above Re 400). That is a choice of what to test, not a claim that this motion is turbulence.
Three boxes (wave numbers along x and z): A (0.577, 1.150), the published box of lowest speed; B (1, 2); C (1.14, 2.5), both with a published lower branch.
Re = half the speed difference times half the gap over viscosity: 250, 400, 600, 900, 1300, 1800, 2500. The nearest benchmark row is at 3000; every solve goes through the row guard.
**Turbulence of the same box:** one time run per box at 400, 900, 2500, same program, made and read only after the steady motion of that box is finished and stored.

## Program
Steps of `src/turbmom/chdns.py` with moving walls (`programs/couette.py`), net raised to degree 48 or more; Newton's method on "the state after time T equals the state", inner solves by a Krylov method, symmetries imposed.
Checks before anything is read: the published lowest speed of box A (127.7) within 1%; wall shear 1.809 there within 1%; the published upper-branch wall shear at Re 400 in box A (3.43 +- 0.05, read off a figure) within 3%; energy in equals heat within 1e-4; residual 1e-8; two nets within 2% in wall shear at every Re that is reported.

## Lines
| | Question | Line | Then |
|---|---|---|---|
| S1 | Does the friction keep up? p in C_f ~ Re^(-p) over 250 to 2500, against the same number from the box's turbulence | within 0.1 of it in at least two boxes: **yes**. Larger by 0.2 or more in all boxes followed: **no**. Else open | no: this family is closed, and version 3 follows no other branch without a derived reason |
| S2 | Does the box matter? | C_f of the three boxes at 2500 (or the highest Re all reach) within 5%: **no**. More than 10%: **yes**. Else open | yes: even if S1 holds, the motion can't be the law without a rule for the box |
| S3 | Does it give the mean? Only if S1 is yes | rms miss of U(y) from the box's turbulence, over the gap, at most 2% of the wall speed: **yes**; above 5%: **no** | yes with S1 yes and S2 no: a candidate for version 3; next its rule, other flows and its cost, each with a page of its own |
A branch that folds back or can't be continued before Re 1000 counts as "ends at Re ...", and its box leaves S1 and S2. With fewer than two boxes left: open.
No number found here shapes a form or a rule.

## What it can't show
That such a motion is why turbulence has its mean; which motion counts among many; anything at higher speed or in another flow; a logarithm (the gap is about 200 wall units at most).

## Cost, estimated, not timed
Below Re 1000 minutes to an hour per solve on four cores; at 2500 perhaps 5 to 20 core hours. In all 50 to 150 core hours. **Two stages:** stage 1, box A to Re 1300, at most 15 core hours, then a look at whether the branch goes on at all. Stage 2 only after that, with the measured cost. Every state saved; runs resumable.
