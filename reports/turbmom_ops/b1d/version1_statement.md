# Version 1 of our rule on B1D: the form of `principle-c1` on each flow

**Status: statement for the judge, not yet judged.** Required by [SPEC.md](SPEC.md) section 9 before version 1 is scored.
It comes from reading code, Result files and git history. No benchmark row was solved and no data set was read to choose
a form.

## 0. Result

| | Rows | Which |
|---|---|---|
| Defined | 106 of 119 | F1, F2, F3, F4, F6, F7 and F8 |
| Cannot run | 13 | all of F5: fully rough 7, transitionally rough 6 |

Of the 117 rows outside the final check: 104 defined, 13 cannot run. **As it stands, version 1 cannot pass all 117.**
Weakest "defined" calls, for the judge: injection/suction (Q1), sink flow (Q2), free-shear start (Q3).

## 1. The rule

Six numbers ([`principle-c1.json`](../constants/calibration/principle-c1.json)): κ 0.401, A 25.2, p 0.639, q 0.352,
c 1.118, and s = ½, the damping exponent on τ̂. No option of any module is on.

    ν_t = l² |S|
    l   = D κ min( d τ̂^p (r/r_w)^q ,  H(b−, b+) (r/r_b)^q )
    D   = 1 − exp(−d⁺ τ̂^s / A)          H(a,b) = ab/(a+b),  H(a,∞) = a

| Symbol | Meaning |
|---|---|
| S | mean strain rate across the layer (dU/dy; dU/dr; curved channel dU/dr − U/r) |
| owning wall | the wall whose stress the point carries; in free shear there is none |
| d, d⁺ | distance to the owning wall; d⁺ = d u_τ/ν with that wall's u_τ |
| τ, τ̂ | total (viscous + turbulent) shear stress; τ̂ = \|τ\|/τ_w of the owning wall |
| b−, b+ | distances to the bounds below and above: the owning wall and the turbulent edges, nothing else |
| r/r_w, r/r_b | radius over that of the owning wall, or of the outer bound; 1 in plane flows |
| edge | Y = y_ref + c (y₁% − y_ref): y₁% is where \|U − U_stream\| has fallen to 1% of its maximum |

No owning wall: the first argument of min is absent and D = 1. In a parallel wall flow H = d, so
l = D κ d (r/r_w)^q min(τ̂^p, 1). Walls: U = wall speed; ν_t = 0 there because l = 0. Symmetry plane or free surface:
dU/dy = 0, not a bound, owns nothing.

**Two walls (declared reading).** The gap is split at the zero-stress point; if the stress keeps one sign, at mid-gap; a
wall with exactly zero stress owns nothing (Result 32; Result 50, "The length").

**Code.** `src/turbmom/sigma.py`: `CONST` :46, `H` :107, `length` :117, `edges` :193, `parallel` :526 (closure
"principle" :617), `march` :774 (geometry :806, closure :1003), `similarity` :1237 (closure :1318). This is the path the
constants registry names as the scored rule (`constants/principle.json`). `src/turbmom/principle.py` :31-84 is the same
rule for wall flows with two traps: `CONST` has **q = None** (pipe runs must pass q = 0.352), and `length` has no
min(τ̂^p, 1), so it differs from `sigma.length` wherever τ̂ > 1 (Q4).

## 2. Flow by flow

All wall flows: constant ν, fully developed, U' = dU/dy, G = −(1/ρ) dP/dx. "Driven by" is the row's input.

### 2.1 Forms

