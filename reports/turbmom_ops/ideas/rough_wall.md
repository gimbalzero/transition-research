# Rough walls for `principle-c1`: a derivation for the judge

Status: **judged SOUND WITH LIMITS** ([report](../judge/D90_derivation.md)); revised to its eight findings. Screen-grade
numbers, not frozen as a rule, no code in `src/`. No benchmark row was solved
and the form was compared with no benchmark target. Check script:
[`turbmom_d90_rough_wall.py`](../../../validation/turbmom_d90_rough_wall.py) (`.log` beside it).

## 0. Result

- **Form.** On a rough wall, the wall distance d becomes d + δ in the length and in the damping. δ is not a constant:
  δ⁺ is the height at which the rule's own smooth constant-stress profile reaches the roughness function,
  U₀⁺(δ⁺) = ΔU⁺(k_s⁺).
- **New fitted constants: 0**, which means only this: one added measured number (B_s = 8.5, what k_s means; read from
  Nikuradse's data, which are also 5 of the rows), one imported empirical law (Colebrook), and two inputs per case (k_s,
  from measured drag and not from geometry, so requirement R9 is not met; and the zero plane).
- **One input law is not derived:** ΔU⁺(k_s⁺). Its fully rough end is fixed by the definition of k_s; its transitional part
  is Colebrook's assumption, which is known not to hold for all surfaces.
- **So the rule predicts no roughness effect.** It takes the roughness function in and carries it to the outer flow.
- **Rows:** all 13 become defined. None of the 7 fully rough rows is a blind test of roughness. The 6 transitional rows
  cannot be passed by design.
- **Screen S1 failed**: a finite channel returns less than the input ΔU⁺, by about δ/(κy) (section 5).
- The derivation entry for the judge is **D90**.

## 1. What was already tried

### Here

| Form | What happened | Named failure |
|---|---|---|
| Result 39 rule 1: one origin shift d0·k_s in length and damping, d0 fitted on one Nikuradse point | 129 held-out fully rough pipe rows −20% in λ on average | shift proportional to k_s: at k_s⁺ 70-400 it is far inside the damped layer, so the wall stays damped |
| Result 39 rule 2: length shift d0·k_s, damping shift 1·k_s | fully rough +4% (rms 5.6%); hydraulically smooth sand +12% | a second origin with a chosen coefficient 1; roughness acts at any k_s⁺ |
| Result 49: rule 2 times a protrusion switch in k_rms/k_s, one fitted c_v | transitional mean ΔU⁺ error 0.72 against a declared 0.5 | needs a second geometry input and a fitted constant; onset too abrupt |

Results 39 and 49 have no judge report and no row in `verification.md`: they are provisional.

### In the literature

| Family | Form | Note |
|---|---|---|
| Displaced wall in a mixing length (Rotta 1962; Cebeci & Chang 1978) | y → y + Δy in κy and in the van Driest damping | Δy⁺(k_s⁺) is a fit to sand. The Cebeci-Chang formula is taken from our Result 39 script; neither paper was read |
| Changed damping (van Driest 1956) | an extra roughness term in the damping function | not read; recalled only |
| S-A, Boeing form (Aupoix & Spalart 2003; read on the NASA TMR page) | d → d + 0.03 k_s, χ gets c_R1 k_s/d with c_R1 = 0.5, a new wall condition on ν̃ | two numbers chosen for roughness |
| k-ω (Wilcox; Knopp et al. 2009) | a wall value of ω (and k) as a function of k_s⁺ | the function is fitted to sand. Knopp: search summary only |
| Interpolation for engineering surfaces (Colebrook 1939) | smooth and rough resistance laws added | no new number; disagrees with Nikuradse's sand in the transition |

The form below belongs to the first family. **It is not new.** What differs is that Δy⁺ is not fitted: it follows from the
rule's own smooth profile and a declared ΔU⁺.

## 2. Derivation

### 2.1 Governing equations and inputs

Average in time and over the wall plane. In the roughness layer the momentum equation carries form drag, viscous drag
and dispersive stress. The 1-D rule does not resolve that layer. Above the highest element the total stress
(viscous + Reynolds + dispersive) is linear in y in a channel, exactly. y is measured from a chosen zero plane (volume-mean
surface, or centroid of the drag), and τ_w is that linear stress extrapolated to y = 0. **The zero plane is an input of the
case**, like the channel height. The rule does not supply it.

