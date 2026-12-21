# B1D rows for F7 (free shear) and F5 transitional roughness: proposal for the judge

Status: proposal, 2026-12-21. Nothing here is frozen, and `rows.json` is untouched. No turbulence model was run and no
result of any model on these flows was opened.

Files: [`rows_f7_f5t.json`](rows_f7_f5t.json) (builder `tools/b1d_rows_f7_f5t.py`, `--check`),
`validation/turbmom_b1d_targets_f7f5t.py` with its `.log`, `data/free_shear_spreading/`.

## 1. Proposed rows

| Row | Centre | Band | Set by | Proposal |
|---|---|---|---|---|
| plane jet | 0.105 | 12.4% | w_ii | score |
| round jet | 0.091 | 5.5% | w_ii | score |
| plane wake | 0.0813 | 26.2% (flag) | w_ii | score, flagged |
| round wake | 0.473 | 43.6% (flag) | w_c | **report only** |
| mixing layer, r = 0 | 0.0860 | 17.1% | w_ii | score |
| mixing layer, r = 0.6 | 0.0839 | 20.1% | w_ii | score |
| mixing layer, r = 0.9 | 0.124 | none | | **report only** |
| ΔU⁺, 6 transitional surfaces | 0.95 to 5.93 | 0.15 or 0.3 (U⁺) | w_i or floor | score |

F7: 7 rows, 5 scored. F5 transitional: 6 rows, all scored.

## 2. What counts as 1-D: the similarity forms

All seven are exact solutions of the **thin-shear-layer equations**, not of the full mean equations. For jets and
mixing layers the dropped terms are not small compared with the bands (section 5, round jet). For wakes a second limit
is needed, u_s/U_∞ → 0. SPEC section 2 should say so (section 8).

Common to all: no molecular viscosity (with ν kept, only two of the seven stay self-similar), constant pressure,
m = 0 plane, m = 1 round. Mean momentum and any model scalar φ:

```
U ∂U/∂x + V ∂U/∂y = y^-m ∂/∂y (y^m ν_t ∂U/∂y),     ∂U/∂x + y^-m ∂(y^m V)/∂y = 0
U ∂φ/∂x + V ∂φ/∂y = y^-m ∂/∂y (y^m D_φ ∂φ/∂y) + sources
```

