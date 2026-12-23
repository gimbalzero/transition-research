# Near-wall damping at low Reynolds number (version 2)

Status: **negative, judged UPHELD WITH LIMITS** (`judge/v2_low_re_audit.md`). Both forms are finished; no candidate stands (section 15). A factor for the whole
layer is not refuted, only this form of it. Two findings remain: the near-wall length falls at low Re_τ without following the local
stress ([own page](buffer_layer_uniform_fall.md), which limits the wording of section 8), and version 1's length has the wrong shape at y⁺ 40 to 80
(section 16). Screen-grade. Author: a helper session. No benchmark row was solved or compared for this page.

## 1. Question

Version 1's plane-channel friction is 2.9% high at Re_τ 150 and 8.3% high at 109 (screen-grade,
[script](../b1d/screens/low_re_channel.py)). Its damping was fitted at Re_τ 550 to 4179. Which assumption breaks, and what
replaces it without a new constant?

## 2. What depends on Re_τ (exact)

Smooth channel or pipe, δ the half gap or radius, y the wall distance, wall units, S⁺ = dU⁺/dy⁺.

| # | Statement | Follows from |
|---|---|---|
| E1 | S⁺ − uv⁺ = τ̂ = 1 − y⁺/Re_τ, in both | mean momentum |
| E2 | So at fixed y⁺ in the buffer layer τ̂ falls with Re_τ: at y⁺ 20 it is 0.82 at Re_τ 109, 0.99 at 2000 | E1 |
| E3 | The stress gradient is −1/Re_τ in both, but p⁺ = (ν/ρu_τ³) dP/dx is −1/Re_τ in the channel and −2/Re_τ in the pipe. A damping written in p⁺ therefore treats the two differently at the same stress | E1, force balance |
| E4 | Production is P⁺ = S⁺(τ̂ − S⁺) ≤ τ̂²/4: falling stress cuts the energy supply at fixed y⁺ | E1 |
| E5 | Plane Couette flow has τ̂ = 1 everywhere: no stress effect at any Re_τ | mean momentum |
| E6 | −uv rises at least as fast as y³ at a smooth wall | continuity, no slip |

None of these gives a mixing length. That needs closure.

## 3. Closure

| # | Assumption | Where it should fail |
|---|---|---|
| C1 | One eddy size l0 per point: l0 = κ d (r/r_w)^q min(τ̂^p, 1), as in version 1 (kept) | near zero stress |
| C2 | One eddy velocity per point, (\|τ\|/ρ)^½ (kept: s = ½) | where stress comes from elsewhere |
| C3 | **New.** Viscosity acts on the eddy that is there: the loss depends on l0, (\|τ\|/ρ)^½ and ν only | where the wall blocks an eddy other than through its size |
| C4 | The function is version 1's, 1 − e^(−x) (kept) | shape inside the buffer layer |

By dimensions, C1 to C3 leave one group, the eddy's Reynolds number R = l0 (|τ|/ρ)^½/ν, so l = l0 D(R). With C4,

    D = 1 − exp( −R / R_c ),   R_c = κ A = 10.1
      = 1 − exp( −d⁺ (r/r_w)^q min(τ̂^p, 1) τ̂^½ / A )

R_c is fixed by the constant-stress layer: there l0 = κd and the form must be version 1's. **New constants: none.**

**The assumption that broke.** Version 1 uses R = κ d (|τ|/ρ)^½/ν: a second eddy size, κd, at a point where its own length
says the eddy is κ d τ̂^p. That is harmless only where τ̂ = 1 through the buffer layer.

## 4. Consequences

| Case | Consequence |
|---|---|
| Constant stress, plane Couette | identical to version 1 |
| High Re_τ | in the buffer layer the change in the exponent is p y⁺/Re_τ, so the profile offset moves as 1/Re_τ; κ and the log layer stay |
| Wall | l ∝ y², −uv ∝ y⁴ as before: E6 is met |
| Pipe | exponent of τ̂ is ½ + p + q = 1.49, channel 1.14: more extra damping in the pipe at equal Re_τ |
| Annulus | extra damping at the outer (concave) wall, less at the inner one, from (r/r_w)^q |
| τ̂ > 1 on a plane wall | identical to version 1, because the stress factor is limited at 1 |
| Boundary layer, sink flow | l0 is the smaller of the two lengths, edge cap included |
| Variable properties | local ρ, μ and \|τ\| in R; for constant properties it is the form above |
| No wall, ν → 0 | R → ∞, D = 1: version 1's separate statement "no wall, D = 1" is no longer needed there. At finite ν the form damps a free layer too: a new, untested consequence |
| Zero-stress point | l ∝ ζ^(½+2p), ζ = τ̂, against ζ^(½+p) at finite Re_τ. The core where ν_t < ν widens to ζ ~ (A/Re_τ)^0.88: about 0.02 at 2000, but 0.28 at 109. **This is the form's weak side**: real turbulence reaches the centre. Friction could look right because of a too laminar core. Line L3 tests it |

