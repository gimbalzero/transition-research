# Version 2: loss and return under rotation, and candidate Y's local rate

**Status:** paper work of 2026-12-22, second part of [v2_foundation.md](v2_foundation.md) (that page is under review and is not changed). No comparison with
data. Algebra: `validation/turbmom_v2_nonlinear_identities.py` / `.log` (T1 to T9). Judge on 576fbc1: **UNSOUND as written** (`judge/v2_screen_and_nonlinear.md`, coordinator's branch); this
is the corrected text, not judged again. Section 6 lists the changes.

## 0. Answer

1. **Rotation weakens the loss and the return together.** In the triad equations it enters as one factor on the whole transfer. The effect starts at
   second order for weak rotation and leaves a rate proportional to 1/Omega for strong rotation.
2. **For pure rotation a form without a new constant exists** (section 2), given five closure choices. With shear it is only sketched. So A3 ("the rate does not contain rotation") is not
   forced and can be replaced.
3. **What weaker loss does to the pipe is not known.** For the one eddy family worked out, less loss can raise or lower the stress ratio, depending on the rates and on how the ratio is formed (section 2b).
4. **A2 (isotropic return)** contradicts an exact limit only as Omega/h goes to infinity, where the return itself vanishes. That is no reason to drop A2 at moderate rotation.
5. **The factor of three in N3 keeps its strength,** as evidence against D's nonlinear part as a whole (A2, A2b or A3). It doesn't say which (section 3).
6. **Y's local rate has a definition with gaps, not a derivation** (section 4).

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
B4: directions are weighted isotropically. B5: one mean rate serves all directions.
B1 is standard. B2 is the direct-interaction or test-field type of choice and removes the constant. B3 is a simplification.

The transfer in each triad is multiplied by **m/(m^2 + D^2)** instead of 1/m (T3). It multiplies the whole triad, so loss and return change by the same factor and energy stays conserved.

With one mean loss rate h, and h0 its value without rotation:

    h = (3/2) h0^2 < m/(m^2 + D^2) >,   m = 3h/2,   D = 4 Omega n_3        (n_3: direction cosine of the third eddy)

| Omega/h0 | 0.05 | 0.1 | 0.2 | 0.5 | 1 | 2 | 5 | 20 |
|---|---|---|---|---|---|---|---|---|
| h/h0 | 0.997 | 0.988 | 0.955 | 0.781 | 0.517 | 0.285 | 0.117 | 0.0294 |

- **Weak:** h/h0 = 1 - (32/27) (Omega/h0)^2. **Strong:** h/h0 = (3 pi/16) h0/Omega = 0.589 h0/Omega, carried by near-resonant triads. The powers follow
  from B1 and B2; the numbers depend on B3 to B5. All of this is for pure rotation.
- **Constants:** none beyond h0, which is candidate D's c_s eps/k. *Caution:* the scale equation still has none of this rotation effect.
- **Return.** It goes to the other two eddies of the triad, with the same factor, so it is not isotropic: at strong rotation little reaches n_z = 0 from elsewhere.
  An isotropic return is therefore wrong in the limit, where little returns at all. At moderate rotation this is no argument against it.

**With shear or curvature** a single Omega is not enough, and "which rotation" would be a choice (frame or absolute). The form that avoids it uses the
exact linear operator of each of the three eddies:

    response of the triad = integral over t of exp(-m t) G_k(t) G_p(t) G_q(t)

It is frame independent, reduces to the factor above in pure rotation, and adds no constant. It also changes **plain shear**, so c_s would have
to be fitted with it in place.
- *Does it converge?* For single modes only; the average over triads is not shown. The mode equation (E8) is w'' = -Q w/k^2 with k^2 growing as t^2 for any mode that turns, so its growth is in the end a power of t and the
  integral over time converges for every m > 0. In plain shear Q = 0 and it always does. Only never-turning modes can grow exponentially (Q < 0: rolls on a destabilised wall); there it needs m larger than the
  sum of the growth rates.

## 2b. The pipe's long-lived eddies

Eddies along the total mean shear are never turned (E4). Their wave vectors fill the plane of r and the third direction, and triads among them stay in it.
- **Frequency:** w0 k_p/k, with w0^2 = 2 Omega A [1 + 2 Omega A/(S^2 + A^2)] and k_p the wave number along the third direction (T8). This has the form of an inertial wave, with w0 in place of 2 Omega.
- **Resonance factor:** m/(m^2 + D^2) with D the sum of three such frequencies. Loss and return among these eddies fall once w0 exceeds m, as in pure rotation. The average over their triads is not computed.
- **Stress of the elongated ones (k_r = 0), loss h, isotropic feed I (T7, T9), G^2 = S^2 + A^2, a = 2 Omega A/G:**

      <u_r u_e> = -G I/(h^2 + 4 w0^2)          <u_r u_e>/<u_r^2> = -G h/(h^2 + 2 a G + 4 a^2)

- **Effect of a smaller h on the second ratio** (the measure used in S-V2-1): it falls if h^2 < 2 a G + 4 a^2 and rises otherwise. Per unit energy the ratio also falls for h < G with no
  rotation at all, so this is not an effect of the oscillation. My earlier reading, "less stress because they oscillate", is withdrawn.
- **The extra loss a one-point model would infer** from the second ratio is 2 a (G + 2 a)/h, not 4 w0^2/h as I first wrote.

*Limits.* One family of eddies, h equal for all. No net effect in the pipe is claimed. S-V2-1, which sums all eddies with a fixed h, failed.

## 3. What N3 can and can't tell

- **N3 stands.** I had argued that it is weaker because the rotating and non-rotating runs enter with different measured states. The judge reran the committed model with the measured entry
  anisotropies: exit rotation effect 0.120 and 0.128, against 0.121 and 0.128 with a common start and 0.037 and 0.039 measured. The model forgets its start. **My argument was wrong.**
- **It is evidence against the nonlinear part as a whole:** isotropic return (A2), the direction dependence of the loss (A2b) or its blindness to rotation (A3).
- *Why it can't name one.* If the loss rate h were equal in all directions, with a share f returned isotropically, stress ratios would change by -h f (C - C_isotropic) and see only the product h f (T5). D's rate depends on
  direction, so this holds for D only roughly; one stress ratio per duct still can't separate three assumptions.
- *What would:* data by direction, or the energy decay beside the stress ratios. In decaying rotating turbulence there is
  no production, so the decay gives the net loss alone, while the ratios give the loss times the isotropic share.

## 4. Candidate Y's local rate

**The difficulty.** A rate "at height y for eddies of size 1/K" needs place and size at once. Horizontal wave numbers give no vertical size, and in
2-D and 3-D flows there are no homogeneous directions, so a definition that uses them fails R11.

**A definition that works in any geometry.** Take the Stokes operator of the domain (no slip, no divergence). Its eigenvalues K^2 order motions by
size, walls included, and in open space K is |k|. Let P_b be the projection on the octave b of K. From the two-point state C:

    s_b(x)^2 = strain variance at x of all motions of size K up to octave b                    (from P C P and its gradients at y' = y)
    loss:    dC/dt = -(H C + C H),    H = c_d sum_b (P_b sqrt(s_b) P_b)^2
    return:  F = sum_b P_b g_b(x) P_b,    g_b(x) >= 0; formula below

| Property | Holds? |
|---|---|
| C stays positive | yes: the loss is a congruence, and each term of F is positive |
| energy conserved, except what viscosity takes | in total, yes. **Locally, no:** the energy removed at a point can be negative (the judge: in 354 of 500 random states) |
| no slip and no divergence kept | yes, both are built into P_b |
| no wall distance, no preferred axis, no flow label | yes |
| log layer: rate of order u_tau/y | by scaling, if s_b converges at small K (not shown) |
| open space: a loss with isotropic return, at the turnover rate of the size class | yes. It is **not** candidate D: it has no factor 3 n.R.n/q^2 |

(H is positive: random finite example, T6, and by construction.)

**A formula for g_b.** Since the local removal can be negative, g_b can't be set by it. One choice that stays positive: let L_b = 2 tr[(P_b sqrt(s_b) P_b)^2 C] >= 0 be the energy lost by octave b in the
whole layer, and E_b = r L_b + (1 - r) L_(b-1) what it receives. Then g_b(x) = E_b w_b(x) / integral of w_b(x) P_b(x,x), with w_b = s_b times the local energy of octave b. It conserves energy in total, but moves
some of it across the layer at once. That is a new assumption, not judged.

**What is not unique.** The octave, to begin with. With infinitely narrow bands P_b g(x) P_b no longer knows where it is; with one wide band it no longer
knows size. No limit removes the choice. It is one **chosen** number, and results must be shown for half and double.

**Count:** c_d and r fitted; chosen: the width of the octaves, where they start, transfer to the next octave only, and the weight w_b. **3 numbers is a lower bound.** r and c_d would be set on decay and homogeneous shear.

**Not solved.**
- Whether s_b converges; the value of kappa.
- Rotation: the factor of section 2 needs the direction of each eddy, which has no meaning near a wall. The operator form (three propagators) does, at a much higher cost.
- It inherits the known fault of isotropic return: too much streamwise and too little wall-normal energy (I24's prior art).
- Cost: all sizes down to the viscous ones are carried. High Reynolds numbers need a cut-off, which is one more closure.
- Published quasi-linear runs with no given mean flow report kappa 0.71 and 0.77 (Bretheim et al., as read by the prior-art agent).
- LRA-T is a derived version of the same object and gave kappa 1.43 to 1.93. I know of no reason why this cruder form should do better by itself; it has two fitted
  numbers where LRA-T has none.

## 5. What this changes

| Item | Before | Now |
|---|---|---|
| A3 | rotation-blind, unavoidable | replaceable without a constant in pure rotation, under B1 to B5; with shear only sketched |
| A2 | suspected | still only suspected |
| N3 | the main practical threat | unchanged: still the main practical threat |
| Y | a direction | a definition with gaps, at least 3 numbers; kappa is still the test (S-V2-2) |
| Pipe | - | no net effect claimed; the linear screen with a fixed rate failed (`b1d/screen_v2_1.md`) |
| Odds on the foundation page | - | lowered there after S-V2-1 |

## 6. Changes after the ruling

| Finding | Change |
|---|---|
| 1 | B4 and B5 listed; strong limit exact (3 pi/16), quadrature replaced by the exact average |
| 2 | A2 not called contradicted at moderate rotation |
| 3 | the reading of the long-lived eddies withdrawn; ratio and inferred loss corrected and checked (T9); convergence limited to single modes |
| 4 | N3 restored; the statement on ratios limited to a rate equal in all directions |
| 5 | Y: local removal, a formula for g_b, the hidden choices, not D's limit |

**Limits.** Waleffe (1992, 1993), Greenspan (1969) and Cambon & Jacquin (1989) are used from memory. Rubinstein & Zhou (2004), a reduced eddy viscosity for this pipe from two-point closure, is closed; no open copy was found and it is not read.
Zhu et al. (2019, abstract) needed a return-to-isotropy hybrid for growth in plain shear, so A2 is under pressure without rotation as well.
The coefficients and the resonance statement were re-derived (T1, T2). Prior art: `ideas/v2_foundation_prior_art.md` on the coordinator's branch. HOM12 numbers were read in committed logs; no new comparison was made.
