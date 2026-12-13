# Review of the outside derivation (reply 1, 2026-12-13)

The owner pasted the reply into the session. It is not stored verbatim: its equations were lost in the paste, and many
displayed formulas are missing. Treated as untrusted until each step is checked. Summary of the reply, then the check.

## What it proposed
- **The route:** Kaneda's LRA written directly in the bounded channel (ILRA), then made realizable and Markovian
  following Bowman & Krommes (R-MLRA).
- **Exact claims:**
  - the Helmholtz-Leray projection in the channel;
  - a Lagrangian position function advected by the full velocity;
  - because the velocity is zero at the walls, parcels never cross them, so the wall conditions of the Lagrangian
    fields are fixed by Navier-Stokes;
  - sweeping by the mean flow and by the fluctuations cancels exactly along trajectories.
- **Two assumptions:**
  - A1: first-order renormalised truncation;
  - A2: realizable Markovianisation, Theta = int exp[-(Gamma_k^H + Gamma_p^H + Gamma_q^H) tau] dtau.
- **The log layer:**
  - claims invariance under y -> cy, k -> k/c, U' -> U'/c;
  - after scaling the fluctuations by kappa/u_tau, a parameter-free fixed point gives a number I, with
    kappa = sqrt(I) from -<uv> = u_tau^2;
  - B from matching to the sublayer.
- **An estimate:** kappa = (3 a1 K_o)^(3/2) / (k0 y), with a1 = 0.155 and a wall-blocking wavenumber
  k0 y in [pi/2, pi/sqrt 2], giving kappa in [0.32, 0.46], "central" 0.40 +- 0.07.
- **Its self-audit:**
  - the Markovianisation is a structural choice and could move kappa by 10-20%;
  - the buffer layer, and so B, is not trustworthy;
  - the closure is quasi-Gaussian and misses the non-Gaussian near-wall cycle;
  - kappa is not closed-form.

## Check
1. **Two real corrections to our file, accepted** (DERIV_CHANNEL_CLOSURE.md, lines 19, 31, 39):
   - The mean balance nu U' - <uv> = u_tau^2 (1 - y/h) holds with y measured from a wall at y = 0. Our text had the
     walls at y = +-h, which was wrong.
   - In the d psi/dt = A psi + f form, the v-part of f contains Delta^-1, so it is nonlocal in y (the pressure).
2. **The wall argument for LRA is the useful new point.**
   - No-slip gives zero velocity at the walls. So the Lagrangian position function maps the domain onto itself, and
     wall points stay fixed.
   - The Lagrangian fields then need no extra wall conditions. That answers the free-choice problem of the test-field
     model (sec. 7, T4) for this route.
   - Status: plausible and checkable on paper. Not yet checked here.
3. **The central LRA step is asserted, not derived.**
   - Step 5 (the ILRA equations) is written schematically, and the displayed equations are missing.
   - "Unique lowest-order truncation" is a claim without proof.
   - The fluctuation-dissipation relation Q = G R, "exact within ILRA", is plausible for LRA (Q and G obey the same
     equation) but unverified for a bounded domain.
   - Whether K_o = 1.72 survives the Markovianisation of step 6 is not shown. The Markovian LRA may give a different
     K_o.
4. **The log-layer logic is right in structure.** With U' = u_tau / (kappa y) fixed, the equilibrium amplitude is set
   by the balance of production and transfer. So -<uv> / (y U')^2 is a pure number of the closure, and
   kappa = sqrt(I). This is exact given scale invariance and a unique fixed point. Neither existence nor uniqueness is
   shown.
5. **There is an inconsistency in its wall condition.** It requires finite horizontal variance at the wall in the
   h -> infinity log layer. Attached eddies give u'^2 ~ ln(h/y) (fp32), which diverges as h -> infinity. The stress
   and the gradient-based damping converge (fp32), but the covariance itself does not. The self-similar problem must
   allow a k_h^-1 range in uu and ww. Its stated boundary condition is therefore wrong, or it needs an outer cutoff.
6. **The kappa estimate is not a prediction (fp34, symbolic, reproduces its algebra).**
   - kappa = (3 a1 K_o)^(3/2) / (k0 y) is exact given its inputs.
   - But k0 y, where the k^-5/3 range is cut, is chosen, and kappa is inversely proportional to it. The range
     [pi/2, pi/sqrt 2] gives 0.455-0.322.
   - The "central 0.40" corresponds to k0 y = 1.79, picked inside that range.
   - The argument is the classic dimensional estimate, not the closure's eigenvalue.
   - Its "blind prediction" formulas were lost in the paste. The claimed peak of the premultiplied v spectrum at
     k_h y = 1.6 +- 0.3 could be checked against committed channel spectra, but that is not done here.

## Verdict
Not a solution.
- **What it gives:** a clear plan, and one strong argument. LRA's fluid-following frame makes the wall conditions
  automatic, so the only remaining choices are A1 (truncation order) and A2 (the realizable Markovian form).
- **What it does not give:** the ILRA equations, a proof that the constant is free after A2, or a kappa from the
  closure.
- **Next, on paper:**
  - (a) write Kaneda's LRA steps for the channel and check, line by line, where homogeneity in y was used;
  - (b) check whether Q = G R holds in the bounded domain;
  - (c) fix the log-layer boundary condition (point 5).
