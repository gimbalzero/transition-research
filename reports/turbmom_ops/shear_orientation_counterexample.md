# Equal Reynolds stresses, opposite pressure response

This is a data-free calculation in uniform planar shear. The parent flow is \(U=Sy\), with constant \(S>0\), on an unbounded or shear-periodic domain. Averages are over phase and over the orientation ensemble specified below. The calculation uses exact single-mode solutions of the incompressible equations. It concerns shear response in those solutions. Transfer to a turbulent wake would require a separate derivation.

## 1. From the governing equation to the stress response

In each realization put one two-dimensional solenoidal wave on the background shear. Its phase is \(\theta=k_x x+k_y(t)y+\theta_0\), with \(\dot k_y=-Sk_x\) and \(k_x\ne0\). Write \(r=k_y/k_x\) and \(z=(1+r^2)^{-1}\). If its cross-stream velocity is \(v'=V(t)\cos\theta\), then \(u'=-rV(t)\cos\theta\) by incompressibility. The wave velocity is orthogonal to the wavevector, so its nonlinear self-advection vanishes. The perturbation vorticity is advected by the base shear and decays at rate \(\nu|\boldsymbol{k}|^2\) if viscosity is retained. Equivalently,

$$
\dot r=-S,\qquad
\frac{\dot V}{V}=\frac{2Sr}{1+r^2}-\nu|\boldsymbol{k}|^2 .
$$

Let \(K_i=V^2(1+r^2)/4\) be the energy of one realization. Phase averaging gives \(\overline{v'^2}=2K_i z\), \(\overline{u'^2}=2K_i(1-z)\), and \(C_i=\overline{u'v'}=-2K_i r z\). Differentiation gives

$$
\dot C_i=2SK_i(4z^2-3z)-2\nu |\boldsymbol{k}|^2 C_i .
$$

