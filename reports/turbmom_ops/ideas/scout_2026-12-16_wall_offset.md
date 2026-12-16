# Scout report: what sets the smooth-wall offset B (2026-12-16, commit e7f7c6b)

Stored verbatim.

Scout report: what sets the smooth-wall offset B. Commit e7f7c6b. No files were edited. I read the files listed in the task, backlog facts 56-59, D78 and D79.

**Conclusion first.** I found no closed-form route to B with no input number, and I do not think one exists short of solving Navier-Stokes on the near-wall unit.
- Kinematic blocking, which is exact, fixes the near-wall exponents (v' ~ y², −uv ~ y³). It does not fix their coefficients. Those come from wall-shear fluctuation statistics, which only the near-wall cycle sets.
- Every theory in the record sets the viscous scale through an O(1) factor, and B is very sensitive to that factor. This is frame sign F2 below.
- The cheapest objects that carry no constant are therefore an exact coherent state (Charter 1, a steady or travelling Navier-Stokes solution) and a resolved minimal-span cell (Charter 2). Charter 3 is the blocking route the task asked for. I expect it to die on F2.

**Frame sign F2 (my computation, screen-grade, scratch only).**
- Van Driest mixing length at κ 0.399: B is 4.59, 5.21 and 5.81 at A⁺ 23, 26 and 29. So ±0.3 in B needs the viscous length to about ±6%.
- With ν_t⁺ = c₃y⁺³ capped at κy⁺: B is 4.2 at c₃ 0.0007 and 3.1 at c₃ 0.001, so ±0.3 needs c₃ to about ±11%.
- An undamped ν_t⁺ = κy⁺ gives B = ln κ/κ = −2.3. Baumert with the exact wall limit (−0.29) and Gioia's −1.15 both sit near this floor.
- Reading: any factor "equal to one" in the inner scale is a guess made knowing the answer, unless it is derived to about 6%.

---

### Charter 1 (rank 1): the buffer layer is the lowest self-sustaining exact coherent state
- **Mechanism.** The wall layer is as thin as the self-sustaining process allows. Its state is the Navier-Stokes travelling wave (streaks, rolls and a wave) of the family that appears at the lowest Reynolds number over all box periods. Everything is put in wall units with the solution's own u_τ.
- **Object.** The π-only two-field closure (κ = 0.399 exact) above the wall layer. Below it, an inner condition: the mean ν_t⁺(y⁺) of that state, computed by Newton-Krylov. The hand-over height is where the state's mixing length first reaches κy, which is a flow quantity. Applying a pressure gradient to the state (the Couette-to-Poiseuille homotopy, Waleffe 2003) gives B as a function of p⁺. This bears on L4 and L9.
- **Numbers.**
  - Navier-Stokes solution: exact, computed.
  - Box periods: derived only if fixed by minimising the fold Reynolds number. Any other choice is chosen.
  - Branch (upper, fold or lower): **chosen**, and it moves B a lot. Lower branches approach the drag-reduction limit (MDR), upper branches the Newtonian profile.
  - Family: chosen (the lowest fold known).
  - Hand-over criterion: chosen.
- **Kill test (about 2 h, paper only).** Freeze the selection first. Then take published upper-branch profiles (Park & Graham 2015, P4 family; Gibson's channelflow solution files) and compute B_ECS = U⁺(y_m⁺) − ln(y_m⁺)/0.399 at the hand-over height y_m⁺. The idea is dead if any of these holds:
  - |B_ECS − 5.1| > 0.3;
  - no y_m⁺ exists below the centreline;
  - two families or boxes that meet the same frozen selection differ by more than 0.3.
- **Nearest work.**
  - Waleffe 2003 (Phys. Fluids 15, 1517): the optimal spanwise period is about 100 wall units (search snippet; text not extracted).
  - Park & Graham 2015 (JFM, arXiv:1509.04748): the upper-branch profile is "slightly higher … y⁺ < 30, almost collapses … y⁺ > 45" (snippet). Nobody turns this into a B rule, and the box there is taken from the minimal channel, which is a choice.
  - Search found no derivation of B from coherent states.
- **Cost if it survives.** One to two weeks to build or wrap a travelling-wave solver. Then one solve per p⁺ value, minutes to hours each.
- **Risk.** The branch selection is the whole content. Separated rows have no equilibrium wall state, so R10 is at risk.

### Charter 2 (rank 2): a resolved minimal-span wall cell, two-way coupled to the closure
- **Mechanism.** B is set by the autonomous near-wall cycle (Jiménez & Pinelli 1999). The rule resolves that cycle in a narrow, reduced-height cell. The cell's top is coupled to the closure through the mean stress.
- **Object.** The π-only closure plus a DNS cell (Lz⁺, Lx⁺, top height y_c⁺) used as the wall condition. It is universal for zero pressure gradient and tabulated in p⁺.
- **Numbers.** Lz⁺, Lx⁺, y_c⁺ and the grid are numerical: each must show B moving by less than 0.1 when doubled. The open-top or slip condition is chosen, and must be shown not to matter.
- **What stops it being simply a small DNS.** Nothing in kind. The claim is universality: one cell per p⁺, not one per row.
- **Owner ruling needed.** The rule computes Navier-Stokes itself. This sits between "derived" and "values read from DNS". R11 also applies, because a stochastic boundary condition goes into the 2-D solvers.
- **Kill test (about 2 h, paper only).** From Flores & Jiménez 2010 and MacDonald et al. 2017 (JFM, arXiv:1703.00950), check that the profile below the critical height z_c (z_c ≈ 0.4Lz from memory, unverified) reads B within ±0.3 of the full channel, in the smallest box whose z_c⁺ is at least 60. MacDonald shows a half-height slip channel works. The idea is dead if:
  - no Lz⁺ ≤ 300 gives that;
  - or B depends on the top condition by more than 0.3.
- **Cost.** Of order 10²-10³ core-hours per p⁺ (from memory, unverified). Per row, this is the cheapest resolved object. If the owner rules that this counts as "read from DNS", the honest statement is that no constant-free B exists.

### Charter 3 (rank 3): a blocked wall-normal carrier from exact kinematics (rapid distortion)
- **Mechanism.** The image (no-penetration) plus no-slip blocking of Hunt & Graham (1978) reduces the velocity that carries momentum. The rule uses ν_t = (k/ω)·b(y). The factor b comes from a 1-D linear sub-problem: the blocking integral over the closure's own spectrum, with an exact Stokes-layer viscous correction.
- **Numbers.**
  - Wall exponents: exact.
  - Spectrum shape: chosen, or derived if taken from the committed LRA run.
  - The ratio L/(k^½/ω): chosen, unless Baumert's dipole geometry fixes it.
  - Whether v² or k carries the stress: chosen.
- **Kill test (algebra plus a quadrature).** Compute B over the chosen ratio c in [0.5, 2] and the log-layer value of b. The idea is dead if:
  - |dB/d ln c|·ln 2 > 0.3 (by F2 I expect this);
  - or b ≠ 1 in the log layer moves κ out of 0.38-0.41. That would destroy the one exact success.
- **Nearest work.** Durbin's elliptic relaxation (C_L and C_η, the viscous-length factor, are fitted). Gioia et al. 2010. The earlier rejected item #3 (blocking for κ).
- **Cost.** Days. The odds are low.

---

**Rejected, with reasons.**
- **Surface renewal (Einstein-Li / Higbie penetration theory, from chemical engineering).** The wall stress of a renewed Stokes layer gives U_s⁺ = √(πT⁺)/2. Renewing at linear instability (Re_δ*c ≈ 520) gives U_s⁺ ≈ 20 and T⁺ ≈ 520, against about 100: far too thick. A nonlinear threshold would be a choice.
- **Linear stochastic forcing or resolvent with the molecular operator.** This is the restricted-nonlinear (RNL) class, which gives B 11-14.
- **Maximum transport or upper-bound selection (Busse).** It gives a constant C_f and no log law.
- **Galerkin self-sustaining-process models (Waleffe 8-mode, Moehlis 9-mode).** The truncation is a choice, and the input-sufficiency facts show sign reversal under truncation.
- **Edge-state escape (Kramers).** It needs a noise amplitude.

**Anomalies.** None new. I checked no committed data beyond confirming the B figures in facts 58-59.

**Sources.**
- [Waleffe 2003](https://chaosbook.org/library/WaleffePF03.pdf)
- [Park & Graham 2015](https://arxiv.org/abs/1509.04748)
- [MacDonald et al. 2017](https://arxiv.org/pdf/1703.00950)
- [Lo, L'vov, Pomyalov & Procaccia 2005](https://arxiv.org/abs/nlin/0506044)
- From memory, unverified: Jiménez & Pinelli 1999; Flores & Jiménez 2010; Hunt & Graham 1978; Durbin 1991.

Relevant files:
- /home/user/transition-research/reports/turbmom_ops/sketches/baumert_wall_limit.md
- /home/user/transition-research/reports/turbmom_ops/prior_art_reports/wall_offset_before.md
- /home/user/transition-research/reports/turbmom_ops/ideas/backlog.md
