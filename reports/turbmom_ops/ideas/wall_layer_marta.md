# Wall layer, one mechanism: Marta's report (inventor, 2026-12-23)

*Verbatim from the inventor, who read only [the brief](brief_wall_layer.md) and the web. Screen-grade; not tested, not checked against our archive by the author.*

INVENTOR REPORT  blocker=wall-layer  commit=9878925  (all numbers screen-grade)

**SUMMARY**
1. Finite reach: the motion carrying momentum at y was set up elsewhere. It reaches the shape of A and most of B.
2. Pumped rolls: one elliptic (two-sided) smoothing for both. It gives the best fit to A, but gets the pipe's sign wrong in B.

## 1. Born elsewhere (ranked first)
**Core and film.** A sweep starts near a "roof" (about half a streak spacing, y⁺ 50) and keeps the vigour it had there down to the wall. A lifted streak keeps the mean shear it met on the way up. Stress and shear at a point are not properties of that point.
**Replaces:** the velocity and length scales are local.

**Equation.** √(−uv) = κ D M · u_m/u_τ
- M is a smoothed y⁺S⁺ (cause of A).
- u_m² = τ at max(y⁺, y_r) (cause of B).
- D = 1−exp(−y⁺/A).

**Forms for A** (fit to Re 5186, y⁺ 30–200; rms of ln l):

| Form | rms |
|---|---|
| No memory (control) | 0.048 |
| Jump, M = [U(y)−U(βy)]/ln(1/β), β 0.26 | 0.019; peak at 60, not 80 |
| Lag, y dM/dy = (yS−M)/m, m 0.6 | 0.007; 0.420 at 80, 0.396 at 150 |
| Two-sided, M−c²(y∂y)²M = yS, c 0.62 | 0.0014; l/y .298 .364 .418 .421 .414 .397 .387 |

All fail at y⁺ 5 if fitted only above 30. Two-sided fitted from y⁺ 5 has rms 0.041 (.072 .119 .171 .222 at y⁺ 5–20, data .080 .119 .163 .210).

**Forms for B** (one constant y_r = 53, fitted on the four channel rows; rise of S⁺):

| Flow | ch109 | ch150 | ch183 | ch547 | pi181 | pi361 | pi520 | fp252 | fp359 |
|---|---|---|---|---|---|---|---|---|---|
| Data | .140 | .073 | .057 | 0 | .110 | .034 | .018 | −.004 | −.018 |
| (a) roof stress | .129 | .082 | .063 | .017 | .064 | .028 | .018 | .024 | .013 |
| (b) plus sweep dilution | .129 | .082 | .063 | .017 | .127 | .059 | .040 | .024 | .013 |

(b) says half the transport is sweeps, spread over more wall in a pipe: u_m² × (1+r_roof/r)/2.

- **Uniform share.** −ln l is 0.33 (channel 109; data 0.34), 0.21 (channel 150; 0.20), 0.17 (pipe 181; 0.25 with dilution; data 0.24).
- **Heights.** At Re 182, predicted 0.167 for y⁺ 5–40 (data .181 .166 .161 .155 .147 .169). At 60 and 80 it predicts .194 and .282 against .268 and .398. At Re 1001 it predicts .022–.092 against .010–.155, the right trend with height.
- **v².** If v ∝ u_m, −ln v² is 0.33 in the channel (data 0.42). In the pipe it is 0.33 without and 0.49 with dilution (data 0.45).
- **Pipe against channel at equal stress.** (a) says equal, contrary to the 4–8%. (b) gives 7.9%, but overshoots pipe 361 and 520.
- **Flat plate.** The stress at the roof is still about 0.9, so it does not give "nothing": it misses by about 0.03. I used τ = 1−(y/δ)^1.5 from memory.
- **The A smoothing does not produce B.** It changes l by at most 0.04 in ln at Re 182 (lag and two-sided). B rests entirely on u_m.

