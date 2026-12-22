# Mean equations of the B1D flows, derived without the repository

The report of a fresh agent that was asked to derive the mean equations from the Reynolds- or Favre-averaged
Navier-Stokes equations and told to read no file (2026-12-22). It is kept as received, lightly reformatted, so that the
claim "no mismatch with the corrected page" can be checked. It is not a judge's report and it verifies no code.

**Conventions.** τ = viscous + turbulent shear stress = μ_eff × strain, μ_eff = μ + μ_t; strain means 2S_ij;
G = −dp/dx > 0; isotropic turbulent stress is absorbed into pressure; walls have no slip and no fluctuations.

| Flow | Mean equation and strain | Boundary and integral conditions |
|---|---|---|
| plane channel | τ = G(h − y) = τ_w(1 − y/h), τ_w = Gh; strain U′ | U(0)=0, U′(h)=0; U_b = (1/h)∫U dy |
| pipe | (rτ_rx)′/r = −G, τ_rx = −Gr/2; strain dU/dr. With y = R − r: τ = τ_w(1 − y/R) | U(R)=0, U′(0)=0; U_b = (2/R²)∫U r dr |
| open channel | τ = G(h − y); strain U′ | U(0)=0, τ(h)=0. Turbulence condition differs from a centreline: v′=0 at the surface |
| annulus a<r<b | (rτ)′/r = −G, τ = (G/2)(r0²/r − r); strain dU/dr | U(a)=U(b)=0; r0 from ∫τ/μ_eff dr = 0; aτ_a + bτ_b = G(b² − a²)/2; U_b = 2∫U r dr/(b² − a²) |
| plane Couette | τ = τ_w; strain U′ | U(0)=0, U(H)=U_w |
| Couette-Poiseuille | τ = τ0 − Gy; strain U′ | U(0)=0, U(H)=U_w, which fixes τ0 |
| spanwise-rotating channel | rotation does not enter the x equation: τ = τ0 − Gy; strain U′, not the absolute vorticity. Coriolis appears in y: d(p + ρ⟨v²⟩)/dy = −2ρΩU, and in the Reynolds-stress equations | U(0)=U(2h)=0; symmetry about h is lost; wall stress magnitudes sum to 2Gh |
| axially rotating pipe, rotating frame | (r²τ_rθ)′/r² = 0 (Coriolis_θ ∝ V_r = 0); regularity gives τ_rθ = 0; isotropic ν_t then gives W ∝ r, and W(R)=0 gives W = 0 (solid-body rotation in the inertial frame). Axial equation unchanged | as pipe |
| curved channel a<r<b, Π = −∂p/∂θ | (r²τ)′/r² + Π/r = 0, τ = −Π/2 + C/r² = (Π/2)(r0²/r² − 1); strain dU/dr − U/r. "Constant pressure gradient" is read as constant ∂p/∂θ (the arc-length gradient Π/r is not constant) | U(a)=U(b)=0; ∫τ/(μ_eff r) dr = 0; a²τ(a) − b²τ(b) = Π(b² − a²)/2 |
| injection and suction, V constant | ρVU′ = G + τ′, τ = τ0 + ρVU − Gy; strain U′ | U(0)=U(2h)=0; τ(0) − τ(2h) = 2Gh |
| supersonic channel, force f per volume | τ = f(h − y) = μ_eff du/dy; total energy d/dy(κ_eff T′ + uτ) + fu = 0, κ_eff = c_p(μ/Pr + μ_t/Pr_t); integrated κ_eff T′ + uτ = f∫_y^h u dy | u(0)=0, T(0)=T_w, u′(h)=T′(h)=0; p = ρRT uniform |
| supersonic pipe | τ_rx = −fr/2 = μ_eff du/dr; r(κ_eff T′ + uτ_rx) = −f∫0^r u r dr | u(R)=0, T(R)=T_w |
| plane jet (ξ = y/y_½, F = ∫f) | (N f′)′ = −(S/2)(F f)′, so N f′ = −(S/2) F f | f(0)=1, f′(0)=0, f(∞)=0, f(1)=½ |
| round jet (F = ∫f ξ) | (ξ N f′)′ = −S(F f)′, so N f′ = −S F f/ξ | as plane jet |
| plane small-deficit wake | (N f′)′ = −S(ξf)′, so N f′ = −S ξ f | f(0)=1, f(1)=½, f(±∞)=0 |
| mixing layer (η = y/x, f = U/ΔU) | (n f′)′ + F f′ = 0 | f(±∞) = U_{1,2}/ΔU, F(0)=0; this gauge puts η=0 on the dividing streamline, whose orientation the thin-layer equations do not set |
| sink flow (η = yU_e/ν, f = u/U_e) | T = (1 + ν_t/ν) f′, T′ = −K(1 − f²) | f(0)=0, f(∞)=1, T(∞)=0; C_f/2 = T(0) = K Re_θ(1+H). Normal-stress x-derivatives neglected |

**Bulk velocity of the curved channel**, listed without choosing: (i) the gap mean ∫U dr/(b − a), which is also the
area mean of a θ = const section; (ii) the r-weighted mean 2∫U r dr/(b² − a²), the volume average over an annular
sector; (iii) angular-velocity forms.

**Assumptions it states for the supersonic flows:** k diffusion neglected; the force's work uses the mean velocity.

**Checked with sympy:** the cylindrical stress forms, the curved viscous operator against the vector-Laplacian form, the
Coriolis product, the energy reductions, the transpiration integrating factor, the similarity reductions of jets, wake,
mixing layer and sink flow, and the constant-ν_t jet and wake solutions. **By hand:** boundary and integral conditions,
wall heat fluxes, the rotating pipe, the y-momentum balances and the bulk-velocity remarks.
