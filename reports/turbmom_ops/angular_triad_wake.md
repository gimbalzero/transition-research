# A phase-sensitive change in wake width and its spectral selection rule

This is a data-free extension of the [equal-radius stress transfer](angular_triad_stress.md) calculation. It locates a nonlinear contribution that affects the width of a spatially nonuniform wake. The equations are the two-dimensional incompressible Euler or Navier–Stokes equations on the periodic square. The initial conditions and wake definition below are analytic choices, with no fitted constants.

## 1. Identical initial wake and stress, different width acceleration

Initially take the mean velocity to be \(U(y)=-1-\cos y\), with fixed deficit reference zero and no applied pressure gradient. The centreline deficit is two and the initial half-width is \(h=\pi/2\), with \(w_y(h)=-1\). Superpose either sign of one streamfunction packet. Its carriers are

$$
p=(2,3),\qquad q=(3,-2),\qquad r=(-5,-1).
$$

Write \(\psi_\star\) for the real Fourier series on these carriers and their conjugates with streamfunction coefficients \(-1/|j|^2\). The packet is \(\psi_{\pm}(x,y)=\pm A(y)\psi_\star(Nx,Ny)/N\), with \(A=1+\frac14\cos y\) and positive integer \(N\). Both sign choices have exactly the same mean, spatially resolved initial Reynolds stresses, bulk energy, and initial velocity autospectra and cross-spectra. The packet is divergence-free. Let \(C=\langle u'v'\rangle_x\) and let \(\Delta\) denote the difference between the two flows. The first mean time derivatives and the first half-width rates agree. The mean momentum equation implies

$$
\Delta w_{tt}=\partial_y\Delta C_t,\qquad
\Delta\ddot h=\frac{\partial_y\Delta C_t(0)/2-\partial_y\Delta C_t(h)}{w_y(h)}.
$$

The terms from molecular diffusion cancel in the difference. In the equation for \(C_t\), the mean–fluctuation terms and molecular terms are even under changing the packet sign, so they also cancel. The remaining difference is twice the cubic contribution of the packet itself. Subtraction of the generated mean tendency from the fluctuating tendency has no effect on this cross-product because the initial fluctuations have zero streamwise mean.

## 2. The cubic term is nonzero from the equations

The carriers \(p,q\) have the same radius and opposite shear-stress multipliers, \(-12/13\) and \(12/13\). The only horizontal resonances among three input carriers are permutations of \(p,q,r\) and their conjugates. In particular they also sum to zero in the fast vertical coordinate. The equal-radius Fourier transfer formula gives the nonlinear stress rate of the unmodulated unit packet:

$$
\gamma=-\frac{24}{169}.
$$

For the modulated packet, each carrier has only the three sidebands \(m=0,\pm1\) in the slow vertical variable. At the mode \(Nj+(0,m)\) the initial vorticity coefficient is \(|Nj+(0,m)|^2 A_m/(N|j|^2)\). To leading order the velocity coefficients are \(A_m\) times the unmodulated velocities, while the nonlinear velocity tendency gains one factor of \(N\). Summing the resonant triples over their sidebands therefore multiplies the unmodulated stress rate by \(NA^3\). Because the surviving slow Fourier sums are finite, this expansion and its derivative with respect to slow \(y\) have bounded remainders as \(N\to\infty\):

$$
\Delta C_t=2N\gamma A^3+O(1),\qquad
\lim_{N\to\infty}\frac{\Delta\ddot h}{N}
=\frac{36}{169}.
$$

Here \(A'(0)=0\) and \((A^3)'(\pi/2)=-3/4\). The initial Fourier coefficients are real, so the resulting streamwise-averaged stress tendency is even in \(y\), and its centre derivative also vanishes in the exact finite-\(N\) calculation. At \(N=4\), exact rational Fourier arithmetic gives a positive width-acceleration difference of about \(0.84696225\). An independent periodic-grid evaluation gives the same value. This is a difference in initial acceleration of wake width, with the initial width and widening rate both matched. The limit concerns the initial acceleration. It gives no uniform finite-time estimate as \(N\) increases.

## 3. A selection rule for when the phase sign first matters

Start a smooth parallel wake with a perturbation of amplitude \(\epsilon\), with a finite streamwise Fourier support \(S_x\subset\mathbb Z\setminus\{0\}\). Assume a regular amplitude expansion over a fixed smooth time interval and a simple half-width crossing. The base and its linearized pressure operator preserve the streamwise wavenumber. Each quadratic interaction adds the two input wavenumbers. Consequently the coefficient of order \(m\) in any streamwise-averaged velocity moment can contain only \(m\) input wavenumbers from \(S_x\) whose sum is zero, with repeats allowed. The mean and any regular analytic readout of it, including the half-width defined implicitly, inherit this rule. Equivalently a translation multiplies a degree-\(m\) input monomial by the phase associated with the sum of its input wavenumbers, and a streamwise-averaged observable is invariant under every translation.

Thus the earliest odd order at which changing \(\epsilon\) to \(-\epsilon\) can split the mean or the wake width is the smallest odd length of a zero-sum relation in the input support. This is a necessary condition. A particular interaction may still cancel.