The exact production term in the covariance budget is \(-S\overline{v'^2}=-2SK_i z\). The remaining inviscid contribution is the pressure–strain term \(4SK_i z(2z-1)\). This follows independently from the pressure Poisson equation \(\nabla^2p'=-2S\partial_x v'\), with density set to one. Phase averaging eliminates pressure transport, and the single mode eliminates nonlinear transfer. This separates pressure redistribution from a dissipation or production mismatch.

## 2. Two exact ensembles with opposite initial responses

Choose the same initial energy \(K\) and wavenumber magnitude in each realization, and a uniformly random phase. Each listed slope has equal weight within its ensemble.

| Ensemble | Slopes \(r\) | Mean \(z\) | Mean \(z^2\) | \(\partial_t\langle u'v'\rangle/(SK)\) | Pressure–strain / \(SK\) |
|---|---|---:|---:|---:|---:|
| A | \(-1,+1\) | \(1/2\) | \(1/4\) | \(-1\) | \(0\) |
| B | \(-3,-1/3,+1/3,+3\) | \(1/2\) | \(41/100\) | \(7/25\) | \(32/25\) |

The initial Reynolds stresses in both ensembles are \(\langle u'^2\rangle=\langle v'^2\rangle=K\), \(\langle u'v'\rangle=0\), and the remaining components vanish. The mean gradient, energy, and radial energy spectrum (energy on the wavenumber shell) are equal. So is the initial scalar dissipation \(2\nu|\boldsymbol{k}|^2K\). Covariance dissipation cancels by slope-sign symmetry. The pressure redistribution alone makes the two initial covariance tendencies have opposite signs. This difference persists in the presence of viscosity at the initial instant.

The extra statistic for this response is the energy-weighted fourth angular moment \(M_2=\langle K_i z^2\rangle\). The stress determines \(M_1=\langle K_i z\rangle\), and scalar energy determines \(M_0\). These two moments do not determine \(M_2\). For symmetric slopes with \(M_1=K/2\), \(K/4\le M_2\le K/2\) by Jensen's inequality and \(z^2\le z\). The inviscid initial stress tendency thus lies in \([-SK,SK]\) under these constraints. The lower endpoint is attained and the upper endpoint is a supremum approached by concentrating orientations toward \(z=0,1\).

## 3. A new moment answers the instantaneous question only

For inviscid shear, define \(M_j=\langle K_i z^j\rangle\) and \(N_j=\langle K_i r z^j\rangle\). Differentiating the exact mode equations gives

$$
\dot M_j=2S(j+1)N_{j+1},\qquad
\dot N_j=S\big[(2j+1)M_j-2(j+1)M_{j+1}\big],
\qquad C=-2N_1.
$$

Every new angular moment calls the next one in its evolution. In particular, for symmetric initial slopes all \(N_j=0\). The derivative \(C^{(2n+1)}(0)\) involves \(M_{2n+2}(0)\) with a nonzero coefficient. To reach that index in \(2n+1\) steps, the index must rise in every differentiation, giving a unique path in the two recurrences. There is no cancellation of the highest moment.

This supplies exact indistinguishable inputs for any finite set of these angular moments. Start on a closed interval contained in \(0<z<1\) and symmetric about \(1/2\). Use constant initial energy per realization and two positive densities proportional to \(1\pm\epsilon P_\ell\) on the rescaled interval, where \(P_\ell\) is a Legendre polynomial, \(0<\epsilon<1\) and \(\ell\) is an even integer larger than the highest retained order. Give each orientation \(z\) equal probability of the positive and negative slope. Orthogonality makes all \(M_j\) below \(\ell\) identical, while \(M_\ell\) differs. All \(N_j(0)\) match. The derivative \(C^{(\ell-1)}(0)\) differs. Consequently, any finite selection of these polynomial moments is insufficient for an exact prediction of the stress history across this family. This argument is about ordinary angular moments of exact shearing waves. It does not exclude reduced approximations for restricted ensembles or flows.

## 4. An exact nonlocal pressure comparison in a wake

Let the mean now be any smooth parallel \(U(y)\). For a nonzero streamwise Fourier wavenumber \(k>0\), take initial fluctuations \(v'=\Re[V(y)e^{ikx}]\) and \(u'=\Re[iV_y(y)e^{ikx}/k]\). This pair is divergence-free. The part of the pressure Poisson source linear in the fluctuations is \(-2U_y\partial_x v'\). With decay at infinity its horizontal Fourier coefficient satisfies

$$
(\partial_y^2-k^2)P_r=-2ikU_y V,\qquad
P_r(y)=i\int_{\mathbb R}e^{-k|y-\eta|}U_y(\eta)V(\eta)\,d\eta .
$$

The Green function is \(-e^{-k|y|}/(2k)\), since the first derivative jumps by one across the origin. The quadratic pressure source has horizontal wavenumbers 0 and \(2k\), so it has zero phase-averaged covariance with the initial \(k\)-mode velocity. This is an exact separation at the initial instant.

Take real \(V_1\) nonzero and constant in an open neighborhood of \(y_0\). Choose \(V_2=V_1+g\), with real smooth \(g\) supported outside the neighborhood. The initial velocity fields, all their spatial derivatives and all their local statistics agree throughout that neighborhood. At \(y_0\), the streamwise fluctuation vanishes, so the difference in the pressure term of the \(\langle u'v'\rangle\) equation is just \(-\langle v'\partial_x\Delta p'\rangle\). The local production, advection and viscous terms agree. Thus

$$
\Delta \partial_t\langle u'v'\rangle(y_0)
=\frac{k V_1(y_0)}{2}
\int_{\mathbb R} e^{-k|y_0-\eta|}U_y(\eta)g(\eta)\,d\eta .
$$

A same-sign perturbation supported where \(U_y\ne0\) makes the integral nonzero. At \(y_0\), the pressure-transport contribution to this difference vanishes because \(u'=0\) across the neighborhood. In this example rapid pressure–strain changes the local stress even though all local input fields are identical on an open set. This sharpens the uniform-shear example. Even resolving local orientation cannot recover the remote source unless the approximation controls the pressure footprint.

If the support starts at a distance \(d\), the absolute rate difference is bounded by
\(\tfrac{k}{2}|V_1(y_0)| e^{-kd}\|U_yg\|_1\).
This shows exactly how the omitted pressure term is screened for a single horizontal mode. The relevant comparison is \(kd\), not the coherent energy fraction. Long waves can couple across the width of a wake.

For a mode with a vertical carrier \(k_y\), write \(V(y)=B(y)e^{ik_yy}\), \(F=U_yB\), and \(D=k^2+k_y^2\). Taylor-expand the envelope in the exact integral, keeping the carrier phase:

$$
P_r(y)=e^{ik_yy}\left[\frac{2ik}{D}F(y)
-\frac{4kk_y}{D^2}F'(y)+{\cal R}(y)\right],
\qquad |{\cal R}|\le \frac{2\|F''\|_\infty}{k^3}.
$$

The two coefficients are the zeroth and first signed moments of \(e^{-k|\xi|}e^{ik_y\xi}\). The error follows from the Taylor remainder and \(\int e^{-k|\xi|}\xi^2\,d\xi=4/k^3\). This is an absolute pressure-amplitude bound. With slowly varying envelopes, slopes \(k_y/k\) of order one and no vanishing leading term, the first term recovers the uniform-shear pressure operator locally. For the covariance tendency one must also control the derivative of the envelope, since the stress equation uses \(\partial_yP_r\). The expansion supplies a route for short waves and a reason to keep the nonlocal integral for long ones. It does not impose either scale regime on a real wake.

## 5. A predictive equation in the small-disturbance regime

For a two-dimensional disturbance about the base profile \(U(y,t)\), put the exact rapid pressure functional from §4 into the linearized cross-stream momentum equation:

$$
\dot V=\mathcal L_k(t)V,\qquad
\mathcal L_k V=-ikUV+\nu(\partial_y^2-k^2)V
-\partial_y\!\left(i\int_{\mathbb R} e^{-k|y-\eta|} U_y(\eta,t)V(\eta,t)\,d\eta\right).
$$

This operator propagates orientation and phase together. Define the two-height covariance \(Q_k(y,\eta,t)=\langle V(y,t)V^*(\eta,t)\rangle\). Since the operator is linear, this covariance has a closed equation and a direct connection to the flux:

$$
\partial_t Q_k=\mathcal L_k^{(y)}Q_k+\overline{\mathcal L_k}^{(\eta)}Q_k,
\qquad
R_k(y,t)=\frac{1}{2k}\Im\left[\partial_y Q_k(y,\eta,t)\right]_{\eta=y}.
$$

The derivative in the flux formula is with respect to the first argument, taken before restricting to the diagonal. It follows from \(u'=\Re[(iV_y/k)e^{ikx}]\) and the factor \(1/2\) in averaging two real Fourier modes. If \(G_k\) propagates the linearized velocity from the initial time, the covariance solution is \(Q_k(t)=G_k(t)Q_k(0)G_k(t)^*\). The product both preserves positive semidefiniteness and explains why a local variance cannot reconstruct the needed mixed derivative. This is a coefficient-free prediction of the linearized flux from a prescribed mean and initial two-height covariance. It trades a scalar closure for information about a field.

There is a precise regime in which this predicts the leading nonlinear-flow stress. Start with a smooth base solution and a small perturbation of amplitude \(\epsilon\) occupying just a single horizontal Fourier pair \(\pm k\). On a fixed interval on which the solution has a bounded fourth-order expansion in \(\epsilon\), translating by half a wavelength maps the \(\epsilon\) initial condition to the \(-\epsilon\) initial condition. Translation-invariant mean and stress are therefore even in \(\epsilon\). The order-\(\epsilon\) amplitudes solve the linear equation, and the first nonzero mean Reynolds flux is

$$
R(y,t;\epsilon)=\epsilon^2 R_k(y,t)+O(\epsilon^4).
$$

Equivalently, the quadratic interactions of the first-order wave generate only the mean and the second harmonic. Neither can make an order-three phase-averaged stress with the first harmonic. At nonzero viscosity the base profile in \(\mathcal L_k\) can evolve by laminar diffusion. The leading perturbation to that mean is then driven by \(\partial_y R_k\) in the mean momentum equation. The expansion supplies a prediction for weak, single-band disturbances over a fixed smooth interval. Its bounds say nothing about large disturbances, long-time growth, many interacting bands, or a model for initially unknown covariance.

The corresponding width prediction follows by writing \(U=U_b+\epsilon^2 U_2+O(\epsilon^4)\), with the same initial mean \(U_b(0)\) in both runs. For a decaying perturbation on the unbounded cross-stream domain,

$$
U_2(t)=\int_0^t e^{\nu(t-s)\partial_y^2}\partial_y R_k(s)\,ds,\qquad
h_2(t)=
\frac{U_2(h_b(t),t)-U_2(0,t)/2}{\partial_y w_b(h_b(t),t)}.
$$

Here \(w_b=U_\infty-U_b\) and \(h_b\) is its simple positive half-width. The second identity differentiates the half-deficit condition with respect to \(\epsilon^2\). In this regime the predicted half-width is \(h_b+\epsilon^2 h_2+O(\epsilon^4)\). No empirical spreading constant enters the formula.

## Relation to the wake problem and prior work

The earlier [wake construction](wake_phase_counterexample.md) showed that equal mean and energy can hide different instantaneous flux. The uniform-shear comparison shows that adding the full Reynolds stress leaves pressure redistribution undetermined, and identifies a specific spectral quantity behind that ambiguity. The pressure field couples velocity components through the incompressibility constraint, which depends on wavevector orientation.

The broad mechanism is established. Kassinos, Reynolds & Rogers (2001), abstract checked, explicitly connect wavevector anisotropy with the nonlocal pressure–strain term and use structure tensors to describe information missing from Reynolds stresses. Hunt & Carruthers (1990), as reviewed in the repository, discuss the dependence of rapid-distortion responses on initial structure. The exact two-ensemble example and restricted moment argument here are documented as diagnostics. Priority has not been established. [Kassinos et al.](https://doi.org/10.1017/S0022112000002615) · [Rapid-distortion literature review](prior_art_reports/sheartime_rapid_distortion.md)

For a temporal wake, the base shear varies with height and pressure must satisfy the full nonlocal Poisson equation. Nonlinear transfer couples scales. The result therefore does not assign the observed wake spreading gap to a measured fourth moment. Section 4 gives that rapid-pressure term for a spatially varying mean and identifies the scale-separation condition. The remaining task is to evolve the pressure source and nonlinear transfer together without prescribing a spectrum from the answer. The symbolic check is in validation/turbmom_shear_orientation_counterexample.py.


## Judge audit qualifiers (added at import, 2026-12-12)

Judge AUDIT report 1 on the imported notes ([report](judge/phase_import_notes_audit.md)): UPHELD WITH LIMITS. The
headline numbers reproduce from an independent implementation. Common scope: this is a statement about maps from
instantaneous reduced statistics to stress or its time derivatives, over all admissible initial states. It says nothing
about whether the states a statistically stationary flow visits are restricted enough to make such a map exact, nothing
about late-time or finite-amplitude turbulence, and it does not show that a rule taking geometry, fluid properties and
forcing as inputs fails on the benchmark flows. No priority is claimed.
