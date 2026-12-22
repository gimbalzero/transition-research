# Version 2: loss and return under rotation, and candidate Y's local rate

**Status:** paper work of 2026-12-22, second part of [v2_foundation.md](v2_foundation.md) (that page is under review and is not changed). No comparison with
data. Algebra: `validation/turbmom_v2_nonlinear_identities.py` / `.log` (T1 to T8). Not judged.

## 0. Answer

1. **Rotation weakens the loss and the return together.** In the triad equations it enters as one factor on the whole transfer. The effect starts at
   second order for weak rotation and leaves a rate proportional to 1/Omega for strong rotation.
2. **A form without a new constant exists** (section 2), given three closure choices. So A3 ("the rate does not contain rotation") is not
   forced and can be replaced.
3. **It makes loss smaller, not larger, in the rotating pipe.** But for the long-lived eddies there, less loss means **less stress per unit energy**, because they
   oscillate (section 2b). The stress is lost by oscillation, a linear effect, and the weaker loss strengthens it. My first version of this page missed that.
4. **A2 (isotropic return) also breaks** at strong rotation: exact resonance forbids any return to eddies uniform along the axis.
5. **The factor of three in N3 can't tell A2 from A3** (section 3).
6. **Y's local rate can be defined in any geometry, but not uniquely.** It needs one chosen resolution in size (section 4).

## 1. The exact triad equations with rotation

