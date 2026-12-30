**Prior art, "C. Edge", stage BEFORE (Vigdis).** Read marks: [F] read in full by me; [P] in part; [A] abstract or search snippet; [R] our record, not re-read at source; [M] memory, unverified.

## Already known?
The core is published. It is Malkus 1956 (frozen mean), and Farrell and Ioannou's restricted or second-order models (breathing mean), which hold the streamwise mean at exactly zero Lyapunov exponent.

| Work | Flows | What it fixes | Numbers from data; result | Known failure |
|---|---|---|---|---|
| Malkus 1956 [A/R]; Reynolds & Tiederman 1967 [A] | channel | whole profile within a family (marginal and most dissipative) | Malkus: slope constant "within experimental error", wall intercept too small | R&T computed neutral curves for a two-parameter family. Profiles matching experiment were stable; the marginal one of greatest dissipation did not match. Neutral Reynolds number 25 times the observed (Ierley & Malkus abstract) [R] |
| Eddy viscosity in the linear operator: Reynolds & Hussain 1972 [A]; Kashyap et al. 2024 [R, read by an earlier agent] | channel | nothing | Cess or DNS viscosity | mean stable. Sen & Veeravalli reach instability with a coefficient matched to data [R] |
| Energy and background bounds: Busse; Doering & Constantin; Plasting & Kerswell 2003 [A/R] | Couette, channel, pipe | a whole optimal profile, as a ceiling | none; Couette dissipation coefficient 0.008553, pipe friction 0.27 | drag stays constant as Re grows, no logarithm; profiles are not the measured ones [A] |
| Zero exponent: Farrell & Ioannou; Nikolaidis et al. 2018 [F]; Farrell & Ioannou 2023 [P] | Couette, channel; pipe reported [A] | profile from momentum balance, one amplitude per neutral mode | restricted-model slope constant .71 for .44 (Re_tau 350), .77 for .40 (950) [R] | full DNS Couette, R=600: breathing-mean exponent is **+0.020 U_w/h, not zero**; the excess goes to export to other wavelengths (0.039). Time mean decays at 0.12. A half-channel variant picks wavelength against a friction law with .41 [R] |
| Self-consistent mean (Mantič-Lugo 2014 [A]; Bengana & Tuckerman 2021 [P, pp.1-12]) | cylinder wake; thermosolutal waves | one amplitude per mode | none | travelling waves: right only near onset (and one other point), although the true mean is neutral; higher orders converge non-monotonically. Standing waves: true mean not neutral (Turton et al. 2015) [A] |
| Slow-fast marginality: Chini et al. 2022 [P, pp.1-4] | stratified 2-D Kolmogorov | amplitude slaved to keep slow fields marginal | scale-separation limit | not tied to wall flows |
| Threshold transient growth: Markeviciute & Kerswell 2024 [R, read in full by an earlier agent] | channel | proposed test of a profile, not used to pick one | gain threshold about 40-50; horizon and mean from DNS | frozen streak; threshold uncertain |
| Marginal wall sublayers: King et al. 1984, Marcus 1984 [A]; Brauckmann & Eckhardt 2016 [F] | Taylor-Couette, rotating | two layer thicknesses and the central angular momentum (profile of three straight lines) | central slope .02 from DNS; factor 1.5 on layer width chosen to match torque; transition Re 280-340 from DNS. Broad torque maximum reproduced; torque ~ Re^(5/3) | misses narrow maximum without the extra transition condition; bursting; without the factor, torque too low |

**Plane Couette and pipe.** The smooth laminar flow is linearly stable (pipe [M]), so modal marginality of a smooth mean cannot by itself demand any swirl (my inference). Energy-limit Reynolds numbers: channel 49.6 [R], Couette 20.7 and pipe 81.5 [M].

