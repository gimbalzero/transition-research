# Four ways past the ladder (Folke, 2026-12-25; paper, unjudged, screen-grade)
Read since the brief: the ruling `judge/version2_shared_stirring_derivation.md` (growth not proved; one time per trio not excluded) and Astrid's `form_b.md` at 5a8cedcf.
T trio correlation, σ its source, Λ exact stirring action (shared terms in).

**On form_b.** I agree: carrying cancels group by group, so a life may belong to a set of four. That weakens "one common time", not the ladder (four's life still needs five). One addition, offered as a dispute: her D composes two stirrings (Λ²) and may turn negative with stretching. For a statistically steady correlation the first bend is exactly -‖dT/dt‖², so the form Λ†wΛ (w ≥ 0, one per set of four) is never negative and keeps her grouping. Candidates 1 and 3 use it.

## 1. Add the whole ladder up
**Core.** A swirl joining the company is like those already in it, so the endless list can be summed instead of stopped.
**Forms** (2).
- F1: dT_n = σ_n + Λ†T_(n+1) - viscosity; dT_(n+1) = -ΛT_n + Λ†T_(n+2). Result: f_n(p) = [p + Λ_n†f_(n+1)(p)Λ_n]^-1, trio time f_3(0). "The cut" is the limit of infinite depth.
- F2 (solvable reduction): wear of n members = nw. Then τ_n = 1/(n w τ_(n+1)) and f_n(p) = D_(-n)(p/√w)/(√w D_(1-n)(p/√w)) (parabolic cylinder), τ_n = Γ(n/2)/(√(2w) Γ((n+1)/2)). Recursion checked numerically.
- The recursion alone allows odd/even alternating families. The convergent one is unique by theorem (Carleman: Σ a_k^(-1/2) diverges, a_k the k-th coefficient), not by choice.
- Hand check: one member, frozen Gaussian stirrer (a_k = kw) gives exactly exp(-ws²/2).

This is Astrid's cut 6, with a solution in the reduced case.
**Assumptions** 3: each rung's memory is the next rung's own decay; down-coupling is the adjoint of up-coupling; (F2) members wear alike and independently. **Numbers:** counts of members.
**Demands.** Proof: energy (T symmetric), uniform carrying at every rung, f positive-definite in time. Hope: still fluid; averages R non-negative (Celeste's B unanswered); convergence with stretching.
**Stirrer pays:** what rung n passes up returns through the adjoint. With stretching, adjointness holds only in a chosen inner product; that is the hole.
**Prediction.** In box turbulence four swirls stay in step about 0.85 (Γ(2)²/(Γ(5/2)Γ(3/2))) as long as three.
**Cheapest test.** Two non-commuting random stirrers on a 2x2 system: do depths 4, 5, 6 close on the simulated value?
**Weakest.** Real kicks split a member into smaller ones, so wear is not nw. F1 between walls is out of reach without a reduction.
**Known:** Mori continued fraction, Krylov recursion. No terminator needed is the only point claimed, and unsearched.

## 2. Each size is a gentle wind on the sizes below it (different unknown: no T of the big flow)
**Core.** Build the turbulence from the smallest swirls up; each new size acts on all that is there like a weak changing outside wind, and pays for what it stirs.
**Unknown.** N_K[U]: the force the swirls smaller than 1/K exert under any time-dependent main flow U(t).
**Forms** (2).
- F1 (flow in size): dN_K[U] = ½∬ds ds' δ²N_K/δU(s)δU(s') : dQ(s,s'), plus the slice's own Reynolds stress. Q: two-time correlation of the added slice a.
- F2 (finite slice): N_new[U] = E_a N_old[U+a] - div⟨aa⟩, ∂t a = L_U a + P N_old[U+a] (slice part) + noise. No Taylor step.
- Seed, exact: the smallest motions obey linear viscous equations.
- Scaling: damping of a by smaller swirls goes as K^(2/3), with no sweeping in it.

**Assumptions** 4: order small to large (by Stokes eigenvalue between walls, so no wall distance); a Gaussian; a independent of the old except through its payment; a's two-time correlation = slice of R times its own response. **Numbers:** ½ (Taylor).
**Why no ladder.** A uniform a(t) is an accelerating frame, an exact symmetry of incompressible flow (not across walls). A covariant N_old is blind to it in every draw; no common time is built by perturbation. Each step keeps covariance.
**Demands.** Proof: uniform carrying (along walls); energy per draw if N_old conserves: small swirls gain what a loses; F2 squares stay non-negative if the old ones do. Hope: still fluid (a must be a whole no-slip field); settling; F1 positivity.
**Stirrer pays:** through δN/δU, the same functional that stirs. a is not drawn beforehand.
**Prediction.** A size's answer to weak shear follows from the answers of smaller sizes to time-dependent shear: shear flickering faster than a size's turnover changes its hand-down less than steady shear, by a computable curve.
**Cheapest test.** A passive scalar stirred white in time (exact), then finite correlation time: does F1 give the known two-point equation?
**Weakest.** Exact only for wide separation; in a k^-5/3 range swirls at least 2, 4, 10 times larger supply only 40, 16, 5% of the strain (Astrid). Neighbouring sizes dominate.
**Known, openly:** differential effective-medium theory (Bruggeman, composites); iterative-averaging and renormalization-group closures (which remove small scales and use an expansion parameter); Germano; Astrid's counting demand, here turned into an equation, with U(t) replacing "a must outlast". Exact time-gauged Galilean identities: [Canet, Delamotte, Wschebor](https://arxiv.org/abs/1411.7778).

## 3. Stop where the least is thrown away
**Core.** Nobody knows the fourth swirl, so keep three and let them fade just as fast as ignoring the fourth makes them wrong; the present moment suffices.
**Forms** (3). W = Λ†Λ.
- F1: trial density Gaussian(R) + trio term; minimise ∫ mean square Liouville residual. Value function v' = W - v², v(0) = 0, v = W^½ tanh(W^½ s); memory 1/cosh(W^½ s), time (π/2)W^-½.
- F2: steady: dT/dt = σ + linear motion - W^½T (operator root).
- F3: one time per trio: c² = ‖Λσ‖²/‖σ‖², τ = π/(2c). Finite at the equal trio by the ruling's symmetry argument (c² is a ratio of derivative sums there; my inference).

F3 is Astrid's cut 1 with another curve and norm.
**Assumptions** 2: trial family (R, T); residual measured in the Gaussian's own (Fisher) metric. **Choice** 1: its weight, which the source method leaves free; set to one. **Numbers:** π from the curve.
**No ladder:** no stirrer's life appears.
**Demands.** Proof: energy for symmetric T; uniform carrying; loss never negative. Hope: still fluid (an operator root is non-local and may reach into still fluid); averages non-negative; settling against production.
**Stirrer pays:** W includes pairings where the stirrer is one of the three, all being one Gaussian field (ruling, finding 8). Fading only loses; payment is in the source.
**Prediction.** Box turbulence: trio time × c = π/2 for every shape, c measured at one instant.
**Cheapest test.** F3 at large size separation and at the equal trio, by hand.
**Weakest.** On a frozen Gaussian stirrer truth is exp(-c²s²/2), time √(π/2)/c; this gives π/(2c), 25% long. It cannot see how long the fourth swirl really lasts.
**Known:** [Turkington's optimal closure](https://arxiv.org/abs/1207.2692), used on [truncated Burgers](https://arxiv.org/abs/1206.6545) with adjustable weights. Its curve is Astrid's second route-2 curve, here derived.

## 4. Don't stop the ladder at all: squeeze from both sides
**Core.** Never ask how long anything lasts; ask which steady averages every rung's budget allows, no square averaging negative.
**Unknown.** Velocity moments of the steady state up to degree 2N.
**Forms** (2).
- F1: ⟨L_ν φ⟩ = 0 for polynomials φ, moment matrix ≥ 0; minimise and maximise the momentum flux.
- F2 (dual): find V with flux + L_ν V - B a sum of squares (lower bound B), and the reverse.
- L_ν carries a small noise, taken to zero, to pick one state.

**Assumptions** 1: that limit picks the observed state. **Numbers:** none; N is a sequence.
**Demands.** Proof (exact equations): still fluid, carrying, energy, non-negativity. Steady by definition; nothing on transients. **Stirrer pays:** full equations.
**Prediction.** For a noisy truncated shear model, degrees 4 then 6 narrow both bounds. A lower bound stuck at laminar means the claim is empty in practice.
**Cheapest test.** Three or four modes.
**Weakest.** Our ledger: not admitted (I14, scout N2). Plate bound (u_τ/ΔU)² ≤ 1/8 does not fall with Reynolds number; measured friction does and is hundreds of times below. Only noise selection differs; its cost in degree at high Reynolds number is unknown, likely beyond simulation.
**Known:** [Goluskin and Fantuzzi](https://arxiv.org/abs/1802.08240), [Chernyshenko](https://arxiv.org/abs/1704.02475).

## Archive search
Terms: maximum entropy, fluctuation-dissipation, vertex, continued fraction, lack-of-fit, Turkington, parabolic cylinder, upper bound, sum of squares, renormalisation. Hits: entropy (rapid pressure only); functional renormalisation (scout 2026-12-13: sweeping, no shear route); random coupling (forgets too fast); bounds (I14); none for lack-of-fit or a summed ladder. No novelty claimed.
