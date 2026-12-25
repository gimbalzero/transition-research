# R3 on the 50 waves: setup, written before any number (Eleonora, 2026-12-25)
Known to me: g of my first test (exact any 0.7445/1.907, linear 0.692/1.762, Gaussian 0.742/1.987; F 0.870/2.054), the 20-wave numbers on the design page. No Sigma_box of any kind.

**Is it well defined?** Yes, with these readings, none of which I expect to decide the outcome:
1. *Waves.* Labels k at t = 0 with |k|^2 = 2..5; k(t) = k - S t k1 e2. The set is a set of labels: S t <= 0.15, no wave enters or leaves, and k+p+q = 0 stays true for every triad. No question of waves leaving arises.
2. *Exact, X:* du_k/dt = -S u2 e1 + 2 S k1 u2 k/k^2 - nu k^2 u - i P_k sum_s [(k.a_s) u_{k-s} + (k.u_{k-s}) a_s], all wave vectors at time t, nu = 1/50.
3. *Stirrers* a_s(t) = P_{s(t)} a_s with a_s across s(0): as the page writes. The average is P_t P_0 P_t/4, round across s(t) up to (S t)^2, which the central difference removes. They don't feel shear or viscosity otherwise.
4. *Start:* round, <u_k u_k^*> = P_k, equal energy, at t = 0, S t = 0. The page doesn't say so in section 5; its section 3 does, and only then S = 0 returns the known g.
5. *Renewed every 1 or 2:* new independent a_s at t = 1, 2 (or t = 2). Phases uniform, so the average over old draws has no correlation between different waves: only the averages R_k pass on, and averaged maps multiply exactly. With renewal every 2, t = 1 and 2 are the steady case.
6. *F:* T = integral of G G (stirrer held as in X) of the exact source; dG/dt = [L(t) - P h P] G, h(age) = age times 2 sum_s (k.R_s k) s s^T/|k+s|^2 over stirrers whose third wave is in the set, all at time t. At a renewal T = 0 and ages start anew, since old stirrers are independent of the new. F knows only averages: the same for all three kinds.
7. *Sigma_box* = -sum_k [R12 + (1/2) k^1 k^2 R_ii]/(S E), k^ at time t, E = (1/2) sum R_ii at that time, each form by its own E. A round state on moved waves gives zero. (With E = sum R_ii all values halve; ratios stay.) Central difference: [Sigma(S) + Sigma(-S)]/2 with the same draws.
**Numbers.** Per draw a real 100 x 100 propagator for each unit of time, fourth-order Magnus, step 0.5, checked with 0.25. Two seeds of 16000 draws per kind, in 8 groups each, saved after every group; error by leaving out one group of 16. F: Heun, steps 0.1, 0.05, 0.025.
**Controls** as in the task: stirrers off F = X to 1e-6; S = 0 returns g at a t = 3; steps and seeds within 2%; S = +-0.025 within 2%.
**Reading** (section 5): F/X <= 0.8 in all kinds, times, renewals: carries over. >= 0.9 in all: doesn't. Else undecided. Ratio means nothing if X is within three sampling errors of zero, or below a tenth of the value without stirrers: then differences. F/X above 1 counts as ">= 0.9" by the words; I say so where it happens.
**Beside it:** maker's programs with `every = False`, no cap and 1c, steps 0.05 and 0.025, four loaded pairs, against my 64000-draw exact numbers.
