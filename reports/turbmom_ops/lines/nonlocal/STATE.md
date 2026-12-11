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
