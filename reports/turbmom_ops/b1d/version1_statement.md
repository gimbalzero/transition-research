# Version 1 of our rule on B1D: the form of `principle-c1` on each flow

**Status: judged.** Required by [SPEC.md](SPEC.md) section 9 before version 1 is scored.
[Gate report](../judge/b1d_version1_statement_gate.md): NOT TESTABLE as first written (`b427351f`), FROZEN WITH LIMITS once
its closing wordings are in verbatim. They are in (`0a4de96f`), and the [difference check](../judge/b1d_version1_statement_gate_rev1.md)
rules **FROZEN WITH LIMITS**. The curved-channel stress was then corrected before any scoring
([ruling](../judge/b1d_version1_statement_gate_rev2.md)). The page comes from
reading code, Result files, data READMEs and git history. No benchmark row was solved to choose a form.

## 0. Result

| | Rows | Which |
|---|---|---|
| Defined | 106 of 119 | F1, F2, F3, F4, F6, F7 and F8 |
| Cannot run | 13 | all of F5: fully rough 7, transitionally rough 6 |

Version 1 has a stated form on 106 rows and none on 13. It therefore cannot pass all 117.

It may not claim: blindness on any row; that "before" in section 3 means the data were unknown; a unique free-shear
solution; any response to rotation; "six numbers" as the whole ingredient count; that injection was a form declared in
advance.

## 1. The rule

Six fitted numbers, plus the choices the registry lists as 'chosen'.

The numbers ([`principle-c1.json`](../constants/calibration/principle-c1.json)): κ 0.401, A 25.2, p 0.639, q 0.352,
c 1.118, and s = ½, the damping exponent on τ̂. Among the chosen items (`constants/principle.json`, which lists them all): the 1% edge level, the
edge reference point, the ownership and mid-gap split, the carry of q to the round jet, and the start edge 3.0. The
semi-local damping form and Pr_t = 0.90 come on top. No option of any module is on.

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
| r/r_w, r/r_b | radius over that of the owning wall (r_w), or over r_b (below); 1 in plane flows |
| edge | Y = y_ref + c (y₁% − y_ref): y₁% is where \|U − U_stream\| has fallen to 1% of its maximum |

In parallel flows r_b = r_w. In the round jet r_b is the edge radius, and q = 0.352 must be passed.

No owning wall: the first argument of min is absent and D = 1. In a parallel wall flow H = d, so
l = D κ d (r/r_w)^q min(τ̂^p, 1). Walls: U = wall speed; ν_t = 0 there because l = 0. Symmetry plane or free surface:
dU/dy = 0, not a bound, owns nothing.

