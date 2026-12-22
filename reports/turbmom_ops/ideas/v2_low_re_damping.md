# Near-wall damping at low Reynolds number (version 2)

Status: **derivation written, screen S-DAMP-1 not yet run.** Not judged. Author: a helper session. No benchmark row was solved
or compared for this page.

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

**Rivals.** (a) Stress taken at the sublayer edge (Cebeci type). (b) A stress-gradient term with a fitted constant. (c) The miss is in
the outer length, not in the damping: L2 and L3 show this.

## 6. SEEN before writing

- The two friction misses of section 1.
- `validation/turbmom_local_damping.log` (Result 16): friction errors on channel, open-channel and Couette cases that are now rows, for
  s = 0, ½, 1 with refitted constants. The low-Re channel error falls as s rises. The new form acts like a larger s where τ̂ < 1, so
  **the direction was known**. No number from it sets anything here. A free fit there gave s = 0.42, which speaks against a larger s
  over the whole Re range; that fit varied s with the length unchanged.
- The pipe at Re_b 5300: its Re_τ (about 181) is known from the literature. The model was not solved there before the lines.
- `RESTART.md` (pass counts). No run, score or diagnosis file was opened.
