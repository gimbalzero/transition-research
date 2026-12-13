# State of line `nonlocal`

## HANDOVER (2026-12-13, outgoing lead; a fresh lead needs only this section)
**Where the line stands.** It is a sketch-lane line, all screen-grade, with nothing on the scoreboard. The question
since I21: why separations from smooth crests (hump, hills, curved step) carry more −u′v′ than a plane mixing layer or
the sharp step at the same ΔU. Every route that treats −u′v′ as one scalar with one scale has failed. Budget work
(I22-I24) has located the excess.
**Closed. Carried facts are on main in `ideas/backlog.md`.**
- Fact 16, I21: an inherited time scale in single-point transport is dead for SA, k-ε and k-ω.
- Fact 43, I21b and C-SL:
  - frozen-mean-field SA/k-ω transport is not decidable under its rule (no inflow state matches the step), and k-ω
    gives 0.23-0.34 of the hump stress for every inflow state;
  - C-SL, relaxation to the free-layer value, was closed by its overshoot check: the hump in-bubble value exceeds
    1.2 × c_ml, with c_ml = r_ω/(2π) = 0.0107 (Rogers & Moser).
- Fact 44, I22: crest layers have plane-layer structure (−u′v′/v′², R_uv and −u′v′/k within about 8%) and extra v′²
  (1.24×). Fragile: against the Bell & Mehta reference the ratio is 1.13 and the outcome is null.
- Fact 48, I23b: I23's δ_ω for the crest LES took the TOP-WALL gradient. I23's H-Π kill is void and its
  residence-time reading is withdrawn.
- I23c (merged): with a bounded thickness, the verdict is mixed. On the hill the v′² excess is pressure-strain-fed
  (Π 2.6-3.0× the step per ΔU²S_p). On the curved step it is not: production shares the supply equally. The
  residence time per local shear is equal (0.97-1.11).
- Fact 49, I24: the crest k excess is supplied locally (production 1.2-2.6×). The non-local terms are a net sink at
  the peak (turbulent transport exports k). τ_k ratio median 1.31, marginal.
- The coordinator's note: "larger production per ΔU²S_p restates larger −u′v′ per unit shear; it is not a cause."
**Admitted proposal (prior art N2, `prior_art_reports/nonlocal_rapid_phi22.md`).** A non-local rapid pressure-strain
object for v′², returning R12 = −a v′² (a = 0.67) and N from φ₁₁ and φ₂₂. The nearest prior work is
Hamlington & Dahm 2009 (closed form, never tested) and Jeyapaul & Rumsey 2013 (local models fail a priori near
separation on the same LES sets). The a-priori non-local test has not been done before.
The coordinator corrected two things: fact 26 is VOID (not a kill of elliptic blocking), and R108 stopped as a
null, so no torque floor exists.
**State of the next step.** I25 (a-priori kernel test, declared in this file, script `sketches/i23/i25.py` frozen at
be7b7df, acked by the coordinator 00:48 UTC) was RUN ONCE, unchanged, 00:49 UTC on 2026-12-13; queue empty before the
run. Output `sketches/i23/i25.out`. **Verdict line: "NL neither"** (screen-grade). Median e over 8 stations: LOC 0.614,
NL 0.485, NL/LOC 0.79 (confirm needs ≤ 0.75, kill > 0.9). Hill/curved ratio NL/LES 0.74 at s 0.64, 1.05 at s 0.96
(both within ±30%). The kernel lowers φ₂₂ everywhere but both models still overshoot LES (curved step e 0.46-1.08),
and NL tracks LOC's hill/curved ratio (2.23 vs 2.21), so the non-locality does not carry the hill excess. Awaiting the
coordinator's ruling; nothing further run.
- Its design: Rotta slow (C₁ 1.8) plus IP rapid (C₂ 0.6, so φ₂₂^r = 0.4 P_k), local against a kernel convolution.
  The kernel is exponential, Λ_e = 0.52 × 0.23 k^{3/2}/ε, with one image per wall.
- It is compared with the split LES φ₂₂ at 8 crest stations.
- Rules, kill over confirm: confirm if the NL median error ≤ 0.75 × LOC's and the hill/curved-step ratio is within
  ±30% at both s; kill if NL > 0.9 × LOC's, or the ratio is off by more than 30% at both s.
- The Hamlington-Dahm isotropic kernel was rejected because it gives φ₂₂ ≈ 0 in thin shear.
- The torque score is deferred, as an a-priori check after this step, not a kill.
**Data this line added.** Each directory has a README with quotes, sha256 and a generator run with `python -I`.
- `data/curvedstep_budgets_lardeau_les`: k, uv and vv budgets at stations.
- `data/periodic_hill_les_temmerman_budgets`: mean field plus k, uv and vv budgets at stations.
- Archives are in gitignored `data/sources/{curvedstep_budgets_tmr, hill_les_budgets_tmr, hill_les_avg_tmr}`.
- `data/backstep_le_moin_kim1997` already had rs11/22/33/12/kk budgets. Its Π is NOT split. Its sign convention is
  "a": all columns gain-signed, ε negative.
**Pitfalls specific to this line.**
1. **Bound the shear-layer part** between the heights of U_min and U_max before taking ΔU, δ_ω or the −u′v′ peak.
   The hill and curved-step columns contain a top wall. This bug voided I23.
2. **Both LES budget sets give ε as a remainder** (resolved ε is about 50-70% of it), so their residual is 0 by
   construction. Use the three-window spread as the noise floor.
3. **Signs differ between the two LES READMEs.** Curved step: convection and dissipation are loss-signed. Hill:
   both are gain-signed, and there is an `sgsterm`.
4. **Hill LES grid i-lines are not vertical.** The generator interpolates j-lines to a fixed x.
5. **Read the notification queue immediately before any single run.** I23 ran before a second ack that was already
   queued; the deviation is recorded.
6. **State the precedence when a rule has both confirm and kill branches** (I23c was ambiguous).
7. **The pinned numpy 2.5.3 has no `np.trapz`;** use `np.trapezoid`.
8. **Message economy:** message the coordinator only when it must act; about 120 words; details go here. Every run
   order: declaration, then script committed, then SHA to the coordinator, then ack, then read the queue, then the
   single run, then output and outcome. 9. **Re differs:** LMK 5100 against curved step 13700 and hill 10595. Say so with every crest/step comparison.
---

Kept by the line lead; the coordinator reads it at each strategy review. Newest entry first. Sketch-lane numbers in
this file are screen-grade and are never quoted as results.

## Now

- Line benched for the scoreboard (2026-12-11, on the lead's recommendation; return conditions in lines.json).
  Sketch-lane work continues at the owner's request of 2026-12-12 (S7-S12, R1), screen-grade.
- Claim lane: D46 merged (second opinion SOUND WITH LIMITS); D47 (scale-source statement) merged.
- Shared data produced: data/plane_jet_spatial_stanley2002 (merged), data/plane_jet_temporal_er2023 (for review).
- Open questions: D46 (iii); why the temporal plane-jet DNS split into two intensity families (vRH/Cimarelli
  0.107-0.110 against Er/dSP about 0.073 on the centreplane); the 15% offset between the temporal jet and MRE wake
  values of S/√k_axis (S12). The dSP paper (wanted) is the next source to read.
- Next candidate, not started: a profile functional that reads the outer tail (S7 lead); judged likely to be a fit
  with only two flow classes, so not started without a physical definition of the tail weight.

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

### 2026-12-11, sketch S4 declared (before running): charter test 1 completed for the boundary layer and free shear

Same window operator and c = κ² as S3 part A. Implied half-width s_imp at each height for the ZPG boundary layer
(Schlatter and Örlü, Re_θ 4061 and 1410; ν_t = −uv/(dU/dy) from the DNS, window cut at the wall, free end at U_e), and
for the four free-shear shapes with the band-midpoint ν_t (exact momentum identities, as in S3). Script
`sketches/s4_implied_span_bl_free.py`.
**Test (decisive for the window reading of the charter).** Express s_imp in the candidate flow scales: δ_ω (velocity
difference / maximum shear of the layer), the distance to the nearest zero of the shear or wall, and the local
von Kármán length |U′/U″|. Keep the window reading if one of them gives s_imp/scale within ±25% across the stress-
carrying part (stress > 30% of its peak) of the channel (S3), the boundary layer and all four free flows. Otherwise
the window reading is dropped, and the line moves to kernels that are not windows on the cross-stream profile.
Expectation: none collapses all six; the wall rows need s ≈ y, which no free-shear scale gives.

**Outcome of S4 (2026-12-11, screen-grade; `sketches/s4_implied_span_bl_free.out`).** No scale collapses the implied
span: s/δ_ω spreads by 35× in the channel and 6-14× in the boundary layer; distance to the nearest wall or shear zero
by 1.6× (channel) and 2.4-2.5× (BL) and 12-21× in the jets; the von Kármán length by 1.6-4.3× in wall flows and
60-900× in free shear. In free shear s/δ_ω is 0.40-0.60 (mixing layer), 0.45-0.80 (round jet), 0.52-0.84 (plane
jet), 0.79-1.04 (wake): the same order as S3. **Window reading dropped** (charter test 1 answered: on the cross-stream
profile, only the wall distance collapses the wall rows, and not well in the outer layer).

**Paper note after S4: what separates jet and wake.** A temporal wake is exactly a temporal jet (Galilean shift
by U_∞ and the reflection x → −x; no small-deficit assumption needed). So a closure on the mean field cannot tell a
temporal wake from a temporal jet, and the spatial far wake is the temporal wake in the limit U_s/U_∞ → 0. Data
(Result 79): the temporal jets give S_T = 0.071-0.072, inside the plane-wake band 0.060-0.105 in the same
normalisation, while the spatial plane jet is 0.100-0.110. With the same ν_t/(U_s b) the exact similarity identities
give S_T/S_spatial = ⟨fF/2⟩/⟨ξf⟩ = 0.39 for a Gaussian shape; the data give 0.68. So the temporal jet carries about
1.7 times the spatial jet's eddy viscosity per U_s b on the same mean profile. The wake/jet row is therefore the
spatial-versus-temporal difference of one flow (plus the initial-condition spread inside the wake band). A kernel in y
cannot see it; what can is whatever the spatial jet has and its temporal twin has not: non-uniform streamwise
advection (the edge fluid is slow, the core fast), the axial strain ∂U/∂x, the entrainment inflow. Caveat: the
temporal DNS are at low Reynolds number (Re_λ 50-100).

### 2026-12-11, sketch S5 declared (before running): a scale-free kernel for the entry exam (Hilbert closure)

Idea (paper). The only order-zero, scale-free, odd linear operator on a line is the Hilbert transform H. With the
wall acting as a mirror (U extended evenly through each wall, so the channel becomes periodic with period 4h), the
Hilbert transform of a log profile is exactly constant: H[(u_τ/κ) ln|y|] = (π/2)(u_τ/κ) sgn y. So the closure

    −u′v′ = (2κ/π)² · H[U] · |H[U]|   (sign: that of dU/dy in a wall layer)

has no length and no velocity scale except U itself, gives constant stress with the given κ in a log layer, and
vanishes on a channel centreline by symmetry (H of an even function is odd), where the total stress also vanishes.
Walls enter only as the boundary of the integral (the mirror), never as a distance. Known on paper already: (i) it
fails L5 by the structural remark (wake/jet = 0.39 like every profile closure); (ii) on a mixing layer H[U] grows
like ln|y| outside the layer, so a mirror-free free stream needs care; (iii) near a wall H[U] ~ y ln y, so the
stress goes like y² ln² y, not y³ (R7): a viscous damping question for later. Prior art to ask for: Epps and
Cushman-Roisin's order-1 fractional Laplacian (they report the log law with u_τ as velocity scale); a Hilbert form
squared with no velocity scale was not in the report.
**Decisive a-priori test.** On the channel DNS at Re_τ 550, 2000, 4179 and the pipe DNS (same formula on the radial
line, mirrored through the wall and the axis, no area weighting: a declared simplification), compute the closure's
stress from the DNS mean profile and compare with the DNS turbulent stress τ − dU⁺/dy⁺. Keep if the ratio is within
±15% of a Reynolds-independent constant over 50 < y⁺ and y/h < 0.8 in all of them (the constant then replaces
(2κ/π)²). Drop if the ratio drifts with y/h by more than that, which would mean the outer flow dominates the integral
in the wrong way. Script `sketches/s5_hilbert.py`. Time box one hour.

**Outcome of S5 (2026-12-11, screen-grade; `sketches/s5_hilbert.out`).** FAIL by the declared test, but the most
informative sketch so far.
- Check: H[ln y] near the wall of a large mirrored box is −1.56 to −1.70 (π/2 = 1.571 expected): the log-layer
  identity holds numerically.
- Channel, ratio model/DNS of −u′v′⁺ with C = (2κ/π)², κ = 0.40: 1.01-1.15 over y/h 0.1-0.5 at every Re_τ 550-4179,
  with no length and no fitted constant; then 0.79-0.92 at 0.6, 0.66-0.77 at 0.7, 0.48-0.57 at 0.8. At y⁺ = 50 it is
  1.42 at every Re (the mirror makes the wall a kink, and the buffer layer leaks into H).
- Pipe (planar formula on the radial line, a declared simplification): 1.15-1.48 over y/h 0.1-0.6, falling with Re
  (pipe 1132: 1.34-1.48; pipe 12055: 1.15-1.25); the pipe and channel constants differ by 20-35%.
- Why the outer layer fails, structurally: H of a profile even about the centreline is odd and linear there, so H² is
  quadratic, while the exact stress is linear (1 − η). A square of one order-zero operator cannot have the right
  centreline behaviour. Any fix needs an even, finite second factor, and I found none that is not a global velocity
  (which breaks the log layer) or a fit.
- Decision: **drop the squared Hilbert form**. **Keep** the facts: a scale-free, wall-as-mirror kernel reproduces
  the channel's log and inner-outer stress to ±15% over y/h 0.05-0.5 with κ alone; and its failure mode (centreline
  quadratic, pipe geometry) is specific. Asked the coordinator for a prior-art check (Hilbert / order-1 fractional
  closures with no velocity scale) before any further sketch on it.

## Where the line stands after S1-S5 (for the coordinator's review)

1. The closest published form (Villermaux 2025) fails with one constant (S1, S2).
2. Charter test 1 is answered: windows on the cross-stream profile need the wall distance for the wall rows and put
   the mixing layer on the wrong side of the jets (S3, S4).
3. A scale-free kernel can produce the log layer without wall distance (S5, and S3 part B), but neither form found
   gets the channel's outer layer.
4. On paper: no closure on the cross-stream mean profile can pass L5 (wake/jet), local or non-local, because a
   temporal wake is exactly a temporal jet and the spatial far wake is its limit. The data (Result 79) say the
   temporal jet carries about 1.7 times the spatial jet's ν_t per U_s b. The jet/wake row is a spatial-development
   effect, which a kernel in y cannot see.
Next candidates (none started): (a) a two-dimensional kernel along the mean streamlines that sees non-uniform
advection (the core outruns the edge in a spatial jet, not in its temporal twin), declared as a sketch with the R79
ratio 1.7 as its decisive number; (b) the Hilbert closure's outer-layer fix, only if the prior-art check finds the
square form unpublished and a principled even factor exists.

