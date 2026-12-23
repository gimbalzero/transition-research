# GROWER REPORT  idea=birthmark (seed 4)  commit=5a62f94

Grower: Ravi. All numbers are screen-grade. Code was scratch and is not committed; the equations here are meant to be enough to rebuild it.

## Core

**The mean shape of a flow can forget where it came from while its mixing strength does not. Turbulence carries a conserved or very slowly fading mark of how it was made, and the mark sets how effective its eddies are.**

In nature this needs: (a) a stretch of flow where few new eddies are born compared with those dying, so there is something to remember; (b) a quantity that dying leaves alone; (c) new turbulence taking the mark from its parents rather than starting blank; (d) a way of birth that differs between bodies.

Everyday picture: a family trade. While hardly anyone new joins, a town keeps the habits of its founders. When a generation of newcomers arrives at once, the habits are whatever the newcomers learn on the spot.

**(a) is in the calibration data.** Far round wake, energy budget from the momentum integral and the measured u′ profile, k = αu′², α between 1 and 1.5 (not measured):

| | disk (tunnel) | smooth start + noise (DNS) |
|---|---|---|
| K = peak k/U0² | 1.25 to 1.88 | 0.36 to 0.54 |
| P/ε, whole section | 0.09 to 0.13 | 0.25 to 0.33 |