## 5. Screen S-DAMP-1 (lines fixed before the run)

[Script](../b1d/screens/low_re_eddy_damping.py), with the four lines in its header. Forms tried: one, beside version 1. Flows:
channel at Re_τ 109 and 150 (Iwamoto, Suzuki & Kasagi 2002), pipe at Re_b 5300 (El Khoury et al. 2013), and two channel
solves without data.
Tsukahara's channel tables were not reachable from here (connection reset), so there is no independent second channel source.

**Result: failed** ([output](../b1d/screens/low_re_eddy_damping_output.txt), lines committed at fb57688 before the run).

| | L1 friction, version 1 | L1 friction, new form | L2 length ratio, version 1 / new | L3 core, version 1 / new |
|---|---|---|---|---|
| channel 109 | +8.3% | −1.2% (limit 3) | 1.113 / 1.008 | +5.8% / +12.3% (limit 1.5) |
| channel 150 | +2.9% | **−4.5%** (limit 2) | 1.030 / **0.961** | +4.4% / +10.0% |
| pipe, Re_b 5300 | +4.6% | **−3.5%** (limit 2) | 1.043 / **0.956** | +8.6% / +19.9% |

L4 holds (−0.73% at 1000, −0.05% at 10000). L1 fails in two of three flows. L2 fails in two: inside 10%, but not nearer to 1. L3 fails
in all three. The pass at 109 is not evidence, because the core is wrong there. **C3 is dropped as the repair.**

**Where the miss is ([read after the run](../b1d/screens/low_re_where_output.txt), version 1, exact split of U_b⁺ at equal Re_τ, % of U_b).**

| y⁺ | channel 109 | channel 150 | pipe 180 | pipe 360 | pipe 550 | pipe 1000 |
|---|---|---|---|---|---|---|
| 5 to 15 | −5.1 | −3.5 | −4.2 | −2.2 | −1.8 | −1.4 |
| 15 to 30 | −2.3 | −1.1 | −1.4 | −0.4 | −0.3 | −0.2 |
| 30 to 60 | +1.4 | +1.5 | +1.6 | +1.7 | +1.6 | +1.5 |
| above 60 | +1.3 | +1.3 | +1.2 | +1.1 | +1.0 | +0.5 |

- The part that depends on Reynolds number is below y⁺ 30, most of it at 5 to 15. Above 30 the error is nearly constant.
- At high Re_τ the exponential's error at y⁺ 5 to 30 is cancelled by the opposite error above 30. A was fitted to that sum.
- C3 acts more strongly the larger y is. The data need the reverse. A local power of τ̂ can't do that: τ̂ is still 0.91 at y⁺ 10, Re_τ 109.
- The core is already too peaked in version 1. That is an error of the outer length at zero stress, not of the damping.

**Rivals.** (a) Stress taken at the sublayer edge (Cebeci type). (b) A stress-gradient term with a fitted constant. (c) The miss is in
the outer length, not in the damping: L2 and L3 show this.

## 6. Reading S-DAMP-2: falling stress, or the end of the layer? (line fixed before the run)

[Script](../b1d/screens/low_re_length_cause.py), line in its header. No model is solved. The zero-pressure-gradient boundary layer has nearly
constant stress near the wall at every Re_τ, so it separates "stress falls" from "outer eddies end".

## 7. SEEN before writing

- The two friction misses of section 1.
- `validation/turbmom_local_damping.log` (Result 16): friction errors on channel, open-channel and Couette cases that are now rows, for
  s = 0, ½, 1 with refitted constants. The low-Re channel error falls as s rises. The new form acts like a larger s where τ̂ < 1, so
  **the direction was known**. No number from it sets anything here. A free fit there gave s = 0.42, which speaks against a larger s
  over the whole Re range; that fit varied s with the length unchanged.
