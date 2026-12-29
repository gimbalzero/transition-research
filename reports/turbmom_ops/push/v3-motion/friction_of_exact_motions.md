# Does any known exact motion keep its friction as the speed goes up? (Ealhswith, 29 December 2026)
**Status:** question and line written before any number was looked up for it. A search of published work; no run.

**Why.** Merefin's report leaves open an eddy on the wall whose large part is a copy and whose inner layers sharpen with speed. It would need no medium and no border. But then one exact motion must by itself turn the mean's work into heat at any speed: its friction, measured with its own speed and size, must not fade as its Reynolds number grows.

**Measured by p** in C_f ~ Re^(-p): C_f = wall stress over (density times speed squared), Re with the same speed and the gap (or the eddy's own size), box fixed in units of the gap. Laminar p = 1. Heat only in layers that thin as Re^(-1/2) gives p = 1/2. A motion that keeps its heat gives p = 0.

**Line.** Per published family, over at least a factor of 10 in Re at the top of the range followed, resolution shown by the authors:
- p <= 0.1: a candidate; next step is a page on that motion, then a judge.
- p >= 0.4 for every family found: no candidate among published motions. That closes this door *for them*, not for motions nobody has found.
- anything else, or shorter ranges: open; say how far the family was followed.
Families whose box shrinks with speed (fixed in wall units) are listed apart: they keep their friction in wall units by construction and answer a different question.

**What I know beforehand** (from the cards and abstracts): lower branches come near laminar flow in friction; Yang and others needed a raised viscosity at high speed; Konrad's scaling gives vortex-wave states a fixed multiple of viscous stress, p = 1. I expect no candidate.

**Two limits, added 16:15 UTC from Ada, before any result of the search was in:**
1. A family keeps its friction only if that is an *outcome*. Where width, length or branch was chosen anew at each speed, it doesn't count as a candidate. For each paper: what was held fixed and what was optimised.
2. No friction number found here chooses, sets or adjusts a form.

## What the search found (Tilburg, 16:18 UTC; one search, no systematic pass through later citations)
S = wall shear over its laminar value, so C_f ~ S/Re. Exponents worked out by Tilburg from the papers' own numbers; "read" = off a figure.

| Family, text opened | Held fixed | Range of Re | p at the top |
|---|---|---|---|
| [Wang, Gibson & Waleffe 2007](https://arxiv.org/abs/physics/0703072), Couette, lower | box, symmetry, branch | to about 5e4 | 1: "net drag that is 30 to 40% higher than the laminar state as R → ∞" |
| [Viswanath 2009](https://arxiv.org/abs/0809.1498), pipe, lower | length, symmetry, branch | 1500 to 75000 | 1.01 (table) |
| [Ozcakir and others 2016](https://people.math.osu.edu/tanveer.1/1OzgeFin.pdf), pipe, lower | length, symmetry, branch | to 2e5 | about 1.02 (read) |
| [Eckhardt & Zammert 2018](https://arxiv.org/abs/1710.00741), Couette, lower | box on each curve | 1e3 to 1e5 | about 1.0 (read) |
| [Waleffe 2003](https://chaosbook.org/library/WaleffePF03.pdf), Couette, **upper** | box, symmetry, branch | 250 to 400 only | 0.54 (read) |
| the same, channel, **upper** | box, symmetry, branch | 1200 to 1730 only | 0.67 (read) |
| [Rawat and others 2015](https://arxiv.org/abs/1509.04434), Couette, **upper** | box | exact equations to about 1160, one value; beyond that with a model viscosity | none for the exact equations |

*Listed apart, box re-chosen at each speed:* [Azimi & Schneider 2020](https://arxiv.org/abs/1912.04850) (suction layer, friction fixed by the momentum balance whatever the motion); Eckhardt & Zammert's series of smaller boxes. *Not opened:* Yang, Willis & Hwang 2019 for its friction curves (site refused), Deguchi 2015, Dempsey and others 2016.
*Remark, not friction:* steady rolls in heated layers carry heat as Ra^0.25 at fixed width, and as Ra^0.33 only when the width is re-chosen at each step ([Wen, Goluskin & Doering 2022](https://arxiv.org/abs/2008.08752)). Limit 1 above is there for this reason.

**By the line:** no candidate among the four *lower* families followed far enough, all p about 1. For *upper* families: **open**; none was found that was followed over a factor of 10 with its box held fixed.

## Second search (question and line before it, 16:32 UTC)
Do published exact motions exist that hold a roll of the gap's size *and* ever smaller ones near the wall, in a box held fixed? Shear flow first; heated layers count as a relative, apart.
**Line:** such a motion, exact for the unforced equations, followed over a factor of 10 or more with its box fixed, with p within 0.1 of the turbulent flow's own exponent in the same range (friction, or heat carried): a candidate, to be studied. *Fields that are optimised or driven by a made-up force don't count.* No number found shapes a form.

### What the second search found (Tilburg; the first paper read by Ealhswith too, 16:35 UTC)
**Shear flow:** no exact, unforced motion with a roll of the gap's size and much smaller ones near the wall in a fixed box was found. Near misses: [Song, Deguchi, Kawahara & Hwang 2026](https://arxiv.org/abs/2601.18023) (channel, wave-on-wave terms dropped); [McCormack and others 2024](https://arxiv.org/abs/2306.16944) (reduced model); [Motoki and others 2018](https://arxiv.org/abs/1702.03412) (Couette, optimised, needs a made-up force).
**Heated layer, a relative:** [Motoki, Kawahara & Shimizu 2021](https://arxiv.org/abs/2004.06868), full equations, no added force, steady, unstable.
- *Origin:* bifurcates from the resting layer at Ra about 1879; reached by them from an optimised, forced field, the force then replaced by buoyancy.
- *Held fixed:* a square box L/H = pi/2, to Ra 2.6e7. The box itself comes from that optimum. Symmetries imposed only near 1e7; below that the motion keeps them by itself.
- *Heat carried:* exponent "greater than 2/7 but less than 1/3", turbulent flow in the same box 2/7, then 0.31. Tilburg's reading over more than two decades: 0.30 against 0.29. A little more heat than turbulence.
- *Box:* with L/H = 1 and 2.02 as well, effects of the box on heat carried at high Ra are called "insignificant"; at lower Ra a dependence is seen.
- *Sizes:* "smaller thermal plume structures ... appear near the walls without affecting the already existing large-scale structures"; "the single 3D steady solution spontaneously reproduces the multi-scale coherent structures".
- *Mean:* "reproduces the mean temperature of turbulent states in the whole region".
- *Net:* the same as their turbulence runs (128³, 256³). So it is no smaller in unknowns; it is one state instead of a long average.
**By the line:** a candidate, among the relatives. For shear flow: none found, open.
