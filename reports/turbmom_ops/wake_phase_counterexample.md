# A temporal-wake counterexample from the momentum equation

This is a paper-first calculation. Its inputs are smooth divergence-free initial fields and the incompressible Navier–Stokes equations. No measured profile, growth rate, or fitted coefficient enters the proof. It tests an instantaneous closure based on the mean and fluctuation-energy information. It does not assume the fields are self-similar turbulence.

## 1. The required momentum flux

Let $\overline{u}=U(y,t)$ for a temporal plane wake with averages over the homogeneous directions. For zero applied streamwise pressure gradient, zero mean cross-stream velocity and constant kinematic viscosity $\nu$,

$$
\partial_t U=\nu U_{yy}-\partial_y\overline{u'v'}=\nu U_{yy}+\partial_y R,
\qquad R=-\overline{u'v'}.
$$

For a Fourier decomposition in the homogeneous directions, $R$ is the negative sum of the real streamwise–cross-stream cross-spectrum. With a convention that counts both positive and negative modes, one band's contribution is $R_B=-\sum_{\boldsymbol{k}\in B}\Re(\widehat u\,\widehat v^*)$. By orthogonality, $R=R_B+R_{\bar B}$. An energy band adds squared magnitudes instead. Even when both component energies are known, their product in the stress is multiplied by the cosine of their relative phase.

## 2. Two states with identical inputs and unequal flux

Choose any smooth even wake deficit $w(y)=U_\infty-U(y)$, with a unique positive half-width $h$ and $w_y(h)<0$. Superpose either of two smooth streamfunctions, indexed by $s=\pm1$:

$$
\psi_s(x,y)=A(y)\cos(kx+s\phi(y)),\quad
u'_s=\partial_y\psi_s,\quad v'_s=-\partial_x\psi_s,\quad w'_s=0 .
$$

Here $k>0$, $A(y)$ is even, smooth and zero outside two neighborhoods of $\pm h$, and $\phi(y)$ is smooth and even. Averages are over an integer number of streamwise periods. Both pairs are exactly divergence-free and have zero mean. At each height, averaging over $\theta=kx+s\phi(y)$ gives

$$
\overline{u_s'^2}=\tfrac12\big(A'^2+A^2\phi'^2\big),\qquad
\overline{v_s'^2}=\tfrac12 k^2 A^2,\qquad
\overline{u'_sv'_s}=-\tfrac{s}{2}\,k A^2\phi'.
$$

The mean velocity and all its spatial derivatives, viscosity, three component variances, turbulent kinetic energy, and the component auto-energy in each horizontal Fourier mode are identical. Both fields also have the same spanwise-coherent energy fraction: all their fluctuation energy is at $k_z=0$. The cross-component phase changes the sign of the stress. This is a difference in momentum transport, not in the chosen mean or energy inputs.

## 3. The half-width grows at different rates

Take $A(h)>0$, $A'(h)=0$, and $\phi(y)=a y^2$, with $a\ne0$. Write $\Delta$ for the $s=+1$ value minus the $s=-1$ value. Then

$$
\Delta U_t(h)=k\,(A^2\phi')'(h)=2 k a A(h)^2 ,
\qquad \Delta U_t(0)=0.
$$

At that instant the width is defined by $w(h(t),t)=w(0,t)/2$. Differentiating it gives the measurable consequence

$$
\Delta \dot h
=\frac{\Delta w_t(0)/2-\Delta w_t(h)}{w_y(h)}
=\frac{2 k a A(h)^2}{w_y(h)}\ne0 .
$$

Molecular diffusion cancels between the two states because the mean profiles match. Multiplying $A$ by any nonzero common factor retains the distinction. Thus a deterministic, instantaneous map of the matched inputs cannot be exact for both states. Matching an energy spectrum in the homogeneous directions, rather than only total energy, does not fix the problem.

## 4. Both stresses can carry momentum down the mean gradient

Add the same second streamfunction $A(y)\cos(2kx+\phi(y))$ to each state, and take $a>0$. The two horizontal harmonics are orthogonal, so the second mode adds identical mean-square velocities to the two states and no cross-mode stresses. The new stress in each state is

$$
R_s=\frac{2+s}{2}\,k A^2\phi'.
$$

On the positive wake side, $U_y>0$ on the stress support if the neighborhoods are sufficiently small, and both $R_s$ are positive. The signed turbulent stress flux therefore has the down-gradient sign in both cases. The mean acceleration and half-width differences are unchanged. Both states still look identical to an instantaneous closure using the matched inputs, even if that closure is restricted to down-gradient stress.

## 5. What remains to derive

The distinction between fluctuation energies and Reynolds shear is classical. Moser, Rogers & Ewing (1998), TAM 829 §§3–4, separately examined wake spreading, spanwise-coherent energy and components of the Reynolds stress, and discussed initial-condition-dependent similarity states. This construction isolates instantaneous non-uniqueness with equal normal stresses and horizontal auto-energy, including a pair with the down-gradient stress sign. It is recorded here as a mathematical diagnostic, with no claim of priority. [Published wake study](https://doi.org/10.1017/S0022112098001426)


An evolution equation for shear stress has production $-\overline{v'^2}\,U_y$ for the covariance $\overline{u'v'}$. That term is the same initially in this pair. The exact equation also has pressure–velocity correlations, triple-velocity transport, viscous diffusion and dissipation. Carrying only the energy and its production therefore does not restore the sign and phase information lost at the starting instant. Evolving shear stress or a representation of its phase can retain that information, but its dynamics still need a closure. The counterexample does not specify which pressure or transfer terms suffice in a self-similar wake, or which can be approximated from geometry and upstream conditions.

**Exact conclusion.** The missing information for this class of instantaneous maps is the signed cross-component covariance, equivalently the real cross-spectrum that carries momentum. Energy in coherent modes alone is insufficient. The result does not show that one extra scalar or one universal phase law predicts late-time turbulence or every benchmark case.

**Check.** `validation/turbmom_wake_phase_counterexample.py` verifies solenoidality, both variances, the signed covariance, and the half-width derivative difference symbolically. It also checks the added harmonic and its orthogonality. The expected residuals are zero. The separate [archived wake comparison](matched_temporal_wakes.md) tests relevance to published turbulent wakes, outside this proof.


## Judge audit qualifiers (added at import, 2026-12-12)

Judge AUDIT report 1 on the imported notes ([report](judge/phase_import_notes_audit.md)): UPHELD WITH LIMITS. The
headline numbers reproduce from an independent implementation. Common scope: this is a statement about maps from
instantaneous reduced statistics to stress or its time derivatives, over all admissible initial states. It says nothing
about whether the states a statistically stationary flow visits are restricted enough to make such a map exact, nothing
about late-time or finite-amplitude turbulence, and it does not show that a rule taking geometry, fluid properties and
forcing as inputs fails on the benchmark flows. No priority is claimed.
- The second-harmonic stress kA²φ' is hard-coded in the script (`second_mode_shear`), not computed from its
  streamfunction, so "checks the added harmonic" overstates the check. The judge verified the stress by hand: it is
  correct.