Inputs for a rough wall: the zero plane, and k_s.

### 2.2 Consequences (E-dim without closure; the rest under A135, the one-shift assumption)

- **E-dim.** Near the wall the mean shear depends on u_τ, y, ν, k_s and the surface's shape. So a length at the wall obeys
  l(0)/k_s = f(k_s⁺, shape). Fully rough means ν drops out: f is a number for each shape.
- **E-def.** k_s is the sand size whose fully rough profile matches: U⁺ = ln(y/k_s)/κ + B_s far above the elements and far
  below the outer layer. This absorbs the shape in the log intercept in the fully rough limit. That it also fixes l(0)
  needs A135.
- **E-shift** (exact for this rule in a constant-stress layer). The length with d + δ is the smooth length evaluated at
  y + δ. The equation has no other y, so U_r⁺(y⁺) = U₀⁺(y⁺ + δ⁺) − U₀⁺(δ⁺), with U₀ the smooth solution. Far from the
  wall this lies below the smooth profile by **ΔU⁺ = U₀⁺(δ⁺)**. U₀ rises strictly from 0 without bound, so every
  ΔU⁺ ≥ 0 has exactly one δ⁺. (Log, E2.)
- **E-rough.** For large k_s⁺, δ → k_s e^(−κB_s) = k_s/30.2, and then l(0) → κ k_s e^(−κB_s) = 0.0133 k_s. This is the
  usual roughness length. The approach is slow, because at moderate k_s⁺ viscosity and damping still act: δ/k_s is 0.116
  at k_s⁺ 70, 0.054 at 300 and 0.033 at 3000 (log, E3). A shift proportional to k_s cannot do this, which is what broke
  Result 39 rule 1. The length is slower still: l(0)/k_s is 0.0127, 0.0104, 0.0111, 0.0129 at k_s⁺ 70, 300, 1000, 3000
  (log, J1).
- **E-smooth.** ΔU⁺ = 0 gives δ = 0, and the length is the smooth one bit for bit (log, E4).

### 2.3 Closure assumptions