- The pipe at Re_b 5300: its Re_τ (about 181) is known from the literature. The model was not solved there before the lines.
- `RESTART.md` (pass counts). No run, score or diagnosis file was opened.

## 8. Second form: one driving eddy sets the buffer layer (written after sections 5 and 6 were read)

**Result of S-DAMP-2** ([output](../b1d/screens/low_re_length_cause_output.txt), line committed at 9993307 before the run). Fall of the
measured length over y⁺ 5 to 15 against channel Re_τ 5200:

| | about 109 | 150 | 181 | 252 | 360 | 550 (layer 492) | 1000 |
|---|---|---|---|---|---|---|---|
| channel | 28% | 18% | | | | | 2.4% |
| pipe | | | 22% | | 9.1% | 5.8% | 3.0% |
| boundary layer, no pressure gradient | | | | 0.4% | −0.9% | −0.9% | −0.4% |

- **The falling stress is the cause, not Re_τ and not the end of the layer** (ratio −0.10 at Re_τ 360; line 0.5).
- The fall is about 24 to 31 over Re_τ in the channel and 30 to 40 in the pipe. p⁺ would make the pipe twice the channel: it is not
  the variable.
- Read after the run ([script](../b1d/screens/low_re_where.py), [output](../b1d/screens/low_re_where_output.txt)): −ln of the measured
  length over its value at Re_τ 5200, same y⁺.

  | y⁺ | 5 | 8 | 10 | 15 | 20 | 30 | 40 |
  |---|---|---|---|---|---|---|---|
  | channel 109 | 0.33 | 0.33 | 0.33 | 0.34 | 0.34 | 0.33 | 0.36 |
  | channel 150 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.22 |
  | pipe 181 | 0.26 | 0.25 | 0.25 | 0.24 | 0.24 | 0.22 | 0.23 |

  **The fall is nearly the same at every height**, although τ̂ goes from 0.95 to 0.63 (channel 109). In the pipe at 361 and above it
  drifts down with height (0.11 to 0.07). So the length there does not follow the local stress.

**The assumption that broke is locality** (C2, and C3 with it): the motion at y⁺ 10 is not an eddy of its own.

**Closure.** Van Driest's argument already contains this. The viscous layer is shaken by eddies above it, with one time scale for the whole
layer. Version 1 gave each height its own.

| # | Assumption | Where it should fail |
|---|---|---|
| C5 | An eddy lives on its own only where the damping exponent d(\|τ\|/ρ)^½/(νA) reaches 1. Call that height y_e | the edge is a layer, not a height |
| C6 | Below y_e the motion is the foot of the eddy at y_e: its stress and its radius factor set the length there, through version 1's formula | where the driving eddy itself is not in balance with the local stress |

    y* = max(d, y_e),   y_e: smallest d with d (|τ(d)|/ρ)^½ / ν = min(A, its maximum over the wall region)
    l  = κ d (r*/r_w)^q min(τ̂*^p, 1) [1 − exp(−d (|τ*|/ρ)^½/(νA))],   starred: taken at y*

**Constants.** None is fitted. The value 1 in C5 is **chosen** (the e-folding point). I had seen that the data ask for a stress taken near
y⁺ 27 (my estimate by hand) before I chose it; A is 25.2. That agreement is a reading, not a prediction.

**Consequences, on paper.**
- Constant stress and plane Couette: version 1, unchanged. Log layer and κ unchanged. −uv ∝ y⁴ at the wall.
- First order in 1/Re_τ, over the buffer layer: fall of l about (p + ½)A = 29 over Re_τ in the channel (less where the damping is near its end), and qA = 9 more in the pipe.
- τ̂ rising from the wall (adverse gradient, stress-free wall): the foot takes the larger stress above it, so the length near the wall grows
  and stays defined where τ_w = 0.
- **Onset.** In channel and pipe d⁺τ̂^½ has the maximum 0.385 Re_τ. Below Re_τ = 2.598 A = **65.5** no height lets an eddy live on its own.
  Read as the end of sustained turbulence, that is a prediction with no fitted number. The formula stays continuous there, no switch.
- Weak point: in the boundary layer the stress at y⁺ 25 has fallen 2 to 3% at Re_τ 252, and the measured length has not. L5 tests this.
- Not repaired: the core (outer length at zero stress), and the exponential's shape error at y⁺ 5 to 60 that A cancels at high Re_τ.

