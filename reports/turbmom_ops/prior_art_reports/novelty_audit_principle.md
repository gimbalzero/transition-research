# Novelty audit of the Principle: what is ours and what is published

Novelty-audit session, 2026-12-16, audited against main `dc3e548`. This audit is not a verdict on correctness. For each
component it states whether it is published, gives the direct citation, the depth at which the source was read, and a
rating on the fixed N0–N4 scale in [novelty.md](../novelty.md).

Read depth is recorded as follows:
- **FULL**: the whole paper was read.
- **SECTION**: the relevant section was read in the primary source; equations taken from page images are marked as such.
- **ABSTRACT** or **SNIPPET**: only the abstract or a search snippet was seen.
- **SECONDARY**: the source was seen only through another source, which is named. A secondary citation is never counted
  as verified.

Literature work was split into three parallel searches: (W) wall stress factor and damping; (E) edges as surfaces;
(C) curvature and one constant set. I verified the two verdict-moving quotes myself from the downloaded primaries:
Lenderink & Holtslag 2004 eqs. (6)–(8), and Julien, Kays & Moffat 1969 eq. (V-5). The downloads are in
`data/sources/novelty_audit/{w,e,c}/`, which is gitignored.

## 0. What the code implements (this differs from the one-line statement)

The rule as stated is l = κ·d₁d₂/(d₁+d₂)·τ^p·(r/R)^q·(1−e^(−y⁺√τ/A)): one product. The scored code path is different.
It runs `scorecard.MODELS["principle"]` = `sigma.py`, closure `"principle"`, with ν_t = l²|∂U/∂y|. The length is a
**minimum of two branches**, `sigma.length` (`src/turbmom/sigma.py:116-132`):

    l = κ · D · min( d_w · τ̂^p · (r/r_w)^q ,  H(b₋, b₊) · (r/r_b)^q ),    H(a,b) = ab/(a+b)
    D = 1 − exp(−d_w⁺ √τ̂ / A)   (D = 1 where no wall owns the point)
    κ 0.401, A 25.2, p 0.639, q 0.352, c 1.118   (principle.CONST; sigma.CONST)

What each scored flow family gets:

| Flow family (scored rows) | Wall branch | Edge branch H(b₋,b₊) | Source in code |
|---|---|---|---|
| Channel, pipe, open channel, Couette (`par:*`), Couette–Poiseuille (`kkh:*`) | κ D y τ̂^p (r/R)^q. τ̂ is the exact forcing-set balance: 1−η in a channel and open channel, 1 in Couette, with r/R = 1−η applied to the pipe through q. Two-wall flows are split at the zero-stress node. | None. `length(dw, th, dwp, dw, INF, ...)` gives H = d_w, so the branch is inactive when τ̂ ≤ 1. **The two-wall harmonic distance is never used.** | `sigma.parallel` (`sigma.py:454-494`), `scorecard._job` |
| ZPG and APG boundary layers, wall jet | κ D y τ̂^p, where τ̂ is the momentum-balance total stress of the marched profile, τ_w + ∫(u u_x + v u_y − U_e U_e′) dy, over τ_w | H(y, Y−y) = y(1−y/Y), with Y = y₀ + 1.118·(1 % velocity-defect height) = 1.118 δ₉₉; l = 0 beyond Y | `sigma.march` `geometry()` (`sigma.py:730-756`), `sigma.edges` |
| Plane jet, plane wake | None (τ̂ = 1, D = 1) | H(Y+ξ, Y−ξ) = (Y²−ξ²)/(2Y). The opposite edge, mirrored across the centreline, is the second surface. Y = 1.118 × the 1 % point measured from the axis. | `sigma.similarity` (`sigma.py:1225-1230`) |
| Round jet | None | Same, times (ξ/Y)^q, so l = 0 on the axis | same |
| Mixing layer | None | H(y−Y_lo, Y_hi−y), with Y = y₅₀ + 1.118 (y₁% − y₅₀) on each side | `sigma.edges`, `sigma.march` |

Consequences for the audit:
- **(i)** In channels the Principle is κ D y (1−η)^p. It is not the parabolic κy(1−y/2h) of Sun 2023. That precedent
  bears on the harmonic form itself, not on the channel row.