| # | Assumption | Why | Where it should fail |
|---|---|---|---|
| A134 | Away from the roughness the rule is unchanged: τ̂, r/r_w, edges and the ownership split are those of the true positions | outer-layer similarity (Townsend); Result 39 saw it in Nikuradse's and one DNS surface | large k_s/h; ridge-like surfaces with secondary flows |
| A135 | The whole effect of roughness on the length is one shift δ of the wall distance. Dispersive stress is part of the modelled stress | one length per wall (E-dim) | inside the roughness layer; k-type against d-type cavities |
| A136 | Transition: the smooth and fully rough log-intercept lengths add, ΔU⁺ = ln(1 + e^(−κ(B_s − B0)) k_s⁺)/κ (Colebrook's form) | needs no new number; right at k_s = 0 and in the fully rough limit | **any surface whose transition differs**; the smooth end (ΔU⁺ 1.40 at k_s⁺ 3, sand 0.18); +0.14 at k_s⁺ 70 |

### 2.4 The form

For a point owned by a rough wall, with δ of that wall and d_s = d + δ:

    l = D κ min( d_s τ̂^p (r/r_w)^q ,  H(b−, b+) (r/r_b)^q ),     D = 1 − exp(−d_s⁺ τ̂^s / A)
    δ⁺:  U₀⁺(δ⁺) = ΔU⁺(k_s⁺),   k_s⁺ = k_s u_τ/ν with that wall's u_τ
    wall condition: U = wall speed at y = 0, and no other

A bound in H that is a rough wall is b + δ of that wall. Turbulent edges are not shifted. At y = 0, ν_t is not zero on a
rough wall, so requirement R7 applies to smooth walls only. Free shear flows are untouched. Compressible rough walls are
not defined here (no row needs them).

### 2.5 Numbers, by origin

| Number | Origin | Status |
|---|---|---|
| κ, A, p, q, s, c | version 1 | unchanged |
| B_s = 8.5 | definition of k_s (Nikuradse) | measured, not fitted by us, not derivable from κ |
| B0 = 5.058 | the rule's own constant-stress smooth profile | derived (computed, E1) |
| δ⁺(k_s⁺) | inversion of that profile | derived |
| the form of A136 | Colebrook | assumed, no number |

**The sources' conventions** (read 2026-12-22 from the sources; no friction or ΔU⁺ value was compared):

| Source (rows) | How its k_s is defined | Same as B_s = 8.5? |
|---|---|---|
| Nikuradse (5 pipe) | the grain size; fully rough intercept 8.5 with κ 0.4 | yes, it is the definition |
| Yang et al. 2022 (2 channel) | their eq. (2.9): ΔU⁺ = B − 8.48 + ln(k_s⁺)/κ, B ≈ 5.2, κ 0.4: a rough-profile intercept of 8.48 | **yes** (0.02) |
| Thakkar et al. 2018 (grit) | matched to the fully rough asymptote ΔU⁺ = ln(0.3 k_s⁺)/0.4: an offset convention; their smooth intercept is not stated in the lines read | unknown; 0.3 in intercept would be 13% in k_s |
| Busse et al. 2017 (graphite) | ΔU⁺ matched to "the expected fully rough behaviour" (their figure 3b; same group); constant not stated in the text | unknown, as above |
| Barros et al. 2018 (2 rows) | a fully rough asymptote (their figure 3); constant not found in the text | unknown |

So the fully rough rows are not biased by the k_s convention. In the two ΔU⁺ rows the rule's input is smooth minus rough
with its own smooth intercept (B0 = 5.058, against the 5.2 in Yang's formula), which makes its input 0.14 lower than that
formula. That is a property of the rule's smooth profile, not of k_s.

**The offset conventions** (corrected after the judge's report). Thakkar et al. 2017 print ln(k_s⁺)/κ − 3.4 (eq. 2) and
Colebrook with 0.26 (eq. 3); 0.3 is in their 2018 text and, the judge says, in the 2017 figure 1. I had quoted 0.3 as the
2017 equation; that was wrong. The judge's reading of the plotted lines:

| Rows | Source's fully rough line | D90's asymptote lies below it by |
|---|---|---|
| grit, 2 | ln(0.3 k_s⁺)/0.40 (2018 text) | 0.45 |
| graphite, 2 | ln(0.3 k_s⁺)/0.41 (Busse 2017, fig. 3b) | 0.23 to 0.29 |
| Barros, 2 | about 8.0 at k_s⁺ 100 (fig. 3, by eye) | about 0 |
| Yang, 2 | intercept 8.48 with B 5.2 | 0.19 |

These are gaps between asymptotes, not row errors. 0.3 equals an intercept of 8.5 when the smooth intercept is 5.5, so the
gap comes from each model's smooth intercept, and every model gets the same ambiguous k_s. **Ruling: not an input error**
(the rows carry the sources' own k_s); it is an unstated input uncertainty, which belongs in the limit:
[ks_uncertainty.md](../b1d/ks_uncertainty.md).

## 3. The transitional regime

**Exact:** k_s is defined by the fully rough end (E-def). Nothing fixes ΔU⁺ at finite k_s⁺: by E-dim it depends on the
shape. Sand has a late, sharp onset; Colebrook's surfaces a gradual one. Results 39 and 49 record surfaces that differ by
more than 1 in ΔU⁺ at about the same k_s⁺.

- A rule whose only roughness input is k_s **can** give: the fully rough limit, the smooth limit, one ΔU⁺ per k_s⁺, and the
  outer flow once ΔU⁺ is right.
- It **cannot** give two surfaces two values at one k_s⁺. No k_s-only function is right for all surfaces.
- **The 6 rows.** They come from four surfaces at six different k_s⁺, so some function of k_s⁺ might pass all six. I had
  seen data for two of them: Result 49 prints ΔU⁺ at grit k_s⁺ 13 and graphite k_s⁺ 20. A function chosen with targets in
  view is fitting. No derivation of the transition was **found**; that none exists is not proved. Version 1 with this form
  defines the rows and should be expected to fail some: Result 49 already records Colebrook's errors there.
- A second input (a height statistic, Result 49) needs a mechanism we do not have and was not derived here.

**Is there a mechanism from the geometry, with no fitted constant?** Not for the transition: **none found.** One exact
limit exists at the smooth end. As k⁺ → 0 the flow around the elements is Stokes flow, and ΔU⁺ is the difference between
the origins seen by the mean shear and by the cross-flow of the eddies (protrusion heights; Luchini, Manzo & Pozzi 1991,
recalled, not read). Both follow from a Stokes solve on the surface, with no constant. But the result stops at small k⁺,
says nothing about where form drag takes over, and for a statistically isotropic surface the two origins coincide, so the
linear term vanishes. That last point cuts against A136, whose ΔU⁺ rises linearly from zero. A protrusion switch was
tried (Result 49) and needed a fitted c_v. Bridging the two ends needs the drag on the elements, which is a flow solve
around them.

## 4. Rows and prediction

### 4.1 Rows that become defined

| Rows | What they would test | Not a blind test because |
|---|---|---|
| 5 rough pipe (λ) | the rule's outer part in a rough pipe | B_s was read from these data: they are **calibration** rows (clause (a)) |
| 2 rough channel (ΔU⁺) | A134 | k_s = 1.05 k was fitted by the source to this surface |
| 6 transitional (ΔU⁺) | A136, and at low Re_τ also A134 | the law was chosen with Results 39 and 49 in view |

SPEC section 9 bars added options, so this would be part of a new version, judged and frozen whole. **D90 alone does not
meet its entry conditions:** no prediction for the rows to be repaired; B_s comes from a flow outside the calibration list
(needs the owner's ruling); unchecked in a pipe, where five rows lie.

### 4.2 Blind prediction: one rough wall, one smooth wall

A channel with one fully rough and one smooth wall. It is not a benchmark row and no such data are in the repository.
Under this rule each side of the zero-stress plane is exactly a half channel with its own height h_i and u_i, joined by
continuity of U and one pressure gradient: u_i² = G h_i. The friction ratio follows with nothing free.

With Re\* = h √(G h)/ν = 5000 (h the half gap), computed by quadrature (log, P1):

| h/k_s | τ_rough/τ_smooth | with B_s = 8.7 / 8.3 |
|---|---|---|
| 50 (rough-side k_s⁺ about 110) | **1.757** | 1.730 / 1.784 |
| 25 | **2.022** | 1.988 / 2.057 |

- **Not specific to this form:** two textbook log laws with the same κ and intercepts give 1.768 and 2.050 (log, J5); the
  smooth rule minus Colebrook gives 1.757 and 2.023 (judge). A standard model would probably pass P90 too. It tests the
  outer part, zero stress at the velocity maximum, and k_s. The frozen script's test (total C_f within 5%) is weaker
  still: in its made-up case the mean of the two symmetric C_f values is within 3.2% of D90.
- **Prediction uncertainty:** ±1.6%, from B_s ± 0.2 (chosen range) only, not from A134, A136 or the zero stress. A source with other h/k_s or Re\* is evaluated with
  the same frozen script before its friction values are read.
- **Numerical error:** below 0.01% (two grids).
- **Measurement spread:** unknown until a source is chosen.
- **Fails** if the measured ratio is outside the prediction range by more than the source's uncertainty. A source
  qualifies only if its k_s comes from symmetric runs of the same surface and its rough side is fully rough.
- **Sources** (no friction value opened; checked 2026-12-22 from abstracts and set-up only). The evaluation is frozen at
  commit `c974e0c` ([script](../../../validation/turbmom_d90_asymmetric_eval.py)).

| Source | Rough-smooth pair | Same surface on both walls too | Fully rough | Open | Note |
|---|---|---|---|---|---|
| **Meyer 1979, KfK 2764** (and Meyer 1980, IJHMT 23, 591) | yes | **yes**: six rib roughnesses, four channel heights | yes (abstract) | report: yes | **first choice** |
| Hanjalić 1970, thesis (Hanjalić & Launder 1972) | yes (square ribs) | not found: smooth-rough and smooth-smooth | not checked | yes | k_s would have to come from elsewhere |
| Wilkie et al. 1967 | not confirmed: the abstract speaks of two ribbed plates, identical or not | yes | not checked | no | |
| Aghaei Jouybari et al. database; Yang et al. 2022 data | no | yes | partly | yes | no pair |

  **A test on Meyer is not blind.** Its text says the rough-wall log constants of one-side and two-side rough channels do
  not differ and give the same friction in both, the very transfer the script tests. It can be a disclosed quantitative
  check only. It also reports that zero stress does not lie at the velocity maximum in any one-side rough channel, and that
  the rough log slope varies (it is below 1/0.4 on tall ribs).
- **Contradicted by measurement, recorded as missing physics for a version 2:** the rule puts zero stress exactly at the
  velocity maximum. Meyer 1979 reports that they differ in this flow, and so do Hanjalić & Launder 1972
  (cited from memory). No eddy viscosity of the
  form ν_t |S| can give that, so a miss here would not be specific to the roughness form.

## 5. Screen S1 and its result

The text below was committed before the script existed (commit `7642911`).

The form under test: the wall distance d of a rough wall is replaced by d + δ in the length and the damping,
with δ⁺ set by U⁺_smooth,CS(δ⁺) = ΔU⁺(k_s⁺). Here U_smooth,CS is the rule's own constant-stress smooth profile and
ΔU⁺ = ln(1 + e^(−κ(B_s − B0)) k_s⁺)/κ, B_s = 8.5.

**Question.** Does the rule's outer part leave that shift alone, so that ΔU⁺ in a finite channel is the input ΔU⁺?

**Cases** (channel; none has the (Re_τ, k_s⁺) of a benchmark row): (330, 22), (1500, 45), (2600, 130), (4000, 270),
(9000, 90), and one deliberately large roughness, (750, 150), k_s/h = 0.2.

**Measure.** e = [mean over 0.2 ≤ y/h ≤ 0.3 of U⁺_smooth − U⁺_rough] − ΔU⁺_input, smooth and rough both solved with
the rule at the same Re_τ.

**Fail line.** S1 fails if |e| > 0.10 on any case with k_s/h ≤ 1/15. The k_s/h = 0.2 case is reported only.
0.10 is a third of the 0.3 floor band. All numbers are screen-grade.

**Result: S1 failed.** (Log, section S1. The (750, 150) case is the reported-only one.)

| Re_τ, k_s⁺ | k_s/h | e |
|---|---|---|
| 330, 22 | 1/15 | **−0.175** |
| 1500, 45 | 0.030 | −0.047 |
| 2600, 130 | 0.050 | −0.039 |
| 4000, 270 | 0.0675 | −0.034 |
| 9000, 90 | 0.010 | −0.010 |
| 750, 150 (reported) | 0.2 | −0.144 |

(4000, 270) has k_s/h = 0.0675, just over 1/15, so strictly it was also outside the line's scope; it passes either way.
**Why, for most of the miss** (judge's finding, reproduced in the log, J4; it replaces the cause I first suggested, a stress that is not
constant). E-shift itself gives, at a finite height, U_s − U_r = ΔU⁺ − [U₀(y + δ) − U₀(y)]: short by about δ/(κy). The
identity alone gives −0.146, −0.044, −0.149 at (330, 22), (1500, 45), (750, 150). The miss scales with δ/h, not with low
Reynolds number as such. It does not refute the form. It **refutes "a finite channel returns the input ΔU⁺"**. It depends
on the measure: at (330, 22), −0.05 at the centre line and −0.27 in bulk velocity, so 0.175 does not carry over to the
rows, which use one or the other. The form is left as it is.

## 6. Seen, and not checked

- **Seen before writing:** Results 39 and 49 in full (their tables include Colebrook and displaced-origin errors at points
  that are now rows, and ΔU⁺ data at grit k_s⁺ 13 and graphite 20, which are rows); the row inputs of the 13 rows; `rows_f7_f5t.md` section 6. The form was compared with no row target.
  No b1d score, no vault file and no injection/suction data were opened.
- **Not checked:** the form in pipe, annulus or Couette
  flow; a second code; any friction value of a source for the asymmetric channel; Barros's k_s convention.
- **Weakest assumption:** A136.