**Two walls.** The gap is split at the zero-stress point; a wall with no friction owns nothing (Result 32; Result 50,
"The length"). One-signed stress: mid-gap. 'Exactly zero' applies only where zero stress is an input. If no τ₁ meets the
row's inputs because ΔU jumps at τ₂ = 0, the row is 'unconverged'; a bracket that closes on the jump is not a solution.
Two roots are 'not unique'. (τ₁, τ₂: the two walls' stresses.) Result 50's remark that Couette-Poiseuille gives
l = Dκdτ̂^p is false for one-signed unequal stresses; its formula governs.

**Code.** `src/turbmom/sigma.py`: `CONST` :46, `H` :107, `length` :117, `edges` :193, `parallel` :526 (closure
"principle" :617), `march` :774 (geometry :806, closure :1003), `similarity` :1237 (closure :1318). This is the path the
constants registry names as the scored rule (`constants/principle.json`). `src/turbmom/principle.py` :31-84 is the same
rule for wall flows with two traps: `CONST` has **q = None** (pipe runs must pass q = 0.352), and `length` has no
min(τ̂^p, 1), so it differs from `sigma.length` wherever τ̂ > 1. Version 1 uses `sigma.length` (min(τ̂^p, 1),
unlimited τ̂ in the damping). `freeshear.symmetric` defaults to q = 0, a trap for the round jet.

## 2. Flow by flow

All wall flows: constant ν, fully developed, U' = dU/dy, G = −(1/ρ) dP/dx. "Driven by" is the row's input.

### 2.1 Forms

| Flow (rows) | Mean equations with the rule | Walls, centre, driven by | Status |
|---|---|---|---|
| channel (5) | (ν+ν_t)U' = τ_w (1 − y/h); τ̂ = 1 − y/h | U(0)=0, symmetry at h; Re_τ | defined |
| pipe (12) | (ν+ν_t)U' = τ_w (1 − y/R); r/r_w = 1 − y/R | U(0)=0, symmetry at axis; Re_b = 2 u_b R/ν (Superpipe Re_D) | defined |
| open channel (6) | as channel, h = depth | free-slip top; Re_b = u_b h/ν | defined |
| annulus (12) | (ν+ν_t)dU/dr = τ = −G r/2 + C/r; r_w = own wall radius | U(r_i)=U(r_o)=0; split at τ=0; R_b = u_b (r_o−r_i)/ν | defined |
| plane Couette (6) | (ν+ν_t)U' = τ_w; τ̂ = 1 | walls at ∓u_c; mid-gap split (or half domain); Re_c = h u_c/ν | defined |
| Couette-Poiseuille (18) | (ν+ν_t)U' = τ₁ − G y | walls and inputs below; split as section 1 | defined |
| rotating channel (12) | (ν+ν_t)U' = τ₁ − G y in the wall frame; Coriolis only in the y pressure balance | U=0 both walls; Re_b = u_b h/ν | defined: no Ω in the rule |
| rotating pipe (5) | the pipe's axial equation; swirl zero in the wall frame | as pipe; Re_b (N has no effect) | defined: no Ω in the rule |
| curved channel (10) | τ = a + b/r²; (ν+ν_t)(dU/dr − U/r) = τ; no (r/r_w)^q | U(r_i)=U(r_o)=0; split at τ=0; Re_b = u_b (r_o−r_i)/ν | defined |
| injection/suction (2) | V U' = G + d/dy[(ν+ν_t)U'], so τ = (ν+ν_t)U' = τ₁ + V U − G y | U=0 both walls, V uniform from wall 1; split at τ=0; Re_m, V/U_m | defined, never implemented |
| supersonic channel, pipe (7) | section 2.2 | isothermal wall; Re_b, M_b | defined |
| fully rough (7), transitional (6) | no roughness in the six numbers | | **cannot run** |
| plane jet, round jet, plane wake (3) | section 2.3 | symmetry, free edge | defined |
| mixing layer r = 0, 0.6 (2) | section 2.3 | two free edges | defined |
| sink flow (6) | section 2.4 | wall, free stream; K | defined |

- **Couette-Poiseuille.** KKH: U(0)=0, U(2h)=U_w. CPQS: walls at −U_w and +U_w, difference 2U_w. Cheng: walls at ±U_c,
  Re_c = U_c h/ν, Re_M as in R43, Re = √(Re_c²+Re_M²), bottom-wall stress set to zero. Corenflos: h is the full gap;
  speeds as defined in the data README.
  - KKH inputs: U_w h/ν and −(dP/dx)h/(ρU_w²), 2h the gap. CPQS: Re = U_w h/ν and P = −(dP/dx)h/(ρU_w²), 2h the gap;
    the friction wall is at −U_w.
  - Cheng, in R43's frame (stressed wall at rest, y measured from it): Re_c = Re_τ ΔU⁺/2 and
    Re_M = −Re_c + ½∫U⁺dy⁺ over the gap.
  - Corenflos (README): lower wall moving at U_w, upper at rest; U/U_q with U_q the bulk velocity; Re_q = U_q h/ν,
    Re_w = U_w h/ν; G is solved for. Re_τ = u_τ (h/2)/ν.
- **Injection.** τ is the momentum-balance stress (R50; `sigma.py`:817-819). First application to this flow. Each wall's
  own τ_w sets its u_τ, τ̂ and d⁺. No blowing correction to D exists in the rule. The blown wall has τ̂ > 1 if
  Vτ₁/ν > G. Stated from the equations alone: where τ = 0, U' = 0, so τ' = −G < 0 and the split is unique. Re_m and
  V/U_m are as the row inputs name them; their definitions were not checked (that data directory stays closed).