Helical modes, amplitude a_k with sign s_k, triad k + p + q = 0, pure rotation Omega about z (Waleffe's form):

    da_k/dt = -i 2 Omega x_k a_k + sum g (s_q q - s_p p) a_p* a_q*          x_k = s_k k_z/k

| Statement | Standing |
|---|---|
| Each triad conserves energy and helicity | exact, T1 |
| The third moment turns at D = 2 Omega (x_k + x_p + x_q) and is otherwise fed by fourth moments | exact |
| At D = 0 the coefficients are proportional to (x_k, x_p, x_q). A mode with k_z = 0 then gets nothing from, and gives nothing to, modes with k_z not zero | exact, T2; known (Waleffe, Greenspan) |
| Reversing Omega changes no rate if the turbulence is mirror symmetric | exact symmetry, so the first change is of order Omega^2 |

With shear the last line does not hold: Omega and S together have a sense.

## 2. Closing it

**Published form.** Mahalov & Zhou (ICASE 95-72, 1995; pages 8 to 19 read): the triple relaxation time from EDQNM for each combination of signs is mu/(mu^2 + D^2) apart from
oscillating and decaying terms (their eqs 4.4 to 4.7), with mu the eddy damping, not changed by rotation. The denominators are printed with (phi +- psi +- chi)^2 Omega^2 while
the numerators carry 2 Omega; their own integral (4.3) gives (2 Omega)^2, so I take the print to be a slip. They then assume an isotropic spectrum. They cite Cambon & Jacquin's EDQNM2 for the same
choice. So the factor below is **not ours (N1)**. What is added here is B2, the reduction to direction, and section 2b.

**Can it be a function of direction alone?** D depends on the three directions only, never on size: that part is exact. Which triads occur, and with what weight, depends on
the size ratios. So not exactly; one assumption on sizes (B3) is enough.

**Assumptions.** B1: fourth moments are taken as Gaussian and their remainder as a decay m of the third moment (EDQNM). B2: m is the sum of the
three modes' own loss rates, m = (h_k + h_p + h_q)/2, not a separate rate. B3: the three eddies have equal size.
B1 is standard. B2 is the direct-interaction or test-field type of choice and removes the constant. B3 is a simplification.

The transfer in each triad is multiplied by **m/(m^2 + D^2)** instead of 1/m (T3). It multiplies the whole triad, so loss and return change by the same factor and energy stays conserved.

With one mean loss rate h, and h0 its value without rotation:

    h = (3/2) h0^2 < m/(m^2 + D^2) >,   m = 3h/2,   D = 4 Omega n_3        (n_3: direction cosine of the third eddy)

| Omega/h0 | 0.05 | 0.1 | 0.2 | 0.5 | 1 | 2 | 5 | 20 |
|---|---|---|---|---|---|---|---|---|
| h/h0 | 0.997 | 0.988 | 0.955 | 0.781 | 0.517 | 0.285 | 0.117 | 0.029 |

- **Weak:** h/h0 = 1 - (32/27) (Omega/h0)^2. **Strong:** h/h0 = about 0.58 h0/Omega, carried by near-resonant triads. The powers follow
  from B1 and B2; the numbers 32/27 and 0.58 depend on B3.
- **Constants:** none beyond h0, which is candidate D's c_s eps/k. *Caution:* the scale equation still has none of this rotation effect.
- **Return.** It goes to the other two eddies of the triad, with the same factor, so it is not isotropic: at strong rotation little reaches n_z = 0 from elsewhere.
  An isotropic return therefore contradicts an exact limit.

**With shear or curvature** a single Omega is not enough, and "which rotation" would be a choice (frame or absolute). The form that avoids it uses the
exact linear operator of each of the three eddies:

    response of the triad = integral over t of exp(-m t) G_k(t) G_p(t) G_q(t)

It is frame independent, reduces to the factor above in pure rotation, and adds no constant. It also changes **plain shear**, so c_s would have
to be fitted with it in place.
- *Does it converge?* The mode equation (E8) is w'' = -Q w/k^2 with k^2 growing as t^2 for any mode that turns, so its growth is in the end a power of t and the
  integral converges for every m > 0. In plain shear Q = 0 and it always converges. Only never-turning modes can grow exponentially (Q < 0: rolls on a destabilised wall); there it needs m larger than the
  sum of the growth rates.

## 2b. The pipe's long-lived eddies

Eddies along the total mean shear are never turned (E4). Their wave vectors fill the plane of r and the third direction, and triads among them stay in it.
- **Frequency:** w0 k_p/k, with w0^2 = 2 Omega A [1 + 2 Omega A/(S^2 + A^2)] and k_p the wave number along the third direction (T8). This has the form of an inertial wave, with w0 in place of 2 Omega.
- **Resonance factor:** m/(m^2 + D^2) with D the sum of three such frequencies. Loss and return among these eddies fall once w0 exceeds m, as in pure rotation. The average over their triads is not computed.
- **Stress of the elongated ones (k_r = 0), loss h, isotropic feed I (T7), G^2 = S^2 + A^2:**

      <u_r u_e> = -G I/(h^2 + 4 w0^2)          stress over energy = (h G/2)/(h^2 + 4 w0^2 + G^2)

  Without rotation the first is -G I/h^2. So rotation cuts the stress at given feed and loss by 1 + 4 (w0/h)^2, with no constant beyond h.
- **Lower h then lowers the stress per unit energy** when h^2 < G^2 + 4 w0^2. A one-point model would record this as an extra loss of u_r u_z of 4 w0^2/h, although nothing is lost faster.

*Limits.* One family of eddies; the others, amplified or sheared, are not in this formula. h is taken equal for all. The pipe data were known when it was written, and no number is compared.

## 3. What N3 can and can't tell

Let each eddy lose energy at rate h; a fraction f comes back isotropic, a fraction e goes to small scales, the rest comes back in the eddy's own shape.
Then, apart from an overall decay that cancels in stress ratios, the state changes by **-h f (C - C_isotropic)** (T5).
- Stress ratios see the **product h f** only. A lower rate (A3) and a less isotropic return (A2) are the same thing to them.
- The contraction data give one stress ratio. **They can't separate A2 from A3.**
- *Direction:* in the linear limit the contraction drives u_axial^2/q^2 towards zero, with rotation too, because the wave vectors turn towards n_z = 0, where
  rotation stops acting. So a smaller h f moves the rotating case towards more anisotropy. The model was too isotropic, so the sign is right. The size is not computed.
- *A third suspect:* the measured entry state differs between the rotating and non-rotating runs (0.366 and 0.420 in one duct), and the
  model started both from the same state. The factor of three is taken at the exit without correcting for this. **N3 is weaker evidence than I wrote.**
- *What would separate them:* data by direction, or the energy decay beside the stress ratios. In decaying rotating turbulence there is
  no production, so the decay gives h e alone while the ratios give h f: if both fall alike under rotation, A3 is at fault; if only h f falls, A2 is.

## 4. Candidate Y's local rate

**The difficulty.** A rate "at height y for eddies of size 1/K" needs place and size at once. Horizontal wave numbers give no vertical size, and in
2-D and 3-D flows there are no homogeneous directions, so a definition that uses them fails R11.

**A definition that works in any geometry.** Take the Stokes operator of the domain (no slip, no divergence). Its eigenvalues K^2 order motions by
size, walls included, and in open space K is |k|. Let P_b be the projection on the octave b of K. From the two-point state C:

    s_b(x)^2 = strain variance at x of all motions of size K up to octave b                    (from P C P and its gradients at y' = y)
    loss:    dC/dt = -(H C + C H),    H = c_d sum_b (P_b sqrt(s_b) P_b)^2
    return:  F = sum_b P_b g_b(x) P_b,    g_b(x) >= 0 set by the energy removed at x: a share r stays in octave b, 1 - r goes to b + 1

| Property | Holds? |
|---|---|
| C stays positive | yes: the loss is a congruence, and each term of F is positive |
| energy conserved, except what viscosity takes | yes, by the choice of g_b |
| no slip and no divergence kept | yes, both are built into P_b |
| no wall distance, no preferred axis, no flow label | yes |
| log layer: rate of order u_tau/y | by scaling, if s_b converges at small K (not shown) |
| open space: a loss with isotropic return, at the turnover rate of the size class | yes, so its one-point form is candidate D without rotation |

(H is positive: random finite example, T6, and by construction.)

**What is not unique.** The octave. With infinitely narrow bands P_b g(x) P_b no longer knows where it is; with one wide band it no longer
knows size. No limit removes the choice. It is one **chosen** number, and results must be shown for half and double.

**Count:** c_d and r fitted; the octave chosen. **3 in all.** r and c_d would be set on decay and homogeneous shear.

**Not solved.**
- Rotation: the factor of section 2 needs the direction of each eddy, which has no meaning near a wall. The operator form (three propagators) does, at a much higher cost.
- It inherits the known fault of isotropic return: too much streamwise and too little wall-normal energy (I24's prior art).
- Cost: all sizes down to the viscous ones are carried. High Reynolds numbers need a cut-off, which is one more closure.
- Published quasi-linear runs with no given mean flow report kappa 0.71 and 0.77 (Bretheim et al., as read by the prior-art agent).
- LRA-T is a derived version of the same object and gave kappa 1.43 to 1.93. I know of no reason why this cruder form should do better by itself; it has two fitted
  numbers where LRA-T has none.

## 5. What this changes

| Item | Before | Now |
|---|---|---|
| A3 | rotation-blind, unavoidable | replaceable without a constant; in shear only through the three-propagator form |
| A2 | suspected | contradicts an exact limit at strong rotation |
| N3 | the main practical threat | weaker: entry states differ, and it can't name the assumption |
| Y | a direction | defined, with 3 numbers; kappa is still the test (S-V2-2) |
| Pipe | nonlinear part opposes the observed trend | nonlinear part and oscillation work together for the long-lived eddies; net effect unknown |
| Odds on the foundation page | - | unchanged |

**Next, if S-V2-1 is not killed:** the triad average for the long-lived eddies and for plain shear, by mathematics alone.

**Limits.** Waleffe (1992, 1993), Greenspan (1969) and Cambon & Jacquin (1989) are used from memory. Rubinstein & Zhou (2004), a reduced eddy viscosity for this pipe from two-point closure, is closed; no open copy was found and it is not read.
Zhu et al. (2019, abstract) needed a return-to-isotropy hybrid for growth in plain shear, so A2 is under pressure without rotation as well.
The coefficients and the resonance statement were re-derived (T1, T2). Prior art: `ideas/v2_foundation_prior_art.md` on the coordinator's branch. HOM12 numbers were read in committed logs; no new comparison was made.
