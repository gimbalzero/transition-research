# Review of the outside derivation (reply 3, 2026-12-13)

The reply was pasted by the owner and is not stored verbatim; its equations are (67)-(93). It is untrusted until
checked.

## Checked by machine
**TASK 0, kernel normalisation: PASS (fp36, quadrature, 2 s).**
- Solved its stationary two-time LRA response equation (71) with no Markovian step. The response g(s) decays more
  slowly than the Gaussian, as it says: g(1) = 0.667 against the Gaussian's 0.590.
- Built the triad time (72)-(73) from g, and put it into the same isotropic flux integral as fp28.
- The plumbing reproduces EDQNM with lambda = 0.4918: K_o = 1.7202, against fp28's 1.7200.
- **The two-time LRA gives K_o = 1.7303.** Changing the quadrature moves it 0.3%. Kaneda's published value is about
  1.72 (from memory, unverified).
- So kernel (27), and the response-equation form, are right to within 0.6%.
- Consequence: the earlier K_o shifts under Markovianisation (3.10 for form A, 2.28 for form B; fp35) were computed
  with a correctly normalised kernel. So Markovianising really does move the constant by a factor of 1.3-1.8.

## Checked on paper
- **C4 (advection velocity): removed. The argument is sound.**
  - Labels advected by the fluctuation alone are not fluid parcels. Under a boost U -> U + U_0, the field moves past
    them, so the "Lagrangian" velocity decorrelates by U_0 sweeping. That breaks Galilean invariance, and in the log
    layer it breaks dilation invariance, through the arbitrary constant in U = (u_tau/kappa) ln(y/y_0).
  - Total-velocity labels are the physical fluid-particle frame. Their mean-shear phase exp[i cos(theta) ln(xi/xi')
    tau_hat] depends only on height ratios.
- **C2 and C3 (Markovianisation, Theta form): removed in principle.** The stationary two-time system (86)-(90) needs
  neither, and only the two-time form passes both exact limits: rapid distortion, and the O(tau^2) short-time
  behaviour. This follows if (86)-(90) are what they claim.
- **C1 (shear FDT): removed in principle.** H_k and Sigma^(L) are kept. But they are not written explicitly:
  - (18) is a schematic "<delta/delta f [...]>^(2)";
  - (20)/(90) leaves contractions implicit.
  Until written out, the closed problem cannot be coded or checked.
- **Realizability:** the reply concedes, with an argument, that two-time ILRA has no stochastic representation, and
  that positivity can fail under non-normal shear. It is to be checked at the fixed point. If it fails, the closure
  fails, and there is no repair that does not introduce a choice.
- **Assumptions it does not list:**
  - the inviscid wall-side matching (46): complete similarity of the overlap layer, independent of the sublayer;
  - the O(lambda^2) truncation itself.

## Verdict
Real progress.
- The route is now **constant-free, and choice-free up to one named truncation (first-order renormalised LRA)**,
  conditional on:
  - (a) explicit forms of Sigma^(L) and H that pass the exact checks;
  - (b) realizability holding at the fixed point;
  - (c) the inviscid overlap assumption.
- The isotropic constant is no longer imported: the closure produces K_o = 1.73 itself (fp36).
- **Still missing before any solve:** fully explicit vertices for Sigma^(S), Sigma^(L) and H in the (v, eta)
  similarity form, with their Rogallo phases, written out to the level of code.
- **Exact checks those must pass on paper:**
  - the homogeneous isotropic limit must reproduce (71);
  - the homogeneous shear limit;
  - energy conservation of the triads, checked numerically on random fields;
  - the rapid-distortion limit.