## Your direct question
**I found nobody** who sets a local mean-flow eddy viscosity to the value that makes a wall-distance region around each point energy-stable (two extended and two standard searches; low to medium confidence). Nearest:
- **Minimum-dissipation LES** (Verstappen 2011; Rozema et al. 2015 [A]; Verstappen, Rozema & Bae 2014 [F]). The eddy viscosity is the least that stops a box around the point from making smaller scales: nu_t = C max(0,r)/q, C = (box/pi)^2. The box is the grid, not the wall distance, and the condition is on velocity gradients. r = -det S vanishes in pure parallel shear (my arithmetic). Channel Re_tau 395: the continuous constant gave 417, the grid-adjusted one 392.4.
- **Marginal wall sublayers** (above): one region per wall, not per point.
- **Our D78** [R]: eddy-viscosity energy neutrality over the whole log layer gives 0.624 or 0.564, over channel families 0.76-1.06, against 0.38-0.41.
- On a flat wall the seed's scaling gives nu* = C c y, which is Prandtl's mixing length with an eigenvalue as coefficient. I found no published value of C for that region [M for the dimensional step's history].

## Our own record on the five tests
1. **Life-cycle break-even:** not tried. Nearest: Konrad's fold ladder (`ideas/round_4/konrad/card.md`: every size at its turning point, smaller ones as viscosity; parked card, nothing computed).
2. **Neutral mode of the swirl-dressed operator:** tried. D78 failed: modal neutrality gives 0.012-0.018, energy as above; theory book row "closed line (D78, D83)". The mirror-pair version: not found.
3. **Zero long-time growth:** partly tried. `push/v4-mean-and-swirls/page.md` sections 2-3: mean plus spread was 23% too slow, the restricted model 22%, both "unconverged". Wilhelmina's made-up wobbling mean (lab book, 12-26) gave "no decision". D78 explicitly did not cover this test.
4. **Return ratio through streaks:** not found.
5. **Energy bound per region:** not tried per region. D78 and D83 did it over the whole layer. D83 E83.5 bears on the seed's ruler M: once oblique waves are present, only equal component weights survive the nonlinear and pressure terms, so unequal weights certify the linearised motion only.

## Untried, as far as I can tell
The per-point wall-distance energy bound (tests: log constant, channel, pipe, Couette); a height-by-height "return ratio at most 1, else no flux"; a weighted population of whole nonlinear life cycles with break-even. Not searched properly: periodic-orbit populations, vortex-wave interaction (where neutrality on a streaky mean sets the wave amplitude [M]), pipe restricted models. Any could lower ratings for tests 1 and 4.

## Ratings per test
| Test | Rating | Why |
|---|---|---|
| 1 life-cycle break-even | N2 | "present ones neutral, absent ones decay" is published for modes; life-cycle weights not found; nearest not excluded |
| 2 neutral swirl-dressed mode | N1 | Malkus with eddy viscosity; Sen & Veeravalli; our D78. Mirror-pair form alone N2 |
| 3 zero long-time growth | N0 | Farrell & Ioannou; Nikolaidis et al. 2018, abstract |
| 4 return ratio through streaks | N2 | threshold growth and streak loops published; this condition at every height not found; nearest not excluded |
| 5 energy bound per region | N2 | energy method, least-viscosity-per-box and marginal wall layers published; combination not found |

```
NOVELTY
stage: before
rating: N0
confidence: medium
depth: standard
read_in_full: 3
nearest: Nikolaidis, Farrell & Ioannou 2018 (turbulence sustained on a streamwise mean held at zero Lyapunov exponent), after Malkus 1956
difference: none for the family's core as worded in 3.1; tests 1, 4 and 5 are N2 and test 2 is N1
would_change: ruling that the core is the whole family rather than 3.1's statement -> N1 (Malkus restated)
```

## Papers to register
```
| Brauckmann2016 | Brauckmann, H. J. & Eckhardt, B. Marginally stable and turbulent boundary layers in low-curvature Taylor-Couette flow | arXiv:1609.00556 | prior_art (v4 Edge): read in full | open |
| Verstappen2014 | Verstappen, R. W. C. P., Rozema, W. & Bae, H. J. (2014). Numerical scale separation in large-eddy simulation. CTR Summer Program, 417-426 | https://web.stanford.edu/group/ctr/Summer/SP14/09_Large-eddy_simulation/06_verstappen.pdf | prior_art (v4 Edge): read in full | open |
| Verstappen2011 | Verstappen, R. (2011). When does eddy viscosity damp subfilter scales sufficiently? J. Sci. Comput. 49, 94-110 | https://link.springer.com/content/pdf/10.1007/s10915-011-9504-4.pdf | prior_art (v4 Edge): not opened | wanted |
| Bengana2021 | Bengana, Y. & Tuckerman, L. S. (2021). Frequency prediction from exact or self-consistent meanflows | arXiv:2102.07255 | prior_art (v4 Edge): pp.1-12 | open |
| Chini2022 | Chini, G. P., Michel, G., Julien, K., Rocha, C. B. & Caulfield, C. P. Exploiting self-organized criticality in strongly stratified turbulence. J. Fluid Mech. | arXiv:2111.08806 | prior_art (v4 Edge): pp.1-4 | open |
```
Updates: Nikolaidis2018 now read in full; Farrell2023 pp.1-6 read again.

Sources: [Reynolds & Tiederman 1967](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/stability-of-turbulent-channel-flow-with-application-to-malkuss-theory/C18D749B68CA58A993D2E4236682E68F), [Nikolaidis et al.](https://arxiv.org/abs/1801.02093), [Farrell & Ioannou](https://arxiv.org/abs/2304.05631), [Brauckmann & Eckhardt](https://arxiv.org/abs/1609.00556), [Verstappen et al.](https://web.stanford.edu/group/ctr/Summer/SP14/09_Large-eddy_simulation/06_verstappen.pdf), [Bengana & Tuckerman](https://arxiv.org/abs/2102.07255), [Chini et al.](https://arxiv.org/abs/2111.08806), [Plasting & Kerswell record](https://research-information.bris.ac.uk/en/publications/improved-upper-bound-on-the-energy-dissipation-rate-in-plane-coue/), [Markeviciute & Kerswell](https://arxiv.org/abs/2206.09681).

## What a grower must know first
1. Zero growth on a breathing mean is the restricted model's own property (Nikolaidis 2018); its slope constant is .77 for .40 at Re_tau 950 [R].
2. In full DNS the breathing mean is not exactly neutral: +0.020 U_w/h, balanced by export to other waves (same paper).
3. Any bounded actual swirl has zero average growth automatically; the test with content is the linear one without swirl-on-swirl terms (same paper).
4. Measured smooth means are linearly stable; R&T's marginal profile failed; D78 and Kashyap 2024 agree [R].
5. Energy neutrality with eddy viscosity gave 0.564-0.624 in the log layer and no neutral planar free layer (D78) [R].
6. Unequal component weights do not survive the nonlinear term in 3-D (D83 E83.5) [R].
7. A least eddy viscosity per region around a point exists in LES; its constant had to follow the numerical scheme (Verstappen 2014).
8. Marginal wall layers in rotating flow needed data-set numbers to match torque (Brauckmann & Eckhardt).
9. One neutral condition fixes one amplitude; the profile then comes from momentum balance, and needs as many neutral conditions as the unknown has freedom (my reading).
10. No source found for the per-point wall-distance bound or the height-by-height return ratio; this search could have missed one.

No files written. Record files cited are under `/home/user/transition-research/reports/turbmom_ops/`.