**A third form was stopped on paper:** the driver's stress in the damping only, not in the size. It gives 12.6 over Re_τ from the damping plus 6.4 from
the local size at y⁺ 10, against 24 to 31 measured.

## 9. Screen S-DAMP-3 (lines fixed before the run)

[Script](../b1d/screens/low_re_driver_damping.py), five lines in its header. Its core line is relative to version 1, because this form does not act on the core.

**Result: failed as it stands** ([output](../b1d/screens/low_re_driver_damping_output.txt), lines committed at 6f8a311 before the run).

| | L1 friction, version 1 | L1 friction, driver | L2 error at y⁺ 5 to 30, version 1 / driver (% of U_b) | error above y⁺ 30 (both forms) |
|---|---|---|---|---|
| channel 109 | +8.3% | −1.1% | −7.3 / **−2.3** | +2.6 |
| channel 150 | +2.9% | **−2.8%** | −4.6 / −1.4 | +2.8 |
| pipe 181 | +4.6% | −1.3% | −5.5 / **−2.3** | +2.8 |
| pipe 361 | −0.6% | **−3.2%** | −2.6 / −1.2 | +2.8 |
| pipe 550 (no line) | −1.3% | −2.9% | −2.0 / −1.2 | +2.6 |
| pipe 1000 (no line) | −1.0% | −1.8% | −1.6 / −1.2 | +2.0 |

- L1 missed at channel 150 and pipe 361 (limit 2%). L2 missed at channel 109 and pipe 181, by 0.07 and 0.08 (limit: within 1 of −1.18).
  L3, L4 (−0.57%, −0.04%) and L5 (at most 2 points too much fall) hold.
- **At pipe 361 to 1000 the form is worse in friction than version 1.** A version with it and the old constants would lose accuracy there.
- What it does do (read after the run): the friction errors of the six flows spread over 2.1 points, against 9.6 for version 1. They are
  all negative, −1.1 to −3.2%.
- Why negative: the error above y⁺ 30, +2.0 to +2.8% of U_b in every flow and untouched by this form, used to be cancelled by the
  low-Re error near the wall. It comes from the exponential's shape and the core. A was fitted to the sum, with the old form.

**Not shown:** that a refit of A would bring all flows inside 2%. That is a guess from the constant offset. It has not been tried.

## 10. Decision asked for (taken: a, then b as a diagnosis; sections 15 and 16)

| Option | For | Against |
|---|---|---|
| a. Refit A alone (same count of constants) on declared off-row high-Re flows, channel Re_τ 1000 and 5200 (Lee & Moser) *[correction 12-23: Re_τ 1000 isn't off-row, it is open-channel row 19; see section 15]*, then predict the four low-Re flows once, lines first | tests whether one constant offset is all that is left; low-Re flows stay out of the fit | those flows are no longer blind; A also sets y_e; a third attempt after two failures |
| b. First repair the shape: the error above y⁺ 30 and the core, then return | the offset is that error, not the damping's Re dependence | larger job; touches the outer length |
| c. Stop, and record only the cause | clean | the miss at low Re_τ stays |

My recommendation is a, with b as the next step if a misses.

## 11. Predictions that could fail (from the form's structure, not its constants' fit)

**Superseded by section 15:** 3 falls with the form. 1 and 2 still stand as statements about the cause, untested.

1. **Plane Couette flow has no low-Re fall of the near-wall length**: over y⁺ 5 to 15, at Re_τ 100 to 150, within 3 points of its high-Re value, where the channel
   loses 18 to 28%. It fails if Couette loses more than 10%. Version 1 says the same, so this tests the cause, not the driver.
2. **The fall in a channel is the same at every height from y⁺ 5 to 25.** Local forms make it vary with height. Already seen at Re_τ 109 and 150; blind for any other
   low-Re channel, for example Re_τ 80.
3. **No fully turbulent channel or pipe below Re_τ 65.5.** I know from the literature, from memory, that channel turbulence becomes patchy near Re_τ 80 and is
   reported down to about 60, so this is not blind.

No quantitative friction prediction is frozen: with the present constants it would carry the known −1 to −3% offset. It waits for section 10.

## 12. Count and sources of doubt

- **Forms: 3** (two solved, one stopped on paper). By SPEC's count (forms times flows, section 3 flows only): S-DAMP-1, 5 (three data
  flows, two without data) plus 1 for version 1 on the pipe at Re_b 5300; S-DAMP-3, 8 (six data flows, two without) plus 3 for version 1 on
  the pipes at 361, 550 and 1000; the paper form, 1; S-DAMP-2, no candidate. **Total 18.** These lines still have to be entered in `../b1d/versions.md`.