- **(ii)** τ̂^p, damping and the wall-curvature factor act only on the wall branch. Free shear uses the edge branch alone.
- **(iii)** "τ from the laminar forcing" holds in the scored rows only in the trivial sense that the exact parallel-flow
  balance is forcing-set. In boundary layers the code uses the momentum-balance stress of the turbulent mean profile.
  The laminar-flow stress field (`duct.py`, `tau_mode="laminar"`, Result 19) is on no scored row.
- **(iv)** R115's `apg_clip` (`scorecard._apg_inflow`, off unless named) clips the LES inflow velocity to U_e. It is a
  numerics and scoring option, not part of the law, and it is not rated.

## (a) Component table

| # | Component (as implemented) | Ours or published | Nearest prior work: exact citation and equation | Read depth | Rating | Confidence |
|---|---|---|---|---|---|---|
| 1 | **Harmonic two-surface distance** H(a,b) = ab/(a+b) as the algebraic length | **Published** | Lenderink & Holtslag 2004, QJRMS 130, 3405, doi 10.1256/qj.03.117, eqs. (6)–(8): "1/l_int = 1/l_up + 1/l_dw" … "l_int = c (z/z_inv)(z_inv − z)". Sun 2023, Acta Mech. Sin. 39, 322066 (eqs. 3–12, channel ℓ = κy(1−y/2h), after Pomeau & Le Berre 2021). Mellor & Yamada wall-proximity L⁻¹ = (η−z)⁻¹ + (H+z)⁻¹ (Berntsen 2004 POM guide eqs. 14–15, used in W̃, not as l). | LH2004 SECTION (eqs. 6–11 verified by me); Sun FULL (coordinator, earlier pass); MY SECONDARY (Berntsen SECTION) | **N0** in form | high |
| 2a | **Turbulent edge as a surface, wall-bounded layers** (BL and wall jet: l ∝ y(1−y/Y)) | **Published** in another domain | Lenderink & Holtslag 2004, eq. (8): for a convective boundary layer "capped by a strong inversion … z_top is the inversion height z_inv", l_int = c z(z_inv−z)/z_inv, neutral slope α_n = c_n κ (eq. 11). The same κ is used at the surface and at the capping turbulent top. Glushko 1965 (via Rubesin 1976, NASA TM X-73128, eq. 11): "L/δ … (1.48 − x₂/δ)/2.52, 0.57 ≤ x₂/δ ≤ 1.48", a BL length vanishing at an edge placed beyond δ. | LH2004 SECTION (verified); Rubesin FULL; Glushko SECONDARY | **N1** (atmospheric TKE length → engineering BL mixing length) | medium |
| 2b | **Turbulent edges as surfaces, free shear** (jets and wake: l = κ(Y²−ξ²)/2Y with the mirrored opposite edge; mixing layer: κH between its two edges) | **Not found**; ours as far as searched | Nearest: Rudy & Bushnell 1973, NASA SP-321, pp. 67–137, eqs. (12)–(16): l/δ constant across the layer, "0.07 … all two-dimensional flows … 0.05 … axisymmetric". Launder et al. 1973, NASA SP-321 pp. 361–426, Table 1 p. 408: "l_m = λ y_G … λ = 0.11 (Axisymmetric) = 0.125 (Plane)", uniform across the layer. Labarre et al. 2025 (arXiv:2501.03706) leave open flows to "future work". Pomeau & Le Berre 2021 (PRF 6, 074603): nonlocal kernel, edges not boundaries. | Rudy & Bushnell FULL; Launder et al. SECTION (Table 1, page image); Labarre FULL; Pomeau–Le Berre FULL (earlier pass) | **N3** (UNCONFIRMED: needs a second check by a different model family) | low–medium |
| 3 | **Edge choice**: Y = 1.118 × the 1 %-velocity-difference height (BL: 1.118 δ₉₉; jets and wake from the axis; mixing layer from y₅₀) | Concept **published**; the constant 1.118 is ours (one calibration) | Rudy & Bushnell 1973 eq. (12): "δ = (Scaling factor)(y.95 − y.05) … taken to be 1.425"; eq. (14), jets: "2(Scaling factor)(y.95 − y℄) … 1.2". Glushko 1965 via Rubesin 1976 eq. (11): length zero at 1.48 δ. | Rudy & Bushnell FULL; Rubesin FULL | **N1** | medium |
| 4 | **√τ inside the damping argument**, D = 1 − exp(−y⁺√τ̂/A) | **Published** (same form) | Julien, Kays & Moffat 1969, NASA CR-104140 (Stanford HMT-4), eq. (V-5), p. 78: "As proposed by Rotta [40], the mixing length in transpired boundary layer flows is assumed to have the distribution given by ℓ = κy[1 − exp(−y⁺√τ⁺/A*)]", with κ 0.44 and A* 26. Thielbahr, Kays & Moffat 1969, NASA CR-104141, p. 53: "local shear was used, instead of wall shear … [18]" (= Patankar & Spalding 1967). Herring & Mellor 1972, NASA CR-2068, Fig. 2: χ = 0.41 y√(τ/ρ)/ν with τ the local stress. | JKM1969 SECTION (page image verified by me); Thielbahr SECTION; Herring & Mellor SECTION; Rotta and Patankar–Spalding SECONDARY | **N0** in form (N1 with constants) | high |
| 5 | **τ̂^p as a length multiplier**, l = κ y τ̂^p, p = 0.639 | **Published** in form; p = 0.639 is our calibration | p = ½: Galbraith, Sjolander & Head 1977 via Griffin & Fu 2020 (arXiv:2010.04097, eq. A1): "ℓ_G⁺ = ℓ_P⁺√τ⁺"; Absi 2021, Hydrology 8, 126, §2.3: "lm = κy√(1 − y/h)" (open channel, = κy τ̂^½); Bi 2026 (arXiv:2604.26225, p. 2): "ℓm = √τ⁺ κ_u y". Fitted exponent on the same factor: Xu & Xu 2026 (arXiv:2604.09454) eq. (30): "ℓ(y) = καy(1 − y/δ)^p(1 + y/δ)^q(1 − e^(−y⁺/A))". In a channel 1 − y/δ = τ̂ exactly, so this is κ y τ̂^p after rearrangement, with p fitted per flow (−0.46 channel, 0.20 open channel, −0.43 pipe). No published p near 0.64 was found. | Griffin & Fu FULL (relevant sections); Absi FULL; Bi SECTION; Xu & Xu SECTION; Galbraith SECONDARY | **N1** | medium–high |
| 6a | **τ input in the scored rows**: the exact balance (parallel flows); the momentum-balance total stress (BLs) | **Published** | Same as 5: Galbraith 1977 uses the local total stress (secondary via Griffin & Fu, who use τ ≈ τ_w + y dP/dx, eq. 8); Julien et al. 1969 eq. (V-3): local τ⁺ = 1 + v_w⁺u⁺ from the momentum balance; Absi 2021: linear balance in an open channel. | as in 5 | **N1** | medium |
| 6b | **τ from the laminar flow under the same forcing** (a solution-independent stress field; duct, Result 19; no scored row) | **Not found** | Searches for laminar-stress or prescribed-stress mixing-length input in ducts and rod bundles (Buleev, Gessner & Emery, Launder & Ying) found none. Nearest: Rowe 1973 (BNWL-1736, eq. 2.50, Buleev's directional harmonic wall-distance scale), which is geometry only, with no stress. | Rowe SECTION (page image) | **N3** (UNCONFIRMED; not on the scoreboard) | low |
| 7 | **(r/R)^q factor**: (1−y/R)^q in a pipe, r/r_w > 1 outside a convex wall, (ξ/Y)^q on the round-jet free-shear length | **PENDING** | Nearest read: Nikuradse 1933 (NACA TM-1292, eq. 29): l/r = 0.14 − 0.08(1−y/r)² − 0.06(1−y/r)⁴ (pipe polynomial, no κy core). Prandtl 1925 (NACA TM-1231, p. 4): l ∝ [(a−r)(a+r)]^(6/7). Wilcox 1979 (NTRS 19800011170, eq. 41, after Aguilar 1976): ℓ = κ r₀ ln(r/r₀)[…] on convex bodies, which shrinks the length. Patel, Nakayama & Damian 1974 (JFM 63, 345; FULL) measure a mixing length that *decreases* with δ/r₀. Tsai et al. 2025 (arXiv:2508.09737, eq. 10) cite Boersma & Breugem 2011: ν_t = α√(τ_i/ρ)(r − R_i). With τ ∝ 1/r this is l ∝ y(r/R_i)^½ (my inference, not stated). **Not read:** Patel 1973 (Aeronaut. Q. 24:55), which claims a universal mixing length including transverse curvature; Boersma & Breugem 2011; Cebeci 1970. | Nikuradse SECTION; Prandtl SECTION; Wilcox SECTION; Patel 1974 FULL; Tsai SECTION | **PENDING** (no rating) | — |
| 8 | **Outer structure**: min(wall branch, edge branch), with l = 0 beyond Y | Structure **published** | An inner length capped by an outer one: Herring & Mellor 1972 (NASA CR-2068, Fig. 2), outer function capped at Φ = 0.016; Escudier 1966 min(κy, 0.09δ) (SECONDARY, via Wilcox's textbook and our own `sigma.py` outer84 note); Glushko's piecewise L (via Rubesin). The zero beyond the edge with a harmonic outer branch is component 2a. | Herring & Mellor SECTION; Escudier SECONDARY | **N1** | medium |
| 9 | **One constant set** (κ, A, p, q, c) for an algebraic model across walls, BLs and free shear, with no planar/axisymmetric or wall/free switch | **Not found** for an algebraic model (known for transport models) | Per-flow or switched constants in every algebraic precedent read: Launder et al. 1973 Table 1 (λ 0.11 axisymmetric / 0.125 plane); Rudy & Bushnell 1973 (0.07 / 0.05); She, Chen & Hussain 2017 (JFM 827, 322, eq. 69: "m=4 for channel and TBL, and m=5 for pipe"; no free shear); Xu & Xu 2026 Table 4 (all constants per flow); Labarre et al. 2025 ((12, 0.43, 0.18) channel vs (13√2, 0.41, 0.2) pipe). One constant set across wall and free shear is standard for transport models (Spalart–Allmaras 1992; Wilcox 2006), which were not re-read in this pass. | Launder SECTION; Rudy & Bushnell FULL; She 2017 FULL (arXiv v5); Xu & Xu SECTION; Labarre FULL | **N2** | medium |
| 10 | **The combination as a whole** | **Not found** | Every factor has a published counterpart (rows 1–6a, 8). The assembly was not found: harmonic edge branch vs wall branch with τ̂^p and √τ̂ damping, free-shear edges as surfaces with the wall κ, and one constant set scored across 13 flow families. | — | **N2** | medium |
| — | R115 `apg_clip` (inflow clipped to U_e) | Numerics, not law | — | — | not rated | — |

**PENDING components: 1** (row 7, (r/R)^q).

## (b) What is ours (plain language)

Almost every ingredient of the Principle is already in print.
- The harmonic "distance to two surfaces" length is the Lenderink–Holtslag (2004) atmospheric length scale and the
  Sun (2023) channel mixing length.
- The atmospheric version already treats the capping turbulent top of the boundary layer as a surface, with the same κ
  at both ends. So "the boundary-layer edge is a surface" is not ours. Placing the zero beyond δ (Glushko's 1.48 δ) and
  fixing an edge as a constant times a velocity-level width (Rudy & Bushnell) are also published.
- Van Driest damping in local-stress units is Rotta's form, used at Stanford in 1969.
- Multiplying κy by a power of the stress ratio is Galbraith (1977) with p = ½. The fitted-exponent version on 1 − y/δ
  (equal to the stress ratio in a channel) is Xu & Xu (2026).
- Capping an inner length by an outer one is classical.

What we found nowhere is:
1. Carrying the edge-as-surface idea into free shear flows. Jets, the wake and the mixing layer get a length that
   vanishes harmonically at their turbulent edges (the mirrored edge across a symmetric centreline), with the same κ as
   at a wall and no per-flow constant.
2. Doing all of this with one constant set (κ 0.401, A 25.2, p 0.639, q 0.352, c 1.118) in one algebraic code path,
   scored on walls, pressure-gradient boundary layers and free shear together, with no planar/axisymmetric switch.
3. Possibly, the radius factor (r/R)^q, including its use on the round-jet free-shear length. This waits on three
   papers.

So our honest claim is the **combination and its free-shear extension** (N2 overall). The free-shear part rates N3 but is
UNCONFIRMED until a second model family checks it. The specific constants (p 0.639, q 0.352, c 1.118) are
calibrations, not discoveries.

Two corrections to earlier reports:
- The Sun 2023 precedent does not make the Principle's channel row "published": the code never uses the two-wall
  harmonic distance in a channel. The channel row is κ D y (1−η)^p, which is the Galbraith/Xu family (row 5).
- The earlier N3 for "edges as surfaces" should be split. For boundary layers it is N1 (Lenderink & Holtslag 2004). It
  survives only for free shear.

## (c) Papers needed from the owner

| Paper | DOI / source | Why it matters | Verdict that depends on it |
|---|---|---|---|
| Patel, V. C. (1973). A unified view of the law of the wall using mixing-length theory. Aeronaut. Q. 24(1), 55–70 | Cambridge Core (Aeronautical Quarterly); DOI not shown on the listing | Claims "a truly universal distribution of mixing length" that includes transverse curvature; it may contain a radius-ratio factor | Row 7, **PENDING** |
| Boersma, B. J. & Breugem, W.-P. (2011). Numerical simulation of turbulent flow in concentric annuli. Flow Turb. Combust. 86, 113–127 | 10.1007/s10494-010-9295-y | Eddy viscosity α√τ_i (r − R_i), equivalent to a √(r/R_i) factor outside a convex wall | Row 7, **PENDING** |
| Cebeci, T. (1970). Laminar and turbulent incompressible boundary layers on slender bodies of revolution in axial flow. J. Basic Eng. 92, 545 | 10.1115/1.3425060 (Crossref-verified by coordinator 2026-12-16) | The transverse-curvature mixing length (r₀ ln(r/r₀) family) | Row 7, **PENDING** |
| Galbraith, Sjolander & Head (1977). Aeronaut. Q. 28(2), 97–110 | 10.1017/S0001925900008003 | Primary for √(τ/τ_w) on the length and for their damping variable | Row 5 (not blocking; would refine N1 toward N0 for p = ½) |
| Patankar & Spalding (1967). IJHMT 10, 1389; Rotta (1964/66) DLR-FB 64-65 | 10.1016/0017-9310(67)90029-X | Priority for the local-stress damping | Row 4 (not blocking) |
| Glushko, G. S. (1965). Izv. AN SSSR Mekh. no. 4, 13–23 | — | Original L(y/δ) and its δ definition | Rows 2a, 3 (not blocking) |
| Holtslag & Moeng (1991) JAS 48, 1690; Troen & Mahrt (1986) BLM 37, 129; Mellor & Yamada (1982) Rev. Geophys. 20, 851 | 10.1007/BF00122760; 10.1029/RG020i004p00851 | Earlier atmospheric two-surface or edge-vanishing forms | Rows 1, 2a (could move the priority date earlier; would not change the rating) |
| Ng & Spalding (1972) Phys. Fluids 15, 20; Madni & Pletcher (1977) | 10.1063/1.1693747 | Unchecked leads for a free-shear length vanishing at the edges | Row 2b (would move N3 → N1/N2 if positive) |

## Searches that found nothing (for the "not found" rows)

**Rows 2b, 9, 10**

Web searches (standard, plus extended where results were thin):
- "κy(1−y/δ)" and "kz(1−z/h)" as a mixing length
- free-shear mixing length that "vanishes at the edge", "distance to the edge", "1−(y/b)²"
- "harmonic mean" or "reciprocal" of wall distances for annuli and ducts
- "1/l = 1/κy + 1/κ(2h−y)"
- "mixing length model same constants wall boundary layer and free shear flows … calibrated once"
- She/SED mixing length for free shear or jet/wake

Sources checked: Rudy & Bushnell 1973; Launder et al. 1973; Labarre 2025; Bi 2026; Delage 1974 (snippet);
Cafiero et al. arXiv:1811.02444 (snippet); NTRS 19830002119 (Cebeci–Smith review); Kumar & Mahesh arXiv:1801.04258;
Bushnell SP-321 status paper. Not reached: Prandtl 1942; Schlichting NACA TM-1218; Liepmann & Laufer 1947;
Escudier 1966 primary; Michel et al. 1969; Cebeci & Smith 1974; Bradshaw AGARDograph 169; Russian-language
(CyberLeninka) and Chinese-language databases.

**Row 6b**

Searches: duct, rod-bundle and laminar-stress mixing length; Buleev; Gessner & Emery; arXiv API "mixing length" AND
"shear stress". No source used a stress field computed from the laminar solution.

**Row 5, p ≠ ½**

Searches: arXiv and NTRS API; Pirozzoli 2014 √τ; Reeves 1974. The only fitted exponents found are those of Xu & Xu.

**What would change the verdicts**
- A jet, wake or mixing-layer mixing length that vanishes at both edges with a wall-type κ: row 2b → N1.
- An algebraic model with one constant set scored on wall and free-shear flows: row 9 → N1, and the whole rule toward N1.
- A radius-ratio power factor on a mixing length in Patel 1973, Boersma & Breugem 2011 or Cebeci 1970: row 7 → N1.

## Sources read (with depth)

FULL:
- Rudy & Bushnell 1973 (NTRS 19730019426)
- Rubesin 1976 (NTRS 19760018059)
- Labarre et al. 2025 (arXiv:2501.03706)
- Patel, Nakayama & Damian 1974 (JFM 63, 345; Kobe repository hdl 20.500.14094/90001184)
- She, Chen & Hussain 2017 (arXiv:1112.6312v5)
- Absi 2021 (Hydrology 8, 126)
- Griffin & Fu 2020 (arXiv:2010.04097; relevant sections and appendices)

SECTION:
- Lenderink & Holtslag 2004 (author copy, KNMI)
- Launder et al. 1973 (NTRS 19730019433)
- Julien, Kays & Moffat 1969 (NTRS 19690025573)
- Thielbahr, Kays & Moffat 1969 (NTRS 19690025609)
- Herring & Mellor 1972 (NTRS 19720018579)
- Baldwin & Rose 1975 (NTRS 19760002932)
- Crawford & Kays 1976, STAN5 (NTRS 19770009347): it uses τ_w, not local τ, in the damping
- King & Johnson 1985 (NTRS 19860005777)
- Xu & Xu 2026 (arXiv:2604.09454)
- Bi 2026 (arXiv:2604.26225)
- Bi 2026b (arXiv:2612.06983)
- Nikuradse 1933 (NACA TM-1292)
- Prandtl 1925 (NACA TM-1231)
- Wilcox 1979 (NTRS 19800011170)
- Tsai et al. 2025 (arXiv:2508.09737)
- Pleim 2007 (J. Appl. Meteor. Climatol. 46, 1383)
- Berntsen 2004 POM guide
- Rowe 1973 (BNWL-1736)

Earlier passes, not re-read here: Sun 2023 and the Pomeau & Le Berre papers (FULL).

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: standard
read_in_full: 7
nearest: Lenderink & Holtslag 2004 (harmonic surface-inversion length, same kappa, ABL); Julien, Kays & Moffat 1969 eq. V-5 (Rotta local-stress van Driest damping); Galbraith et al. 1977 via Griffin & Fu 2020 and Xu & Xu 2026 (stress-ratio power on kappa*y); Rudy & Bushnell 1973 and Launder et al. 1973 (free-shear lengths constant across the layer, planar/axisymmetric switch)
difference: free-shear turbulent edges (jets, wake, mixing layer) as harmonic surfaces with the wall kappa, and one algebraic constant set across walls, BLs and free shear with no switch; not found. BL edge-as-surface is N1 (Lenderink & Holtslag 2004); damping N0 in form; tau^p N1; (r/R)^q PENDING
would_change: a free-shear mixing length vanishing at both turbulent edges with a wall-type kappa (edges part to N1); an algebraic one-constant-set model scored on wall and free-shear flows (whole rule toward N1); Patel 1973, Boersma & Breugem 2011 or Cebeci 1970 with a radius-ratio power factor ((r/R)^q to N1)
```

Free-shear edges-as-surfaces (row 2b) is rated N3 at stage *after*. It stays UNCONFIRMED until a stored report from a
different model family names it ([second_opinion.md](../second_opinion.md)). Nothing may describe it as new until then.
