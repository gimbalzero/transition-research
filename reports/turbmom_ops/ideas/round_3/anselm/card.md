# Card: a kick shared is not a memory lost (Anselm, round 3)

2026-12-25. Unjudged, screen-grade, paper only. Pages: [core](core.md), [equations, predictions, results](equations.md). Scripts and logs: `validation/turbmom_v2_shared_kick.py` (first, numerically unsound),
`validation/turbmom_v2_shared_kick_whole.py` (use this one).

## In one paragraph
Swirls exchange motion through a relation of three. That relation, not the single swirl, has a memory. Kicks from all other swirls wear it away, but only by the part its three members don't share. This removes the sweeping problem by itself and
makes memory finite with no number put in. **It stops one step later:** the principle needs the life of a *kick*, and that belongs to a relation of four. Three ways of closing this step give Ko 1.39, 1.53 and 2.21.
One lies in the measured range. I can't say from the principle that it is the right one, so **the principle does not yet give a number.**

## Core
- The nonlinear term acts on a product of velocities as a sum over its members. Wear is the variance of the sum, not the sum of variances. Uniform carrying: zero, exactly.
- The kicks are made of the flow's own motion, so nothing from outside enters.

## Equation
 dT/dt = sigma(R) - M T - viscosity, M T = -∫ d^3l tau_l < (A_k+A_p+A_q)(l) (A_k+A_p+A_q)(-l) > T
T the three-swirl relation, sigma its exact Gaussian source, A what a kick does to one member, tau_l the life of a kick.

| | Exact | Assumed | Chosen |
|---|---|---|---|
| all forms | energy from T; sigma; sum over members; viscosity | kicks come from strangers and are short-lived | state steady over the memory; one life per kick, whoever it hits; how that life follows from T |
| A, B | | | also one time per triad |
| A, C | | | kicks carry (with pressure) but don't stretch |

Numbers in it: 2, 3 (or 3/4) and pi, from geometry and counting members.

## Results, round turbulence without mean flow
| Form | Kicks | Relation | Ko, asked 1.5 to 1.7 |
|---|---|---|---|
| A | carry | one time per triad | 1.81 to 1.86; 2.61 to 2.68; 2.11 to 2.13: **misses**, not converged to 2% |
| B | carry, stretch | one time per triad | no number; memory negative at many shapes |
| **C** | carry | whole | **W1 1.52 to 1.55: holds. W2 2.19 to 2.23, W3 1.38 to 1.41: miss** |
| D | carry, stretch | whole | no number; not converged |

The three lives of a kick were written down and pushed before form C was computed:
- W1: energy a swirl has exchanged over the rate at which that exchange builds up, that is the life of a relation of three.
- W2: three times that. Right for a lone swirl under viscosity.
- W3: three quarters of that. The relation has to hold together with the kick, so it is a relation of four. Right for equal swirls under viscosity. **The best argument, and it misses.**

**Good**
- Sharing works: a member's own wear is 14,551 and grows without end as larger swirls are added (313,787 with a ten times smaller cutoff). With the shared part taken off it is 7.7 and 8.0, the same within sampling.
- Energy is kept triad by triad (2e-16). With carrying kicks M can only wear down, by construction.
- The program gives the published triad constant (0.220 for 0.218); two programs agree to nine digits on the same points.

**Bad**
- The gap above: a spread of 1.6 in Ko between choices the claim allows.
- The full coupling, kicks that stretch, gives no usable answer. Real kicks do stretch. Leaving it out is an assumption with no derivation, and it carries the whole result.
- **The guarantee and the number don't come together.** Form A is the average of a real random process, so round states can't go negative, but it misses Ko. Form C has no such process that I know of.
- States that aren't round: no guarantee in any form. The old difficulty of the eighth form is inherited, not solved.

## What it says elsewhere (argument only, nothing computed)
| Where | Claim |
|---|---|
| Uniform shear | The mean flow is no kick. It tilts and stretches the relation to smaller sizes, where kicks differ more across it; memory shortens that way |
| Near a wall | Motion that passes over both points of a relation shortens nothing; memory follows velocity differences at that height |
| Free layer | The largest relation is as wide as the layer and doesn't settle; T has to be carried as a state of its own |
| Rotation | The members turn at different rates: the relation swings and cancels, useful time m/(m^2+w^2). Not wear |
| Viscosity alone | T dies at nu(k^2+p^2+q^2), exact |

## Weakest point
The life of a kick. In truth the second kick acts on a relation of four that the first has made. Closing at three needs a rule for four, and closing at four one for five. **What is missing is a reason why this ladder may be cut, or a way to sum it.**
Second weakest: kicks that carry without stretching.

## One surprising prediction
Compare triads whose smallest swirl has the same size. **A relation of three nearly equal swirls lives about three times shorter than one whose three waves lie nearly in line** (form C, relation over source: 0.26 for wave numbers
1, 0.85, 0.85; 0.79 for 1, 0.55, 0.46). The usual closures add up three rates and give 1.2 for the same two shapes. A ratio near 1.2 in simulated box turbulence would count against form C. The ratio doesn't depend on W1, W2 or W3.

## Not done
- **Weak uniform shear.** The brief asks for it after the box. Its number would carry the same open factor, and the relation without roundness has many more parts. I stopped here rather than compute with an unsettled life.
- Walls, rotation, free layers: words only. Core 2 (longest memory positivity allows) and core 3 (knowledge moves up): parked, no equations tried.
- Prior art not searched. The shared part is known as a vertex correction in field theory (from memory). I claim no novelty.

## For whoever tests this
- **Independence of the core isn't proven.** I worded it before reading the archive, but the push hook refused the command and I didn't notice; it was saved after I had read. See the note in `core.md`.
- W3 was thought of after I had seen a (faulty) 1.95. The numerics of form C were changed three times after seeing numbers, for drift with the grid; the form itself wasn't.
- First things to attack: the least-squares solution (equation missed by 2 to 9%), and whether stretching can really be left out.