- One source for the channel at 109 and 150, from one database. Tsukahara's tables were not reachable. Its friction lies 4.7% and 2.9% below Dean's
  1978 correlation (0.073 Re^−0.25, from memory), so the last percent or two at 109 can't be judged.
- The pipe data (El Khoury) are also used for bands of the benchmark as an independent source; the cases read here are not rows.
- Prior art: section 13. The driving-eddy form itself has not been searched for.
- The two-dimensional form of y_e (R11) is not written: "the wall region above a point" needs a definition there.

## 13. Prior art and what it changes

The report (`prior_art_reports/low_re_damping_before.md`, on the coordinator's branch) reached me after both screens had run. I have not
read its sources myself. It covers the form of section 3, not that of section 8.

- **Section 3 is not a new principle** (rated N1). Kays 1971 (HMT-14, eqs 19-20) already reads A⁺ as a critical mixing-length Reynolds number;
  Herring & Mellor 1968 use the same group. On a plane wall section 3 is version 1's damping with s = p + ½ = 1.139 in place of ½, for τ̂ ≤ 1.
- **Section 8 is close to Cebeci's idea** of taking the stress at the edge of the viscous layer. It differs in where the edge is (the damping's own exponent
  reaches 1, not y⁺ 11.8) and in that the eddy size follows that stress too.
- **Kays's fitted A⁺(p⁺) (eq. 21) is a serious rival:** it also acts on the whole layer at once. A reading on paper, no line, against the fall
  left over after version 1's own stress factors (S-DAMP-2, y⁺ 5 to 15); −ln of each, Kays's taken at y⁺ 10:

  | | A⁺ over its value at p⁺ = 0 | extra fall from it | left over, measured |
  |---|---|---|---|
  | channel 109 | 1.38 | 0.27 | 0.23 |
  | channel 150 | 1.25 | 0.18 | 0.13 |
  | pipe 181 | 1.50 | 0.33 | 0.17 |
  | pipe 361 | 1.20 | 0.15 | 0.06 |

  It is too strong everywhere, and most in the pipe, where p⁺ is twice the channel's. That is what E3 leads one to expect. Its coefficient has a stated
  uncertainty of 10% and comes from accelerating boundary layers. This adds one form and four flows to the count of section 12: **forms 4, total 22.**

## 14. What the driving-eddy form does where it must not hurt (constants of version 1)

| Place | Effect relative to version 1 |
|---|---|
| Channel, high Re_τ | friction −0.57% at 1000, −0.04% at 10000 (solved, S-DAMP-3) |
| Pipe, high Re_τ | friction −0.8 points at 1000 (solved). Above that it falls as 1/Re_τ by the first-order estimate; not solved |
| Pipe, Re_τ 361 and 550 | friction −2.5 and −1.5 points: **this hurts** with the present constants |
| Sink flow | τ̂ falls from the wall, so the length near the wall is shorter and friction lower. Not solved: size unknown |
| Zero-stress point away from a wall | version 1's behaviour, unchanged, as long as y_e lies nearer the wall |
| Wall with zero stress | the foot takes the stress at y_e, so the length there stays defined; not solved |

A refit of A (section 10, option a) would be **a new fit**, not version 1's constants.

## 15. S-DAMP-4: one refit of A, then untouched flows (written before the fit)

> **Correction, 2026-12-23** ([found by Nadia](../b1d/screens/low_re_unguarded.md) reading the script, ruled by the coordinator). **Open-channel row 19 and annulus row 28 are calibration rows for the driving-eddy form, for A = 24.9 and for anything grown from them.**
> - *Row 19:* A was fitted on the plain channels at Re_τ 1000.5 and 5186. The first is the same flow as row 19 (Re_b 19999.5), 0.3% apart. The plain channel was on the calibration list; the open-channel twin was named nowhere. Limits committed 2026-12-22 21:57:59 UTC (a127f489), A at 21:58:07 (4a55109a); the twins were first named on 2026-12-23 at 07:58:18 (71ee2a06). Version 1 had counted the open-channel rows as its own since 2026-12-19; that didn't declare row 19 for this fit.
> - *Row 28:* the "blind" plain channel at half-gap Re_b 2450 lies 1.8% from it (radius ratio 0.99). It was compared with data and counted in lines B2 and B3; no constant was set there.
> - So "off the rows", "off-row" and "blind" below don't hold for these two flows. The outcome stands: the form failed, also in the pipes at 361 and 550. A = 24.9 was used again only in the control of the [wall-layer examination](wall_layer_exam/verdicts.md), as far as found.


