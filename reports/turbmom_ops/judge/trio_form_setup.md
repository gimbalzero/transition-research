# The trio form for given stirrers: setup, before any number of the form (Leocadia, 2026-12-25)
Known to me: all exact values and F, W, B numbers in the reports; the maker's prediction. No number of the trio form.

**Is it well defined?** For given stirrers, yes, with the readings below. Setting (50 labels, 36 triads, nu = 1/50, k(t) = k - S t k1 e2, a_s(t) = P_s(t) a_s, |a_s|^2 averaging 1/2, round start or one loaded pair) as in the exact runs.
1. *T.* For member stirrer s: T(i, j) = <u_i u_j^* a_s^*> on all pairs of kept weak waves with k_i = k_j - s. 24 pairs for each s. Source and hand-down exactly equation.md (1), (3), stirrer pair by its average P/4 (projected at both times).
2. *Loss.* M(t) = the exact linear action of the stirrers on the weak waves (triad term with one stirrer). 𝓛 T = M T + T M^H. Λ T = -∫0^τ dr <𝓛(t) E(r) 𝓛(t-r)>, average only over an outside pair s', -s' at A_s' = 1. Per T: own, M M on one leg (2 terms); shared, M T M^H (2 terms), which carries T(i, j) to T(i+s', j+s'). The third leg (the stirrer) isn't pushed: nothing mutual. So of 3 own and 6 shared terms 2 and 2 remain.
3. *Pairing of the pushing stirrer with the member stirrer.* "All pairings" would include it (R of the member, T holding the other); the page calls exactly this payment and says "absent for given stirrers". Read so: absent. (In the exact answer it isn't absent: it is the same stirrers acting again.)
4. *Pushes out of the set.* A push to a wave outside the 50, or a shared push with either new leg outside, doesn't exist: neither own loss nor shared term. M is cut to the 50 waves in both pushes, exactly as in the exact problem.
5. *Two readings of "act on the T of now".*
   - **A:** T(t-r) is replaced by T(t) carried back by exact linear motion (viscosity, shear). This is exact to second order in the stirring, as the page claims (T2), and well defined in shear, where T(t) isn't across the wave vectors of t-r.
   - **B':** T(t) is put in as it stands; the formula as printed, E(r) then acts on it once more. Then viscosity enters Λ and T2's claim fails at second order; in shear it needs a convention (components kept in the turning frames).
   The printed formula is nearer to B', the claims T2 and "exact linear motion met" hold only for A. **A is primary, chosen now.** B' is computed beside it; if it gives another word, I say so.
6. *Shear* enters through L in T, in the back and forth motion of E, in the wave vectors of both pushes, and in a_s(t). Present R of the stirrer against its exact two-time average differs by (S t)^2 only; the exact one is used.
7. *Renewal:* T = 0, new births only, r runs back to the renewal at most (it does by itself, since r <= τ).
**Numbers.** Per birth a 96 x 96 matrix for each s, midpoint exponential; R by Heun. Steps 0.1, 0.05 (0.025 where negative averages decide). S = +-0.05.
**Marks** of pieces.md, against exact any polarisation: Sigma 0.4647, 0.4900, 0.5652, 0.5056, 0.5944; g 0.7445 and 1.900 (1.907 in the first test); emptied wave from 64000 draws.
