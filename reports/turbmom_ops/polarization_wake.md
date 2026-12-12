# A nonlinear polarization response in the mean of a nonuniform wake

The [homogeneous polarization construction](polarization_radius.md) gives a
stress response. Here the same effect enters the mean momentum equation of a
nonuniform temporal wake. The two initial ensembles match the Reynolds stress
and the gradient-squared dissipation tensor at every height. The calculation
uses no measured data or fitted constants.

## Matched initial states

On the periodic cube let the initial mean be any smooth parallel wake
\(U(y)\hat x\). Average over \(x,z\) and over the disturbance ensemble. Set
\(A(y)=1+\cos(y)/4\). At each of the ray radii \(m=1,2,3,4\), use two independent
centred circular complex Gaussian amplitudes. The positive-carrier velocity
shapes are

\[
r_{m,y}=e^{iNmx}(i A'/(Nm), A, 0),\qquad
r_{m,z}=e^{iNmx}(0,0,A).
\]

Each field includes the conjugate modes. Both shapes are solenoidal. In
ensemble \(s=\pm1\), their amplitude variances are \(1+s\delta_m\) and
\(1-s\delta_m\), where

\[
\delta=(-7/162,\,28/81,\,-1/2,\,16/81).
\]

Both ensembles also contain the same independent oblique Gaussian carrier, of
unit variance, with wavevector \(N(1,-1,-1)\) and polarization \((1,0,1)\).
A common amplitude \(\epsilon\) multiplies the entire initial disturbance.
All ensemble time derivatives below mean expectations of the initial
derivatives of the smooth realizations. The argument needs only their
finite Gaussian moments, with no common positive existence time assumed.

The stress contribution from a single ray shape with amplitude variance \(n\)
is \(2n\Re(r\otimes r^*)\). The \(xy\) entry of the \(y\)-polarized shape
vanishes because its two components differ by a factor of \(i\). Its diagonal
entries before the factor \(2n\) are \((A'^2/(Nm)^2,A^2,0)\), versus
\((0,0,A^2)\) for the \(z\)-polarized shape. The difference vanishes after
summing radii because \(\sum\delta_m=\sum\delta_m/m^2=0\).
Likewise the diagonals of \(\sum_j\Re(\partial_j r\otimes\partial_j r^*)\)
before the same variance factor are
\((A'^2+A''^2/(Nm)^2,(Nm)^2 A^2+A'^2,0)\) and
\((0,0,(Nm)^2 A^2+A'^2)\). The off-diagonals are again zero. The additional
identity \(\sum m^2\delta_m=0\) makes the full tensor match pointwise.
The common oblique and mean contributions cancel from both comparisons.

## Effect on the mean momentum

Write \(C=\langle u'v'\rangle\), and let \(\Delta\) denote the difference of the \(s=+1\) and \(s=-1\) values.
The exact mean equation is \(U_t=\nu U_{yy}-\partial_y C\).
The initial mean and its first time derivative agree. At the initial instant,
the coefficient of \(\epsilon^4\) in \(C_{tt}\) comes entirely from two
applications of the pressure-projected quadratic Euler term. Mean-flow and
viscous operators have one fewer disturbance factor when they replace a
quadratic interaction. Also \(U_{tt}\) has degree at most three at this
instant, so the diffusion term in \([\epsilon^4]U_{ttt}\) vanishes. Therefore

\[
[\epsilon^4]\Delta U_{ttt}=-\partial_y[\epsilon^4]\Delta C_{tt}.
\]

To evaluate the leading response, write each modulated mode as three
sidebands. The velocity correction for solenoidality in each ray sideband is
\(O(N^{-1})\). Each Euler interaction at a nonzero fast wavevector has leading
projector equal to its carrier projector and one factor of \(N\). An
interaction whose carrier sum is zero gains no factor of \(N\): by
solenoidality its advective multiplier can use the output wavevector, which
then has only the bounded sideband offset. Such terms contribute at most
\(O(N)\) to the unscaled curvature.

Gaussian pairing in the quartic term leaves products of two carrier
variances. A pure ray contribution to this stress is zero by reflection in
\(x\), since the ray ensemble is invariant and \(uv\) changes sign. The
single oblique plane wave has zero self-advection. For the mixed terms, the
leading operator on each sideband is the homogeneous pair operator. Summing
the two ray envelopes in each product gives \(A^2\), while the oblique
envelope is constant. It follows, pointwise in \(y\), that

\[
N^{-2}[\epsilon^4]\Delta C_{tt}
\longrightarrow \Gamma A^2,\qquad
\Gamma=2\sum_m\delta_m\,g(m)=24080/8019 ,
\]

where \(g(m)=-24m^2(m^2-3)/(m^4+2m^2+9)\) is the exact homogeneous
pressure-projected exchange response. The convergence also holds after
differentiation in \(y\): the surviving terms have bounded Fourier support
from sideband offsets, because Wick pairing cancels the fast carrier sums.
Thus the normalized quartic mean response tends to
\(-\Gamma(A^2)'\). At \(y=\pi/2\), this is \(\Gamma/2\), a positive change
in the mean streamwise velocity third time derivative for plus relative to
minus.

## Independent check and scope

The [validation script](../../validation/turbmom_polarization_wake.py) applies
the projected Fourier convolution twice to the actual sidebands. It bypasses
the homogeneous pair formula when computing the finite-\(N\) response. In
each ray–oblique pair, the two carrier phases can be changed independently by
translations in \(x,z\), so the horizontally averaged response is phase
invariant. With both pure contributions zero, the surviving term is linear
in each amplitude variance and can be calculated with unit magnitudes.
The predicted first complex Fourier coefficient of the normalized stress
curvature is \(\Gamma/4=6020/8019\). At \(N=128\) the direct calculation
gives 0.750691421, with an absolute error of \(2.563\times10^{-5}\).

The provable distinction is the quartic, short-time contribution to the mean
of a nonuniform wake. The two ensembles may differ in other initial
statistics, including individual sideband energies, and the lower-degree
response need not agree beyond the first mean time derivative. The example
does not establish a universal spreading rate, a long-time effect, or
publication priority for the construction.


## Judge audit qualifiers (added at import, 2026-12-12)

Judge AUDIT report 1 on the imported notes ([report](judge/phase_import_notes_audit.md)): UPHELD WITH LIMITS. The
headline numbers reproduce from an independent implementation. Common scope: this is a statement about maps from
instantaneous reduced statistics to stress or its time derivatives, over all admissible initial states. It says nothing
about whether the states a statistically stationary flow visits are restricted enough to make such a map exact, nothing
about late-time or finite-amplitude turbulence, and it does not show that a rule taking geometry, fluid properties and
forcing as inputs fails on the benchmark flows. No priority is claimed.
- Only the ε⁴ coefficient is isolated. The ε² terms in U_tt and U_ttt may already differ between the two ensembles (as
  noted above), so the nonlinear polarization response is not shown to be the only difference. The numerical check
  covers only the cos y Fourier coefficient.
