# Wall layer, one mechanism: Idris's report (inventor, 2026-12-23)

*Verbatim from the inventor, who read only [the brief](brief_wall_layer.md) and the web. Screen-grade; not tested, not checked against our archive by the author. Count by the author: 50 formula x flow, 7 inversions and one hand estimate on 3 flows.*

**Idris: wall layer, candidates for the examiner** (screen-grade, commit 9878925)

**Common test.** l0 is l⁺ from your Re_τ 5186 table and A is an amplitude. Then l = A·l0, S = 2τ/(1+√(1+4l²τ)) with τ = 1−y/Re, and the rise is the mean ln(S/S₅₁₈₆) over y⁺ 10–40. With A = 1, S **falls** (−0.133 at channel 109).

## 1. Carriers remember where they were launched (most explained by one cause; A link weakest)
**Words.** The wall layer is a Knudsen layer between the wall and a reservoir of eddies at height H⁺ of about 50. Momentum is carried by finite flights. Each carrier's speed is set by the stress where it was launched, not where it is measured. This replaces "u_τ and the local shear set the transport at y".

**Form 1a (B).** A = √τ(H). H is set on channel 184 only: H⁺ = 51.

| flow | predicted | measured |
|---|---|---|
| channel 109 | .117 | .140 |
| channel 150 | .074 | .073 |
| channel 546 | .015 | .000 |
| pipe 181 | .058 | .110 |
| pipe 361 | .025 | .034 |
| pipe 520 | .016 | .018 |
| plate 252, 359 | .002 | −.004, −.018 |

- The A each channel row needs gives H = 54, 50, 50 (109, 150, 184).
- The uniform shortening of l is built in. At channel 182 the model gives 0.16 and the table 0.148–0.177.
- ⟨v²⟩ ∝ A² gives a fall of 0.30 against 0.42. This check is independent of S, and short.
- The −⟨uv⟩ match (0.19) is **not** independent, since it follows from S by momentum balance.
- Form A = τ(H), with H = 28, does worse at 109 (.098).

**Form 1b (A).** √(−⟨uv⟩) = κy times the average of S over flights y(1±a). The nonlocal gain over a pure log profile is computed from the 5186 S table.
- At a = 0.5 the gain is 1.14 at y⁺ 40 and 1.03 at 80. The remaining damping would have to exceed 1 (1.07), so this fails to give the whole overshoot.
- At a = 0.7 the gain is 1.33, 1.13 and 1.06 at y⁺ 40, 80 and 100. The damping is then .71, .97 and 1.02, nearly monotonic.
- a is chosen, and κ = 1/(0.385·y) normalisation is taken from y⁺ 200.

**Form 1c (field).** A screened average T − ∇·(L²∇T) = τ_total, with zero normal gradient at the wall and L of order Hν/√T. It is frame-free and label-free. With no stress variation, T = τ.

**Weakest point.** 1a and 1b are not yet one equation. Joining them needs a launch-height distribution that is concentrated near H for observers at y⁺ 5–40.

**Pipe and channel.** Equal stress gives equal τ(H), so the difference needs convergence, A = √τ(H)·(1−H/R)^m: fewer carriers fit at radius R−H. With m = 0.2, set on pipe 181, the predictions are .112, .050, .034 against .110, .034, .018. That is high by .016 at the two higher Re. m is not derived. A screened average alone in cylindrical geometry goes the wrong way.

**Plate.** I set τ = 1 there. The true total stress at y⁺ 51 with δ⁺ 252 is slightly below 1, which would predict a rise of about +0.01–0.02 (my estimate, not run). The data are negative, so this counts against it.

**Surprising prediction.** In a channel simulation with a body force, change the total stress only around y⁺ 40–70, keeping wall stress fixed. l at y⁺ 5–15 should change by √τ(H), although the local stress there is unchanged. Forcing confined below y⁺ 20 should leave the amplitude alone. In adverse pressure gradient, l⁺ lengthens by about √(1+51p⁺). At p⁺ near −0.02 the factor reaches zero. I remember relaminarisation onset near there (Patel 1965), but did not check it.

**Constants.** H⁺ (fitted on the channel), a (chosen), m (fitted on the pipe), and κ.

## 2. The smallest self-sustaining eddy (strangest)
**Words.** The layer's clock is the smallest eddy that can keep itself alive. Its size is fixed by its own Reynolds number, H·u(H)/ν = N, with u² = τ(H). This is the same physics that limits transition. The constant could in principle be measured in minimal-channel flow.

**Form 2a.** H√(1−H/Re) = N, with A = √τ(H) and N = 42.6 set on channel 184. It gives .085 at channel 150, .014 at 546, and .059, .022, .015 for the pipes. **At channel 109 it predicts 1.36 against .140.** The equation loses its root near Re ≈ 2.6N ≈ 110. Either the idea is wrong there or that is a real collapse threshold, which real channels seem to contradict (turbulence persists lower, from memory).

**Form 2b (not computed).** Use the Reynolds number of a finite eddy, ∫₀^H √T dy/ν = N, which replaces the point value with a volume count.

**Where it helps.** It still has a meaning where wall stress is zero, because H·u(H) stays finite.

## 3. First rung of a counted hierarchy (A-first)
**Words.** Attached eddies come in discrete generations. The first (height about H) is wall-born and not self-similar, so it is counted whole. That leaves a bump in l/y near y⁺ 80. Its speed √τ(H) rescales everything below it (B). This replaces the continuum of self-similar eddies starting at the wall.

**Form 3a.** l = κ_∞y·D + one extra family of height H and speed √τ(H).
**Form 3b.** A discrete sum over heights H·bⁿ with an Euler–Maclaurin end correction.

Neither is computed, so A is only asserted. The l/y peak falling from .422 to .409 at Re 1000 is **no** evidence, because universal S plus momentum balance already gives it.

**Prediction.** The bump moves and shrinks with the eddy launched at H, not with y⁺ alone.

## Nearest published ideas (from memory unless linked)
- Huffman & Bradshaw 1972: low-Re constants depend on the stress gradient.
- Van Driest and Cebeci–Smith damping with a pressure-gradient correction. It acts only on damping, and is about 0.03 at channel 184 against the 0.16 needed.
- Tuerke & Jiménez 2013: local stress scaling, seen only in a [secondary summary in search](https://arxiv.org/pdf/1810.10028).
- [Luchini 2017](https://arxiv.org/pdf/1612.07361): a linear pressure-gradient correction, different for pipe and channel.
- [Lozano-Durán & Bae 2019](https://arxiv.org/abs/1901.04613): scales of momentum-carrying eddies.
- Townsend attached eddies, and Jiménez & Moin's minimal channel.

I found none with stress read at a fixed launch height, but I did not search thoroughly.

## Read, guessed, count
- **Read:** the brief, its script and output, and three web searches (summaries only, no full papers).
- **Guessed:** carrier flights, the convergence factor, the discrete first rung, and the minimal-eddy reading of H.
- **Count:**
  - Three amplitude forms × 9 flows, a no-change baseline × 9, and three pipe exponents × 3 pipes.
  - Three flight widths × 1 flow, and 2 ⟨v²⟩/⟨uv⟩ pairs: 50 formula–flow comparisons.
  - Also 7 inversions for the needed A, and a hand estimate of a linear pressure-gradient term on 3 flows.

I made no repository edits and removed only my own scratch directory (`inventor.ljzaHT`). Another agent's `inventor.BsQStC` sits beside it, untouched.