### 2026-12-11, candidate (a) checked on paper before any sketch: dropped

A kernel of eddy size along the mean streamlines averages ν ∝ U_s b over the last turnover. In a spatial plane jet
the eddy travels about b per turnover, over which U_s b (∝ x^½) changes by about S/2 ≈ 5%; in a round jet, a
temporal jet or a wake U_s b is constant along the path. So an eddy-sized streamwise kernel separates the spatial jet
from its temporal twin by O(S) ≈ 5-10%, against the 1.7 needed. A longer kernel (memory over 1/S eddy lengths) is the
streamline lag and relaxation already in the ledger, or the initial state. Not run.

Observation passed to the coordinator as a seed for the backlog (outside this charter, which is non-local): the
extra-strain ratio |∂U/∂x|/|∂U/∂y| at the centre of the layer is about S/2 = 0.05 in the plane jet, S ≈ 0.09 in the
round jet and → 0 in the far wake and the temporal jet; with Bradshaw's (1973) rule of thumb (an extra strain of e/S
changes the stress by about 10 e/S) that is a 50% and 90% reduction, in the order wake > plane jet > round jet that the
bands need. The mixing layer (no extra strain, yet the lowest need in ν_t/(U_s δ_ω)) does not fit this order in that
normalisation. Not tested; a local idea.

**State: waiting for the prior-art check requested in report 2. No sketch running.**

### 2026-12-11 (evening): D46 drafted

Coordinator agreed two entries: D46 (this line) = exact reduction; D45 (wildcard) = bound for local closures, citing
D46. Draft in `reports/turbmom_derivations.md` on this branch; check script `validation/turbmom_d46_wake_jet_reduction.py`
(verify_logs OK). Prediction: unseen temporal plane jets/wakes have S_T in 0.060-0.105. Next: judge feedback;
prior-art report; then decide between the Hilbert outer fix and a bench recommendation.

### 2026-12-11 (evening): line assessment after S1-S5 and D46

- D46 revised (eb2b436) after reading Ghosal & Rogers (1997) in full; the first blind prediction was contradicted by
  their forced state (S ≈ 0.27) and narrowed to unforced temporal flows. Waiting for both judges via the coordinator.
- Cushman-Roisin & Jenkins (2006) is the nearest published form to S5 (quadratic, scale-free); closed access, on the
  Wanted list. S5 is not resumed unless the paper arrives (it must be tested as published first).
- What the foundation offers, judged against the charter:
  1. Free shear (the charter's motivation). D46: with A1, the wake/jet row is the temporal/spatial jet ratio. A kernel
     in y cannot tell the two apart except through their small difference in shape; an eddy-sized kernel in x changes
     the spatial jet by O(S). So non-locality is not the missing ingredient for L5, on present evidence.
  2. Entry exam. Every flow-set kernel tried reaches the wall in the log layer (good) but none caps the outer channel
     without the wall distance or the stress (S3, S5). The exam is not passed and no candidate is left.
  3. Separation and reattachment (L7, L8, D42/D43): a non-local length would plausibly carry the shear layer's length
     into the recovery region. Untested; it would need the 2-D solvers and is a long step from the entry exam.
- Recommendation to the coordinator: bench the line after D46 is judged, keeping its state; return condition: the
  Cushman-Roisin & Jenkins paper or a measured momentum kernel above Re_τ 180 or in a free shear flow (none committed).
  Alternative if a slot has nothing better: one time-boxed sketch on item 3 (a priori, D&S step data: does a
  window-averaged length over the upstream shear layer reproduce the measured 1.2-1.4 κy at x/H 32?).

### 2026-12-11, sketch S6 declared (before running): does fading upstream memory explain the recovery excess (L7)?

Coordinator decision: one time-boxed a-priori sketch on L7, then the bench decision when D46 is judged. Data only
(Driver & Seegmiller 1985, α = 0, `data/backstep_driver1985_profiles/profiles_alpha0.csv`); no held-out data.
Script `sketches/s6_recovery_memory.py`. Time box one hour.
**Quantity.** R(x, y) = l/(κ y), l = √(−uv)/|dU/dy|, slope by D43's E1 three-point formula (E2 local quadratic as
the reading-error check), κ = 0.401, y from the step-side floor, at y/H = 0.15, 0.2, 0.3, 0.4, 0.6 (interpolated),
stations x/H 8, 10, 12, 14, 16, 20, 32. Excess E = R − 1.
**Hypothesis (any kernel of the line's kind).** The length at (x, y) is a non-negative-weighted average along x of
upstream lengths, with a kernel that depends on x − x′ (or on eddy turnovers) and fades, relaxing toward a local
wall-attached value κy. Then at fixed y the excess is non-increasing downstream, and between stations it decays by
a factor exp(−Δx/L) with one memory length L.
**Decisive numbers.** (1) E(32)/E(20) at each height: memory predicts < 1 beyond the reading error (the E1-E2
difference). (2) Fit L per height from E(x) over x/H 10-32 (log-linear); a single kernel needs the L to agree within
a factor 2 across the five heights.
**Keep** if both hold at four of five heights. **Drop** if E(32) ≥ E(20) within reading error at three or more
heights, or the L spread exceeds 2×. Known caveats (D43, both judges): the excess is resolved only at the sampled
heights; a thinner wall layer below 0.15 H is not excluded; the C_f reference velocity is unverified (does not enter R).

**Outcome of S6 (2026-12-11, screen-grade; `sketches/s6_recovery_memory.out`). DROP.** By the declared rule both
tests fail. E(32) ≥ E(20) within reading error at four of five heights: the excess grows at y/H 0.15 (0.23 → 0.29) and
0.6 (0.04 → 0.27), and falls only within error at 0.2 and 0.3. The fitted memory lengths spread by 5.8× (L/H 12, 16,
25, 72, and growth at 0.6). At x/H 32 the ratio l/(κy) is nearly uniform, 1.27-1.38 over y/H 0.15-0.6, while at
x/H 20 it ranges from 1.04 to 1.48. That looks like a different equilibrium of the recovering layer (a uniform
factor, as if κ were about 0.52, or an origin shift of y), not the fading imprint of the shear layer. A fading
upstream kernel of the line's kind does not explain the L7 excess on these data. Stopped here as instructed.

### 2026-12-12, sketch S7 declared (before running): D46 item (iii), how different are the spatial and temporal jet profiles?

Owner instruction of 2026-12-12: keep researching autonomously; the coordinator is told. The line stays benched for
the scoreboard; this is sketch-lane work on D46's open item (iii), screen-grade.
**Question.** A closure on the cross-stream mean profile (local or non-local in y), scaled by U_s and y_1/2, assigns
ν_t/(U_s y_1/2) as a functional of the normalised profile f(ξ). If the measured spatial and temporal plane-jet
profiles are nearly the same f, such a closure gives them nearly the same ν_t/(U_s y_1/2), while the momentum
identities (D46 E2, E4) applied to the measured rates require ν_T/ν_S of about 1.35 on the axis rising outward. The
ratio of the two relative differences is the sensitivity (gain) the closure functional must have.
**Data.** Spatial: Gutmark & Wygnanski (1976), AGARD SHL31 (`data/free_shear_agard/SHL31_planejet.dat`), U/U_c vs
y/y_1/2. Temporal: van Reeuwijk & Holzner (2014) U fit (R79, c = 0.146) and digitised panel b; Cimarelli et al.
(2021) fig. 4 U (z in Kolmogorov units, normalised here by its own half-width).
**Measures.** (1) δ_f = max |f_T − f_S| over 0 ≤ ξ ≤ 2, and the L2 difference. (2) Required ν_T/ν_S(ξ) from the
identities with each flow's own measured f and the rates S_T = 0.071, S_S = 0.105 (spatial band midpoint; GW76
reports 0.10). (3) Gain G = |ln(ν_T/ν_S)| / (δ_f in L2 relative norm), at ξ = 0.5, 1, 1.5.
**Decision (declared).** If δ_f ≤ 0.03 (twice the digitising error) and G ≥ 10, record that (iii) is answered "only
by a closure whose ν_t responds at least tenfold to profile-shape changes": fragile in the sense that the reading
error of the data exceeds the shape signal, and recommend D46 (iii) be closed with that conditioning statement. If
δ_f > 0.05, the shapes do differ and (iii) stays open: then report which feature (tails, curvature at the axis)
carries the difference, as a lead for a non-local functional.
Script `sketches/s7_profile_gain.py`. Time box one hour.

**Outcome of S7 (2026-12-12, screen-grade; `sketches/s7_profile_gain.out`). (iii) stays open; the lead is the tails.**
- Profile differences (0 ≤ ξ ≤ 2, ξ = y/y_1/2): temporal vs spatial (GW76, renormalised to its own half-width)
  max 0.054-0.096, relative L2 0.036-0.081, above the declared 0.05. But the vRH digitised panel against its own fit
  already differs by max 0.065: the signal is the size of the reading scatter over most of the profile.
- Where the classes differ: the tails. Near ξ 1.7-1.85, the spatial sources give U/U_c 0.10-0.17 (GW76 table and
  symbols, Ramaprian & Chandrasekhara symbols) and the temporal ones 0.03-0.11 (vRH fit, da Silva & Pereira symbols,
  Cimarelli at Re 1000 highest). RC drops to 0.010 at ξ 2.1, so the outermost points disagree within the spatial
  class too. Caveat: hot-wire data overestimate the mean at a jet edge (high intensity, flow reversal), which would
  fatten GW76's tail; whether RC used LDA is not checked here.
- Required ν_T/ν_S from the identities with each flow's own measured f: 1.1-1.9 depending on ξ and dataset (vRH fit
  1.39, 1.87, 1.44, 1.17 at ξ 0.25, 0.5, 1, 1.5; Cimarelli 1.12, 1.61, 1.70, 1.61). A profile closure would need a
  gain of 5-15 (|ln ν ratio| per unit relative L2 shape change).
- Reading for D46 (iii): not closed. A closure on the mean profile could in principle separate the spatial and
  temporal jets only by reading the outer, intermittent part of the profile (ξ ≳ 1.5), and with a large gain. That
  points at the entrainment region: the spatial jet's tail is fed by the entrainment inflow V, which the temporal jet
  does not have. A non-local functional that weights the tail is the one form of this line not yet tried; whether it
  can do so without the fragility the gain implies is the open question. Not pursued further today.

### 2026-12-12, candidate S8 checked on paper: entrainment-velocity functional, dropped before running

Idea from S7's lead: let ν_t depend on the entrainment ratio E = |V_e|/U_s, a non-local integral of ∂U/∂x across the
half-layer (E ≈ S F(∞)/2 ≈ 0.056 for a Gaussian spatial plane jet; 0 for the temporal jet and → 0 for the far wake).
Dropped on paper: (1) it is the integral of Bradshaw's extra strain (∂V/∂y = −∂U/∂x), i.e. backlog I6 moved from the
point to the layer; (2) in the round jet V ∝ 1/r outside the layer, so an edge value of E needs a chosen radius (an R10
choice); (3) it says nothing about the mixing layer, which needs the least ν_t per U_s δ_ω while having E → 0 in its
small-ΔU temporal form. Not run.

### 2026-12-12, sketch S9 declared (before running): is the jet/wake gap in the intensity or in the structure?