| Flow (rows) | Mean equations with the rule | Walls, centre, driven by | Status |
|---|---|---|---|
| channel (5) | (ν+ν_t)U' = τ_w (1 − y/h); τ̂ = 1 − y/h | U(0)=0, symmetry at h; Re_τ or flow rate | defined |
| pipe (12) | (ν+ν_t)U' = τ_w (1 − y/R); r/r_w = 1 − y/R | U(0)=0, symmetry at axis; Re_b | defined |
| open channel (6) | as channel, h = depth | free-slip top; Re_b | defined |
| annulus (12) | (ν+ν_t)dU/dr = τ = −G r/2 + C/r; r_w = own wall radius | U(r_i)=U(r_o)=0; split at τ=0; R_b | defined |
| plane Couette (6) | (ν+ν_t)U' = τ_w; τ̂ = 1 | mid-gap split (or half domain); Re_c | defined |
| Couette-Poiseuille (18) | (ν+ν_t)U' = τ₁ − G y | U(0)=0, U(2h)=U_w; split as section 1; inputs below | defined |
| rotating channel (12) | (ν+ν_t)U' = τ₁ − G y in the wall frame; Coriolis only in the y pressure balance | U=0 both walls; Re_b | defined: no Ω in the rule |
| rotating pipe (5) | the pipe's axial equation; swirl zero in the wall frame | as pipe; Re_b (N has no effect) | defined: no Ω in the rule |
| curved channel (10) | τ = a r + b/r²; (ν+ν_t)(dU/dr − U/r) = τ; no (r/r_w)^q | U(r_i)=U(r_o)=0; split at τ=0; Re_b | defined (Q5) |
| injection/suction (2) | V U' = G + d/dy[(ν+ν_t)U'], so τ = (ν+ν_t)U' = τ₁ + V U − G y | U=0 both walls, V uniform from wall 1; split at τ=0; Re_m, V/U_m | defined, never implemented (Q1) |
| supersonic channel, pipe (7) | section 2.2 | isothermal wall; Re_b, M_b | defined |
| fully rough (7), transitional (6) | no roughness in the six numbers | | **cannot run** |
| plane jet, round jet, plane wake (3) | section 2.3 | symmetry, free edge | defined (Q3) |
| mixing layer r = 0, 0.6 (2) | section 2.3 | two free edges | defined (Q3, Q6) |
| sink flow (6) | section 2.4 | wall, free stream; K | defined (Q2) |

- **Couette-Poiseuille inputs.** KKH: U_w h/ν and the pressure gradient. CPQS: U_w h/ν and P. Corenflos: flow-rate and
  wall-speed Reynolds numbers (G is solved for). Cheng: Re, bottom wall frictionless (it owns nothing).
- **Injection.** Each wall's own τ_w sets its u_τ, τ̂ and d⁺. No blowing correction to D exists in the rule. The blown
  wall has τ̂ > 1 by construction, so Q4 matters here. Stated from the equations alone.
- **Rough walls.** The only forms on record are `principle.length(roughness=...)` with d0 = 0.0396 k_s (Result 39,
  rule 2) and, for transition, c_v = 0.26 as well (Result 49). Both are added fitted constants and added options, which
  version 1 excludes. A smooth-wall solve ignores the row's input k_s and is not a form for a rough wall. Note also that
  d0 was fitted on Nikuradse r/k = 60, which is a B1D row.
- **Rotation.** A form exists because the rule's equations close without Ω: it is the rule applied unchanged (Result 28,
  "Model, frozen", factor off). The Ri factor (Results 17, 20) and `rotcurv.py` (Result 38) add constants and are off.
- **Reported rows, not scored.** Round wake and mixing r = 0.9: same forms as 2.3. Homogeneous shear, strain and
  rotation, and isotropic decay: no wall and no edge, so l is unbounded: **cannot run**.

### 2.2 Supersonic channel and pipe (Result 22)

Wall units (ρ_w, μ_w, u_τ); η = y/h or y/R; hats are ratios to wall values.

    (μ̂ + μ̂_t) dU⁺/dy⁺ = 1 − η                      μ̂_t = ρ̂ l⁺² |dU⁺/dy⁺|,  ρ̂ = 1/T̂
    l⁺ = κ y⁺ (1 − exp(−y* (1−η)^½ / A)) (1−η)^p (r/R)^q ,   y* = y⁺ ρ̂^½ / μ̂
    energy: (1/r^m) d/dr[ r^m (k_eff dT/dr + μ_eff U dU/dr) ] = −f U,   k_eff from μ/Pr + μ_t/Pr_t

m = 0 channel, 1 pipe; f = uniform force per volume. U(wall) = 0, T̂(wall) = 1, symmetry at centre. The row settings
(SPEC section 4) are γ = 1.4, Sutherland S/T_w = 0.41, Pr 0.72 (channel) or 0.71 (pipe), Pr_t = 0.90. Code:
`compressible.py` `_length` :33, `momentum` :53, `solve_full` :101. It has a power-law viscosity; Sutherland is a flow
property to be coded, not a rule change. The options `Bp` and `BM` are off.

### 2.3 Free shear (Results 18 and 50)

No wall, no damping, no stress factor, no molecular viscosity, no transported quantity.

**Jets and wake.** ξ = y/y½, f = velocity excess or deficit over its axis value, N = ν_t/(U_s y½) = L² |f'|, L = l/y½:

    N f' = −S w,   f(0) = 1,   f(1) = ½ (this fixes S)
    plane jet w = ½ f ∫₀^ξ f dξ     round jet w = (f/ξ) ∫₀^ξ f ξ dξ     plane wake w = ξ f
    L = κ (ξ_e² − ξ²)/(2 ξ_e) for |ξ| < ξ_e, else 0; round jet times (ξ/ξ_e)^q
    ξ_e = c ξ₀₁,   f(ξ₀₁) = 0.01