Coordinator's decision 2026-12-22: option a, once. [Script](../b1d/screens/low_re_refit.py): objective, all limits and the untouched flows are in its
header, committed before the fit. **If any line misses, the driving-eddy form is finished: no fourth variant, no second fit.**

- **Why a fit.** A was fitted inside another damping, so its value has no meaning in this form. The refit is forced by the change of form.
  It also removes an offset I had already seen; that is a reason to distrust a good result on the seen flows.
- **The value 1 for the edge was chosen after the data were seen.** The script shows 0.8 and 1.25 beside it, to show sensitivity and never to pick.
- **Order:** this commit, fit, commit A, predict, commit predictions, open the data.
- **Seen flows** (channel 109, 150, pipe 181, 361): a check, third attempt.
- **Untouched by this work:** annuli with radius ratio 0.5 and 0.1 and a plane channel at half-gap Re_b 2450 and 3062 (Wang, Zhang & Zhao 2026), and a
  plane channel at Re_τ 100 (Kuroda, Kasagi & Hirata). Only set-up was read. Results 40 and 87 ran version 1 on the annuli; I have not
  opened them. The channel at 100 comes from the same laboratory as 109 and 150, so it is not an independent source.

**Result: failed; the form is finished** ([fit](../b1d/screens/low_re_refit_fit.txt), [predictions](../b1d/screens/low_re_refit_predict.txt),
[check](../b1d/screens/low_re_refit_check.txt); limits committed at a127f48, A at 4a55109, predictions at 5f71d1a, then the data opened).

A = 24.9 (from 25.2). The fit hardly moves, so the offset of section 9 stays: my guess that a refit would remove it was wrong.

| Line | Outcome |
|---|---|
| F1, F2 fitted flows | held (friction −0.5% and +0.1%) |
| H1 pipe 361, 550, 1000 not worse | **missed** at 361 (−2.5%) and 550 (−2.3%), held at 1000 |
| H2, H3 high Re_τ, boundary layer | held |
| C1 low-Re friction | held at channel 109 (−0.2%) and pipe 181 (−0.6%); **missed** at channel 150 (−2.03%, limit 2) and pipe 361 |
| C2 near-wall share | **missed** at channel 109 and pipe 181 |
| B1 annuli | four of six walls held; **missed** at both inner walls of radius ratio 0.1 |
| B2 plane channels | held |
| B3 mean of eight | **missed**: 7.2% against 5.0% for version 1 |

| Untouched flow | Version 1 | Form | Edge at 0.8 / 1.25 |
|---|---|---|---|
| annulus 0.5, Re_b 2450, inner / outer | +3.3 / +4.2% | −2.7 / +0.2% | +0.2 / +2.1; −7.8 / −2.7 |
| annulus 0.1, Re_b 2450, inner / outer | −5.5 / +3.3% | **−32.7** / +0.2% | −13.9 / +1.7; −33.1 / −1.9 |
| annulus 0.1, Re_b 3062, inner / outer | −5.8 / +3.2% | **−18.5** / +0.8% | −12.0 / +2.0; −36.4 / −0.9 |
| plane channel, Re_b 2450 | +5.7% | +1.0% | +3.3 / −2.7 |
| plane channel, Re_τ 100 | +8.7% | −1.3% | +3.6 / −12.2 |

- **Six of the eight untouched values are inside their limits and closer than version 1.** Both misses are the thin inner cylinder.
- **What broke there (my reading, not tested):** C6. On a thin cylinder the stress falls as r_w/r by geometry alone, close to the wall. The form
  reads that as loss of the driving stress, and the simulation does not. So "the stress at one height above the wall" is not the right
  measure of what feeds the layer.
- **The chosen edge value decides the answer.** Between 0.8 and 1.25 friction moves by about 12 points at channel 109 and 16 at Re_τ 100. A form that
  sensitive to a chosen number would need that number derived.

## 16. S-DAMP-5: which part of the length above y⁺ 30 is wrong (diagnosis, no form)