Data first, no closure. The structure ratio a₁ = |u′v′|/k at the stress peak and its profile over ξ 0.5-1.5, for the
spatial plane jet (GW76, AGARD SHL31: u′, v′, w′, u′v′), the temporal plane jets (vRH: digitised u′v′ and e;
Cimarelli fig. 4: rms values, its flux φ₁₃) and the temporal plane wake (MRE unforced and weakly forced: normal
stresses digitised; u′v′ from the identity with S = 0.060 and 0.105). Also k_peak/U_s².
**Decision.** If a₁ agrees within ±15% between spatial and temporal flows while k_peak/U_s² differs by more than 30%,
the gap is in the intensity: a closure must carry an energy-like variable (D47's source 1) to see it, and profile or
kernel closures cannot. If a₁ differs by more than 30%, the gap is in the structure of the stress. Otherwise
undecided. Script `sketches/s9_structure_ratio.py`. Time box one hour.

**Outcome of S9 (2026-12-12, screen-grade; `sketches/s9_structure_ratio.out`). The gap is in the intensity.**
Temporal against spatial plane jet: a₁ at the stress peak ×1.09 (Cimarelli) and ×1.15 (vRH), inside ±15%; k_peak/U_s²
×1.50 and ×1.52 (0.127-0.129 against GW76's 0.085). By the declared rule the jet/wake gap is carried by the turbulence
intensity, not by the structure of the stress: a closure that sees it must carry an energy-like variable (D47's
source 1) or otherwise know the intensity. The temporal-wake class itself spreads both ways with initial conditions
(MRE unforced: a₁ ×1.38 at k ×0.96; weakly forced: a₁ ×1.07 at k ×2.35; wake u′v′ from the identity with a Gaussian
shape, so shape-assisted). Consequence for this line: a kernel on the mean profile is the wrong object for L5; the
intensity difference between the temporal and spatial jet is what has to be predicted, which is an energy-budget
question (advection by the spatial jet's decelerating core and entrainment inflow against pure time decay).

### 2026-12-12, sketch S10 declared (before running): does k-ω 2006 (reference, as published) get the intensity gap?

S9 says the spatial/temporal jet difference is an intensity difference (k_peak/U_s² ×1.5, a₁ ×1.1). k-ω 2006 carries
k. By D46 its small-deficit plane wake (scored row, `sigma.similarity(..., closure="komega")`) is its temporal plane
jet. Measure from its similarity solutions: S, k_peak/U_s², a₁ at the stress peak, for plane jet and plane wake.
**Decision.** Compare its ratios (wake/jet) with S9's data ratios (temporal/spatial jet: k ×1.50-1.52, a₁ ×1.09-1.15,
S_T/S 0.65-0.71 on the momentum-balance values). Report which of k, a₁, S k-ω gets right and which it misses by more
than 20%. This is a diagnostic of a reference model, screen-grade, no claim for this line.

### 2026-12-12, sketch S11 declared: S9's rival, technique and source rather than flow class (coordinator's request)

Rival: the ×1.5 in k_peak/U_s² between temporal (DNS) and spatial (hot-wire) plane jets comes from technique,
normalisation or Reynolds number. **Disclosure:** the overlay values of vRH fig. 4(e) (GW76 hot wire, Ramaprian &
Chandrasekhara 1985 spatial, da Silva & Pereira 2008 temporal DNS) were printed in this session (during S7) before
this declaration, so the test is not blind; it is stated here before being computed.
**Test.** From the committed data only: peak √k/U_c and k_peak/U_c² for each source, grouped (spatial: GW76 table,
GW76 overlay, RC overlay; temporal DNS: vRH panel e, Cimarelli fig. 4, dSP overlay). Within-class spread = max/min of
k_peak inside each class; between-class gap = ratio of the class medians.
**Decision.** S9's conclusion survives only if each within-class spread is below the square root of the between-class
gap (so the classes separate). Otherwise S9 is withdrawn as undecided: the committed data cannot separate the flow
class from the source. A within-technique comparison (spatial DNS such as Stanley, Sarkar & Mellado 2002, not
committed) would then be needed.

**Outcome of S11 (2026-12-12, screen-grade; `sketches/s11_source_spread.out`). S9 WITHDRAWN as undecided.**
Peak k/U_c²: spatial 0.070 (RC85), 0.081-0.085 (GW76 hot wire), spread 1.20; temporal DNS 0.127-0.129 (vRH,
Cimarelli) but 0.073 (da Silva & Pereira 2008 overlay), spread 1.75. Median gap 1.57, √gap 1.25: the temporal class
spread exceeds it, so by the declared rule the committed data cannot separate the flow class from the source. One
temporal DNS (dSP) sits with the spatial experiments. Caveat: the dSP overlay's normalisation is taken from vRH's
figure, where the GW76 symbols match the SHL31 table within 2-4%, so it is probably right but is not checked against
the dSP paper (not read). What would decide it: a spatial plane-jet DNS or LES with k and u′v′ (Stanley, Sarkar &
Mellado 2002; wanted, not committed), or the dSP paper's own statistics. The intensity-vs-structure question is
therefore open again; S9's conclusion and its implication for this line are withdrawn.

**S10 partial (n = 1001 only; both solves flag converged = False, so read with care).** k-ω 2006 as published:
plane jet S 0.107, k_peak/U_s² 0.076, a₁ 0.284 (close to GW76's 0.085 and 0.277); plane wake (its temporal jet, D46)
S 0.110, k_peak/U_s² 0.243, a₁ 0.247. Wake/jet: S 1.03, k_peak 3.19, a₁ 0.87. Against the temporal/spatial data
(S 0.65-0.71 on momentum-balance values; k 0.9-1.6 after S11), k-ω puts three times the spatial jet's intensity into
its temporal jet and so spreads it as fast as the spatial jet. It passes the wake/jet row by over-energising the wake.
The n = 2001 runs are pending.

**S11 follow-up (reading, 2026-12-12).** Stanley, Sarkar & Mellado (2002, JFM 450, 377-407; open PDF from the
authors' group site, read in the parts used: §3 and figs. 11-14, tables 1-3). Their spatial plane-jet DNS (Re_h 3000,
Re_δU 4838 at x/h 12, near-self-similar at x/h 10.5-12) "compare[s] reasonably well" with GW76 and RC85 in u′², w′²
and u′v′, with v′² about 20% higher (attributed to their inflow forcing). So within the spatial class a DNS agrees
with the hot-wire and second experiment: the technique rival does not explain the spatial value (k_peak/U_c² about
0.08, perhaps +5% from v′²). The unresolved disagreement is inside the temporal DNS class (vRH 0.129, Cimarelli 0.127
against the dSP overlay 0.073). The dSP paper (Phys. Fluids 20, 055101, 2008; erratum 21, 019902, 2009) has no open
copy found; it goes on the Wanted list. S9 stays withdrawn until that is resolved.

**Outcome of S10 (2026-12-12, screen-grade; `sketches/s10_komega_gap.out`, n = 1001 and 2001 agree within 0.2%).**
k-ω 2006 as published (similarity, `sigma.similarity(kind, closure="komega")`): plane jet S 0.1069, k_peak/U_s² 0.076,
a₁ 0.284; plane wake = its temporal jet (D46) S 0.1103, k_peak/U_s² 0.243, a₁ 0.248. Wake/jet: S 1.03, k_peak 3.18,
a₁ 0.87. Against the data: its spatial jet matches GW76 and the Stanley DNS (k 0.085-0.097, a₁ about 0.27); its
temporal jet carries 0.243 against 0.073-0.129 in the temporal DNS, i.e. 2-3 times too much energy, and spreads 50%
faster than the temporal-jet DNS (0.110 against 0.071). It passes the wake/jet row because the wake band (0.060-0.105)
reaches almost up to its over-energised value. This is the reference model; no claim for this line.
`converged = False` on every solve: S stationary to 7 digits; the stop test's ν_t and edge terms sit at a 2e-4 noise
floor (`sketches/s10_conv_verbose.py`); reported to the coordinator for the numerics audit.

**Note (2026-12-12): Reynolds number inside the temporal DNS class.** Re_λ: Cimarelli 2021 about 50, vRH 2014 about
100, da Silva & Pereira 2008 about 120 (Crossref abstract; paper not read). Their k_peak/U_c²: 0.127, 0.129, 0.073.
Not monotone in Re_λ (50 and 100 agree), so Reynolds number alone does not explain dSP's low value; initial
conditions or the dSP normalisation remain the candidates. Nothing follows until the dSP paper is read.

### 2026-12-12, reading R1 (no test declared; a data reading, screen-grade): a fourth temporal plane-jet DNS

Er, Laval & Vassilicos (2023), "Length scales and the turbulent/non-turbulent interface of a temporally developing
turbulent jet", J. Fluid Mech. 970, A33, doi:10.1017/jfm.2023.654; open accepted version on HAL
(https://hal.science/hal-04201069/file/Er-JFM-2023-Accepted-Version.pdf). Read: §2, §4, §5.1-5.2, figs 2-4. Temporal
planar jet, five-member ensemble, Re_λ 45-65 at the centreplane; self-similar for t/T_ref 30-100.
- Fig. 4a (read by eye from the 130-dpi render, ±0.005): centreplane K₀/u₀² ≈ 0.072-0.075 and K₀/R₀ ≈ 2.5, where
  R₀ = ⟨u′v′⟩_max, so R₀/u₀² ≈ 0.029.
- §5.1: dδ²/dt = A U_J H_J with A ≈ 0.058 and u₀δ = U_J H_J/2 (fig. 4b normalisation), so
  S_T = (1/u₀) dδ/dt = A U_J H_J/(2 u₀ δ) ≈ 0.058. (The factor uses fig. 4b's (u₀δ)/(U_J H_J/2) ≈ 0.98; not checked
  against their eq. 3.6, which I did not read.)
Comparison on the centreplane (k_axis/U_c²): vRH 0.110, Cimarelli 0.107; Er 0.072-0.075; dSP about 0.073 (overlay
at y/b 0.27); spatial GW76 overlay and RC85 0.06-0.08, Stanley DNS 0.090 (0.08 with its v′ corrected).
Reading: the temporal DNS split into two families. vRH and Cimarelli (sharing an author) are about 1.5 times more
energetic. Er (an independent group) and dSP sit with the spatial jets. All four temporal DNS have S_T 0.058-0.072,
below the spatial jet's 0.10-0.11. So the jet/wake gap in S is robust across the temporal sources, but the intensity
difference is not: on Er's numbers the temporal jet has the spatial jet's intensity and about 1.2 times its peak
shear stress (0.029 against 0.0234), i.e. a different stress structure. With S9 already withdrawn, this reverses the
lean of S9: the gap may sit in the structure (a₁), not the intensity. Undecided until the families are explained
(initial conditions, domain size, averaging window). Nothing here is evidence.

**Reading R1, continued (2026-12-12; arithmetic on the values above, screen-grade).** vRH (§3-4, arXiv v3, read
in the parts used) note their "slightly higher turbulence levels ... compared to those observed by others" and put it
down to initial conditions (non-universal self-similarity); their statistics are from t/t* 150-300 in a domain 3 times
dSP's. The ratio of growth rate to centreplane intensity removes that spread:
- temporal: S_T/√(k_axis)/U_c = 0.216 (vRH: 0.0715, k 0.110), 0.217 (Cimarelli: 0.0711, 0.107), 0.216 (Er: 0.059,
  0.0735). k varies by 1.5 times across the three; the ratio by 1%.
- spatial: 0.36-0.38 (GW76: S 0.100-0.105, k_axis 0.076; Stanley: k about 0.08).
So within the temporal class the initial-condition spread in S is carried entirely by the intensity (S_T ∝ q_axis),
and at equal intensity the spatial jet spreads 1.7 times faster than the temporal one. If this holds, the jet/wake
row needs two things a closure can be tested on separately: (i) growth proportional to the carried intensity at fixed
flow class (a closure carrying q gets this; a profile closure cannot follow initial conditions at all); (ii) a factor
1.7 between spatial and temporal growth at equal q, which is D46's open item restated per unit intensity.
Caveats: three temporal sources, two of them from one group; Er's S_T is derived from the paper's A and fig. 4b
(eq. 3.6 not read); dSP has no S here. Kinematic remark, not checked: 0.216/0.37 = 0.58 is close to the usual
convection velocity of large structures in plane jets (about 0.6 U_c), i.e. the spatial jet grows per unit time in
the frame of its large eddies about as its temporal twin does. A lead, not a result.

### 2026-12-12, sketch S12 declared (before computing): does the temporal wake obey the temporal jet's S/√k_axis?

By D46 E1 the temporal plane wake is the temporal plane jet (one equation set). If R1's regularity is a property of
the class, the MRE wakes obey it too. **Prediction (frozen here):** S = 0.216 √(k_axis)/U₀ within ±10% for both MRE
cases, with k_axis = (u′² + v′² + w′²)/2 at y = 0 from `data/plane_wake_moser1998/fig5_normal_stresses.csv` (already
in units of U₀²) and S from the benchmark/R79 normalisation (unforced 0.060, weakly forced 0.105). Disclosure: I have
seen these normal-stress files (S4, S9) but have not computed the axis k or this ratio. **Decision:** both within
±10%: the regularity holds across jet and wake temporal data (four groups, three initial-condition levels) and is
worth a derivation entry; one or both outside: it is a coincidence of the three jet sources, record and drop.

**Outcome of S12 (2026-12-12, screen-grade). FAILS as declared; recorded and the class claim dropped.**
MRE axis values (digitised by eye earlier, ±0.003): unforced k_axis 0.0595, S/√k_axis 0.246; weakly forced
k_axis 0.1745, S/√k_axis 0.251. Predicted S from the jets' 0.216: 0.053 and 0.090, i.e. −12% and −14%, outside the
declared ±10%. So R1's 0.216 is not shown to be a property of the temporal class. What remains, as an observation and
not a claim: inside each family the ratio is flat across a large intensity range (jets: 0.214-0.217 over k ×1.5;
MRE wakes: 0.246-0.251 over k ×2.9), and the two families differ by 15% although their equations are identical (E1).
Candidates for the offset: the digitised MRE axis values, the profile-shape difference between the DNS, or the
normalisation of the different studies. The statement "growth per unit intensity is flat within a family under
initial-condition changes" stays a lead for a closure that carries q (D47 source 1), with no claim attached.

**R1, rivals recorded (coordinator, 2026-12-12).** (1) Reynolds number: Er's ensemble is at Re_λ 45-65, below vRH
(about 100) and dSP (about 120). A Re dependence of k would rival both "two families" and "structure, not intensity".
Against it, on the committed numbers: Cimarelli is at Re_λ about 50, like Er, but sits with vRH (k_axis 0.107 against
Er's 0.0745), and dSP at the highest Re_λ sits with Er. So k is not monotone in Re_λ across these four; the rival is
not excluded, because the four also differ in initial conditions, domain and averaging window. (2) Caution (a): with
ν_t ∝ √k y_1/2 at a fixed profile shape, S ∝ √k/U_c follows dimensionally, so the 1% flatness inside a family is
close to an identity and carries little information. The informative number is the factor between classes.

### 2026-12-12, sketch S13 declared (before computing): the between-class factor under identical definitions

Caution (b). For every source, compute S/√k with S = growth of the velocity half-width (spatial dy_1/2/dx; temporal
(1/U_c) dy_1/2/dt), k = (u′² + v′² + w′²)/2 over U_c², taken (A) on the axis and (B) at its peak where the source
gives a profile (Er gives the centreplane only, so it enters (A) only). Then the between-class factor F = median
spatial / median temporal, for (A) and (B), with the temporal set taken as the jets alone and as jets plus MRE wakes.
Also the mixing length per √k from the exact identities (D46 E2, E4) at ξ = 1: ℓ_k = ν_t/(√k y_1/2), using a Gaussian
f for every flow (one shape for all, so the identities alone carry the class difference).
**Decision.** F survives caution (b) if all four variants (A/B × jets/jets+wakes) lie within 1.4-2.0. Then draft the
derivation entry as the coordinator described (momentum and k equations, committed script, Stanley and Er data). If
any variant falls below 1.3, F is not robust; record and stop.

**Outcome of S13 (2026-12-12, screen-grade; `sketches/s13_between_class.out`). F survives caution (b).**
F = 1.68 (axis k, temporal jets), 1.67 (axis, jets + MRE wakes), 1.72 (peak k, jets), 1.68 (peak, jets + wakes): all
inside 1.4-2.0. With peak k the MRE wakes move toward the jets (0.210, 0.236 against 0.199-0.200), so part of S12's
15% offset was the axis-versus-peak choice. Half-width convention is the same in every source (U = U_c/2). Mixing
length per √k at ξ = 1 from the identities with one Gaussian shape: spatial 0.10-0.11, temporal jets 0.155-0.157,
MRE wakes 0.177-0.181. Side note (S10 numbers, not computed here): k-ω 2006's own ratio is 0.107/√0.0763 = 0.387
(jet) against 0.110/√0.2431 = 0.223 (its temporal jet), F = 1.74: k-ω gets the factor and misses the wake's
intensity level.
Per the coordinator's instruction, the next step is a derivation entry (momentum and k equations, committed script,
Stanley and Er data), with a blind check declared inside it.

### 2026-12-12: D50 drafted, judged UNSOUND, closed as NEGATIVE (45bc333)

D50 (axis identity F = 2 (κ_S/κ_T)(Λ₀,S/Λ₀,T); reading "one axis mixing length per √k, flatter spatial axis") was
judged UNSOUND: P1 was contradicted by committed HCG data (Λ₀ 0.092-0.095 against 0.16-0.22) and P2 was settled by the
R74 log (F_kL 2.18), neither listed as SEEN. Closed as a negative; E1, E2 and the measured F (1.65-1.71) survive.
Lesson: grep data/ and validation/ for a predicted quantity before freezing it. Recommendation sent: bench the line again.

## 2026-12-12: backlog I21, assigned to this line by the coordinator (sketch lane, data only, screen-grade)

### I21 declared (before any data run): homogeneous-shear transport along the measured peak-stress path

**Question.** Can each baseline closure's own homogeneous-shear dynamics, integrated along the measured path of the
separated layer's peak −u′v′ under the measured strain history, with only the inherited time scale T₀ = k₀/ε₀ free,
reproduce the stress growth on both the hump and the step?

**Closure ODEs along the path** (Lagrangian time t, dt = dx/U_c; S(t) = |∂U/∂y| at the peak; no diffusion, no
transport along or across the path; published constants; P = ν_t S², −u′v′ = ν_t S).
- k-ε, Launder-Sharma high-Re form (C_μ 0.09, C_ε1 1.44, C_ε2 1.92): dk/dt = P − ε; dε/dt = (ε/k)(C_ε1 P − C_ε2 ε);
  ν_t = C_μ k²/ε. Constant-S fixed point (x = ε/(kS)): x* = √((C_ε1−1)C_μ/(C_ε2−1)) = 0.2075; k grows as
  exp(0.226 St); P/ε = 2.09; −u′v′/k = 0.434 (sympy, in the script).
- k-ω 2006 (β* 0.09, β₀ 0.0708, α 13/25, C_lim 7/8, f_β = 1 in 2-D): dk/dt = P − β* k ω; dω/dt = α (ω/k) P − β₀ ω²;
  ν_t = k/ω̃, ω̃ = max(ω, C_lim S/√β*). With y = ω/S: the unlimited ω equation alone has y* = √(α/β₀) = 2.71, below
  the limiter threshold C_lim/√β* = 2.917, so the limiter is active at the fixed point; then y* = α/(2.917 β₀) = 2.515,
  k grows as exp(0.116 St), P/ε = 1.52, −u′v′/k = 0.343 (sympy, in the script).
- SA (c_b1 0.1355, c_w1 = c_b1/κ² + (1+c_b2)/σ, standard f_w, κ 0.41; f_v1 → 1 at these ν̃/ν): dν̃/dt = c_b1 S̃ ν̃ −
  c_w1 f_w (ν̃/d)², S̃ = S + ν̃ f_v2/(κ²d²), d the distance from the path point to the wall below; ν_t = ν̃ f_v1.
  Without destruction ν̃ grows as exp(0.1355 ∫S dt). SA carries no k: its inherited state is mapped from T₀ by
  ν̃₀ = C_μ k₀ T₀ (declared mapping, so the same T₀ grid serves all three).

**Path and convection velocity.** At each station the path point is the maximum of −u′v′ in the separated layer
(above the reversed-flow region). Primary U_c = U at that point; second reading U_c = (U_max + U_min)/2 over the
column. S from a local quadratic fit of U against y over ±2 grid points (the step LDV grid is coarse: about 4 points
across the layer at x/H 1; reported).

**Flows and data** (same code on each).
- Hump, PIV (Greenblatt 2006, regions 1-2, x/c 0.66-0.95): uv only; k₀ = −u′v′₀/0.30 (PIV k is biased, scout A2).
- Hump, WRLES (Uzun & Malik 2017, columns x/c 0.66-1.00): k₀ and u′v′ from the LES.
- Step, Driver & Seegmiller 1985, α 0 and α 6 (x/H 1-6): k₀ = 0.75(u′² + v′²) (no w′ in the LDV set).
- Step, Le, Moin & Kim 1997 DNS: only x/h 4 and 6 lie in the layer, so no path; used for the neglected-term estimate.
Start: hump x/c 0.66; step x/H 1.

**T₀ grid.** T₀ S₀ over 0.3-100, 41 values log-spaced; ε₀ = k₀/T₀, ω₀ = 1/(β* T₀).

**Measures.** Predicted −u′v′ over measured: hump at x/c 0.80 and 0.85 (PIV and WRLES); step at x/H 3 and 4 (α 0 and 6).

**Kill rule (backlog I21, numbers fixed here).** For each closure, the class "inherited time scale within single-point
transport" is dead if (K1) for every T₀S₀ in the grid at which the step is within ±20% at both x/H 3 and 4 (α 0, U_c
primary), the hump PIV prediction at x/c 0.80 is below 0.8 of the measured value; or (K2) the T₀S₀ intervals that put
each flow within ±20% (hump at 0.80 and 0.85; step at 3 and 4) are disjoint by more than the factor f that the
upstream states support, f = ratio of the equilibrium estimate T S = k/|u′v′| at the separating boundary layer's
stress peak (hump: WRLES x/c 0.65; step: D&S x/H −1), taken as at least 1.5. It survives if one T₀S₀ (within f)
serves both. The other readings (WRLES hump, α 6, second U_c) are reported and do not change the verdict.

**Neglected terms (ledger assumption I21-A).** Cross-stream and along-path transport are dropped. Estimated from the
Le, Moin & Kim budgets at x/h 4 and 6: |convection + turbulent transport + viscous diffusion| / production for u′v′
and for k at the u′v′ peak.

### I21 outcome (2026-12-12, screen-grade; `sketches/i21/i21_path_transport.py`, `.out`)

**Verdict by the declared rule: the class "inherited time scale within single-point transport" is DEAD for SA, k-ε
(Launder-Sharma) and k-ω 2006**, in both convection-velocity readings and both hump readings.
- Checks: the sympy fixed points reproduce the declared values (k-ε x* 0.2075, growth 0.226 per St, P/ε 2.09;
  k-ω 2006 limited branch ω/S 2.518, growth 0.116, P/ε 1.51; SA growth c_b1).
- Primary U_c (U at the peak): on the step the declared path is degenerate. On the coarse LDV grid the −u′v′ peak at
  x/H 2.5-5 sits on the slow side of the layer (U 0.04-0.12), so the residence time explodes (∫S dt = 61 against 12.7
  with the mean U_c) and no T₀ puts step α 0 within ±20% at both x/H 3 and 4 for any closure. K2 then fires formally
  (no step interval). This is an artefact of the declared primary definition on that grid, reported as such.
- Second reading U_c = (U_max + U_min)/2 (all four paths sensible): T₀S₀ within ±20% at both targets:

  | Closure | hump PIV | hump WRLES | step α 0 | step α 6 | hump at x/c 0.80 where step α 0 works |
  |---|---|---|---|---|---|
  | SA | 9.8-11.3 | 8.5-9.8 | 3.5-4.7 | 3.1-3.5 | 0.37-0.50 |
  | k-ε | 4.7-5.5 | 5.5 | 3.1 | 3.1 | 0.45 |
  | k-ω 2006 | 15.1 | 13.1-15.1 | 4.7-5.5 | 4.7 | 0.23-0.29 |

  K1 fires for all three (the hump is at 0.23-0.50 of the data wherever the step is served).
- Direction, the main finding: every closure needs a larger inherited T₀S₀ on the hump than on the step, by 1.7-5
  (geometric mid-points: SA 2.2-3.2, k-ε 1.7-1.8, k-ω 2.8-3.2 with the mean U_c). The upstream states give the
  opposite order: equilibrium T S = k/|u′v′| at the separating layer's stress peak is 2.16 on the hump (WRLES x/c 0.65,
  an accelerated layer) against 4.58 on the step (D&S x/H −1). The upstream-tied ratio is 0.47, so the needed ratio
  misses it by ×3.5-10.5. A time scale inherited from the upstream boundary layer cannot supply the hump's extra
  growth; it would have to be longer on the hump than anything upstream suggests.
- Neglected terms (I21-A), from the Le, Moin & Kim budgets at the −u′v′ peak: turbulent transport is −0.19 (x/h 4) and
  −0.36 (x/h 6) of production for u′v′, −0.13 and −0.40 for k; viscous diffusion about 0; convection +0.03 to +0.10.
  Transport removes 13-40% of production at the step's stress peak, so the dropped term is not small. Including it
  lowers the step's predictions and raises the T₀ the step needs, which narrows the gap but cannot reverse a ×3.5
  wrong-direction miss without much larger transport on the step than measured. The hump has no budget here.
- Where the history must live: not in an inherited time scale (wrong direction against the upstream states, for all
  three closures). The remaining candidates are cross-stream transport (13-40% of production at the step peak,
  unmeasured on the hump) and a second population (backlog I22). These are screen-grade numbers; nothing goes on the
  scoreboard.

### I21b declared (2026-12-12, before any code or run): frozen-mean-field transport of SA and k-ω 2006

**Question.** With the measured mean velocity frozen, do the baselines' full transport equations (production,
destruction, gradient diffusion across the layer, convection by the measured U and V) give the measured stress on the
hump and on the step? Only the turbulence equations are solved; there is no momentum equation.

**Models (published constants).**
- k-ω 2006: U·∇k = P − β* k ω + ∇·((ν + σ* k/ω)∇k); U·∇ω = α (ω/ω̃) S² − β₀ ω² + (σ_d/ω) ∇k·∇ω +
  ∇·((ν + σ k/ω)∇ω). Here ν_t = k/ω̃, ω̃ = max(ω, C_lim √(2S_ijS_ij/β*)), P = ν_t 2S_ijS_ij, and the constants are
  β* 0.09, β₀ 0.0708, α 13/25, σ* 0.6, σ 0.5, σ_d 1/8 when ∇k·∇ω > 0, C_lim 7/8, f_β = 1 (2-D).
- SA (standard, with f_v1, f_v2, f_w; no trip term): U·∇ν̃ = c_b1 S̃ ν̃ − c_w1 f_w (ν̃/d)² +
  (1/σ)[∇·((ν + ν̃)∇ν̃) + c_b2 |∇ν̃|²], with S̃ from the vorticity magnitude.
- Modelled stress −u′v′ = ν_t (∂U/∂y + ∂V/∂x), with ν_t = ν̃ f_v1 for SA.

**Geometry and grid.** Wall-following coordinates (ξ = x, η = distance above the bottom boundary, y = y_b(x) + η,
s = dy_b/dx). The operators are written exactly for convection (U ∂_ξ + (V − sU) ∂_η) and for the strain (metric
terms included). Diffusion is kept across the layer only, as (1 + s²) ∂_η(Γ ∂_η), and the cross-diffusion term of
k-ω uses η-derivatives only. Streamwise diffusion and the mixed metric terms are dropped (thin-layer; declared).
- Hump (WRLES columns, x/c 0.60-1.40 every 0.01c): η geometric from the wall (first point 5·10⁻⁶ c) to 0.25c, with
  160 points (grid A) or 320 points with ξ halved by linear interpolation of the columns (grid B). ν = 1/936000.
  Wall: k = 0, ω = 60ν/(β₀ η₁²), ν̃ = 0. SA wall distance d = η (vertical distance; declared approximation).
- Step (Driver & Seegmiller α 0): x/H 0-8 from the stations 0, 1, 1.5, 2, 2.5, 3, 4, 5, 5.5, 6, 6.5, 7, 8; U and V
  linear in x between stations and in y between the 0.1H data points. V is measured, so continuity is not used.
  y/H 0.1-3.0 above the floor, Δx 0.05 / Δy 0.025 (grid A) and half of both (grid B). ν = 1/36000 (Re_H about
  36,000). The near wall is not resolved by the LDV (first point 0.1H), so the bottom boundary sits at y = 0.1H with
  two declared treatments: (A) zero gradient for k, ω and ν̃; (B) Dirichlet from the data on that row (k =
  0.75(u′² + v′²), ν_t = −u′v′/∂U/∂y floored at ν). The spread between A and B is reported. At x = 0, y < 1 lies the
  step face: U = V = 0 there and zero gradient. SA wall distance: min of y, and of the distance to the step face or
  corner.
- Numerics: steady solve by implicit pseudo-time iteration, with first-order upwind convection in both directions
  (backflow is handled elliptically by the upwinding), central diffusion and linearised destruction. Inflow
  Dirichlet where U > 0 at the first column, zero gradient at the top and outlet and wherever the flow leaves.
  Converged when the maximum relative change per iteration is below 10⁻⁶.
- Hill (Krank 2018, 10 stations): not run. The stations are about one hill height apart over a separated layer that
  develops within one height, so a march between them would be set by the interpolation, not the data.

**Inflow states.** Hump at x/c 0.60, step at x/H 0 (y ≥ 1.1). k from the data: WRLES k, or 0.75(u′² + v′²) on the
step. ν_t,in = −u′v′/(∂U/∂y), floored at ν. The inflow time scale is swept: ω_in = m · k/ν_t,in and ν̃_in =
ν_t,in/m, with m ∈ {0.1, 0.3, 1, 3, 10} (m = 1 is the state consistent with the measured stress).

**Reported quantities.** Peak −u′v′/ΔU² and ν_t/(ΔU δ_ω), model and data, at hump x/c 0.80, 0.90, 1.00 and step
x/H 3, 4, 6 (ΔU = U_max − U_min of the measured column; δ_ω = ΔU/max|∂U/∂y|; ν_t at the measured peak). Second
reading on the step: the Le, Moin & Kim DNS peak −u′v′/ΔU² at x/h 4 and 6, listed beside the D&S data (different
Re_h, 5100 against 36,000).

**Convergence.** Grids A and B must agree within 2% on the reported model ratios; otherwise the number is flagged.

**Kill rule (coordinator's, numbers fixed).** "Cross-stream gradient-diffusion transport within the closure" is dead
for a closure if, for every m in the sweep, the frozen-field hump stress is below 0.8 of the WRLES data at x/c 0.80
and 0.90 while the step is within ±20% at x/H 3, 4 and 6 (bottom treatment A; B reported). If instead some m
reproduces both flows within ±20%, the baselines' failure lies in the mean-flow coupling, not the stress model, and
this is reported as such.

### I21b amendment 1 (2026-12-12, declared before the rerun; disclosed after seeing grid-A/B and convergence outputs)

What was seen: grid A results for every case, part of grid B, and a convergence study at m = 1 on the hump.
- k-ω converges: η 160/320/640 gives 0.264/0.285/0.294 at x/c 0.80; ξ ×2 and ×4 give 0.260 and 0.262.
- SA is non-monotone in η: 0.985/1.303/1.178. Its values are stationary in iteration count (1.303 at both 300 and
  1200 iterations at η 320), so its failing stop test is a local oscillation.
Cause: the declared inflow ν_t,in = −u′v′/(∂U/∂y) is ill-conditioned at the boundary-layer edge, where ∂U/∂y → 0.
Its maximum is 5.6·10⁻³, 5.4·10⁻² and 1.7·10⁻² on the three η grids. SA carries that edge value into the layer.
**Amendment.** ν_t,in = −u′v′/(∂U/∂y) only where −u′v′ ≥ 0.05 of its inflow peak and ∂U/∂y > 0. Elsewhere
ν̃_in = 3ν (SA's standard free-stream value) and ω_in = k_in/ν_t,in with ν_t,in = ν. The sweep m and everything else
are unchanged. The SA iteration cap is 400; its values are stationary by 300. Results before this amendment are
superseded and kept in the history for the record (commits up to 34a7b90). The kill rule is unchanged.

### I21b amendment 2 (2026-12-12, declared before the rerun)

Amendment 1 did not remove SA's grid dependence (η 320 still 1.303 at x/c 0.80). Diagnostic (`sketches/i21b/sa_diag2.py`):
the inflow column (x/c 0.60) has a local minimum of ∂U/∂y at η ≈ 0.022 where −u′v′ is still 7·10⁻⁴. ∂U/∂y reads
0.127 (η 160) or 0.013 (η 320) there, so ν_t,in jumps tenfold with the grid (5.6·10⁻³ against 5.4·10⁻²). The two SA
solutions differ from x/c 0.60 onward. **Amendment.** The inflow reduction is bounded by the mixing-length value of
an attached layer, ν_t,in = min(−u′v′/(∂U/∂y), κ η √(−u′v′)) with κ 0.41, applied after amendment 1's mask. The wall
distance enters only this inflow data reduction, not either closure. Everything else is unchanged.

### I21b outcome (2026-12-12; screen-grade, sketch lane; amendments 1-2 applied)

Outputs: `sketches/i21b/run_i21b.out` (grids A and B, every m, verdict block), `conv_komega.out`, `conv_sa.out`
(hump, m = 1). Ratios are model/data for the peak of −u′v′. Grid A is listed, with grid B in brackets where it matters.

**Verdict under the declared kill rule: not decidable, for both closures.** The rule needs some m that puts the step
within ±20% at x/H 3, 4 and 6 with bottom treatment A. No m does, for either model. The other branch (both flows within
±20% at one m) does not fire either. Nothing is killed and nothing is attributed to mean-flow coupling.

Hump, x/c 0.80 / 0.90 / 1.00 (data −u′v′/ΔU² 0.0138 / 0.0116 / 0.0137):
| m | k-ω 2006 | SA |
|---|---|---|
| 0.1 | 0.34 / 0.64 / 0.53 | 1.54 / 1.32 / 1.33 |
| 0.3 | 0.30 / 0.59 / 0.44 | 0.85 / 0.84 / 0.93 (B 0.78 / 0.80 / 0.92) |
| 1 | 0.26 / 0.55 / 0.37 (B 0.28 / 0.58 / 0.39) | 0.44 / 0.57 / 0.64 (B 0.40 / 0.55 / 0.63) |
| 3 | 0.24 / 0.51 / 0.33 | 0.32 / 0.48 / 0.54 |
| 10 | 0.23 / 0.49 / 0.30 | 0.29 / 0.46 / 0.51 |

Step, x/H 3 / 4 / 6, bottom A (data −u′v′/ΔU² 0.0071 / 0.0090 / 0.0126; Le, Moin & Kim 0.0087 at x/h 4 and 0.0122
at x/h 6):
| m | k-ω 2006 | SA |
|---|---|---|
| 0.1 | 3.06 / 3.00 / 3.43 | 3.36 / 2.52 / 2.46 |
| 0.3 | 1.34 / 1.08 / 0.90 | 1.97 / 1.65 / 1.51 |
| 1 | 0.95 / 0.58 / 0.27 | 1.13 / 1.01 / 0.77 |
| 3 | 0.89 / 0.49 / 0.10 | 0.98 / 0.82 / 0.49 |
| 10 | 0.86 / 0.46 / 0.05 | 0.96 / 0.79 / 0.43 |
Bottom B: k-ω m = 0.3 gives 0.95 / 0.76 / 0.81. SA bottom B is unusable: 8.7 at x/H 3 for every m, from
Dirichlet ν_t = −u′v′/∂U/∂y on the 0.1H row inside the bubble, and m = 10 diverges.

ν_t/(ΔU δ_ω) follows −u′v′/ΔU² within 10-20% in every SA case. k-ω's ν_t at the hump peak is 3-9× below the data at
x/c 0.90 even where its stress is 0.5-0.6: the k-ω stress peak sits off the measured one.

**Convergence (2% criterion): mostly not met; flagged.**
- k-ω, hump, m = 1, x/c 0.80. η 160 / 320 / 640 gives 0.262 / 0.283 / 0.292 (last step 3%); ξ ×1 / ×2 / ×4 gives
  0.262 / 0.259 / 0.261 (1%).
- SA, same point. η gives 0.440 / 0.463 / 0.467 (1%), but ξ ×1 / ×2 / ×4 gives 0.440 / 0.390 / 0.369, a 5-11% drift
  that is not converged.
- A against B: within 2-10% on the hump and within 0-15% on the step. The FLAG marks in the output are honest.
- The conclusions below rest on factor-2 to factor-4 gaps, not on 2% numbers.

**Reading (screen-grade).**
1. **k-ω 2006 cannot carry the hump stress with the exact mean field.** At x/c 0.80 it gives 0.23-0.34 of the data
   for every inflow state, a 50-fold range of time scale. Its hump response to m is weak (0.34 → 0.23), while the
   step's is strong (3.1 → 0.86). With the mean field frozen, the I21 hump deficit of k-ω is in the closure (source,
   sink and transport), not in mean-flow coupling. Formally this is not a kill, because the step is not matched within
   ±20% at any m either.
2. **SA reaches the hump only with an inflated inflow ν̃.** At m = 0.3 (ν̃_in 3.3× the measured-stress value) it gives
   0.85 / 0.84. That same m puts the step at 1.5-2.0×. The step wants m ≈ 1-3 and the hump wants m ≈ 0.3: the
   inherited-scale mismatch of I21 again (hump about 3× the step), now with exact convection and diffusion.
3. **Both closures lose the step stress by x/H 6 at m ≥ 1** (k-ω 0.27 → 0.05, SA 0.77 → 0.43). Near reattachment
   (D&S x_r ≈ 6.3) the frozen transport destroys stress faster than the data shows. The near-wall bottom treatment at
   0.1H is the main suspect: A and B differ, and B is broken for SA.
4. Neglected terms (declared): streamwise diffusion, mixed metric terms, SA wall distance d = η, first-order upwind.
   The ξ drift of SA (11%) is the size of the upwind error; it does not change any factor-2 statement.

Hill not run (declared). Earlier I21b numbers (up to commit 34a7b90) are superseded. SA's earlier hump ratio of about
0.99 came from the spurious inflow spike that amendment 2 removed.

### Candidate for review (2026-12-12; paper-first, NOT frozen, novelty check requested): what replaces the inherited scale

**What I21 and I21b leave.** No upstream-inherited turbulence scale fits both the hump and the step: the hump needs
about 3× the step's. With the mean field frozen, k-ω's hump deficit does not respond to the inflow state. The measured
numbers point another way. In the I21b reductions, the peak −u′v′/ΔU² of the separated layer is 0.0138 / 0.0116 /
0.0137 on the hump (x/c 0.80 / 0.90 / 1.00, separation at about 0.66), and 0.0071 / 0.0090 / 0.0126 on the step (x/H
3 / 4 / 6, separation at 0). For comparison, the self-similar plane mixing layer is about 0.010-0.013 (literature range;
the exact source still has to be fixed). These are the only numbers I have seen; they are disclosed here, and no other
reduction was made.

**Candidate (C-SL).** In a separated shear layer, the peak stress is not inherited from the upstream boundary layer.
It relaxes toward the free-mixing-layer equilibrium −u′v′/ΔU² = c_ml, set by the layer's own ΔU and δ_ω (a non-local,
two-point quantity, in the spirit of Villermaux 2025). The relaxation runs over a development distance counted in the
layer's own thickness, ζ = ∫ dx/δ_ω from separation, with one universal shape f(ζ) whose start is set by the
separating boundary layer: f(0) = (−u′v′/ΔU²) of the boundary layer at separation, measured on the ΔU and δ_ω of the
layer. The hump separates with a thick layer that has been decelerating, so ζ grows fast and it is near equilibrium by
x/c 0.80. The step separates with a thin layer, so it is still relaxing at x/H 3-4.

**Paper-first route.** The derivation would start from the exact shear-stress transport in shear-layer coordinates
(ξ, η/δ_ω), with the mean-flow similarity broken only by δ_ω(x). The closure assumptions, to be stated: pressure-strain
and turbulent transport take their mixing-layer self-similar form scaled on ΔU and δ_ω (one constant each, taken from
the mixing layer, not from these flows); the wall is felt only through ΔU(x). The output is a blind prediction of the
peak −u′v′/ΔU² against ζ on flows not used here.

**Falsifiable before any solver (data only).** Compute ζ(x) and the peak −u′v′/ΔU² along each committed separated flow
(hump WRLES, step D&S and LMK, Krank hill, Xiao hills, Coleman bubbles) and test collapse onto one curve. Kill: a
spread above ±20% at matched ζ across two or more geometries. Held out: the Xiao hills and the Coleman bubbles, not
looked at before the freeze.

**Known risks.**
- Coleman flat-plate bubbles lose thin-layer validity before separation (fact 39).
- k^1.5/ε lengths drift with Re (fact 38). C-SL uses δ_ω, not k^1.5/ε, which is deliberate.
- The relaxation of mixing layers from initial conditions is classical: Bradshaw 1966 on the development length of a
  free shear layer, and the Wygnanski and Oster papers on initial-condition effects. Novelty is likely low (N1-N2),
  except perhaps in its use as the separated-flow closure.

### C-SL addendum (2026-12-12, after the coordinator's notes; still not frozen, novelty check pending)

1. **Relation to the statistic of fact 17.** At the stress peak, −u′v′ = (l_m ∂U/∂y)², and with
   max ∂U/∂y = ΔU/δ_ω this gives peak −u′v′/ΔU² ≈ (l_m/δ_ω)². This is a monotone relative of l_m/δ_ω, not of the
   fact-17 excess, which divides l_m by the attached-layer surface F(a, b). The two are related but not the same.
   The class ordering of facts 21-25 (crests high, step middle, flat-plate bubbles low) is public, though, and it
   strongly constrains −u′v′/ΔU² as well. **The Xiao hills and the Coleman bubbles are therefore NOT held out.** On
   them, C-SL can only be an exam on known data: it can be killed there but not confirmed. A blind case has to come
   from outside data/ as it stands. If none can be found, the freeze will say that no blind case exists.
2. **Definitions under reversed flow.** At each station, ΔU = U_max − U_min over the column, with U_min negative
   inside a bubble. δ_ω = ΔU / max ∂U/∂y over the shear-layer part of the column: the wall region, where η < the height
   of U_min, is excluded. Separation is where C_f = 0, or the step edge. ζ = ∫ dx/δ_ω from separation.
3. **No free function in the initial condition.** C-SL is fixed as first-order relaxation,
   φ(ζ) = c_ml − (c_ml − φ₀) e^(−ζ/ζ_r). Here φ₀ is the measured −u′v′/ΔU² of the separating layer at ζ = 0 (a datum,
   not a parameter). c_ml is the mixing-layer DNS value, read before the freeze from a case not otherwise used. ζ_r is
   the single constant: derived on paper or calibrated on one named flow and frozen. The shape is then one curve per φ₀.
4. **Density rule (fact 24).** DNS and LES only, read with the three-window agreement rule. The D&S LDV step is a
   second reading only.
5. **Overshoot (coordinator's question).** The first-order form is monotone between φ₀ and c_ml. It never exceeds
   max(φ₀, c_ml) and never falls below min(φ₀, c_ml). **Kill, fixed now:** any DNS or LES station read with the
   three-window rule that lies more than 20% above max(φ₀, c_ml), or more than 20% below min(φ₀, c_ml), kills the form.
   Overshoot is not explained away by a second mode.
   - Known risk, disclosed: the hump WRLES reads 0.0138 / 0.0116 / 0.0137 at x/c 0.80 / 0.90 / 1.00. If the
     mixing-layer DNS gives c_ml ≤ 0.0115, the hump at x/c 0.80 sits more than 20% above it and C-SL dies on a flow
     already seen. The D&S step at x/H 6 (0.0126; LDV, second reading only) carries the same risk.
   - c_ml is read from the mixing-layer DNS before anything else, and this kill is applied first. If it fires, C-SL is
     closed without a freeze.

### C-SL CLOSED before any freeze (2026-12-12): the declared overshoot check fires

The novelty check rated C-SL N2 (`prior_art_reports/nonlocal_C-SL.md` on main). Its stress-relaxation part is
Johnson-King 1985 (N1); collapse across geometries was not found in the literature. The coordinator released the hold.
I applied the pre-freeze check declared in item 5 before anything else.

**c_ml (read first).** Rogers & Moser 1994 TBL case (`data/mixing_layer_rogers_moser1994`): r = 0.014 and
δ_ω/δ_m = 4.8, so r_ω = 0.067. For a self-similar temporal layer with a Gaussian ∂U/∂y, the mean momentum equation
gives exactly peak −u′v′/ΔU² = r_ω/(2π). This yields **c_ml = 0.0107**, consistent with the about 0.011 that the
prior-art report quotes from Bell & Mehta and Rogers & Moser. The experimental range r_ω = 0.067-0.106 maps to
0.0107-0.0169: the equilibrium value itself depends on initial conditions, which already strains a universal c_ml.

**φ₀ and the band (hump WRLES, item 2 definitions, grid-A interpolation of the committed columns).** Separation is
between x/c 0.65 and 0.70, so φ₀ ≈ 0.0056 at x/c 0.65 (0.0030 at x/c 0.60). That makes max(φ₀, c_ml) = 0.0107, and
the kill threshold is 1.2 × 0.0107 = 0.0128.

| x/c (in the bubble) | 0.70 | 0.75 | 0.80 | 0.85 | 0.90 | 0.95 | 1.00 | 1.05 |
|---|---|---|---|---|---|---|---|---|
| φ | 0.0126 | **0.0141** | **0.0138** | 0.0127 | 0.0116 | 0.0120 | **0.0137** | **0.0150** |

Four stations exceed 0.0128, so **the kill fires**. It fires even with the Bell & Mehta value (r_ω 0.077, so c_ml
0.0123 and a threshold of 0.0148), at x/c 1.05. The hump stress rises fast to about the mixing-layer value and then
stays above it. That is non-monotone and is not first-order relaxation from below. Jovic 1996 (step, overshoot beyond
x/h 6) and Castro & Haque 1987 (stresses well above plane-layer values) point the same way. **C-SL is closed without a
freeze.**

**What it leaves.**
- The hump separated layer carries 1.2-1.4 times the stress of a plane mixing layer at the same ΔU, and the step
  reaches it by x/H 6. The excess over the free layer is the quantity a closure has to produce.
- Neither an inherited upstream scale (I21) nor relaxation to the free-layer state (C-SL) produces it.
- This agrees with facts 17-25: the smooth-crest flows read above the plane-layer relation.
- Screen-grade, sketch lane. No number here is evidence for a law.
Note (coordinator): the spread of c_ml with the mixing layer's start is the same initial-condition dependence as
facts 30 and 33 (the wake pair) and Result 64.

### Lead's view on the next foundation (2026-12-12, for the 20:44 UTC review; not frozen, novelty check needed)

Three routes have now failed to produce the 1.2-1.4× excess of smooth-crest separated layers over the free mixing
layer: an inherited scale (I21), cross-stream transport with the mean field frozen (I21b, for k-ω), and relaxation to
the free-layer state (C-SL). All three treat −u′v′ as one scalar with one time or length scale. I propose that the
line's next step be an **exact-budget question before any closure**. The production of −u′v′ is v′² ∂U/∂y. If the
structure parameter −u′v′/v′² and the shear-stress time scale are the same in the hump layer as in the plane mixing
layer, the excess is carried entirely by v′². Then the closure problem moves to what sets v′². That is the
redistribution by pressure, which is elliptic and therefore genuinely non-local: the bubble and the wall below it
reflect the pressure field. This is this line's ground, and it is a different object from the scalar ν_t that every
failed route closed.
- **Data-only test, to be declared before it is read:** compare −u′v′/v′² and v′²/ΔU² at the stress peak on the
  hump WRLES, the step DNS, the Xiao hills (kill-only) and the Rogers & Moser layer (fig. 14 v′² is committed).
- **Kill:** −u′v′/v′² differing by more than 20% between the separated layers and the mixing layer. In that case
  the excess is in the stress-strain structure, not in v′², and the pressure route is not the first lever.
- **Risk:** the measured v′² of the mixing layer is digitised by eye (±0.0007), and fact 24's density rule applies.

**Novelty check on the −u′v′/v′² diagnostic: N2** (`prior_art_reports/nonlocal_uv_over_v2.md` on main). Design changes
accepted before any declaration:
1. −u′v′/v′² is about 0.66-0.69 in the plane mixing layer and about 0.68 in the boundary layer (Eisfeld 2021 tables),
   so "unchanged within 20%" alone says little. The diagnostic reports −u′v′/v′², R_uv = −u′v′/(u′v′)_rms and −u′v′/k.
   The freeze states in advance which pattern would mean what.
2. The production of −u′v′ in 2-D is u′² ∂V/∂x + v′² ∂U/∂y. The first term is included, not bounded away (facts 31-32
   and 39: thin-layer forms fail in and near these bubbles).
3. A v′² excess does not by itself point at pressure-strain. Published rivals: curvature (Castro & Bradshaw 1976),
   re-entrainment at the low-speed edge (Castro & Haque 1987), and low-frequency motion. The freeze must name what
   separates them, or say that the diagnostic cannot.
Holding for the 20:44 UTC review.

### I22 declared (2026-12-12, before any reduction of these quantities): where the separated-layer stress excess sits

Admitted by the eighth strategy review as the line's first step. Diagnostic only (sketch lane, screen-grade). The
assumption tested: "the separated-layer excess of −u′v′ (fact 25; C-SL residue, fact 43) is supplied through v′² with
the stress-strain structure of the plane mixing layer". It is never evidence for a law.

**Data (DNS/LES only).** For each source, "stations" are the columns read at the −u′v′ peak.
| Group | Source | Stations |
|---|---|---|
| Crest | hump WRLES `hump_uzun2017_wrles` | x/c 0.70-1.05, every 0.05 |
| Crest | curved step LES `curvedstep_bentaleb2012_les` | columns inside the bubble, every 0.5H |
| Crest | Krank hill DNS `periodic_hill_krank2018` | stations inside the bubble; ∂V/∂x not available, see below |
| Crest (kill-only, ordering public) | Xiao hills `periodic_hills_parameterized_xiao2020` | columns k = 5-15 of all 29 cases |
| Sharp step | LMK DNS `backstep_le_moin_kim1997` | x/h 4 and 6; ∂V/∂x not available |
| Flat-plate bubbles | Coleman A-C `separation_bubble_coleman2018` | columns inside each bubble, every 0.25 x/Y |
| Plane layer (reference) | Rogers & Moser TBL `mixing_layer_rogers_moser1994` | centreline only |

For Rogers & Moser, u′², v′² and k at ξ = 0 come from fig. 14. −u′v′ at the centreline comes from the exact
self-similar identity r_ω/(2π) = 0.0107 (no −u′v′ profile is committed). The literature value −u′v′/v′² ≈ 0.66-0.69
(Eisfeld 2021, via the prior-art report) is a second reference.

**Definitions (from the C-SL addendum).**
- ΔU = U_max − U_min over the column. The shear-layer part is the region above the height of U_min.
- δ_ω = ΔU / max ∂U/∂y over that part.
- The peak is the maximum of −u′v′ in that part.
- Peak quantities are averages over ±w δ_ω around the peak, with w ∈ {0.05, 0.1, 0.2}. A station counts only if the
  three windows agree (max/min ≤ 1.3), per fact 24.

**Quantities at the peak.**
- A = −u′v′/v′²
- R = −u′v′/√(u′² v′²)
- B = −u′v′/k
- V = v′²/ΔU² and S = −u′v′/ΔU²
- F = u′² ∂V/∂x / (v′² ∂U/∂y), the share of the first production term. Central differences use the neighbouring
  columns, only where the column spacing is ≤ 0.5 δ_ω. Elsewhere F is "not available".
- Y_v = (y at max v′² − y at peak −u′v′)/δ_ω, the offset of the v′² maximum.

Medians and ranges are reported per group.

**Outcomes and what each would mean (fixed now).** The crest-group median and the plane-layer reference are
compared; the flat-plate and step groups are reported beside them.
- **O1, the excess is in v′²:** A and R of the crest group within ±15% of the plane layer, and V_crest/V_ml ≥ 1.15.
  Meaning: the structure is that of a free layer, and the extra stress comes with extra v′². The next step is the v′²
  supply (budget data needed).
- **O2, the excess is in the structure:** A or R of the crest group differs from the plane layer by more than 20%.
  Meaning: the stress-strain structure itself changes, and the v′² route is not the first lever.
- **O3, null on these ratios:** A, R and B all within ±15%, and V_crest/V_ml < 1.15. Since −u′v′/v′² barely
  distinguishes flow types (0.66-0.69 in both the plane layer and the boundary layer), O3 alone means the one-point
  structure ratios do not locate the excess.
- Anything else is reported as mixed. No verdict is stretched to fit.

**First production term.** If |F| ≥ 0.2 at the crest-group median, the thin-layer production v′² ∂U/∂y misses ≥ 20%
and the 2-D term is part of the answer.

**Rivals (prior-art report) and what separates them here.**
- **Curvature** (Castro & Bradshaw 1976) predicts that the V excess grows with |F|, that is, with streamline turning.
  Test: Spearman ρ(F, V/V_ml) over crest stations where F is available; ρ ≥ 0.6 favours curvature.
- **Re-entrainment at the low-speed edge** (Castro & Haque 1987) predicts the v′² maximum below the stress peak
  (Y_v ≤ −0.3 at the crest median).
- **Low-frequency motion of the bubble** cannot be separated with one-point statistics. The diagnostic says so and
  does not claim it.
- **Pressure-strain** cannot be identified without a budget. The diagnostic only locates the excess. It does not
  attribute it to pressure-strain.

**Not done.** No solver, no closure, no fit. Only the Xiao hills enter as kill-only; nothing else is held out. Numbers
are screen-grade.

### I22 outcome (2026-12-12; screen-grade diagnostic; script 5b54741, one run, output `sketches/i22/i22.out`)

**Declared verdict for the crest group: O1, "the excess is in v′²".** Relative to the plane-layer reference, the
crest-group medians are −u′v′/v′² 1.08, R_uv 0.96, −u′v′/k 0.99, v′²/ΔU² 1.24 and −u′v′/ΔU² 1.30. The stress-strain
structure of the smooth-crest separated layers is that of a plane mixing layer, and their extra stress comes with
extra v′².

**Reference and its uncertainty (coordinator's note 1).** Rogers & Moser TBL at ξ = 0:
- The fig. 14 reading gives u′² 0.0220, v′² 0.0160, w′² 0.0195 (±0.0007 each).
- −u′v′ = r_ω/(2π) = 0.0107, from r quoted to 2 digits (±3.6%) and assuming a Gaussian ∂U/∂y.
- Reference uncertainties: A ±6%, R ±4%, B ±4%, V ±4%, S ±4%. That uses 6 points of the ±15% band for A and 4 for R.
  The V margin is 1.24 against the 1.15 threshold, 9 points, more than the 4% uncertainty.
- A matches Eisfeld's 0.66-0.69.

**Sensitivity, not declared, and decisive for how firm O1 is.** With the Bell & Mehta experiment as the reference
(fig. 14 BM symbols v′² 0.0175, r_ω 0.077, so −u′v′ 0.0123), the crest V ratio is 1.13, below 1.15, and S is 1.13. The
outcome would then be O3 or mixed. **O1 therefore holds against the declared DNS reference only. It is not robust to
the scatter between plane-layer references**, the same initial-condition dependence noted for c_ml. The FTBL case
(v′² 0.0165) gives 1.20, still O1. The GTBL case (strongly forced, v′² 0.0365) is not self-similar and is not used.

**Three-window pass counts (coordinator's note 2).**
| Group | Pass | Notes |
|---|---|---|
| Crest | 26 of 32 | The 6 failures are Krank x/H 5-7 at both Re. These lie past reattachment, selected because the rule "inside min..max of C_f < 0" took in a second small negative region near the next hill; they fail the rule on negative ratios and are excluded. |
| Xiao (kill-only) | 319 of 319 | |
| Step (LMK) | 2 of 2 | |
| Coleman A-C | 17 of 17 | |

Two passing crest stations are odd and are disclosed:
- Curved step x/H 1.0, just after separation: A 2.94, V 0.0021, and the v′² maximum lies outside the layer (Y_v 105).
- Krank Re 10595 x/H 0.1: Y_v −7.6.
The medians do not depend on either.

**Contrast groups, the ratio to the reference.**
| Group | A | R | B | V | S | Reading |
|---|---|---|---|---|---|---|
| Xiao hills (kill-only) | 1.07 | 0.92 | 0.96 | 1.87 | 1.95 | Same pattern as the crest group, larger v′². Does not kill O1. |
| LMK step | 1.18 | 0.96 | 1.00 | 0.81 | 0.96 | Plane-layer structure, plane-layer v′². |
| Coleman bubbles | 0.78 | 0.58 | 0.55 | 0.45 | 0.36 | The structure itself is weak (low R and B), with low v′². This is O2-like. |

So the fact-25 classes split two ways:
- The flat-plate bubbles differ in structure.
- The crest flows differ in v′² supply, with plane-layer structure.
- The step sits on the plane layer.

**Hump trend, disclosed.** Along the hump bubble, A falls from 1.02 to 0.65 and R from 0.68 to 0.48 (x/c 0.70 to 1.05).
The group median sits inside the band, but the hump alone crosses it. Its early stations have more stress per v′² than
the plane layer.

**Production and rivals.**
- **First production term:** the median |F| is 0.034 (13 crest stations with F: hump and curved step; Krank has
  none). The thin-layer production v′² ∂U/∂y carries about 97% at the stress peak.
- **Curvature rival:** ρ(|F|, V/V_ml) = −0.60. That is the opposite sign to the curvature prediction, so it is not
  favoured on this footing.
- **Re-entrainment rival:** the crest median Y_v is −0.25, just short of the −0.3 threshold, so it is not favoured by
  the rule. By subgroup, though, the Krank hills sit at −0.55 to −3.4 (v′² maximum well below the stress peak), while
  the hump and the curved step sit at −0.03 to −0.34.
- **Low-frequency motion and pressure-strain:** not separable with these data, as declared.

**What it says for the line (screen-grade).**
- If O1 stands, the lever is what sets v′² in the crest layers, roughly 1.2-1.9× the plane layer, and not the
  stress-strain relation.
- The fragility to the choice of plane-layer reference means the next step needs a v′² budget with its own reference
  inside one data set (pressure-strain, transport and production of v′²), not another cross-data ratio.
- Committed data with v′² budgets: none found yet. To be checked before anything is declared.

### Survey (2026-12-12, on paper; nothing downloaded): public separated-flow data with Reynolds-stress budgets

| Source | Budgets | Group | Notes and URLs |
|---|---|---|---|
| Le, Moin & Kim 1997 step DNS | **Yes: u′², v′², w′², u′v′ and k budgets, already committed** | step | `data/backstep_le_moin_kim1997/rs{11,22,33,12,kk}-nnn.dat`, x/h −3, 4, 6, 10, 15, 19 (x/h 4 and 6 are in the bubble) |
| Bentaleb, Lardeau & Leschziner 2012 curved-step LES (TMR) | **Yes: all components**, `curvedbackstep_budgets_all.dat.zip` | crest | https://www.nasa.gov/wp-content/uploads/2025/11/curvedbackstep-budgets-all-dat.zip. Size not stated. Its velocity and stress field is already committed (columns.csv). |
| 2-D periodic hill LES (TMR "2Dhill_periodic"; source to be confirmed from its README) | **Yes**: `hill_LES_budgets_all.dat.zip` and `hill_LES_budgets_k.dat.zip` | crest | https://www.nasa.gov/wp-content/uploads/2025/11/hill-les-budgets-all-dat.zip. Size not stated. |
| Coleman, Rumsey & Spalart 2018 bubble DNS (TMR) | k budget only (`btkeofxy_CaseC_TMR.dat.zip`), Case C. No per-component budget is stated. | bubble | https://tmbwg.github.io/turbmodels/Other_DNS_Data/separation_bubble_2d.html |
| Uzun & Malik hump WRLES (TMR) | **No**: means, stresses and velocity derivatives only | crest | https://tmbwg.github.io/turbmodels/Other_LES_Data/nasa_hump_uzun_2017.html |
| Krank 2018 hill DNS (mediaTUM) | Not determined: the site blocks automated access. Search snippets describe profiles only (2 files, 382 KB). | crest | https://mediatum.ub.tum.de/1415670 |
| Converging-diverging channel DNS, Re 12600 (TMR) | Yes, `conv-div-budgets.dat.zip` | attached APG with a small bubble | listed on the TMR large-files page |

Source of the list: the TMR large-files page https://www.nasa.gov/reference/turbulence-modeling-resource-large-files/.
Uzun & Malik also have a 2026 NASA TM on Reynolds-stress budgets from a Gaussian-bump DNS
(https://ntrs.nasa.gov/api/citations/20260004880/downloads/NASA-TM-20260004880.pdf), data availability unknown.

**Reading.** A v′² budget inside one data set is available for two crest flows (the curved step and the periodic-hill
LES) and for the step, which is already committed. The I22 contrast, crest v′² against step v′², could then be tested
budget term by budget term (production, pressure-strain, transport, dissipation) with no cross-data plane-layer
reference.

### I23 declared (2026-12-12, before opening any budget file, including the committed LMK rs22): where the crest v′² excess is supplied

Diagnostic, screen-grade, sketch lane. The ledger assumption tested: "the crest-group v′² excess of I22 (fact 44) is
supplied by pressure redistribution". It is never evidence for a law. Nothing in any budget file has been read: neither
LMK `rs*.dat` beyond its README line, nor the TMR archives, which are not yet fetched.

**Data.**
| Role | Source |
|---|---|
| Step | LMK DNS `rs22-360.dat` and `rs22-411.dat` (x/h 4 and 6) |
| Crest | curved-step LES `curvedbackstep_budgets_all` |
| Crest | TMR periodic-hill LES `hill_LES_budgets_all`, if (3) confirms its source and term definitions |

If neither crest archive can be fetched or read, I23 is void, not negative.

**Stations, placed relative to separation and reattachment.** The fraction s = (x − x_sep)/(x_reat − x_sep) is taken
from each flow's own C_f or τ_w. LMK x/h 4 and 6 are at s ≈ 0.64 and 0.96 (x_r ≈ 6.28 from its stat-inf C_f, to be
confirmed in the script). Crest stations are the data columns nearest s = 0.64 and 0.96, within ±0.05 of s, else
missing. Columns at s = 0.25 and 0.5 are also reported as information only, since the step has no counterpart there.

**Height and terms.**
- Height: the −u′v′ peak in the shear-layer part (above U_min), as in I22, with three-window averages ±{0.05, 0.1,
  0.2} δ_ω (max/min ≤ 1.3 per term, else the station is flagged).
- Normalisation: every term × δ_ω/ΔU³ of that column.
- Terms of the v′² budget: convection C (written as a gain, −U·∇v′²), production P, velocity-pressure-gradient Π
  (split into pressure-strain φ and pressure diffusion D_p wherever the source defines them; otherwise Π as given),
  turbulent transport T, viscous diffusion D_ν, dissipation ε (as a loss), and the residual
  R = C + P + Π + T + D_ν − ε. The term definitions and normalisation are quoted from each source before any number
  is read.

**Noise floor.** At each station, |R| is the floor. A crest-step difference in any term counts only if it exceeds
2√(R_crest² + R_step²). A station where |R| exceeds 30% of the largest gain term is void.

**Outcomes (crest over step, both at the same s; both s must agree, else "mixed").**
- **H-Π, pressure redistribution feeds the excess.** All three hold:
  - Π (or φ where split) is the largest gain term in both flows.
  - The normalised crest Π is ≥ 1.2 × the step's.
  - The crest-step difference in Π is ≥ 50% of the difference in total gain (C + P + Π⁺ + T + D_ν).
- **Kill of H-Π.** Any one is enough:
  - The crest Π is ≤ 1.0 × the step's.
  - The Π difference is below the noise floor.
  - Another single term carries more than 50% of the gain difference.
- **Rivals named by the term that carries the difference.**
  - T or D_p: transport-fed. This is consistent with re-entrainment or low-frequency motion, which one-point budgets
    cannot separate.
  - C: history advected from upstream.
  - P: direct production (curvature or straining, via ∂V/∂x and ∂V/∂y).
- **Plain report.** ε and the in-budget v′²/ΔU² are reported, crest against step, checking I22's crest/step v′² ratio
  of about 1.5 (1.24/0.81) inside these two data sets alone.

**If Π is not split.** The verdict is stated for Π as a whole, with the caveat that pressure diffusion could carry the
difference. The pressure-strain claim then waits for a source that splits the term.

**Not done.** No closure, no solver, nothing held out. Any closure idea that follows must return N and R12 and pass the
torque score first.

### I23 amendment 1 (2026-12-12; declared after reading only the two archives' header comments and variable lists, before any number)

What the headers say (verbatim facts):
- **Curved-step LES** (Lardeau et al.; `curvedbackstep_budgets_all.dat`): "dissipation not computed; taken to make
  budget sum to zero". The budget reads 0 = P + T + φ + D_p + D_ν − ε − convection, so convection here is the loss
  form D⟨⟩/Dt. Pressure-strain and pressure diffusion are split. Variables are given per component (k, uu, uv, vv, ww).
- **Periodic-hill LES** (Temmerman, Leschziner et al.; `hill_LES_budgets_all.dat`): dissipation is "not computed;
  taken to make budget sum to zero", and convection = −D⟨⟩/Dt (gain form). There is an extra `sgsterm` per component.
  Pressure-strain and pressure diffusion are split.

Consequences, fixed now:
1. **The residual R is identically zero in both crest sets**, so the declared noise floor 2√(R_c² + R_s²) collapses
   to the step's residual alone. Replacement floor: for each term, the three-window spread (max − min over
   w ∈ {0.05, 0.1, 0.2}) in each flow, combined as 2√(spread_c² + spread_s² + R_s²). LMK's own residual stays in.
   The void rule (|R| > 30% of the largest gain) applies to LMK only.
2. **ε is not an independent measurement in the crest sets.** It absorbs every error, and for the hill also any SGS
   imbalance not in `sgsterm`. ε is reported but never used to decide.
3. **Term signs are normalised to gains per source:** curved-step convection is multiplied by −1; the hill's
   convection and dissipation are used as given. The hill's `sgsterm` is reported separately and is not counted as
   a gain unless it is positive. Then it is listed but does not enter the 50% share.
4. **Pressure-strain is split in both crest sets,** so H-Π is tested on φ and D_p is a rival term. If LMK's rs22 does
   not split them (unknown until read), the step's Π is compared with the crest φ + D_p, and the verdict carries the
   caveat that the split exists on one side only.
5. **Locating the −u′v′ peak and δ_ω needs U and u′v′**, which the budget files do not contain. For the curved step,
   the committed `curvedstep_bentaleb2012_les/columns.csv` columns at the same x are used. For the hill, the TMR
   mean-field archive `hill_LES_avgresults.dat.zip` from the same LES is fetched as part of item (3).

Nothing else changes.

### I23 outcome (2026-12-12; screen-grade diagnostic; script 944c6fb, one run, output `sketches/i23/i23.out`)

Data: new committed directories `data/curvedstep_budgets_lardeau_les` and `data/periodic_hill_les_temmerman_budgets`
(d789dc1), plus LMK rs22. LMK's sign convention was read from its own balance: all columns are gain-signed, ε is
negative, and the residual is about 0.

**Declared verdict: H-Π KILLED for both crest flows at both stations** (curved-step LES and periodic-hill LES, against
the LMK step DNS at s = 0.64 and 0.96). The crest Π = φ + D_p, in δ_ω/ΔU³ units, is 0.55× and 0.37× the step's (curved
step) and 0.88× and 0.61× (hill). The kill "crest Π ≤ 1.0 × step" fires everywhere. Π is the largest gain term in all
flows.

**What the budgets show instead.** Terms × δ_ω/ΔU³ at the −u′v′ peak (window 0.1):
| s | Flow | v′²/ΔU² | gain G | ε₂₂ | v′²/ε₂₂ (δ_ω/ΔU units) |
|---|---|---|---|---|---|
| 0.64 | step | 0.0110 | 0.0038 | 0.0025 | 4.4 |
| 0.64 | curved step | 0.0153 | 0.0023 | 0.0011 | 14 |
| 0.64 | hill | 0.0274 | 0.0030 | 0.0017 | 16 |
| 0.96 | step | 0.0153 | 0.0060 | 0.0033 | 4.6 |
| 0.96 | curved step | 0.0196 | 0.0023 | 0.0011 | 18 |
| 0.96 | hill | 0.0372 | 0.0036 | 0.0017 | 22 |

The crest layers carry 1.3-2.5× the step's v′² (inside these data sets alone; I22 had about 1.5 across data) while
being supplied and drained LESS per ΔU³/δ_ω. The excess sits in a 3-5× longer residence time of v′², not in a larger
supply. That is a time-scale (scale-equation) property, not a redistribution property.

**Caveats, all decisive for how far this goes.**
1. ε₂₂ in both crest sets is the budget remainder (resolved ε is quoted at 50-70% of it). The residence time inherits
   every error of the other terms. Even so, G itself is lower in the crest, and G does not depend on ε.
2. The normalisation uses δ_ω, which differs strongly: LMK about 1.1h at Re_h 5100 against 0.25-0.35H in the crest
   LES. A δ_ω-free check (v′²/ε₂₂ against the local S⁻¹ = 1/max ∂U/∂y, which is the same thing since
   δ_ω/ΔU = 1/max ∂U/∂y) gives the identical ratio, so the statement is "per mean-shear time". Re differs: 5100
   against 10595 and 13700.
3. LMK does not split Π. The crest sets do: φ dominates on the hill (φ 0.0022 against D_p 0.0001 at s = 0.64), while
   on the curved step φ ≈ D_p.
4. The 50%-share rule was written for a positive gain difference. Here dG < 0, so the shares are reported, not used.
   The kill rests on the ratio rule alone.

**Reading for the line (screen-grade, not evidence).** Four routes are now closed on the crest excess:
- inherited scale (I21);
- frozen-field transport (I21b, k-ω);
- relaxation to the free layer (C-SL);
- more pressure redistribution (I23).

What remains is a longer v′² residence time per shear time in smooth-crest separated layers. In closure terms, that is
the ε (or ω) equation: the crest layer dissipates more slowly per unit shear than the sharp-step layer does. That brings
the line back to the scale equation, from budget data this time. Fact 28 withdrew the earlier pointer to the scale
equation; this one does not depend on that relation.

**Next, if admitted.** A check on the k budget, with the same stations and rule, whether the longer residence time
holds for k/ε and not just v′². The crest k budgets are committed; LMK rskk exists. It is to be declared before
reading.

**I23 process deviation (disclosed).** The coordinator's message of 20:54:37 UTC asked for a second acknowledgement
after the data and script commits and before the budgets were read. It reached this session at about 20:55, but I read
it only at 20:59, after the single run (script 944c6fb, run about 20:58). The run therefore went ahead without that
second ack. Order of commits: declaration 0e7a87c, amendment 1 ba051bc, data d789dc1 and script 944c6fb were all on
the remote before the run, and nothing was changed after it. The coordinator decides whether I23 stands or is to be
treated as unacknowledged. Lesson: read the notification queue immediately before any single run.

### I23b declared (2026-12-12, before the run; coordinator's ruling of 21:02): normalisation robustness of I23

I23 stands as a screen-grade sketch with the deviation recorded. It is not a carried fact until this check runs. The
same data, stations and peak heights as I23 (s = 0.64 and 0.96; −u′v′ peak in the shear-layer part; window 0.1, with
the three-window spread reported).

**(a) What δ_ω measures.** For each station:
- y(max|∂U/∂y|) − y_peak, in δ_ω and in h or H.
- U_max, U_min and ΔU, with the heights of U_max and U_min.
- Whether max|∂U/∂y| lies in the separated shear layer, meaning within ±1 δ_ω of the −u′v′ peak. If it does not,
  the δ_ω of that station is flagged as not measuring the separated layer.

**(b) Four lengths and times.** Π (= φ + D_p for the crest sets, the velocity-pressure-gradient term for LMK) and the
residence time v′²/ε₂₂ are normalised four ways:
| | Π normalised as | Residence time normalised as |
|---|---|---|
| L1, as I23 | Π δ_ω/ΔU³ | (v′²/ε₂₂) · max|∂U/∂y| |
| L2, −u′v′ half-width ℓ_h | Π ℓ_h/ΔU³ | (v′²/ε₂₂) · ΔU/ℓ_h |
| L3, distance from separation x − x_sep | Π (x − x_sep)/ΔU³ | (v′²/ε₂₂) · ΔU/(x − x_sep) |
| L4, local shear, no layer thickness | Π/(ΔU² S_p) | **(v′²/ε₂₂) · S_p** |

- ℓ_h is the half-width at half maximum of −u′v′ around the peak, in the shear-layer part (mean of the two
  half-distances, or the single one if the other side is truncated).
- For L3, x_sep = 0 for LMK, in h; for the crest sets x_sep is from τ_w or U, in H.
- S_p is |∂U/∂y| averaged over the window at the peak.
- The un-normalised Π per ΔU³/(h or H) is also reported.

**(c) Stated with the result.**
- Re_h is 5100 (LMK) against Re_H 13700 (curved step) and Re_h 10595 (hill).
- Crest ε₂₂ is the budget remainder (resolved ε about 50-70% of it).
- LMK does not split Π.

**Rules (fixed now).** For each normalisation, r = crest/step for each of the 4 pairs (2 crest flows × 2 stations).
- **Residence-time reading WITHDRAWN** if the median of the four L4 ratios lies within [1/1.3, 1.3]. It is "not
  robust" if any single L4 ratio lies within that band.
- **H-Π kill REOPENED** if the L4 Π ratio is ≥ 1.2 in all four pairs. The kill stands if it is ≤ 1.0 in all four.
  Anything in between is "normalisation-dependent", and the I23 kill is downgraded to that.
- L2 and L3 are reported beside them as information; they do not decide.

Script, one run after the coordinator's ack. The queue is read immediately before the run.

### I23b outcome (2026-12-13 UTC; screen-grade; script 0891dd7 run once, unchanged, after the coordinator's ack; output `sketches/i23/i23b.out`)

**Rule outcomes (verbatim from the output).**
- "residence time (L4): ratios 1.09 1.10 1.08 1.04, median 1.09 -> WITHDRAWN (median within 1.3 of unity)"
- "H-Pi (L4): ratios 1.63 2.97 1.39 2.79 -> kill REOPENED (all >= 1.2)"

**(a) δ_ω did not measure the same thing.**
- In all four crest stations, max|∂U/∂y| lies outside ±1 δ_ω of the −u′v′ peak: at the TOP-WALL layer (curved step
  y/H 9.48, offset +31 and +36 δ_ω; hill y/h 3.00, offset +6.7 and +8.5 δ_ω), with S_max ≈ 3.8.
- In the step it lies in the separated layer (offset +0.12 and +0.21 δ_ω).
- So the "shear-layer part above U_min" definition picked up the channel's upper-wall gradient in the two LES sets.
  The crest δ_ω of I23 (0.25-0.33) is therefore NOT the separated layer's thickness, and every L1 number in I23 for
  the crest is an artefact.
- Station by station, the crest L1 readings enter only as flagged values; L2, L3 and L4 do not use max|U_y|.
- S_p at the peak: curved step 1.25 / 0.92, hill 1.10 / 0.74, step 1.01 / 0.70 (s 0.64 / 0.96). The step's S_p is at
  a peak whose window includes the reverse-flow side.

**(b) All four normalisations side by side (crest/step).**
| Pair | Π raw | Π L1 | Π L2 | Π L3 | Π L4 | τ L1 | τ L2 | τ L3 | τ L4 |
|---|---|---|---|---|---|---|---|---|---|
| curved step s 0.64 | 2.11 | 0.55 | 1.44 | 1.19 | 1.63 | 3.25 | 1.23 | 1.50 | 1.09 |
| hill s 0.64 | 3.00 | 0.88 | 3.31 | 2.08 | 2.97 | 3.72 | 0.99 | 1.57 | 1.10 |
| curved step s 0.96 | 1.77 | 0.37 | 1.30 | 1.00 | 1.39 | 4.04 | 1.16 | 1.51 | 1.08 |
| hill s 0.96 | 2.77 | 0.61 | 3.54 | 1.92 | 2.79 | 4.74 | 0.82 | 1.52 | 1.04 |

**Consequences.**
- **I23's kill of H-Π is VOID.** It came from the mis-measured crest δ_ω. Under every normalisation that does not use
  max|U_y| (raw, L2, L3, L4), the crest Π is 1.0-3.5× the step's. Under the declared L4 rule, the kill is REOPENED.
- H-Π is not confirmed either. I23's third condition (Π carries ≥ 50% of the gain difference) was not evaluated
  under L4, and the crest Π is φ + D_p against an unsplit step Π.
- **The I23 residence-time reading is WITHDRAWN**: per local shear time, v′²/ε₂₂ is the same in crest and step
  (ratio 1.04-1.10). Its 3-5× was the same δ_ω artefact.
- **Standing picture (screen-grade).** The crest v′² excess comes with a proportionally larger supply. Pressure
  redistribution, the largest gain term in every station, is 1.4-3.0× the step's per ΔU²·S_p, at the same residence
  time. That is consistent with the original H-Π lead, not yet tested by its full rule.
- **Checked for I22.** I22's ratios A, R, B, V and S do not use δ_ω. Its averaging windows (±w δ_ω) were narrower
  than intended for the curved-step and Krank columns (both have a top wall in the column). The three-window rule
  passed, so the I22 medians stand, but the window widths there were not as declared in spirit. Disclosed.
- Caveats as before: Re 5100 against 13700 and 10595; crest ε is a remainder; LMK Π is not split.
- **Lesson:** a column with a second wall needs the shear-layer part bounded above as well as below. δ_ω must be
  taken from the gradient nearest the stress peak.

**Next, if admitted:** a corrected δ_ω definition (the max |U_y| within the region between U_min and U_max, which
excludes the top wall), then the full H-Π rule (all three conditions) under L4 and the corrected L1, declared before
the run. The k-budget test after that.

### I23c declared (2026-12-13, before the run; admitted by the coordinator 00:33 UTC): full H-Π rule with corrected δ_ω

**The one change from I23 and I23b.** The shear-layer part of a column is bounded on both sides: the points between
the height of U_min and the height of U_max, inclusive. The −u′v′ peak, ΔU = U_max − U_min and
δ_ω = ΔU / max|∂U/∂y| are all taken inside this part, so a top-wall layer can no longer enter. Everything else (data,
stations at s = 0.64 and 0.96, sign handling, Π = φ + D_p for the crest against the unsplit LMK Π, three windows)
is as in I23 and amendment 1.

**Normalisations.**
- **L4 is primary:** each term / (ΔU² S_p), with S_p = |∂U/∂y| window-averaged at the peak.
- **L1, corrected, is secondary:** each term × δ_ω/ΔU³.

**Full H-Π rule, applied in each normalisation, per pair (2 crest flows × 2 stations).**
- **C1:** Π is the largest gain term (among C, P, Π, T, D_ν) in both flows.
- **C2:** crest Π ≥ 1.2 × step Π.
- **C3:** the positive-gain difference dG = Σ max(term, 0)|crest − Σ max(term, 0)|step is > 0, and Π carries ≥ 50% of
  it. If dG ≤ 0, C3 fails.
- **Kill:** any of crest Π ≤ 1.0 × step; |ΔΠ| below the floor 2√(spread_c² + spread_s² + R_s²) in the same
  normalisation; another single term carrying > 50% of dG > 0.
- **Per pair:** H-Π if C1, C2 and C3 hold; KILL if any kill fires; otherwise neither.
- **Per crest flow:** the two stations must agree, else mixed.
- **Overall:** both crest flows must agree. L4 decides. If corrected L1 disagrees with L4, the verdict is tagged
  "normalisation-dependent".

**Reported alongside:** the corrected δ_ω and the offset of max|∂U/∂y| from the peak (now required within ±1 δ_ω,
else flagged); S_p; φ and D_p separately for the crest; v′²/ΔU²; and the residence time in both normalisations.

**Caveats stated with the result:** Re 5100 against 13700 and 10595; crest ε is the budget remainder; LMK Π is not
split, so H-Π here is about Π as a whole, and the φ claim waits for a split step budget.

The k-budget test is declared separately, after this run.

### I23c outcome (2026-12-13; screen-grade; 13652aa run once, unchanged, after the ack; output `sketches/i23/i23c.out`)

**Correction check.** With the shear-layer part bounded, max|∂U/∂y| now sits within +0.07 to +0.21 δ_ω of the −u′v′
peak in every station; none is flagged. The corrected crest δ_ω is 0.85-1.31, comparable to the step's 1.11-1.19.
Corrected L1 and L4 now agree to within 0-10%.

**Verdict as printed:** curved step "L4 mixed [normalisation-dependent: L1 H-Pi]"; periodic hill "L4 H-Pi"; OVERALL
"mixed between crest flows (normalisation-dependent)".

**Ambiguity in my rule, disclosed.** The declaration did not say which wins when C1-C3 hold and a kill also fires. The
script gave H-Π priority. Under the stricter reading (any kill overrides), the curved step is KILL at both stations:
- at s 0.64 the Π difference (0.0014) is below the floor (0.0016), and production carries an equal share (0.51
  against Π 0.52);
- at s 0.96 production carries 0.73 of dG against Π's 0.50.

Either reading gives the same overall verdict: **mixed between the crest flows.**

| Crest flow | L4 Π ratio (s 0.64 / 0.96) | Π share of dG | Kills | Reading |
|---|---|---|---|---|
| Periodic hill | 2.96 / 2.64 | 0.84 / 0.57 | none fire | **H-Π holds:** the v′² excess is supplied mainly by pressure redistribution, almost all pressure-strain (φ 0.0124 against D_p 0.0010 at s 0.64) |
| Curved step | 1.53 / 1.33 | 0.52 / 0.50 | yes | **Not H-Π:** the extra supply is shared about equally between production and Π, and Π's excess is at or below the noise floor |

- The residence time per local shear, crest/step, is 0.97-1.11 everywhere, which confirms the I23b withdrawal.
- **Caveats:** Re 5100 against 13700 and 10595; crest ε is a remainder; LMK Π is not split, so this is about Π.
- **Reading (screen-grade):** the two smooth-crest flows do not share one supply mechanism for their v′² excess.
  - The hill's excess is pressure-strain-fed.
  - The curved step's excess is fed partly by direct production. The curved step has v′² only 1.3-1.4× the step's,
    against the hill's 2.5×.
  - A closure that targets pressure-strain alone would get the hill and not the curved step.
- **Lesson:** a rule with both "confirm" and "kill" conditions must state their precedence.

### I24 declared (2026-12-13, before opening any k-budget column, including LMK rskk): is the crest k excess supplied locally or non-locally?

**The question for this line.** Is the crest layers' extra turbulence energy supplied by local production, or carried
in from elsewhere: convection, turbulent transport, pressure diffusion, viscous diffusion? Also, is the k residence
time per local shear the same as the step's? The assumption tested: "the k supply of the separated layer is local
(production-dominated) in crest and step alike". Diagnostic, screen-grade.

**Data and stations.**
- Flows: LMK `rskk-360/411` (step), and the curved-step and periodic-hill k budgets in the committed I23 data
  directories.
- The same stations (s = 0.64, 0.96), the same peak height, the bounded shear-layer part (between the heights of U_min
  and U_max), and the same three windows as I23c.
- L4 decides: term / (ΔU² S_p). Corrected L1 (× δ_ω/ΔU³) is secondary.
- Signs: the crest sets as documented in their READMEs. For LMK, from its own balance, as in I23.
- If the rskk header does not list the six terms that rs22 has, the script stops and I23-style reading is not
  attempted. The crest pres_strain_k (ideally 0, being the trace) is reported as a check.

**Terms.**
- Gains: production P; the non-local group N = C + T + D_p + D_ν (+ sgs on the hill, reported separately). For LMK,
  D_p is its velocity-pressure-gradient term.
- Loss: ε (a remainder in the crest sets).
- dG = Σ max(term, 0)|crest − Σ max(term, 0)|step. Shares are positive-part differences / dG, for P and for N summed.

**Rules, per pair (2 crest flows × 2 stations).**
- **H-loc confirm:** dG > 0, the P share ≥ 0.5, and P_c/P_s ≥ 1.2.
- **H-loc kill:** P_c/P_s ≤ 1.0, or the P share < 0.3, or |ΔP| below the floor 2√(spread_c² + spread_s² + R_s²).
- **H-nl confirm:** dG > 0 and the N share ≥ 0.5.
- **H-nl kill:** the N share < 0.3, or dG ≤ 0.
- **Precedence (stated now):** if a confirm and a kill of the same hypothesis both fire, the verdict is **KILL**. If
  neither fires, it is "neither".
- **Aggregation:** the two stations must agree for each crest flow, and the two crest flows must agree overall,
  else mixed. If L1 disagrees with L4, the verdict is tagged "normalisation-dependent".
- **Residence time** τ_k = (k/ε)·S_p, crest/step. "Same scale" if the median of the four ratios lies within
  [1/1.3, 1.3]; otherwise "scale differs" (reported with the remainder-ε caveat).

**Caveats stated with the result:** Re 5100 against 13700 and 10595; crest ε is a remainder; LMK's pressure term
is the velocity-pressure-gradient (for k, that is pressure diffusion).

### I24 outcome (2026-12-13; screen-grade; bbd7e7e run once, unchanged, after the ack; output `sketches/i23/i24.out`)

The rskk headers list the six terms (the pressure term is velocity-pressure-gradient). The LMK sign convention is
"a", as for rs22. No station is flagged (max|∂U/∂y| within +0.07 to +0.21 δ_ω of the peak).

**Verdicts, verbatim:**
- "H-loc OVERALL: confirm" (both flows, both stations, L4 and L1 agree).
- "H-nl OVERALL: KILL".
- "residence time tau_k = (k/eps) S_p, crest/step (L4): 1.41 1.28 1.34 1.12 median 1.31 -> scale differs".

**What it says (screen-grade).**
1. **The crest k excess is supplied locally.** Shear production P is 1.22-1.36× the step's (curved step) and
   2.35-2.56× (hill), per ΔU² S_p. It carries 70-131% of the gain difference. The non-local group C + T + D_p + D_ν
   is a net SINK at the stress peak in all flows: turbulent transport exports k from the peak (crest T −0.0037 to
   −0.0145 against the step's −0.0010 to −0.0040). Pressure diffusion of k is negligible (≤ 0.001), and convection
   is a gain only on the hill at s 0.96 (+0.0064).
2. **Residence time of k per local shear.** The crest is 1.12-1.41× the step's, with a median of 1.31: just outside
   the 1.3 band, so "scale differs" under the declared rule.
   - This is marginal. Under corrected L1 the four ratios are 1.43, 1.29, 1.29 and 1.04, median 1.29, which would read
     "same scale". τ_k was not declared for the normalisation tag, so this is reported here only as a fragility.
   - The crest ε is the remainder; a 30% error in it would cover the whole difference.
3. **Combined with I23c.** The crest layers produce more k per unit shear, because their −u′v′/ΔU² is larger (I22).
   They hold it for about as long or slightly longer, and they export more of it by turbulent transport.
   - For v′², the hill's extra supply is pressure-strain (the redistribution of the larger production). The curved
     step's is shared between production and pressure-strain.
   - Nothing here asks for a non-local supply of k at the peak. The non-local terms act against the excess.
   - For this line's foundation, this is a negative for "non-local supply". It does not rule out a non-local
     closure of the stress-strain relation itself.
- **Caveats:** Re 5100 against 13700 and 10595; crest ε is a remainder; LMK's k pressure term is pressure diffusion.

### Proposal for prior art (2026-12-13; paper only, not frozen): a non-local rapid pressure-strain object for v′², returning R12 and N

The facts I22-I24 leave are these. The crest layers carry more −u′v′ per unit shear (I24 restates this; it is not a
cause), with plane-layer structure: −u′v′/v′² is within 8%. The extra v′² on the hill is fed by pressure-strain
(I23c), while the k supply is local and the residence time about the same.

The proposed object makes v′² the carrier and computes its pressure-strain source non-locally. The rapid part of φ₂₂
follows exactly from the Poisson equation ∇²p_r = −2 ∂U_i/∂x_j ∂u_j/∂x_i. Its Green's-function solution, with an image
for the wall, depends on the mean-shear distribution over a pressure-coherence length around the point, not only on
the local ∂U/∂y. Close it with the Kim (1989) / Manceau-type kernel ∫ G(y, y′) S(y′) dy′ (a quasi-homogeneous
two-point model with integral length L). That gives φ₂₂ and φ₁₁ = −φ₂₂ − φ₃₃.
- **R12** = −a v′² with a = 0.67, from the plane layer (I22). **N** = u′² − v′² follows from the same φ₁₁, φ₂₂.
- **The hill-against-curved-step difference** would then have to come from the non-local integral: the hill layer
  sits over a deeper bubble with a confining top wall at 2h, and the curved step's top wall is at 8.5H.
- **Cheap a-priori test, declared later:** evaluate the kernel on the frozen LES mean fields at the I23 stations, and
  compare with the LES φ₂₂ (total φ only; this is the known limitation). Then run the torque score before any solve.
- **Expected novelty: low** (Kim 1989 rapid Green's function; Durbin's and Manceau's elliptic relaxation; fact 26
  killed elliptic blocking in its d/L form). The question for prior art is whether a mean-shear Green's-function φ₂₂
  has been tested against separated-flow budgets.
Corrections from the coordinator: fact 26 is VOID, not a kill of elliptic blocking. R108 stopped as a null, so there is
no torque floor. The prior-art rating for this proposal is N2 (`prior_art_reports/nonlocal_rapid_phi22.md`).

### I25 declared (2026-12-13, before the run): a-priori test of a non-local rapid pressure-strain kernel for φ₂₂

**Why not the Hamlington-Dahm kernel as written.** Its isotropic two-point form gives Π^r_ij = (4/5) k ∫ K S_ij. In
thin shear S₂₂ = ∂V/∂y ≈ 0, so it puts essentially nothing into v′². It would fail trivially. The tested object is
therefore the non-local version of the standard rapid model that does feed v′²: isotropisation of production (IP,
C₂ = 0.6). In shear, P₂₂ ≈ 0 and φ₂₂^r = (2/3) C₂ P_k = 0.4 P_k locally.

**Model (constants published, nothing fitted).**
- φ₂₂ = φ₂₂^s + φ₂₂^r.
- Slow part, local Rotta: φ₂₂^s = −C₁ ε (v′²/k − 2/3) with C₁ = 1.8.
- Rapid part, in two variants:
  - **LOC:** φ₂₂^r = 0.4 P_k(y).
  - **NL:** φ₂₂^r(y) = 0.4 ∫ K(y, y′) P_k(y′) dy′ over the column, with K = (1/(2Λ_e)) exp(−|y − y′|/Λ_e) plus one
    image for each wall (reflection, same sign, the Neumann condition on pressure).
- **Λ_e = 0.52 Λ**, with Λ = 0.23 k^{3/2}/ε (Hamlington & Dahm). The 0.52 makes the kernel's ∇² coefficient equal to
  their C₂^(2) ratio: (68/315)/(4/5) = 0.27 = 0.52². Λ_e is evaluated at the target point y.
- Thin-layer assumption (declared): only y-non-locality; the walls are the column's lowest and highest points.
- P_k is the budget's production_k; k, ε and v′² are from the same data set. ε is the remainder in both LES sets.

**Data and stations.** Curved-step LES and periodic-hill LES (φ₂₂ split) at s = 0.25, 0.5, 0.64, 0.96. LMK at x/h 4
and 6, against its unsplit Π₂₂, is reported as information only. The height is the −u′v′ peak in the bounded
shear-layer part, window 0.1 with three-window spread, as in I23c.

**Measures.**
- e = |ln(φ₂₂^model / φ₂₂^LES)| per station, for LOC and NL.
- The hill/curved-step ratio of φ₂₂ per ΔU² S_p: model against LES at s = 0.64 and 0.96.

**Rules (kill overrides confirm).**
- **NL confirmed** if its median e over the 8 crest stations is ≤ 0.75 × LOC's median e, AND it reproduces the
  hill/curved-step φ₂₂ ratio within ±30% at both s.
- **NL killed** if its median e > 0.9 × LOC's, OR the hill/curved-step ratio is off by more than 30% at both s.
- Otherwise "neither".
- LOC alone is reported. If LOC's median e < 0.2 (local already good), NL cannot be confirmed: nothing is left to
  explain.

**Torque score:** not used as a kill (no floor exists). It is deferred to after this a-priori step.