**Mixing layer.** η = y/x, f = U/ΔU, F = ∫f, F(0) = 0:

    (n f')' = −F f',   n = L² |f'|,   f(+∞) = 1/(1−r),   f(−∞) = r/(1−r)
    L = κ H(η − η_lo, η_hi − η) between the edges, else 0
    η_lo = η_m + c (η₁ − η_m),  η_hi = η_m + c (η₉₉ − η_m):  U* = ½ at η_m, 0.01 at η₁, 0.99 at η₉₉
    S = (1+r)/(2(1−r)) (η at U*=0.9 − η at U*=0.1)

| Item | What our rule supplies |
|---|---|
| Edge value | U is the stream value; l = 0 and ν_t = 0 outside the edges |
| Ambient sequence (SPEC step 3) | there is no k, ω or ν̃, so every level is identical |
| Domain | any domain containing both edges; doubling it cannot move S |
| Laminar test | SPEC's, max ν_t/(U_s L) < 10⁻⁴ |
| Start | wide edge ξ_e = 3 (Result 50 amendment 3; `similarity(xe0=3.0)`); mixing: a smooth step (Q3) |

**Code.** Jets, wake: `sigma.similarity` with closure "principle" (:1237) and `freeshear.symmetric` :67 (same
equations). Mixing: `freeshear.mixing_layer` :85 solves exactly the similarity layer above (with a 10⁻⁶ numerical floor
on ν_t); the old scorecard instead marched it with `sigma.march`, same edge definition (Q6).

### 2.4 Sink flow

U_e = U₀/(1 − K U₀ x/ν). With η = y U_e/ν, f = u/U_e, the thin-layer equations reduce exactly to

    ((1+n) f')' = −K (1 − f²),   f(0) = 0,  f(∞) = 1,   n = ν_t/ν = L² |f'|,  L = l U_e/ν
    τ̂(η) = |(1+n) f'| / f'(0) = |f'(0) − K ∫₀^η (1 − f²) dη| / f'(0)
    d⁺ = η f'(0)^½
    L = D κ η min(τ̂^p, 1 − η/η_e) for η < η_e, else 0;   η_e = c η₉₉,  f(η₉₉) = 0.99
    Re_θ = ∫ f (1−f) dη,   H = ∫ (1−f) dη / Re_θ

This is the wall-layer form of the scored path (stress from the momentum balance, `sigma.py` :806-850) written in
similarity variables. **No similarity solver exists**; Result 86 marched it. No free-stream turbulence values arise.
SPEC's two starts set only the first iterate.

## 3. Where each form comes from

"Before" means the form was committed before the row's data entered the repository. That is a record of order, not
blindness: many of these sets were public, and SPEC section 9 says the rows are not blind.

| Flow | Form declared (commit, Result) | Row data entered | Order |
|---|---|---|---|
| channel, pipe, Couette | `a0da5baa` (12-08), R02-R16 | `77eadcdd` | **after**: calibration data |
| open channel | `a0da5baa` | `2a1edece` | **after** |
| Superpipe λ (6 pipe rows) | `a0da5baa` | `ebcca70c` | before |
| annulus | `9a4c0558`, R25: (r/r_w)^q, chosen on Zhao's annuli after two variants failed | `4fee5852` (Orlandi) | before these rows |
| Couette-Poiseuille split | `0bca3219`, `87fd8e2d` (R32); mid-gap R35, R50 | `633fdde2`, `b072196f` | before |
| rotating channel | `a0da5baa`, R28 | `7ef92e11` | before |
| rotating pipe | `a0da5baa`, R20 | `df94e511` | before |
| curved channel | `0bca3219`, R17 (split and momentum form first fixed there) | same commit | **with the data and outcome** |
| supersonic | `c877685a`, R22 (semi-local damping) | same commit | **with the data and outcome** |
| injection/suction | the rule's general definition of τ (`principle.py` docstring) | `633fdde2` (not read) | never run |
| sink flow | balance-stress wall layer, R14-R18, R50; first run R86 | `b67d111b` (12-10) | before |
| free shear | edges `ee9d060b` R18; q on the round jet and the branch R50 `6d424961` | values seen at `ee9d060b` | **with outcomes in view** (record A5) |

## 4. Calibration rows for `principle-c1`

Standard: [`principle-c1.md`](../constants/calibration/principle-c1.md), clauses (a) a constant was fitted on the data
set, (b) the governing choice was first fixed in a commit that showed the outcome.

| Rows | Count | Basis |
|---|---|---|
| channel | 5 | (a) κ, A, p, s |
| pipe U_b | 6 | (a) q |
| open channel, plane Couette | 12 | (b), record A2 |
| F7 free shear | 5 | (b), record A5; SPEC section 9 says the same |
| **On the committed record** | **28** | |
| curved channel | 10 | (b) as read here: `0bca3219` committed the two-wall split with its log |
| supersonic | 7 | (b) as read here: `c877685a` committed the semi-local form with its log |
| **With these two** | **45** | proposed; the record never assessed these flows (they were not v6 rows) |

Not calibration: Superpipe 6, annulus 12, Couette-Poiseuille 18 (the 3 KKH fixed-wall rows are the record's never-seen
rows; the KKH moving-wall rows share the data set and no choice was made on them), rotating channel 12, rotating pipe 5,
sink flow 6, injection/suction 2. F5 cannot run. "Not calibration" does not mean never seen: our code has touched all of
these except injection/suction.

## 5. Open questions for the judge

1. **Injection/suction.** No Result or code has applied the rule with wall-normal flow. Reading A (recommended): τ is the
   exact total shear stress of the solved flow, τ₁ + V U − G y, as the rule's definition says for parallel flows and as
   every marched wall layer does. Reading B: the stress of the laminar flow with the same G and V ("forcing-set", Result
   19, used where the balance is not known in advance). Reading C: neither was ever declared for this case, so "cannot
   run". Note that A makes τ depend on the solution (compare Result 14).
2. **Sink flow τ̂.** The same choice. Recommended: the momentum-balance stress above, the form the registered path uses in
   boundary layers. The other reading is τ̂ = (τ_w + y dP/dx)/τ_w capped at 1 (Results 56, 60; other rules' code).
3. **Free-shear start and uniqueness.** Result 50 records several self-consistent solutions, depending on the starting
   edge, and takes the wide-edge branch (registered as "chosen"). SPEC's second start multiplies ν_t by ten, which in
   similarity variables only rescales S, so for this rule it need not reach another branch. Must a narrow-edge start be
   the second start (likely "not unique"), or is the wide edge part of version 1 (recommended)? Is SPEC's starting
   profile, whose 1% point gives ξ_e = 2.88, an acceptable way to say "wide"?
4. **τ̂ > 1** (blown wall; a two-wall flow with one-signed, unequal stresses). `sigma.length` limits min(τ̂^p, 1);
   `principle.length` does not. Recommended: `sigma.length`, the formula of Result 50 and the registered path. The damping
   uses the unlimited τ̂ in both.
5. **Curved channel.** Recommended: no (r/r_w)^q (Result 17, the form declared for this flow; q is a transverse-curvature
   factor). `sigma.parallel` given a radius would apply it, so it must not be used for this flow as it stands.
6. **Mixing layer numerics.** On record at r = 0.6, the similarity code gave 0.066 and the march 0.058 (Result 50,
   amendment 4), although both use the same edges. The cause is not known. It must be found before this row is scored.
7. **One-signed Couette-Poiseuille.** Mid-gap (declared, R50) is discontinuous: an infinitesimal change of sign of one
   wall's stress moves the split from mid-gap to next to that wall. The curved-channel script gives the whole gap to the
   larger stress instead. Recommended: the declared mid-gap. Is the jump acceptable in version 1?
8. **Rotation and roughness.** Is "defined, ignores Ω" against "cannot run, ignores k_s" the right line? It rests on
   whether the input enters the rule's mean equations (rotation does; a roughness height does not).
9. **Calibration under clause (b)** for curved channel and supersonic rows (section 4).

## 6. Assumed, not checked, and seen

- **Assumed:** SPEC's row settings are flow inputs, not part of the version; a form may be "defined" with no ready
  solver.
- **Not checked:** that any code reproduces these equations on a benchmark case; discretisation and convergence; the
  solvers SPEC section 8 requires. Missing or incomplete: curved channel (script only,
  `validation/turbmom_curved_channel.py` :27), sink similarity, injection, Sutherland law.
- **Seen while writing** (screen-relevant, none used to choose a form): Result files that state this rule's errors
  against targets on most flows. Also, while listing the input fields of `rows.json`, its first injection/suction row was
  printed, including that row's target C_f and wall-stress ratio. No solve or comparison was made on that flow, and
  `data/channel_injection_suction` was not opened.