- For \(\{ \pm2,\pm3,\pm5\}\), the smallest odd order is three. Sections 1–2 exhibit a nonzero coefficient in the width acceleration.
- For two nonzero bands with coprime reduced positive wavenumbers \(a,b\) of opposite parity, the first possible odd order is \(a+b\). The primitive relation uses \(b\) copies of \(a\) and \(a\) copies of \(-b\). Any other signed counts are multiples of the primitive relation, and extra cancelling pairs add an even number of inputs. For example \(\{\pm1,\pm4\}\) rules out the cubic response, while a quintic response is allowed.
- More generally, let \(g\) be the greatest common divisor of the absolute input wavenumbers. If all \(k/g\) are odd, a translation by \(\pi/g\) exactly flips the sign of every input disturbance and leaves the base fixed. The two initial conditions are translates, so their streamwise-averaged wakes agree at every time for which the solution is unique. Conversely, if an even and an odd reduced wavenumber exist, their two-band relation has odd length. Presence of that relation allows an odd response but does not guarantee one.

The distinction is between a wave family whose sign is unobservable at the level of the mean by exact translation symmetry and a family whose sign can be transmitted to the mean through resonant products. Matching energy or second-order statistics alone does not distinguish these cases.

### What phase information is actually identifiable in two bands

If the vertical shape of each of two input modes is fixed, give the two positive streamwise modes \(a,b\) coprime reduced wavenumbers and complex scalar coefficients \(Z_a,Z_b\); their negative modes carry the conjugates. A translation shifts their phases by \(a\vartheta,b\vartheta\). Any observable invariant under translation can depend on the relative phase only through the invariant

$$
\Phi=b\,\arg Z_a-a\,\arg Z_b\pmod {2\pi}.
$$

Indeed the zero-wavenumber condition on the net exponent differences is \(a d_a+b d_b=0\), so \((d_a,d_b)\) is an integer multiple of \((b,-a)\). Below degree \(a+b\), only phase-independent monomials satisfy the condition. At degree \(a+b\), the permitted lowest-order phase term in any real mean observable is of the form

$$
2\,\Re\{H(t)\,Z_a^b(Z_b^*)^a\},
$$

with a coefficient \(H(t)\) determined by the equations, chosen shapes and observable. The selection rule does not supply \(H\), which may vanish. In particular this predicts that phase rotations at fixed power cannot affect a regular mean at a lower order. If \(a+b\) is odd, reversing the disturbance changes this term's sign. This is a specific constraint on what a reduced model can depend on when its inputs really are restricted to two bands.


## 4. A coefficient-free prediction through cubic order

This selection rule can be used with a weakly nonlinear calculation. Expand perturbation vorticity as \(\epsilon\omega_1+\epsilon^2\omega_2+\cdots\) about the smooth laminar reference \(U(y,t)\). For nonzero wavenumber \(k\), write \(\psi_{j,k}=(\partial_y^2-k^2)^{-1}\omega_{j,k}\). The vorticity equation gives

$$
\begin{aligned}
\partial_t\omega_{1,k} &= L_k\omega_{1,k},\\
L_k\omega &=-ikU\omega+\nu(\partial_y^2-k^2)\omega
             +ikU_{yy}(\partial_y^2-k^2)^{-1}\omega,\\
\partial_t\omega_{2,k} &=L_k\omega_{2,k}
+\sum_{p+q=k}\big[iq\,\partial_y\psi_{1,p}\,\omega_{1,q}
-ip\,\psi_{1,p}\,\partial_y\omega_{1,q}\big].
\end{aligned}
$$

The base vorticity is \(-U_y\). The \(U_{yy}\) term follows from perturbation advection of that base vorticity. The second-order equation has zero initial condition if no second-order fluctuation was imposed. The order-three covariance is \(C_3=\langle u_1v_2+u_2v_1\rangle_x\). The next mean equation is \(\partial_t U_3=\nu U_{3,yy}-\partial_y C_3\), and differentiation of the half-deficit condition gives its order-three width coefficient. For opposite signs the first possible split is \(2\epsilon^3 h_3+O(\epsilon^5)\) on a fixed interval with a bounded fifth-order expansion. If the support excludes triads, then \(C_3=0\) by section 3.

This provides a calculation of phase sensitivity from the initial disturbance fields, with no prescribed turbulent length or wake spreading constant. The result does not provide a closure for finite-amplitude broadband turbulence or establish that the phases of real wake modes remain predictable after nonlinear mixing.

## Relation to earlier work

The nonlinear transverse cascade in homogeneous shear is established. [Mamatsashvili et al.](https://doi.org/10.1088/1742-6596/708/1/012001) identify angular redistribution in homogeneous-shear DNS. Here the narrower result is the sign-selective change in the width of a nonuniform wake with identical initial mean and stress, plus a condition fixing the first order at which such a change is possible. No priority claim is made. The same exact nonlinear transfer without a wake envelope is treated in [the equal-radius note](angular_triad_stress.md).


## Judge audit qualifiers (added at import, 2026-12-12)

Judge AUDIT report 1 on the imported notes ([report](judge/phase_import_notes_audit.md)): UPHELD WITH LIMITS. The
headline numbers reproduce from an independent implementation. Common scope: this is a statement about maps from
instantaneous reduced statistics to stress or its time derivatives, over all admissible initial states. It says nothing
about whether the states a statistically stationary flow visits are restricted enough to make such a map exact, nothing
about late-time or finite-amplitude turbulence, and it does not show that a rule taking geometry, fluid properties and
forcing as inputs fails on the benchmark flows. No priority is claimed.
- The "wake" is a periodic cosine profile in 2-D. The result is an initial acceleration that grows like N, with no
  finite-time estimate. "Positive" uses the convention u = −ψ_y.
