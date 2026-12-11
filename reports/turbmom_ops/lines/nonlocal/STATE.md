# State of line `nonlocal`

Kept by the line lead; the coordinator reads it at each strategy review. Newest entry first. Sketch-lane numbers in
this file are screen-grade and are never quoted as results.

## Now

- Lane: sketch (entry exam not attempted).
- Lead session: launched 2026-12-11 (branch `line/nonlocal`).
- Next: see the newest log entry.

## Reading notes (sources read in full before use)

### Villermaux (2025), C. R. Mécanique 353, 879-899, doi 10.5802/crmeca.316 (CC BY) — read in full 2026-12-11

What the paper states (equation numbers are the paper's):
- Closure: −u′v′ = ṽ ℓ ∂u/∂y (16-18). ℓ is a mean free path, ṽ a transfer velocity obtained by integrating u.
- Jets (17, 23): ṽ = flat average of u from the axis to y (area average in the round jet); ℓ = a x. Both jets then
  have the same Gaussian profile u ∝ exp(−η²/4a), η = y/x (22, 25). Only the round jet is given a value: a ≈ 0.004
  with "α = 1/6" for the radius. No plane-jet value is given.
- Mixing layers (33, 44) and wake (52): the integral runs from y outward to infinity, so ṽ = Δu/2, or the centreline
  deficit. ℓ = a Δu t (temporal), a (Δu/u₀) x (spatial), a (x d)^½ (wake). Profiles: error function, Gaussian.
- The constant: a = 0.1²/π = 0.0032 (temporal layer, from a Kelvin-Helmholtz growth argument with a factor-2
  thickening that is argued, not derived); a = 0.09²/π = 0.00257 (spatial layer, set from Brown and Roshko);
  a ≈ 0.011 C_D/2 (wake, set from Schlichting's figure). Section 6 argues ℓ = L/(10π) from a mixing-transition
  picture (R_λ = 100, Re = 10⁴); L is "the integral scale" and is a different length in each flow.
- Rule (20), ṽ = max{area average of u, u_∞}, is the only general statement; the text says the bounds "need to be
  discussed for each flow" and the conclusion says "the spatial integration range depends on the flow
  configuration".
- Wall (65-72): ℓ = y "exactly" (by an argument, not a derivation); ṽ = average of u(y+ξ) − u(y) over ±ℓ = ℓ²u″/6
  to leading order; constant total stress u⋆² = −y³ u′u″/6, hence κ = 6^(−½) = 0.408. Channel: the same equation
  with u′ = 0 on the centreline, giving the closed form (71); the additive constant is set by u⁺(y⁺ = 1) = 5.2
  (72). Compared with Nikuradse's pipe profiles by eye only. No friction law is tested.

Points where the prior-art report needs correcting or sharpening (told to the coordinator):
- The wall form is not "the same kernel bounded by the wall": it is a different ṽ (symmetric window, velocity
  difference from the centre point) from the free-shear ṽ (one-sided flat average), and it uses the total stress as
  constant even in the channel.
- In the wake the paper replaces the centreline deficit by u_∞ (x/d)^(−½), dropping F(0) = 1/(2√(πa)), which is
  about 4, not of order one. Its wake diffusivity a u_∞ d = 0.0055 u_∞ C_D d is one quarter of Schlichting's
  0.0222 u_∞ C_D d for the same data. The wake constant cannot be taken from the paper.
- The paper predicts no spreading rate from first principles except the mixing layer's (through the argued factor 2).

## Log

### 2026-12-11, sketches S1 and S2 declared (before running): Villermaux's closure as published, one constant

An idea already published is tested as published (charter). Screen-grade throughout. No held-out data.
Script: `sketches/s1_s2_villermaux_as_published.py`. Time box: one hour for both.

**S1, wall form as published.** Equations (71)-(72) with κ = 6^(−½) and u⁺(y⁺ = 1) = 5.2, evaluated at the
Reynolds numbers of the committed channel and pipe DNS; the bulk velocity is integrated from the closed form (the
pipe uses the area average of the same profile, as the paper's figure 4 does). Measure: drag error
(U_b,DNS/U_b,model)² − 1 and the centreline velocity. Test: within ±3% drag on every channel and pipe row.
Paper expectation before running: the form (71) lies below its own log law at the centre (4.44 against 5.2) where
the DNS lies above, so the drag should come out high by roughly 10% at Re_τ 2000. Even a pass would not pass the
charter's entry exam: ℓ = y is wall distance by fiat.

**S2, free-shear form with one constant.** The paper's lengths are a x, a Δu t, a (x d)^½: not one statement. The
one-constant reading tested here: ℓ = c δ_ω, with δ_ω = (velocity difference across the layer)/(maximum mean shear)
in every flow, and the paper's own ṽ per flow (reading P). The paper's value is c = 1/(10π). Measures and bands
(the benchmark's): plane jet S 0.100-0.110, round jet 0.086-0.102, plane wake 0.060-0.105, mixing layer (Pope's S)
0.06-0.11, wake/plane jet 0.55-1.05, round/plane jet 0.82-1.0. Test: is there one c with all six in band.
Paper expectation before running (closed forms): jets S = c √(8e ln2) = 3.88 c for both (0.124 at the paper's c);
wake S = 1.94 c (0.062); mixing layer S = 1.02 π c (0.102); so wake/jet = 0.50 and round/plane = 1.00 for every c:
the first ratio is out of band whatever c is, and no c puts both jets and the wake in band.
Second reading (U), on paper only: if the bounds are not chosen per flow, i.e. one Galilean-invariant rule for ṽ,
then ṽ is the layer's velocity difference in every flow and the closure is Prandtl's 1942 ν_t = c Δu δ, which the
ledger already holds as a negative (local ν_t shape law, wake/jet 0.41-0.48). The script evaluates it for the
record.

**Outcome of S1 and S2 (2026-12-11, screen-grade; output in `sketches/s1_s2_villermaux_as_published.out`).**
- S1 FAIL, as expected on paper. Drag is high on every row: channel +3.5% to +14% (Re_τ 550 to 180), pipe +6.5% to
  +9.4%. The centreline velocity is 1.1 to 2.7 wall units low. Cause: the closed form (71) assumes constant total
  stress up to the centreline and so falls below its own log law at the centre, where the DNS rises above it; in
  the pipe the same planar profile is used. Drop the published wall form. (It would not have passed the entry exam
  in any case: ℓ = y.)
- S2 FAIL, as expected on paper. Reading P: both jets have the same Gaussian, so round/plane = 1.00, and
  wake/plane jet = 0.50 for every c (band 0.55-1.05). At the paper's c = 1/(10π): jets 0.124 (bands end at 0.110
  and 0.102), wake 0.062, mixing layer 0.102. Best single c (0.0258): 4 of 6 in band. Reading U (one rule for ṽ):
  Prandtl's 1942 form; wake/jet 0.42, round/plane 1.09, and the mixing layer is double the jets' need.
- What this says about the published idea: its apparent agreement across flows comes from three per-flow choices
  (the bounds of ṽ, the definition of ℓ, the constant). With those removed it is a constant eddy viscosity across the
  layer, which the ledger already holds as a negative. The one thing reading P adds is that a transfer velocity
  averaged from the momentum-rich side moves wake/jet from 0.42 to 0.50, in the right direction and not far enough.
- Keep or drop: **drop** Villermaux's forms as candidates. **Keep** one structural remark for the line (below).

**Structural remark (paper, not a result).** A plane jet and a plane far wake have nearly the same profile shape in
similarity variables. Any Galilean-invariant closure that builds the eddy viscosity from the cross-stream profile at
one station (local or non-local in y, any kernel) therefore gives nearly the same ν_t/(U_s b) in both, while the rows
need the wake's to be about twice the jet's (Result 57 found this for one operator; S2 reading U shows it again).
So non-locality across the layer alone cannot pass L5. Whatever separates the jet from the wake must come from
outside the cross-stream profile: the streamwise direction (history, or the mean strain ∂U/∂x = −∂V/∂y that a
spatial jet has and a far wake does not), or a carried state. Result 79 (temporal jet between wake and spatial jet)
is the data on this. The line's kernel has to be two-dimensional (or space-time) to have a chance on L5.

### 2026-12-11, sketch S3 declared (before running): what eddy span do the measured stress and strain imply, and does the fastest-turnover span supply it? (charter test 1)

Screen-grade, a priori on committed profiles (no solver, no held-out data). Time box two hours.
Script: `sketches/s3_implied_span.py`.

**Operator.** The eddy at y spans the window J(y; s) = [y − s, y + s] cut at walls (no fluid beyond a wall; the
window is not mirrored). Its velocity is the spread of the mean velocity over the window, σ_U(y; s) = standard
deviation of U over J (Result 57's velocity; Galilean invariant, finite on centrelines). Its size is half the window
length, w/2. ν_t = c (w/2) σ_U. What is new against Result 57 is the span: not l/κ from a wall-distance length, but
set by the flow.
**Flow-set span (the candidate).** Turnover rate Ω(y; s) = σ_U/(w/2). s*(y) is the largest s with
Ω ≥ (1 − γ) max_s Ω: the largest eddy that still turns over at nearly the fastest rate available at y. On paper, in
a pure log layer, Ω rises with s up to s = y (the window reaches the wall, where the spread is exactly u_τ/κ for any
window [0, a]) and then falls as 1/(y + s): s* = y(1 + γ)/(1 − γ), a wall-attached eddy without a distance function,
and ν_t ∝ y u_τ. At an inflection (mixing layer) Ω falls from s = 0, about as 1 − 0.1 (s/σ)², so s* = σ √(10γ).
Constants: c (set by κ in the log layer) and γ.
**Part A (data first).** With c set in the log layer of the channel at Re_τ 2000, the span s_imp(y) for which
c (w/2) σ_U equals the DNS ν_t = −uv/(dU/dy), tabulated against y/h for channels (Re_τ 550-4179), and the same for a
ZPG boundary layer and for the mixing layer, plane jet and wake on their similarity shapes with the ν_t the
benchmark bands need (ν_t/(U_s δ_ω): mixing layer 0.0093-0.017, plane jet 0.022-0.024, wake 0.031-0.054).
**Part B (the candidate).** ν_t from s* against the DNS ν_t for γ = 0.02, 0.05, 0.1, 0.2.
**Test.** Keep if one (c, γ) gives the channel's ν_t within ±20% over 0.2 < y/h < 0.8 at Re_τ 2000 and 4179 and the
mixing layer's ν_t inside its band. Otherwise drop the fastest-turnover span and say what the implied span of part A
does scale with.
**Paper expectation.** Fail in the channel's outer layer: for a window reaching the wall the spread is u_τ/κ at
every height, so ν_t stays near κ u_τ y where the DNS has about κ u_τ y (1 − y/h); about twice too large at mid
height. The mixing layer should fit for γ near 0.07-0.12. Free-shear ν_t per width will come out nearly equal for
jet and wake (structural remark above).

**Outcome of S3 (2026-12-11, screen-grade; `sketches/s3_implied_span.out`).**
- Part A (data). With c = κ² the channel DNS needs a window half-width s_imp ≈ 0.96 y for y/h ≤ 0.1, falling to
  0.72 y at y/h = 0.5 and 0.61 y at 0.9 (so s_imp/h saturates near 0.55-0.6 at the centre), the same at Re_τ 550,
  2000 and 4179 within 0.03. Roughly s_imp/h ≈ η − 0.4 η²: a wall-attached eddy whose reach is cut by about the
  same factor as the incumbent's stress factor τ^p.
- Part B (candidate). The fastest-turnover span does find the wall without a distance function: s*/y = 1.04-1.2 in
  the log layer, for every γ, as predicted on paper (the spread of a log profile over [0, a] does not depend on a).
  But it stays wall-attached across the whole channel: ν_t is 1.3-1.5 times the DNS at y/h 0.05-0.2 and 2-4.5 times
  at 0.4-0.8, for every γ. Even in the log layer the ratio is 1.25-1.45 because a wall-attached window includes the
  buffer layer, whose velocity sits below the log law and inflates the spread (a low-Reynolds-number dependence that
  only fades as ln y⁺ grows).
- Free shear (data). The benchmark bands need, in ν_t/(U_s δ_ω) weighted by stress: mixing layer 0.009-0.017,
  round jet 0.017-0.020, plane jet 0.021-0.023, plane wake 0.031-0.054. So the mixing layer needs the least and the
  wake the most (wake/plane jet ≥ 1.34). The window operator gives mixing layer > jets for every γ (ratio 1.3) and
  wake/jet 1.10-1.26. Wrong order for the mixing layer, too small a spread for the wake.
- Decision: **drop** the fastest-turnover span (fails the test: outer channel 2-4.5×; mixing layer high). **Keep** the
  facts: (i) a flow-defined window can be wall-attached in a log layer without wall distance, and the implied span
  is Reynolds-independent in outer units; (ii) the free-shear order mixing layer < round jet < plane jet < wake in
  ν_t/(U_s δ_ω) is the one any kernel must reproduce, and a window on the cross-stream profile gets the mixing layer
  on the wrong side of the jets.
