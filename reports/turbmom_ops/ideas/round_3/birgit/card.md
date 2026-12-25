# Card (Birgit): a swirl keeps its motion until its neighbour's strain breaks it from inside (2026-12-25, unjudged, screen-grade)

## Core
Carrying a swirl does nothing to its memory, and turning it alone does nothing either. Larger swirls strain it; the strain pumps a tilted wave inside it, and that wave takes it apart. The clock is that wave's growth rate, from
the linear equations (elliptical instability), in place of a turnover time with a fitted constant. Details: [core.md](core.md), written first. Forms and steps: [equations.md](equations.md).

## Forms
Rate at size 1/k: sigma = a sqrt(Q(k)/5), Q = strain squared of the larger swirls (int_0^k q^2 E dq), a = sigma/e of the wave.
- **A, direct drain.** Flux Pi(k) = 2 sigma(k) int_k^inf E dq: the smaller swirls are the waves. 2 assumptions (strain from larger only; all smaller energy in the growing phase), 3 choices, 0 fitted.
- **B, fading of three-swirl correlations.** EDQNM with damping sigma(k) + nu k^2 in place of the fitted lambda. 3 assumptions, 2 choices, 0 fitted.

| | A | B |
|---|---|---|
| Energy | kept | kept, triad by triad |
| Averages negative | E stays positive; no full stress tensor shown | no, in steady state (Orszag 1970) |
| Uniform carrying | no effect | no effect |
| Turning | through sigma, tube by tube; not averaged over directions | the same |
| Wall | only through which swirls exist and viscosity: **no wall law** | the same |
| Viscosity alone | nu k^2 | nu k^2 |

## Results, good and bad
Predictions were pushed before the wave computation. The box and weak-shear numbers were **already worked out when I wrote them down: not blind.**

**The wave** ([floquet.log](floquet.log), [floquet_check.log](floquet_check.log)):

| Prediction | Result |
|---|---|
| P1: weak strain, a = 9/16 | holds, 0.5625 |
| P2: rotation formula (3+2R)^2/(16(1+R)^2) | holds (R = -0.25, 0.5, 1); no growth at R = -0.75, -1.25 in weak strain |
| P3: at e/gamma = 0.63 (round turbulence) within 10% of 9/16 | **misses narrowly**: 0.503, 10.6% low |
| P4: fast extra branch at R = -1 | **wrong.** No growth there. The branch is at R = -1/2 (wave along the axis, rate sqrt(e^2 - (gamma+2 Omega)^2)), checked exactly |

**Box turbulence, endless range** (measured C = 1.5 to 1.7):

| Variant (all listed; none picked) | C with a = 9/16 | C with a = 0.503 |
|---|---|---|
| A, rms strain | 1.33 miss | 1.43 miss |
| A, mean strain (0.886 of rms) | 1.44 miss | 1.55 inside |
| B, damping sigma | 1.11 miss | 1.03 miss |
| B, damping 2 sigma | 1.77 miss | 1.64 inside |

B uses C = 1.40 (lambda/0.355)^(2/3) from memory (Lesieur): check before use. Two variants land inside; both are choices I did not make first, so they are **not** support.

**Weak uniform shear** (A, memory 1/(2 sigma), exact start of the rapid response): E_12 = -c S eps^(1/3) k^(-7/3) with c = 0.71 (a = 9/16) or 0.82 (a = 0.503).
Our memory page's estimate from Kaneda's theory gives -uv = 0.53, the same as c = 0.71: an agreement with another theory, not with a measurement, and I made no choice to get it. Not compared with measured spectra: c there
refers to a one-dimensional spectrum and I have not done the conversion.

## Weakest point
**The instability says how fast a wave grows, not when the swirl has lost its motion.** That takes a seed: time = (1/sigma) ln(final/seed). A replaces it by "all smaller swirls are already in the right phase", B by the usual
closure. Both are assumptions from outside the core, and in A it is surely too generous: round small swirls give no net transfer at first. **So the core gives a rate, not yet a principle of memory.** To get further it needs an
exact statement of what share of the smaller motion is in the growing phase, under the running strain. I have none.
Also: it needs tubes, a strain that stays put for 1/sigma, and it says nothing when the mean shear is strong enough to leave no closed tube (near walls), where it matters most.

## What it says for the other flows (no data opened)
- Uniform shear, jets, wakes, layers: the same clock with the mean's strain S/2 and turning S/2 added per tube; tubes spinning with and against the mean differ. Not averaged, so no number yet. Where big two-dimensional rolls hold the
  energy, they feed no inner waves unless strained: the core expects **long** life for the rolls themselves, and says nothing sure about the stress (the low T of forced layers on our memory page is not explained).
- Near walls: nothing new.

## One surprising prediction
In a turning frame with a strain like round turbulence's (e/gamma = 0.63), a tube spinning **against** the frame with Omega/gamma between -1.5 and about -0.82 does not break this way at all, and so outlives every tube spinning
with it; between -0.82 and -0.19 it breaks faster than any. So the survivors are not simply "the cyclones". (Linear fact of this flow; as a statement about turbulence it is a test that can fail. Only R = -1, -1.25 and -0.75 computed;
the band edges are from the axial formula and the weak-strain band.)

## Next, if anyone takes it
1. Is A2 right? Take one strained tube with small round noise and ask on paper how much of the noise projects on the growing wave: that fraction is the missing number, and it may depend on size ratio.
2. A prior-art check of "instability growth rate as eddy damping".