[Script](../b1d/screens/low_re_above30.py), [output](../b1d/screens/low_re_above30_output.txt). Version 1's length over the simulation's:

| y⁺ | 20 | 30 | 40 | 60 | 80 | 100 | 150 |
|---|---|---|---|---|---|---|---|
| pipe 361 | 1.05 | 0.90 | 0.83 | 0.82 | 0.88 | 0.93 | 0.99 |
| pipe 1000 | 1.04 | 0.91 | 0.85 | 0.84 | 0.88 | 0.92 | 1.00 |
| channel 1000 | 1.04 | 0.92 | 0.86 | 0.85 | 0.89 | 0.93 | 1.00 |
| channel 5200 | 1.04 | 0.93 | 0.87 | 0.86 | 0.90 | 0.94 | 0.99 |

- **The error stays at fixed y⁺** from Re_τ 361 to 5200: the length is about 15% short at y⁺ 40 to 80 and right from about 150. At fixed y/h it
  does not stay. So the error at y⁺ 40 to 80 belongs to the wall layer's shape, not to the outer length. *Corrected after the judge:* below Re_τ 1000 this
  leans on the fitted p and q, so the shape should be read at 1000 and above; and a faster damping alone does not repair the length, because
  the simulated length passes κy ([next page](v2_wall_layer_shape.md)).
- It gives +1.6 to +2.6% of U_b between y⁺ 30 and 100 in every flow, nearly all of the error above 30. The opposite error below 30
  cancels it at high Re_τ.
- **The outer length matters too** (*corrected*: this first said "smaller matter"). At Re_τ 1000 and above the error below y⁺ 30 cancels only 59 to 68% of the one at
  30 to 100; the rest comes from beyond y⁺ 100 (−0.75% of U_b at channel 1000, −0.58% at 5200). Between y/h 0.2 and 0.5 it gives −0.8 to +0.1% of U_b. From y/h 0.8 outwards the length is far too
  short (0.5 to 0.8 of the simulation's at 0.8, about 0.1 to 0.2 at 0.95), because it vanishes with the stress. That costs at most 0.3% of U_b but
  makes the centre velocity too high.
- At channel 109 and 150 and pipe 181, y⁺ 30 to 100 reaches into the core, so the two can't be separated there.

**For whoever takes this up:** a damping needs a shape that is right at constant stress first, and then a fall with Re_τ that is
nearly uniform over the layer up to Re_τ about 180 (above that nothing is established), is 1.35 to 1.7 times larger in a pipe than in a
channel at equal stress, does not appear at all in the boundary layer, and does not count a fall of stress due to geometry alone.

## 17. Count after S-DAMP-4

Forms: 4 (unchanged). S-DAMP-4 adds 15 for the form (2 fitted, 6 seen, 2 without data, 5 untouched cases), 22 for the two other edge values on 11 of them, and 7 for
version 1 on flows not solved before: 44. **Total 66.** One one-parameter fit, not counted as a scan. S-DAMP-5 has no candidate.

## 18. Points that crossed with section 15

- **Sink flow.** The coordinator asked for an off-row sink-flow line. The message reached me after the test had been run and lost, so the
  sink flow was not solved: the outcome could not change.
- **Nearest work:** Nickels 2004 (JFM 521, 217; through Zarei et al. 2026, arXiv:2603.23912) already takes the stress at an implicit edge,
  z_c τ(z_c)^½/ν = 12, for the inner scaling. This form differs by its edge at A and by putting that stress into the length as well. Then Cebeci 1970 (through NASA CR-1893): the stress at y⁺ 11.8, in the damping only. The driving-eddy form is rated N1, its implicit
  edge with the length below it at most N2.
- **Existence.** The edge needs d⁺τ̂^½ = A. In a channel or pipe the largest value is 0.385 Re_τ, so there is none below Re_τ 65.5 (A = 25.2) or 64.7 (24.9). The
  search's 110 is right for the exponent p + ½, not for this form. Below that the code takes the height of the largest value. That is
  continuous, but the rule does not follow from the argument there: "no eddy lives on its own" should mean laminar, and the form does
  not give it. The same holds for a sink flow at high K.
- **More than one edge** is possible when the stress changes along the way. The code takes the one nearest the wall, because the foot of an eddy
  reaches down from the first eddy that can live. For a stress that only rises from the wall there is exactly one.