**Weakest points.**
- Two separate lengths (a reach proportional to y for A, a fixed roof for B), so "one cause" is one idea, not yet one equation.
- u_m/u_τ and y_r in wall units have no value at zero wall stress (requirement 5 not met). A possible repair is u_m/u_s with u_s taken near y⁺ 15; not computed.
- Defining y_r in local units, y√τ(y)/ν = 53, has no solution below Re 135.

**Constants.** κ ≈ 0.39, A ≈ 24, c or m ≈ 0.6, y_r ≈ 53: all fitted.
**Fields.** M − ∇·(L²∇M) = d|S| with L = c·d; u_m is read along the wall-normal ray. Both are non-local; this is frame-independent.
**Surprise.** A body force that changes the stress only below y⁺ 40, with τ(53) held, leaves l unchanged there. Where stress rises away from the wall (τ⁺ = 1+0.01y⁺), l at y⁺ 5–40 is longer by 0.21 in ln.
**Kills.** (a) l following the local stress under that forcing. (b) A pipe at Re above 350 with no sweep-side difference from a channel. Core: conditional sweeps at y⁺ 10 whose amplitude does not track the stress near 50.
**Nearest.** [Johnson–King](https://ntrs.nasa.gov/citations/19850013754) (velocity scale from the maximum shear stress; from memory, link not checked). [Hamba's non-local eddy diffusivity](https://ar5iv.labs.arxiv.org/html/2108.10898) for M.

## 2. Pumped rolls (ranked second)
**Core.** The rolls are driven by pressure, which is elliptic. They feel forcing from a region above and below, with a wall image.
**Replaces:** local production and local response.
**Equation.** One operator, F[q] − ∇·(L²∇F[q]) = q.

**Forms.**
- A: the two-sided row above (L ∝ y).
- B, form (c): u_m² = F[τ], fixed L = 57, w′(0) = 0. Channel rises .083 .085 .076 .024, pipe .041 .031 .022, plate .048 .028. Its −ln l varies from 0.25 to 0.30 over height.
- An exponential average of τ equals form (a) on a linear channel stress, so I do not count it as separate.

**Against it.** In a pipe ∇²(r/R) > 0, so F[τ] is higher than in a channel: −ln l is 0.13 against 0.17 at Re 181, the wrong sign. It also doubles the flat-plate miss. Averaging the force flux r τ instead should flip the sign; my paper estimate is that it is too strong, and I did not compute it.
**Surprise.** Wall curvature alone changes l at equal stress.
**Kill.** A pressure Green's-function split showing that roll forcing from above y⁺ 40 is negligible for v at y⁺ 15.
**Nearest.** [Durbin's elliptic relaxation](https://doi.org/10.1007/BF00271513) (from memory).

A possible physical reading of y_r, pure guess: the e-folding depth λx⁺/2π of the streak wave, with λx⁺ about 330.

## Read, guessed, counted
**Read:** the brief, its script and output, plus two web searches. I did not open the data files. [Luchini 2017](https://arxiv.org/pdf/1612.07361), seen only through a search summary, also corrects for geometry, through the pressure gradient.
**Guessed or remembered:** U⁺(5) = 4.78, the flat-plate stress shape, the sweep share of one half, the roof interpretation. U in the jump form is integrated from the brief's S⁺ table.
**Count:**
- B: three formulas ((a), (b), (c)) on 9 flows, 27 comparisons, plus a no-shortening control (rms 0.133; (a) 0.022, (b) 0.020, (c) 0.039).
- A: five formulas (jump, lag, lag of D·yS, lag with squared damping, two-sided) plus the control, on one channel, in two fit windows. Lag of D·yS is no better than lag from y⁺ 5 (0.082) and reaches 0.0045 from 30. Squared damping was worse (0.28 and 0.026).
- A-priori checks at Re 182 and 1001: three forms.

I removed my own scratch directory and changed nothing in the repository.
