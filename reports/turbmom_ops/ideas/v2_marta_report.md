INVENTOR REPORT  blocker=one-time-exchange-five-demands  commit=9ad4893  (Marta)
All numbers: screen-grade, made-up states, my own scripts in this folder. Not evidence.

## Verdict first
- With noise that does **not** depend on the present state, I could not get demand 3 for general states, and I do not think it can be had (argument, not a proof).
- If the noise **may** depend on the state, the five are not in logical conflict away from nearly one-component states. But then the random model is only a certificate that the classical closure is allowed there. It adds no physics.
- A correction to our last result: its checks 2 and 3 do not test what they say.

## Two things found on the way
**A. "Weak shear" in `turbmom_v2_one_or_two_times.py` includes turning.** `L = a` is a general matrix, so half of it is rotation. It also tests one triad, while roundness is a property of the sum over orientations.

**B. An identity.** Take each wave's state round (r_i times the transverse projector, r_i unequal), symmetric strain S stretching the velocity amplitudes, and f timed at half the mean memory time. Then the timed one-time family equals the classical closure **exactly at first order** after averaging over triad orientations.
Proof: Z (the partners' states) commutes with S, so the sides differ only in the output slot, tr(S m S) against tr(S S m), with m the triad's output tensor; these are equal for symmetric S. Rotation covariance turns that scalar into the whole averaged tensor. Turning gives zero in both.
Numerics with incompressible Navier-Stokes couplings: miss 2e-16.

**The limit, which matters as much:** this leaves out the shear turning and stretching the *wave vectors*. With that included the same family misses by a median 53% (flat spectrum) and order one (sloping spectrum), per triad shape after orientation averaging. A one-time noise reads the state at the waves it couples; the classical closure reads it where they were earlier. My classical side for the wave-vector part is new code, checked by nobody.

## Candidate 1: timed one-time family (the best state-blind one)
**Core.** Swirls work on each other through the motion they shared over the time they held on; on average that is half the memory back.
**Forms (2; 1 more failed).** (a) du = [∫f E_r^H B(E_r u, E_r u) dr] dξ, mean time of f = half that of the memory. (b) One operator X = (H − L/2)^(-1) H^(1/2) on all three members: the same at first order, and it repairs the factor of two of the between-walls page. Failed: a change of variable R -> R + κ<c,s> to absorb the mismatch; the fit puts κ near 0 for general states.
**Mechanism.** A triad's correlation is what was built while the three moved together; pressure and viscosity end it.
**Field form.** Memory computed from R; walls enter through L and H. Operator memory not yet written.
**Constants.** None (timing derived).
**Five.** 1 proof. 2 proof. 3: amplitudes, round states: proof (identity B); wave vectors: **no** (screen); general states: **no** (best fit still 39% off for strain, about 100% for turning); wall operators: unchecked. 4 proof, given H. 5 proof.
**Resembles** the universal Lindblad equation (positive, not identical to its non-positive parent).
**Kills form:** wave-vector miss after integrating over inertial-range triad shapes above 10%. **Kills core:** a round-state wall-operator test where the output-slot symmetry fails at order one.
**Weakest point:** the 53%.

## Candidate 2: noise that reads the state
**Core.** What is random is not a fixed sign. How partners stir a swirl depends on how lopsided the present state is.
**Forms (2).** (a) Noise tensors c^n = any set summing to zero over the three members, chosen so that noise plus drain equals the classical exchange at this R. (b) Explicit ansatz: E_r = [R(earlier waves) R^(-1)]^(1/2) × linear motion, inside the Candidate 1 form. It conserves for any E; I have **not** tested its first-order accuracy.
**Mechanism.** Positivity belongs to the state reached; a mean-field model may use coefficients set by its own averages.
**Test done.** Form (a), amplitude part, two noises: general states with weak or strong shear reproduce the full classical exchange (all orders) to 1e-9. With partners nearly one-component: two of four weak cases miss by 3 to 4%, strong cases by 20 to 40% (may be my solver). Very few samples.
**Field form.** A small convex problem per triad (needed only as a check; R evolves by the classical closure). 2-D/3-D: same, costly.
**Constants.** None; the choice among solutions does not change R's evolution.
**Five.** 1 proof. 2: holds where a solution exists; fails or unknown near one-component states, which walls have. 3: exact by construction there. 4 yes, given H. 5 yes.
**Earlier work of ours:** DERIV_LRA_T 9.22 (positivity checked, not built), with a sharper check.
**Kills form (a):** a proof that a wall-like two-component state has no solution. **Kills core:** such a state reached by the closure with a negative eigenvalue next step.
**Weakest point:** it predicts nothing the classical closure does not.

## Candidate 3: keep the triple correlation as state (gives up demand 5)
**Core.** What pressure has not yet destroyed is a real, present thing: the three-swirl correlation.
**Forms (2).** (a) dT/dt = (L_k + L_p + L_q − H) T + s(R), with R fed by T. (b) The same as partner fields carried by the **same** L, including uniform carrying and wave distortion (this is the fault the judge found in the partner page).
**Mechanism.** The third-moment equation, the fourth-order term replaced by pressure's loss.
**Field form.** A three-wave object; between walls three wall coordinates. Probably not affordable beyond a truncated basis.
**Constants.** None.
**Five.** 1 proof. 2 **not** built in (check only). 3 proof at all orders, waves included. 4 yes (H). 5 **given up**.
**Kills:** negative R from realistic wall states; or cost.
**Weakest point:** positivity is hoped.

## Can the five hold together?
Argument for state-blind noise: its exchange is Σ<c^n_k, Z_i(R) c^n_i>, a symmetric (Gram) form in which the same coefficients serve as giver and receiver. The classical closure puts the linear motion on one side of R. Matching for every R needs that one-sided kernel to be symmetric, which it is not (my per-triad best fits: 39% strain, about 100% turning).
If one must be given up, I would give up **state-independent noise** (not one of your five) and accept Candidate 2 as a certificate. If the noise must be physical and state-blind, give up demand 3 for non-round states; the cost is largest near walls and at the large scales.
Demand 4 is separate from all this: it is a property of H. Kaneda's negative two-time averages matter only if they must themselves be a model's correlations. As I read demand 2, only R must be.
Not found: a two-time random-coupling model without large-swirl forgetting; neither a construction nor an impossibility proof.

## Ranking and first test
1 > 2 > 3. Test Candidate 1 first: integrate its first-order anisotropic transfer, wave-vector part included, over triad shapes on a k^(-5/3) spectrum against the classical closure (orientation average exact, a few minutes). An independent agent should rebuild the classical side. Above 10%: the state-blind one-time family is finished for demand 3.

## Earlier work searched
Terms: Lindblad, Redfield, state-dependent noise, Onsager, GENERIC, maximum entropy, Schumann, Lagrangian history, realizab, random coupling. No hit for Redfield/Lindblad or state-read noise. Hits: DERIV_LRA_T 9.21-9.23 (realisable Markovian closure, augmented embedding, checked positivity).

## Papers (search results only; none read)
- Nathan & Rudner 2020, universal Lindblad equation: https://arxiv.org/abs/2004.01469
- Bowman, Krommes & Ottaviani 1993, realizable Markovian closure: https://www.osti.gov/biblio/6190821
- Hammett & Bowman, non-white noise and multiple-rate closure: https://arxiv.org/abs/physics/0203031
- Frederiksen & O'Kane, realizable anisotropic closure: https://arxiv.org/abs/2407.10129