- **Rough walls.** A flow is defined if the rule, the exact mean equations and the row's wall conditions close with
  nothing missing. Rotation does. A rough wall does not: neither the origin of d nor the wall condition is given. The
  forms on record are options with added fitted constants (d0 in Result 39, fitted on a B1D row; c_v in Result 49), and
  SPEC section 9 bars added options. Result 39's "Smooth principle" column is a comparison, not a rough-wall form.
- **Rotation.** The rule applied unchanged (Result 28, "Model, frozen", factor off; Result 20, no curvature term). The
  Ri factor and `rotcurv.py` (Result 38) add constants and are off.
- **Curved channel.** The stress is exact from d(r²τ)/dr = r ∂p/∂θ, with ∂p/∂θ constant across the gap (a = ½ ∂p/∂θ).
  Corrected after the freeze and before any scoring: the page first printed τ = a r + b/r², copied from Result 17's script,
  which is not the balance of this flow. The rule is unchanged. No (r/r_w)^q: Result 17 declares none, and q is a transverse-curvature factor (Result 25).
  `sigma.parallel` would apply it and also has the wrong strain, so it is not used for this flow.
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

**Starts, jets and wake.** First iterate ξ_e = 3, N = 0.3 κ H(3+ξ, 3−ξ); then ξ_e ← ½ξ_e + ½cξ₀₁. The solution is
R50's upper branch. The second start is ten times N and cannot detect other branches; R50 amendment 3 records them, and
this is printed with every score.

