# Signy's card: what ties a pair to its surroundings (29 December 2026; from the report, shortened by Tyra; `HINT`, by hand, unjudged, nothing run)
V = (v at x, v' at x'), z a third place, Q_kl(z;V) = <u_k u_l(z)|V>, m(z;V) = <u(z)|V>.
## Exact ties
- *Containment:* the average of Q over v' is <u_k u_l(z)|v>, known from the pair (z,x); the same for v'. - *Coincidence:* Q = vv at z = x, v'v' at z = x'. - *No divergence:* of m in z; at x' of <u(x') Q|v> for every v.
- *First degree:* <Q v>, <Q v'> are two-place third averages, so the pressure's work follows from any Q right in first degree. *Second degree:* <Q v v'> is a three-place fourth average; nothing gives it.
- *Shear:* 12 real functions of the wave vector make up the two-place third averages; the steady balance of second averages fixes 3.
**On our pages:** test 1 is weak (any rest right in first degree passes). The Gaussian rest failed because its first degree was wrong; "given both velocities" would fail the same way.

## S1. Nothing three-way beyond what each followed place says alone
*Claim:* apart from the Gaussian product of the two places' influences, what the surroundings know of the pair is a sum: what x says plus what x' says.

    d f2/dt + sum over y = x, x' of [ v_y.grad_y f2 + d/dv_y.( f2 a_y ) ] = 0,    a_y = -grad <p(y)|V> + nu lap_z m (z=y) + drive
    lap_z <p(z)|V> = - d_k d_l Q_kl(z;V)   (at a wall dp/dn = nu n.lap m)
    Q = G + h(v) + h'(v'),   G = m_G m_G + C,   m_G = mean + B (V - mean),   B = <u(z)V> <VV>^-1,   C = <uu(z)> - B <VV> B^T
    h, h' from containment:   h(v) + <h'|v> = <uu(z)|v> - <G|v>,   h'(v') + <h|v'> = <uu(z)|v'> - <G|v'>;   m the same way

One equation for f2, every input a pair chance.
*By construction:* containment, coincidence, first degree, div_z m = 0, symmetry. *Tests 1 to 4 pass* (pressure's work, wall-normal feed, Gaussian start, weak swirls). *5, 6: not shown* (reversible without viscosity). *7:* the patches of T1 defeat it.
*Not forced:* no three-way term (the claim); G as reference off Gaussian; a sum of averages and not of logs (keeps div m = 0); two places.
*Weakest:* no divergence at x' in time from <v v u'> on; Q - mm not surely positive. *Cost between walls:* 10 variables.
*Prediction:* <u_k u_l(z) u_a(x) u_b(x')> follows from two-place averages alone.
## S2. The same claim in the logs
Three-place chances = Gaussian times a factor for each pair. Positive, but loses div_z m = 0. Much dearer.
**Signy's plain answer:** the ties leave the second degree open, and no claim is offered that meets all of them.
