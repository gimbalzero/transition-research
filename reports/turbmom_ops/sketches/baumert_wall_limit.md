# Sketch: the π-only closure with the exact near-wall limit imposed (one more derived coefficient)

SKETCH LANE. Time-boxed (about 45 minutes). Every number is SCREEN-GRADE: never on the scoreboard, in the README, in a
result, or cited as evidence. Coordinator session, 2026-12-16. This note is committed before anything is run. No
held-out data. Follows `baumert_closure.md` (backlog fact 58: slope right, intercept B = 2.6, the viscous extension
broke). A prior-art BEFORE pass on parameter-free wall offsets is running at the same time; this sketch is a cheap
assumption test and claims nothing.

## The condition (exact, from the governing equations)

No-slip and continuity give u', w' ~ y and v' ~ y² at a smooth wall, so k = a y² + ... and the exact budget of k at
the wall reduces to ν k'' = ε, i.e.

    ε → 2 ν k / y²        (y → 0).

Any rule that carries k and a dissipation scale must reproduce this. In the two-field form (ε = β* k ω) with a
coefficient σ_ν on the molecular viscosity in the ω diffusion (σ_ν = 1 in `baumert_closure.md`, a choice):

    k:  ν k'' = β* k ω          ω:  σ_ν ν ω'' = β ω²
    ω = C ν / y²  ⇒  6 σ_ν C = β C²  ⇒  C = 6 σ_ν / β;     k ~ y^m  ⇒  m(m − 1) = β* C = 6 σ_ν β*/β.

The exact limit needs m = 2, hence

    σ_ν = β / (3 β*)  = 1/3   for β = β* = 1/π²,      wall asymptote ω → 2 ν / (β* y²) = 2 π² ν / y².

(With σ_ν = 1 the earlier sketch had k ~ y³ and ε three times the exact wall value.)

## The rule

As `baumert_closure.md` (α = 1/2, β = β* = 1/π², σ = σ* = 1, no cross-diffusion, no limiter; molecular viscosity
with coefficient 1 in the stress and in the k diffusion, which the exact k budget requires), except: the ω equation's
diffusivity is ν/3 + ν_t, and the wall value is ω = 6 σ_ν ν/(β y²) = 2π² ν/y².

| Number | Value | Label |
|---|---|---|
| α, β = β*, σ = σ* | 1/2, 1/π², 1 | derived by the source from its postulates (flag as in `baumert_closure.md`) |
| σ_ν | 1/3 | derived here: condition above, written before the value was used in any run |
| that ν enters the ω equation only as a constant multiple of its diffusivity (no viscous source term, no function of k/(νω)) | – | chosen |
| fitted, measured | none | |

## Written prediction (before the run)

The wall value of ω falls by 3, so the dissipation of k next to the wall falls and k/ω rises there: more turbulent
transport inside the sublayer. I expect the intercept to move DOWN from 2.6, away from the measured value (about
5.0 to 5.3), and the rule to fail.

## The one decisive test and its outcome rule

Channel, Re_τ 5200, the ladder's two wall-normal grids (n 600 with first y⁺ 0.05; n 1200 with 0.025). Reading as
defined in `baumert_closure.md`: B = mean of U⁺ − ln(y⁺)/κ, κ = 1/√(2π), over 100 ≤ y⁺ ≤ 0.1 Re_τ; the two grids must
agree within 2%. Also printed: the exponent of k at the wall (must be 2; that is the check that the condition is
realised) and ε y²/(2νk) at the fifth node (must be 1).

- B inside 4.5 to 5.7 on both grids: the full ladder step 2 is run next, from a separate committed line in this note.
- B outside: closed, negative. No further value of σ_ν and no other viscous variant is tried in this sketch.

## How it is run

`komega.solve` gets one optional key in its constants dictionary, `sn` (absent = 1.0 = unchanged), multiplying the
molecular viscosity in the ω diffusion and the wall value of ω. Default bit-identity is shown in the log (SHA-256 of
U for channel Re_τ 550, model 2006, before and after the edit). Script: `validation/turbmom_sketch_baumert_wall.py`
(committed with its log after the run).