**Starts, mixing layer.** First iterate U* = ½[1 + tanh(η/(0.08L))], L = 1.5(1−r)/(1+r) (R18); second start: ten times
its ν_t. Uniqueness is not known. (Here L is Result 18's length scale, not l/y½.)

**Mixing rows, numerics.** Both rows are 'not run' until two codes agree within 0.1%. R18's 0.066 is from n = 1201 only,
and R60 found a sibling solver 10–20% high at that grid. (That is a candidate cause of the recorded 0.066 against
0.058 at r = 0.6, not a proof. At r = 0, SPEC section 9 records "not converged".)

**Code.** Jets, wake: `sigma.similarity` with closure "principle" (:1237) and `freeshear.symmetric` :67 (same
equations; pass q). Mixing: `freeshear.mixing_layer` :85 solves the similarity layer above (with a 10⁻⁶ numerical floor
on ν_t); the old scorecard instead marched it with `sigma.march`, same edge definition.

### 2.4 Sink flow

U_e = U₀/(1 − K U₀ x/ν). With η = y U_e/ν, f = u/U_e, the thin-layer equations reduce exactly to

    ((1+n) f')' = −K (1 − f²),   f(0) = 0,  f(∞) = 1,   n = ν_t/ν = L² |f'|,  L = l U_e/ν
    τ̂(η) = |(1+n) f'| / f'(0) = |f'(0) − K ∫₀^η (1 − f²) dη| / f'(0)
    d⁺ = η f'(0)^½
    L = D κ η min(τ̂^p, 1 − η/η_e) for η < η_e, else 0;   η_e = c η₉₉,  f(η₉₉) = 0.99
    Re_θ = ∫ f (1−f) dη,   H = ∫ (1−f) dη / Re_θ

Version 1 uses this momentum-balance stress (Result 86, "momentum-balance flux / tau_w"); (τ_w + y dP/dx) belongs to
the "region" closures (Results 56, 59). This is the wall-layer form of the scored path (`sigma.py` :806-850) written in
similarity variables. **No similarity solver exists**; Result 86 marched it. No free-stream turbulence values arise.
SPEC's two starts set only the first iterate.

## 3. Where each form comes from

Mid-gap (`2da6de7c`, 12-08 16:54, eight minutes before the KKH, CPQS and Corenflos files) precedes R50 (12-09).
"Before" means the form was committed before the row's data entered the repository. That is a record of order, not
blindness: many of these sets were public, and SPEC section 9 says the rows are not blind.

| Flow | Form declared (commit, Result) | Row data entered | Order |
|---|---|---|---|
| channel, pipe, Couette | `a0da5baa` (12-08), R02-R16 | `77eadcdd` | **after**: calibration data |
| open channel | `a0da5baa` | `2a1edece` | **after** |
| Superpipe λ (6 pipe rows) | `a0da5baa` | `ebcca70c` | before |
| annulus | `9a4c0558`, R25: (r/r_w)^q, chosen on Zhao's annuli after two variants failed | `4fee5852` (Orlandi) | before these rows, by two minutes (07:09, 07:11) |
| KKH, Corenflos, Cheng | split `0bca3219`, `87fd8e2d` (R32) | `633fdde2`, `b072196f` | before |
| CPQS | CPQS: `87fd8e2d`, with the data and outcome. Mid-gap: `2da6de7c`, then R50. | `87fd8e2d` | **with the data and outcome** |
| rotating channel | `a0da5baa`, R28 | `7ef92e11` | before |
| rotating pipe | `a0da5baa`, R20 | `df94e511` | before |
| curved channel | `0bca3219`, R17 (split, strain and no q first fixed there; its stress formula was wrong and is corrected here) | same commit | **with the data and outcome** |
| supersonic | `c877685a`, R22 (semi-local damping) | same commit | **with the data and outcome** |
| injection/suction | R50's definition of τ; `sigma.py`:817-819 | `633fdde2` (not read) | never run |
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
| curved channel | 10 | (b): `0bca3219` committed form, data and outcome together |
| supersonic | 7 | (b): `c877685a` committed form, data and outcome together |
| CPQS | 5 | (b): its Table 1 entered at `87fd8e2d` with R32's outcome; same simulation set |
| **All** | **50** | Not calibration: 54. |

28 of these are on the committed record (the first four lines); the record never assessed the other three groups.

Not calibration (54): Superpipe 6, annulus 12, Couette-Poiseuille 13, rotating channel 12, rotating pipe 5, sink flow 6.
The 3 KKH fixed-wall rows are the record's never-seen rows. Injection/suction 2 are untouched by our code; F5 (13)
cannot run. "Not calibration" does not mean never seen: our code has touched all of these except injection/suction.

## 5. Rulings (gate report)

| Q | Point | Ruling for version 1 |
|---|---|---|
| 1 | injection/suction stress | τ is the momentum-balance stress (R50; `sigma.py`:817-819). First application to this flow. |
| 2 | sink flow τ̂ | version 1 uses the momentum-balance stress |
| 3 | free-shear start | the wide edge is part of version 1: ξ_e = 3 exactly; mixing layer: R18's tanh start (section 2.3) |
| 4 | τ̂ > 1 | version 1 uses `sigma.length`: min(τ̂^p, 1), unlimited τ̂ in the damping |
| 5 | curved channel | version 1 uses no (r/r_w)^q |
| 6 | mixing numerics | the form is defined; "not run" until two codes agree within 0.1% |
| 7 | one-signed Couette-Poiseuille | declared mid-gap; the jump stays, with the no-solution clause (section 1) |
| 8 | rotation against roughness | line upheld; reason as in section 2.1 |
| 9 | calibration, clause (b) | curved channel 10, supersonic 7 and CPQS 5 are calibration |

## 6. Assumed, not checked, and seen

- **Assumed:** SPEC's row settings are flow inputs, not part of the version; a form may be "defined" with no ready
  solver.
- **Not checked:** that any code reproduces these equations on a benchmark case; discretisation and convergence; the
  solvers SPEC section 8 requires. Not checked by the judge either: whether a CPQS or Corenflos row falls in the
  no-solution band; uniqueness for the sink flow and the mixing layer. The band comes from the judge's paper arithmetic
  on the rule (a jump of about 1.37 u_τ in ΔU); whether the register counts that as a screen is the coordinator's call.
- **Result 17's printed numbers** use the wrong stress and are pending a re-run. On one off-row case the author finds that the
  two forms differ by about 1% (convex) and 0.5% (concave) in C_f.
- **Seen while writing** (screen-relevant, none used to choose a form): Result files that state this rule's errors
  against targets on most flows. Also, while listing the input fields of `rows.json`, its first injection/suction row was
  printed, including that row's target C_f and wall-stress ratio. No solve or comparison was made on that flow, and
  `data/channel_injection_suction` was not opened.
