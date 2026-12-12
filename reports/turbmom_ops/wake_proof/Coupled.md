# Phase generation in unforced, mutually interacting modes

## Search criterion before construction

Use periodic incompressible Navier–Stokes with positive viscosity. Seek
two ensembles with independent uniform phases, identical full single-mode
laws and identical total energy and dissipation in every realization. Vary
only the joint distribution of amplitudes. Test whether a signed triple
can acquire opposite initial slopes AND an off-diagonal Reynolds stress
opposite nonlinear curvatures. Include all generated modes, nonzero pressure,
noncoplanar support and two-way interaction. Require a positive time
interval for the sign difference in the untruncated equations.

This is a constructive search using exact evolution, no data or fitted
coefficients. Candidate selection is exploratory. Check any selected
example independently before treating it as a counterexample.

## Selected case and test before independent verification

The exploratory pair calculation in search_coupled.py returned these
vectors in order p,q,r,s (r=p+q). Columns are k and a_k.

    ( 1, 1, 0)    (2,−2,−1)
    (−1, 0, 1)    (0, 3, 0)
    ( 0, 1, 1)    (1,−2, 2)
    ( 1,−1, 0)    (2, 2,−1)

Set u_k(0)=a_k A_k exp(iθ_k) plus conjugate modes, with independent
uniform angles independent of all amplitudes. In ensemble I choose
A=(2,2,1,1) or (1,1,2,2) with equal probability. In II use (2,1,2,1)
or (1,2,1,2). No forcing. Set viscosity ν=10⁻⁶, period 2π.

Predict T = Im E[(a_p·u_p)(a_q·u_q) conjugate(a_r·u_r)] / 81
has initial slopes 135 and −54. For S = E spatial_mean(u_x u_y),
predict the t² coefficients of S−S(0)exp(−4νt) are 34 and −398.
At t=10⁻⁶ predict positive T and S−S(0) in I and both negative
in II. Include pressure and all modes. The first search attempt
had a sign error on the difference-wave return to q, exposed by a
nonzero energy trace. Selection used the corrected search only.
