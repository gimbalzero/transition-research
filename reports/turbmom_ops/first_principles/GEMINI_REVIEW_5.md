# Review of the outside derivation (reply 5, 2026-12-14)

The reply was pasted by the owner and is not stored verbatim; its equations are (130)-(160). It is untrusted until
checked.

## Checked
- **(141) -> (142)-(143), the rapid-distortion limit: PASS (fp38, symbolic).**
  - With U = ln(xi), the corrected linear Lagrangian operator reproduces the inviscid Orr-Sommerfeld equation
    exactly. The extra Delta-commutator terms from the log profile cancel against the rapid pressure.
  - It reproduces the Squire equation exactly.
  - So the non-normal transient growth is in the closure exactly.
- **(147)-(148), the solver fix: sound on paper.**
  - It is backward-Euler pseudo-time with a shifted Lyapunov operator.
  - Re(mu_a + mu_b*) >= 2, so the operator is invertible at every theta, including pi/2.
  - The approximate damping matrix only preconditions: at a fixed point the residual terms cancel, so the stationary
    equation is recovered exactly.
- **(136)-(137), the shear-distortion kernel: the ill-defined delta and the division by beta_1 are gone.**
  - It is built from the three exact O(lambda) perturbations of the flow map: the displaced point, the displaced
    source point with U'(Y), and the Jacobian.
  - Horizontal Galilean invariance holds, because the horizontal derivative components cancel.
  - Its structure is plausible. The full index algebra is not checked here.
- **(154)-(156):** the conjugation slip in the discrete vertex is corrected, and the continuum skew-symmetry argument
  is standard.
- **(157)-(160):** the tau quadrature is consistent with the map to infinity. The out-of-range extrapolation is
  stated as an ASSUMPTION, with an insensitivity test.

## Not checked, and checkable only by implementation
- **The corrected Sigma^(S) (140), Sigma^(L) (110)-(111), H (112) and T (114)-(115):** about 15 tensor expressions
  with phases, sheared derivatives and four-fold coordinate integrals. Writing them is not evidence they are right.
  In five replies the errors found were about one per few equations: a delta of zero, a division by zero, a missing
  conjugate, a quadrature slip, an unused derivative, and a singular solver.
- **The homogeneous-shear limit (150)-(153)** is now written out, but not checked.

## Where the paper stage stands
- The system is now complete as written: every term has a formula, and the one truncation is first-order
  renormalised LRA.
- Its exact limits that have been tested pass:
  - isotropic K_o = 1.73 (fp36);
  - rapid distortion (fp38);
  - the projector and Green function (fp37).
- What paper cannot settle:
  - (a) whether the remaining expressions are free of algebra slips;
  - (b) whether the fixed point exists and stays realizable;
  - (c) the value of kappa.

  (a) is settled by implementing the operators alone and testing them, with machine checks of seconds to minutes
  that the owner's rule allows:
  - energy conservation on random fields (124);
  - the isotropic limit reproducing fp36;
  - the homogeneous-shear rapid-distortion growth;
  - the homogeneous-shear LRA limit.

  (b) and (c) need the solve itself, which the owner's rule does not allow.

## Addendum (fp40, machine check)
- Damping (14)/(115) has one Q too many (Q_p W Q_p). It breaks energy conservation (-0.26 of scale) and scales as
  Q^3. The standard form, built independently, conserves energy to 1e-12.
- (10) omits psi^(1) acting on -<Pi>. This term is zero in the log layer and nonzero in the buffer layer.
- Sigma^(L) and H remain unverified: no independent reference exists yet.

## Addendum 2 (fp41, exact-relabelling check)
- (150), after the projector, is correct (2.5e-8).
- The local part of (110)/(151) is wrong. The source x-derivative must act at q_x = k_x - alpha_1, not k_x, and
  there is a spurious factor i. The exact values are -31.2, 64.9, -45.2; the reply gives 50.9i, -37.8i, 32.9i.
- (108)-(109) omit the shear weight S_ac in the displacement. This term is O(1) in the log layer.
- The published LRA in homogeneous shear (YoshidaIshiharaKaneda2003) has no Sigma^(L) and no H.