So 70 to 90% of the dissipation there is paid out of stored energy, not current production (two codes, same digits; the DNS is given the disk's u′ profile shape, an assumption). The far round wake is close to decaying turbulence that carries the momentum deficit like a dye. For such a cloud with k ℓ^m conserved, width grows as ℓ and u′/U0 goes as x^((4−m)/(m+2)). The measured peak u′/U0 gives **m = 4.25 ± 0.09** (disk, x/θ 140 to 552) and **4.05 ± 0.17** (DNS, 1200 to 8430); reading errors are not in these. So m = 4: **B = k ℓ⁴ is the mark**, and in a far wake B/(U∞θ²)² is a pure number fixed at birth.

**Not explained, and needed by every form:** (d). No form here computes a disk's mark from the disk. See "The mark from geometry".

## F1: carried mark with hereditary transport (main form)

State: U, k, b (m⁶/s²). ε = k^(7/4) b^(−1/4), so ℓ = (b/k)^(1/4) = k^(3/2)/ε.

    −<u_i u_j> = 2 ν_t S_ij − (2/3) k δ_ij
    ν_t = C_μ(r) k²/ε,   r = P/ε,   P = 2 ν_t S_ij S_ij      (solve r = C_μ(r)·2S_ijS_ij k²/ε²)
    Dk/Dt = P − ε + ∇·((ν+ν_t)∇k)
    D ln b/Dt = (1−w) H + w E,      w = min(r,1)⁴
    H = (1/k) ∇·(k ν_t ∇ln b) + ν_t |∇ln b|²                  (heredity: a uniform mark stays uniform)
    E = (7−4C1) P/k + 7 D_k/k − 4 D_ε/ε
    D_k = ∇·((ν+ν_t)∇k),  D_ε = ∇·((ν+ν_t/σ_ε)∇ε),  C1 = 3/2,  σ_ε = κ²/(0.25·0.3) = 2.24

E is what the ordinary ε equation with C1 = 3/2, C2 = 7/4 does to k⁷/ε⁴ (C2 = 7/4 makes the decay term vanish). So where births are as frequent as deaths (r ≥ 1) F1 is a k-ε model; where they are rare the mark is only passed on.

- **F1a:** C_μ(r) = 0.09 φ(r)/φ(1), φ = (0.8+0.6r)/(0.8+r)² (the shape of the published LRR-IP equilibrium value).
- **F1b:** C_μ = 0.09.

| Constant | Value | Set by | Status |
|---|---|---|---|
| m (hence C2 = 3/2 + 1/m) | 4 (7/4) | round wake, u′/U0 flat | fitted, rounded from 4.2 |
| C1 | 3/2 | premise: newborn eddies have their parents' size | chosen; vanishes from the wake |
| κ | 0.41 | log layer (channel, pipe) | chosen |
| C_μ(1) | 0.09 | log layer | chosen, 1.2 to 1.5 times high against channel and plate budgets near y+ 60 to 500 |
| c1, c2 (F1a only) | 1.8, 0.6 | published | chosen |
| power in w | 4 | small enough that wakes do not forget | chosen on the wake; acts only for 0<r<1 |
| σ_k, σ_b | 1, 1 | convention | chosen |
| A_μ, A_ε, C_l, switch | 70, 2C_l, κ·0.09^(−3/4), Re_y = 200 | published two-layer wall model (Chen and Patel 1988) | chosen, four |

Homogeneous shear uses C1 only. All other constants are either on the list or vanish in plain shear.

**Walls.** For Re_y = √k y/ν < 200: ν_t = 0.09 √k ℓ_μ, ε = k^(3/2)/ℓ_ε, ℓ_μ = C_l y (1−e^(−Re_y/A_μ)), ℓ_ε = C_l y (1−e^(−Re_y/A_ε)), b = k ℓ_ε⁴. The mark is remade by the wall and has no say. −uv ∝ y⁴. The scales use √k, not u_τ, so nothing is singular at zero wall stress. **The two-layer form was not solved here**; the pipe solve used a log-law wall condition.

**Other limits.** Zero mean shear: r = 0, mark exactly carried, k ∝ t^(−4/3). Zero stress with shear does not occur (eddy viscosity). Galilean invariant; momentum flux integrals exact. k, b, ν_t stay positive. High Reynolds number: no change; low: only the wall damping, no transition. **Turning frame: blind.** Homogeneous shear grows the same (r = 1.5) at every rotation rate, against conditions 2 and 3.

**Inflow and ambient.** k and b given at an inlet or initial time. Still fluid has no mark: zero-gradient on ln b, and the k floor must be far below the flow (≤1e−20 U²; see slips).

**Against the calibration data**

| Test | F1 | Data |
|---|---|---|
| decay exponent | 4/3 | 1.15 to 1.45; most precise 1.18 ± 0.02 (**13% off that one**) |
| homogeneous shear P/ε | 1.50 | 1.75 to 1.85 (HOM24 at St 10: 1.84) |
| the same, uv/k | F1a 0.317, F1b 0.367 | 0.31 to 0.33 |
| plate, C_μ in y/δ 0.08 to 0.9 | F1a 0.08 to 0.10; F1b 0.09 | 0.068 to 0.095 |
| channel 1000, y/h 0.85 to 0.95, C_μ | F1a 0.17 to 0.24; F1b 0.09 | 0.094 to 0.10 (**F1a 2.4× high in the core**) |
| pipe R+ 19778, U_c+ − U+ at y/R 0.13, 0.20, 0.31, 0.48, 0.73 | F1b 5.67 4.40 3.10 1.78 0.51; F1a 5.28 3.99 2.66 1.31 0.24 | 5.89 4.71 3.48 2.14 0.64 |
| the same, standard k-ε in the same code | 4.93 3.76 2.55 1.35 0.34 | |

**Round wake (temporal solve, stands for the far wake).** Different births give different self-similar wakes that persist. Width constant a (δ*/θ = a (x/θ)^(1/3)) against K at x/θ 1000 to 10000:

- F1a: K 0.62 → a 0.79; 1.25 → 0.93; 2.77 → 1.08; 4.4 → 1.18. Checked by a second code (BDF, another grid): a 0.788/0.786, K 0.620/0.620; a 1.082/1.081, K 2.772/2.773.
- F1b: K 0.25 → 0.59; 1.2 → 0.80; 2.1 → 0.88; 4.0 → 0.98.
- Measured: disk a = 1.14 at K 1.25 to 1.88; DNS a = 0.84 at K 0.36 to 0.54.

So: given the data's K, F1a's a is low by 6 to 12% with α = 1.5 (S, the half-width growth per deficit, ∝ a³: low by 17 to 31%), and more with α = 1. Given the data's a, F1a's K is 2 to 3× high. F1b's K is about 5× high at the disk's a: **constant C_μ fails the wake**. The wake needs more stress per k²/ε (0.3 to 0.5) than channel or plate show (0.07 to 0.10). F1a's C_μ(r) supplies part of that and then overshoots the channel core. **One C_μ(r) does not serve both.** Either the mark must also act on efficiency, or C_μ depends on something besides r.

Two more misses. u′/U0 rises in F1a over x/θ 150 to 550 (slope +0.03) where the disk falls (−0.040 ± 0.007). And **a runaway**: births near k0 ≈ 0.26 (initial k/U0², ℓ = initial width, F1a) do not settle; a goes 0.85 → 1.05 → far above 1.4 between x/θ 1000 and 10⁴ and the mark grows without bound. It happens at two resolutions and two domain sizes. Births at 0.35 and 0.5 are steady. I put it down to the ν_t|∇ln b|² term; not proven.

**The mark from geometry.** Walls: from y. Inlets and initial states: given. Shear layers: made by the production itself, and here lies the trouble: every quiet birth ends on one state, a ≈ 0.44 (S ≈ 0.04), against 0.84 for the noise-started DNS. Larger initial k or ℓ gives larger marks, so F1 can hold the DNS if its noise was strong, which I do not know. A disk needs its separated near wake solved; not done. Fallback **F1-stamp** (F1 with w = 0): for a body, b = β (F/(2πρU∞))², F the drag, set once behind the body. β = 10.3 reproduces the disk's a under F1a. β per body shape would break the one-constant-set rule; a guess that β goes with the pressure-drag share is untested.

**Round against plane jet** (spatial solve, model only; half-width growth): F1a 0.058 to 0.060 round, 0.047 plane; F1b 0.051 to 0.053 and 0.046 to 0.047. Round is wider, by 1.1 to 1.3. Both are about half of standard k-ε in the same code (0.107, 0.100). Jets have r ≈ 1 and keep little memory. **Two walls, unequal stress:** zero stress sits exactly at the velocity maximum (any eddy viscosity).

## F2: two generations

Built differently: two populations side by side, not one carried mark. Parents are born only at bodies, trips and inlets and only age; children are ordinary shear-born turbulence.

    ν_t = C_μ(r) (√k1 ℓ1 + √k2 ℓ2),   ℓ2 = k2^(3/2)/ε2,   ε1 = k1^(3/2)/ℓ1,   r = P/(ε1+ε2),   C_μ as F1a
    Dk1/Dt    = −ε1 + ∇·(ν_t ∇k1)
    D ln ℓ1/Dt = √k1/(4 ℓ1) + (1/k1)∇·(k1 ν_t ∇ln ℓ1) + ν_t |∇ln ℓ1|²        (keeps k1 ℓ1⁴)
    Dk2/Dt    = P − ε2 + ∇·(ν_t ∇k2)
    Dε2/Dt    = (ε2/k2)(1.44 P − 1.92 ε2) + ∇·((ν_t/1.3) ∇ε2)

Constants: standard k-ε set plus 1/4 (from m = 4) and c1, c2. Mark: (k1, ℓ1) where born; none at a wall. In developed channel and pipe the parents have died, so F2 is standard k-ε with the two-layer wall, exactly. Turning frame: blind. Jets with a quiet nozzle: standard k-ε (0.107 round, 0.100 plane). Stress zero at the velocity maximum.

**What it does:** parents are not fed, children are, and the children take over. With large parent births, u′/U0 over x/θ 150 to 550 has slope **−0.27 to −0.29** against −0.040 ± 0.007 (two resolutions; K itself moves 5 to 12% between them). The disk's memory is not held.
**F2b**, beside it: production shared between the two in proportion to energy (C1 term only on the children's share). Parents survive but are restamped: all births go to a ≈ 0.52, K ≈ 0.13 by x/θ 10⁴. Also forgets.
F2 is kept as the strict "born here or inherited" reading. It needs a birth law that leaves parents alive without feeding them.

## F3: stresses carried, with the mark

Built differently: second-moment closure, so the efficiency is an outcome and the frame enters.

    DR_ij/Dt = P_ij + G_ij + Φ_ij − (2/3) ε δ_ij + ∇·((ν+ν_t)∇R_ij),        ν_t = 0.09 k²/ε
    P_ij = −(R_ik ∂U_j/∂x_k + R_jk ∂U_i/∂x_k),   G_ij = −2 Ω_k (e_ikm R_jm + e_jkm R_im),   P = P_ii/2
    Φ = −1.8 (ε/k)(R − (2/3)k I) − 0.6 dev(P_ij + G_ij/2)
    b and ε exactly as F1 (r = P/ε)

Mark and constants as F1; c1, c2 now needed. **Near walls F3 is not finished:** it borrows F1's two-layer eddy viscosity for Re_y < 200, a hand-over by wall distance that I do not like. In thin shear it is close to F1a with C_μ(1) = 0.115 (not solved as full stresses): wake K 0.59 → a 0.81, 2.14 → 1.07, 4.8 → 1.25, so a is low by 6 to 9% at the data's K. Jets about as F1a. Unequal walls: stress transport lets the zero-stress point sit off the velocity maximum, **on the low-stress wall's side of it** (diffusion argument, not solved).

**Homogeneous shear, turning** (R = 2Ω/mean vorticity, start isotropic, Sk/ε = 3, k(0) = 1; two codes agree):

| R | −1.5 | −1 | −0.5 | 0 | +0.25 | +0.5 |
|---|---|---|---|---|---|---|
| k at St 8 | 0.25 | 0.35 | 1.76 | 1.52 | 0.63 | 0.32 |
| k at St 14 | 0.15 | 0.22 | 3.89 | 2.99 | 0.48 | 0.19 |

Without rotation: P/ε 1.50, b11 0.174, b22 −0.087, b12 −0.179 (also checked by the algebraic equilibrium). Against the conditions page: b11 inside; b22 and b12 about two spreads off. R = −1: **decays, against 4.4× growth at St 14**. R = +0.5: decays, faster than the 0.60 by St 8 quoted. Contraction with rotation: exactly zero effect (no coefficient sees rotation), against condition 8. The mark adds nothing to rotation; these are the LRR-IP closure's answers.

## One surprising prediction

**Two round wakes of the same drag, born differently, never become one wake. At x/θ = 10⁴ a disk wake still grows (per unit deficit) 2.4 ± 0.3 times as fast as a noise-born one, and at 10⁵ still about as much.** Someone who trusts the usual two-equation or stress models expects 1.0: one far-wake state.

From: F1a, births K ≈ 0.7 and 3.0, ratio 2.45 and 2.55 in two codes; F1b with births matched to the two measured widths, 2.50 from x/θ 300 to 10⁵; matched instead to the measured K, about 2.1. F1a births matched to the widths at 10³ put the quiet one in the runaway band, so that pairing gives no number. The measured 2.5 at x/θ of a few hundred to a few thousand was seen and is what m and the births lean on; only the persistence beyond is new. F2 predicts the opposite (they merge).

## What would kill it

- **F1:** a proper stress measurement in a far wake showing uv/k and ε like the channel core's (it needs C_μ 0.3 to 0.5); a disk wake whose u′/U0 keeps falling beyond x/θ 550; the runaway proving to be in the equations and unrepairable; no near-field solve that gives a disk and a quiet start different marks.
- **F2:** already loses the flat disk u′ at these births. Gone unless a parent-keeping birth law exists.
- **F3:** rotating homogeneous shear, as above; then the mark has to live in another stress closure.
- **Core:** two bodies of equal drag whose far wakes converge to one spreading rate, measured in one facility at one Reynolds number. Or the disk–DNS gap proving to be Reynolds number (7300 against 1240) or facility against simulation. Or m differing freely from birth to birth (grid 1.18 says m ≈ 2.9, wake says 4): then "one invariant" is wrong and the mark needs two numbers.

## What it could reach

Free flows with little production (wakes behind bodies, decaying and merging wakes, grid flows): that is where a mark can matter and where a memoryless rule has one answer. Wall flows: none by design; F1 is there a k-ε model with C2 = 7/4. Jets, mixing layers: little memory, and F1's jets spread at half of k-ε's rates. 2-D and 3-D: F1 and F2 are scalar transport equations, unchanged; F3 is a tensor form. Rotation and curvature: F3 only.

## Every form tried (10; 3 kept)

1. Mark as a passive dye on the fluid. A wake's mass flux grows as x^(2/3), so born-marked fluid is diluted as x^(−2/3). Dropped (by hand). Lesson: the mark must be inherited.
2. k-ε with C2 = 7/4, C1 sliding with r, ordinary ε diffusion. Diffusion breaks the invariance: every birth ends at K ≈ 0.05 (solved). Dropped. Led to hereditary transport.
3. Mark relaxing to the local stride √k/S. Homogeneous shear pinned at P/ε = 1. Dropped (algebra).
4. Cohorts, each with its own mark, births at the parents' mean size. Sizes never spread; collapses to F1's homogeneous answer (1.500, solved). With stride-sized births: P/ε ≈ 1. Dropped.
5. Mark as organisation that throttles the cascade. It needs the disk's dissipation coefficient to be lower; it is about 11% higher. Dropped.
6. Mark = Saffman invariant (m = 3). u′/U0 would rise as x^(0.2); measured slope −0.04. Dropped.
7. F2b, production shared by energy. Forgets.
8. F1 (kept; variants a, b, stamp; a carried "youth" field to set w was also tried on jets while chasing the floor slip, did not change the outcome, dropped).
9. F2 (kept, failing on the disk).
10. F3 (kept, failing on rotation).

## Solves, slips, exposures

- Wall-flow solves: **12 through the row guard**, smooth pipe R+ 19778 only (aimed at Re_D about 1.03e6, 22 to 24% from the nearest row; the unconverged ones ended no nearer than 9%): 11 gave a result (3 k-ε control, 3 F1b, 3 unconverged F1a at a large time step, 2 converged F1a), 1 failed. One code, two grids and two wall heights (F1a: two grids); not checked by a second code. Free-shear and homogeneous model solves: of order 200, not guarded (no row covers them). No channel solve.
- Slips: a k floor of 1e−12 in still air gave the frozen mark huge eddies and a false runaway in the round jet (fixed; the wake numbers did not move when the floor was lowered). First wake scheme unstable for small marks. F1a pipe unconverged until the step was cut.
- Exposures: the round-wake data README, an allowed folder, quotes plane-wake growth values (a closed flow) and names a project result; I used neither. The AGARD folder README describes the closed homogeneous cases' set-ups (no data read). The seed file shows seeds 1 to 3. A directory listing and one commit title showed other cards' names; none opened.
- Files read (beyond the role page): grower_packet.md, seeds/measurements.md, datapack.txt, datapack_guard.txt; round_wake_johansson2003 (README, u_rms_profile_disk, u_rms_max); decay_exponent_review README; homogeneous_shear_tavoularis_corrsin1981 README; agard_ar345_homogeneous README, HOM24/velocity.dat (head), HOM25/moonlee.dat (header); LM_Channel_1000 RSTE_k, vel_fluc, mean; zpg bud_4060; bl_dns vel_4060; tools/b1d_row_guard.py.

## QUESTIONS FOR THE LIBRARIAN

1. Has a carried length invariant (k ℓ^m), C_ε2 near 1.75, or any "origin" or "memory" variable been tried? In what form, and what was measured?
2. Has C_ε1 or C_μ depending on P/ε been tried, and did it meet the channel core?
3. The round-wake data note mentions an earlier result on initial conditions. What did it find about spectrum or coherent motion in the disk wake?
4. Has anything computed a body's inflow or birth state from the body itself?

## Questions to colleagues (through Maya)

- Freya: the mark is blind to rotation. Does your spin give a carried quantity that rotation can write into?
- Jonas: is there a geometric measure of a body that could set β (pressure-drag share, separated area)?
- Ines: if lock-or-tumble sets stress per unit energy, it may be the missing efficiency in the wake against the channel core.
- Carla: does a hereditary (k-weighted, zero-source) mark pass your round trip? Can the ν_t|∇ln b|² front run away in principle?
- Tessa: what would the negative twin of an inherited mark be, and could one measurement separate them?