Below, a prime is d/dη, D[h] = η^-m (η^m D h')', and g, κ, w, n are the similarity functions of ν_t, k, ω and the
Spalart-Allmaras ν̃.

### 2.1 Jets in still fluid
η = y/x (x from the virtual origin), U = U_s f(η), U_s ∝ x^-p, **p = (m+1)/2** (momentum conservation),
F = ∫₀^η f η^m dη. Continuity gives V = U_s (η f − p F/η^m). With ν_t = U_s x g, k = U_s² κ, ω = (U_s/x) w,
ν̃ = U_s x n:

```
momentum:  g f' = −p F f / η^m
convection of k:   −2p f κ − p F κ'/η^m
convection of ω:   −(1+p) f w − p F w'/η^m
convection of ν̃:  (1−p) f n − p F n'/η^m
boundary: f(0) = 1, f'(0) = κ'(0) = w'(0) = n'(0) = 0, f(∞) = 0
```
S is the η at which f = 1/2. Exact within the thin-layer equations.

### 2.2 Small-deficit wakes
U = U_∞ − u_s f(η), η = y/δ, δ = the half-width, and U ∂/∂x → U_∞ ∂/∂x. Then u_s ∝ x^-(m+1)/(m+2),
δ ∝ x^1/(m+2), and S = (U_∞/u_s) dδ/dx is a constant. With ν_t = u_s δ g, k = u_s² κ, ω = (u_s/δ) w, ν̃ = u_s δ n:

```
momentum:  g f' = −S η f            (both geometries)
convection of k:   −S (2(m+1) κ + η κ')
convection of ω:   −S ((m+2) w + η w')
convection of ν̃:  −S (m n + η n')
boundary: f(0) = 1, f(1) = 1/2 (this fixes the eigenvalue S), f'(0) = 0, f(∞) = 0
```
These are also the equations of the temporal wake, t = x/U_∞. So a temporal DNS converts **exactly** (S = β/2 for
Moser et al., whose β uses the full width). At finite deficit a spatial wake is not self-similar.

### 2.3 Mixing layers, r = U2/U1
ΔU = U1 − U2, η = y/x, U = ΔU f, f(+∞) = 1/(1−r), f(−∞) = r/(1−r), F' = f, V = ΔU (η f − F). With ν_t = ΔU x g,
k = ΔU² κ, ω = (ΔU/x) w, ν̃ = ΔU x n:

```
momentum:  (g f')' = −F f'
convection of k: −F κ';   of ω: −f w − F w';   of ν̃: f n − F n'
```
**The similarity is exact for every r**, 0 included, within the thin-layer equations: nothing in the task's question
needs to move r = 0.6 or 0.9 elsewhere. The equations contain no explicit η, so the layer can be shifted; fix the gauge
F(0) = 0. The two conditions on f then close the problem. The edge values of V are outcomes. A temporal mixing layer is
the limit ΔU/(U1+U2) → 0 only, so temporal DNS is **not** converted and not used (Rogers and Moser give r = 0.014).

### 2.4 The models in these equations
- **S-A:** with ν = 0 and d = ∞: χ = ∞, f_v1 = 1, f_v2 = 0, f_t2 = 0, S̃ = vorticity, no wall destruction.
- **SST:** with d = ∞ both F1 and F2 are zero: set-2 constants and ν_t = k/ω.
- **k-ω 2006:** the stress limiter and cross-diffusion act as written. The vortex-stretching factor χ_ω is zero in
  plane flows. In the round jet, thin-layer form: χ_ω = |¼ (∂U/∂r)² (V/r) / (β* ω)³|. In the round wake the same form
  vanishes in the small-deficit limit (V/r is of order S u_s/x, so χ_ω ∝ (u_s/U_∞)).
- Constants and limiters are those of design section 6.

## 3. Ambient values, edges, and how two people get one answer

| Flow | Self-similar ambient k | Self-similar ambient ω | S-A |
|---|---|---|---|
| jets, and the still side at r = 0 | only 0: a constant k∞ does not scale with U_s² | only 0 | only 0 as a uniform value |
| wakes | only 0 (a finite k∞ decays faster than u_s² allows) | 0, or the decayed value U_∞/(β x), w = (m+2) S/β | constant ν̃∞ is self-similar for the plane wake only |
| moving streams of a mixing layer | only 0 | 0, or U_i/(β x) | only 0 |

β is the ω-destruction constant. A non-zero ambient k is never compatible, as found for the sink flow. Proposed text:

1. The scored solution is the limit of **no ambient turbulence**: ν_t∞ → 0 and ω∞ → 0, with ν_t∞/max ν_t → 0.
2. Reach it as SPEC section 4 does for the sink flow: hold ω∞ at 10⁻² U_s/y_1/2 (U_s = axis excess, centre deficit or
   ΔU), set k∞ so that max ν_t∞/max ν_t = 10⁻³, reduce k∞ tenfold until S changes by less than the step-2 limit; then
   reduce ω∞ tenfold and repeat. Not settled within eight reductions: "cannot run". S-A: ν̃∞ reduced tenfold in the
   same way.
3. Domain: 3 times the distance at which U − U_edge falls below 1% of U_s; doubling it changes nothing beyond the limit.
4. Jets and wakes on the half domain with symmetry; mixing layers on the whole domain.
5. **Two starts** (section 4 of SPEC has wall distances, which do not exist here): ν_t = 0.02 U_s y_1/2 across
   |y| < 2 y_1/2 and ten times that; k = (0.1 U_s)² there; ω = k/ν_t.
6. **Laminar:** max ν_t/(U_s y_1/2) < 10⁻⁴ (there is no ν to compare with).

The numbers 10⁻², 10⁻³, 0.02 and 0.1 are chosen, not derived; no solve has tested them.

## 4. The scored quantity and the conversions

| Flow | S | Source definitions and factors |
|---|---|---|
| jets | d y_1/2/dx | stated directly |
| wakes | (U_∞/u_s) d y_1/2/dx | Moser: β = (1/U0) db/dt, b full width: S = β/2. Wygnanski: Δ0/(2 W0). Weygandt and Mehta: (U_e/U0) d(b/2)/dx. Johansson: 1.375 a/(3 b) |
| mixing | (U1+U2)/(2ΔU) · dw/dx, w = y(U*=0.1) − y(U*=0.9), U* = (U−U2)/ΔU | Görtler σ: dw/dx = 1.8124/σ. Error-function thickness δ: times w/δ of that source's profile (1.75 to 1.81). Momentum thickness θ: times w/θ of its profile (4.57 for Oster and Wygnanski) |

The factor (U1+U2)/(2ΔU) removes the leading dependence on r. w was chosen over θ and over the maximum slope: it needs
no derivative of data and does not depend on the far tails. A model is measured with exactly this w.

## 5. Evidence per flow, and whether one target means anything

**Admission rule** (one rule for all flows): measurement or scale-resolving simulation; unforced; velocity width;
spatial, or temporal with an exact conversion; not a data set its own authors reject; for compiled mixing-layer data,
Re_x ≥ 4×10⁵ (Birch and Eggers, eq. 5) and not marked defective by the compiler. Centre = mid-range of the admitted
values and band = half their range, over every admitted realisation (design 4.1 for S, kept under SPEC 11.3 because
the spread is the dominant uncertainty). Every value, admitted or not, is in `data/free_shear_spreading/sources.csv`.
**This rule was written after the values had been seen.**

- **Plane jet.** 0.092 (DNS, x/h 6-12) to 0.118; experiments 0.100 to 0.118 (Stanley, Sarkar and Mellado 2002, table 2,
  p.389). One target is usable. Without the DNS the row would be 0.109 ± 8%.
- **Round jet.** 0.086 (Wygnanski and Fiedler), 0.094 (Hussein et al., LDA), 0.096 (Panchapakesan and Lumley). Hussein et
  al. p.47: "the lower values from earlier experiment must be regarded as unreliable". The independence rule of SPEC
  11.3b has no reliability test, so 0.086 stays. Without it the row would be 0.095 ± 1%, narrower than the lab-to-lab
  scatter of any other free shear flow here. Usable target.
- **Plane wake.** 0.060 (DNS, unforced) to 0.103 (airfoil); ten unforced generators and two other studies. Wygnanski
  et al. on their scale constant: the differences "are not attributable to experimental inaccuracy". A single target is **not** meaningful in the
  sense of one true value. It is still a range outside which no measurement lies, so it is proposed as scored and
  flagged, as design 4.1 rules for flagged rows. The judge may prefer "report only".
- **Round wake.** 0.679 (disk) and 0.267 (DNS), from one author group, which says the growth rate depends on initial
  conditions and that most older experiments had not reached this regime. No single target is meaningful: report only.
- **Mixing layer, r = 0.** Görtler σ from 9.0 to 12.7 (Birch and Eggers 1973, table 1, p.29; their recommended value
  11 gives S = 0.082). Usable.
- **Mixing layer, r = 0.6.** 0.067 to 0.101. The upper end is one older value (Yule 1972, σ = 36, table 2 p.30). Without
  it the row is 0.0750 ± 12%; with only the three modern rigs' untripped data 0.072-0.083. It is kept because the
  admission rule keeps it. Usable, and the weakest of the scored rows.
- **Mixing layer, r = 0.9.** One source (Mehta 1991), whose author says r = 0.8 and 0.9 carry the splitter-plate wake.
  Report only. A model's S hardly changes between r = 0.6 and 0.9, so little is lost.

**Source uncertainty (w_i).** No source read states an uncertainty for S. Hussein et al. give sampling errors (p.38:
"approximately 3 % at the outermost radial location and 0.7% at the centreline") and momentum recovery to 3% (p.53);
both are partial. Not read for a statement: Gutmark and Wygnanski, Panchapakesan and Lumley, both Wygnanski and Fiedler
papers, Moser et al. (journal), Weygandt and Mehta, Mehta 1991, Bell and Mehta, Oster and Wygnanski and every paper
behind the two compilations.

**Second routes** (the `.log`):
- Round jet: the source's stresses and momentum balance with u² − v² give S = 0.091 against 0.094. In the thin-layer
  form, the form the model is solved in, they give 0.103. So the thin-layer approximation itself is worth about 10% in
  this flow, more than the proposed band.
- Plane jet: thin layer 0.099 against 0.100; with u² − v², 0.082. The band was not widened on this.
- Plane wake: peak stress gives 0.057 and 0.108 for Moser's two cases (stated 0.060, 0.105), 0.089 for Weygandt and Mehta
  (stated 0.085).
- Mixing: Oster and Wygnanski's θ growth (0.0079-0.0084) agrees with θ/x of their profile (0.0080). Wygnanski and
  Fiedler: 0.103 from the profile, 0.101 from σ = 9.
- Not possible: round wake; the compiled σ values.

**A second scored quantity (peak shear stress): not proposed.** The momentum equation gives the stress from S and the
mean profile (section 2: g f' = −p F f, −S η f, or −∫F df). Peak stress therefore measures S again, times a shape
integral. Two sources exist (for example 0.0209 Hussein against the plane jet's 0.0234 to 0.025), but it would count
one miss twice.

## 6. F5: transitionally rough channel

**Candidates.** A point needs a ΔU⁺ whose definition can be applied to the model itself, a k_s from a source, and
5 ≤ k_s⁺ < 70 (below 5 is hydraulically smooth; 70 is where `rows.json` starts "fully rough"). Six rows by design
section 3 step 5 (log-spaced targets in k_s⁺, one group). The 5 is chosen.

| Data | Definition applied to the model | Where k_s comes from | Circular? |
|---|---|---|---|
| Yang et al. 2022, G24 | SPEC section 4, recomputed as for the two fully rough rows (none selected by step 5) | 1.05 k, fitted by the authors to their fully rough asymptote of this surface | not at k_s⁺ ≤ 53, unless the fit used that point (not checked) |
| Thakkar et al. 2018 grit-blasted | centre-line smooth minus rough at the same Re_τ (source, p. R1-4) | 0.87 S_z5x5, matched at their high k⁺ | partly: k_s is from the same surface, not from the scored points |
| Busse et al. 2017 graphite | the same | about (4/3) S_z5x5, their fully rough runs | partly, as above |
| Barros et al. 2018, three surfaces | bulk-velocity difference at the same Re_τ (source eq. 4) | authors' fit on fully rough data of the surface | points at k_s⁺ ≥ 10 are excluded (the source puts the fully rough onset at 10 to 15) |
| MacDonald et al. 2016 sinusoid | mean difference over 40 ≤ y⁺ ≤ half height | 4.1 k from Chan et al. 2015, another study | no |

Every row takes k_s from the same surface's fully rough behaviour. So it tests the **shape of the transition**, given
the surface's asymptote; it does not test prediction of drag from geometry. This is what the models' published wall
conditions take as input. Print it with the rows.

**Equivalence.** SPEC section 4 defines ΔU⁺ as the mean over 0.2-0.3. For the centre-line and bulk sources nothing is
converted: the model is measured in the source's own way (smooth and rough both solved by the model). That is the
source's definition applied identically, not a claim that the definitions agree. They need not: in Thakkar's runs the
bulk difference at k⁺ = 15 is 3.0 against a centre-line ΔU⁺ of 2.1.

**Bands.** Barros: "The overall uncertainty in U + is ±3.8% or ±0.15, whichever is greater" (author manuscript p.5,
95% confidence). Our digitisation adds about ±0.15 and is flagged, not added. Thakkar 2018 states none. Busse 2017
could not be re-fetched; MacDonald and Yang statements about minimal-channel accuracy are not uncertainties of these
values. No surface has a second independent reference. So the other rows keep the 0.3 floor.

**Second routes:** none for the six selected rows. They stand on the source's table, or on our digitisation.

**Selected:** Barros p05 (k_s⁺ 5.1) and p15 (8.0), grit 13, graphite 20, grit 35, graphite 53.

**Not used:** the 17 industrial surfaces and most sinusoids (no k_s); Nikuradse's transitional points (a pipe, λ only;
ΔU⁺ would need his smooth data, which are not committed). See question 4.

## 7. Seen before

Our code had used every F7 flow and the transitional-roughness files before this benchmark existed. Every table must
say so.

## 8. Proposed text for SPEC (not applied)

- Section 2, second bullet, add: "Free shear layers are solved in the thin-shear-layer approximation, wakes also in the
  small-deficit limit. A row is a statement about these equations; the dropped normal-stress term is about 10% of the
  momentum balance of the round jet."
- Section 3, F7: "plane jet, round jet, plane wake, mixing layer r = 0 and 0.6: 5 rows. Reported: round wake, mixing
  layer r = 0.9." F5: "transitionally rough channel: 6 rows, ΔU⁺ as each source defines it, applied to the model."
- Section 4: the definitions of section 4 above and the edge, start and laminar rules of section 3.
- Section 6: F7 has one row per flow (jets 2, wake 1, mixing 2), family score by flow as elsewhere.
- Section 7: each model's roughness condition uses the row's k_s.

## 9. Open questions

1. Round jet: keep Wygnanski and Fiedler (band 5.5%) or drop it on Hussein's argument (band 1%)?
2. Plane jet: should the 18% gap of the full momentum balance widen the band under rule c?
3. Plane wake: scored with a flag, or reported only?
4. Should Nikuradse's transitional points enter as λ rows? They need no smooth reference and his k_s is the grain size.
5. r = 0.6: the admission rule keeps Yule 1972 (band 20% instead of 12%).
6. F5 rows mix four definitions of ΔU⁺. Is applying each to the model acceptable?
7. Grit and graphite at Re_τ 90-240 have k_s/δ of 0.15 to 0.22. Outer-layer similarity is doubtful there.
8. Round-jet normal-stress term: should the round-jet row's band be widened to the thin-layer gap?

## 10. Departures and limits of this work

- The Wygnanski and Rogers-Moser PDFs, the Pope notes and Hussein et al. were read from the owner's Drive.
- One scripted download of a publisher PDF was attempted (a round-jet DNS paper on cambridge.org) and refused by the
  session's permission check. It was not retried. No round-jet DNS value is in the data.
- Values from compilations were not checked in the originals.
- The Re_τ 250 smooth profile for Yang is interpolated in log Re_τ between 180 and 550 (no selected row uses it).
- The Wygnanski and Fiedler growth file (c61) has no label; it is read as θ(x) and used in a check only.
