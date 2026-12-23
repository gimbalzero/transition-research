# GROWER REPORT  idea=birthmark (seed 4), second version  commit=57bcdab

Grower: Ravi. All numbers screen-grade. This page stands alone; `birthmark.md` is kept as first written, with one claim in it **corrected** here (the cause of the runaway). Scratch code is not committed.

## Core

**The mean shape of a flow can forget where it came from while its mixing strength does not. Turbulence carries a conserved or slowly fading mark of how it was made, and the mark sets how effective its eddies are.**

Everyday picture: a town living partly on wages and partly on savings. Money passed between neighbours cancels out in the town's books; what is left is how much of the spending comes from the past. A town on wages behaves by today's rules. A town on savings still behaves like its founders.

## What I put forward: F4, one form, one set of constants

The mark is b = k ℓ⁴ (m⁶/s²). ℓ = (b/k)^(1/4), ε = k^(3/2)/ℓ = k^(7/4) b^(−1/4).

    −<u_i u_j> = 2 ν_t S_ij − (2/3) k δ_ij
    ν_t = C_μ(r̄) k²/ε
    r̄ = ∫P dA / ∫ε dA over the turbulent layer's cross-section      (one number per section)
    P = 2 ν_t S_ij S_ij
    C_μ(r) = 0.09 φ(r)/φ(1),   φ(r) = (c1−1+c2 r)/(c1−1+r)²,   c1 = 1.8, c2 = 0.6
    w = min(r̄,1)⁴
    Dk/Dt    = P − ε + ∇·((ν+ν_t)∇k)
    D ln b/Dt = (1/k) ∇·(k ν_t ∇ln b) + (1−w−w c_g) ν_t |∇ln b|² + w P/k,     c_g = √0.09/(16 κ²) = 0.112

How it reads. With w = 0 the last two terms are only the chain rule of **D b/Dt = (1/k)∇·(k ν_t ∇b)**: the mark is passed on, never made or destroyed, and cannot exceed its largest starting value. With w = 1 new eddies are being born as fast as old ones die: births add P/k, and a gradient sink makes the log law exact. c_g is not a free number: it is what κ requires.

**r̄ is the stock-against-income number.** 1 − r̄ is the share of the layer's dissipation paid from savings. Transport inside the layer integrates to zero, so imported energy cancels and inherited energy does not. From the calibration data: developed channel **1.000** (the LM 1000 budget; an identity), plate **1.04 to 1.06** (bud_0670 to 4060), far round wake **0.09 to 0.33**, grid 0. The form never asks which flow it is in.

**Constants, all 13 counted**

| # | Constant | Value | Set by | Status |
|---|---|---|---|---|
| 1 | m (mark = k ℓ^m) | 4 | round wake, u′/U0 flat (4.25 ± 0.09, 4.05 ± 0.17) | fitted |
| 2 | η c⁴ (birth at a body or start, below) | 0.131 | disk wake width | fitted |
| 3 | C1 = 3/2 (the 1 in w P/k is 7 − 4 C1) | 1.5 | premise: newborn eddies take the parents' size | chosen |
| 4 | κ (through c_g) | 0.41 | log layer | chosen |
| 5 | C_μ(1) | 0.09 | log layer | chosen |
| 6, 7 | c1, c2 | 1.8, 0.6 | published (LRR-IP) | chosen |
| 8 | power in w | 4 | weak births must not restamp | chosen on the wake |
| 9, 10 | σ_k = σ_b = 1 | 1 | the mark travels like the energy | chosen |
| 11, 12, 13 | A_μ = 70, A_ε/C_l = 2, switch Re_y = 200 | | published two-layer wall model (Chen and Patel 1988) | chosen |

**Walls** (Re_y = √k y/ν < 200): ν_t = 0.09 √k ℓ_μ, ε = k^(3/2)/ℓ_ε, ℓ_μ = C_l y (1−e^(−Re_y/70)), ℓ_ε = C_l y (1−e^(−Re_y/(2 C_l))), C_l = κ 0.09^(−3/4), b = k ℓ_ε⁴. No u_τ, so nothing is singular at zero wall stress. −uv ∝ y⁴. **Not solved**: the pipe solves use a log-law condition at y⁺ 100 or 50.

**Still fluid** has no mark: zero-gradient ln b. **Inlet:** k and b from the row. **Zero shear:** r̄ = 0, k ∝ t^(−4/3). **Zero stress** is at the velocity maximum (eddy viscosity). Galilean invariant; momentum integrals exact. **Turning frame: blind.**

**What F4 lacks as a general rule:** "the layer's cross-section" is clear in 1-D and thin layers only. For corners, separation or several streams it needs a definition I don't have. So the requirements on one code path in every dimension are not met as written. It is the weakest joint.

### F4 against the calibration data

| Test | F4 | Data |
|---|---|---|
| decay exponent | 1.333 | 1.15 to 1.45; most precise 1.18 ± 0.02 (13% off) |
| homogeneous shear P/ε; uv/k | 1.50; 0.317 | 1.75 to 1.85; 0.31 to 0.33 |
| channel 1000 core, C_μ | 0.09 | 0.094 to 0.10 |
| channel and plate, y⁺ 60 to 900, C_μ | 0.09 | 0.059 to 0.075 (1.2 to 1.5 high) |
| pipe R⁺ 19778, U_c⁺−U⁺ at y/R .13 .20 .31 .48 .73 | **6.08 4.72 3.30 1.84 0.50** | 5.89 4.71 3.48 2.14 0.64 |
| the same, standard k-ε, same code | 4.93 3.76 2.55 1.35 0.34 | |
| DNS wake, a given its own K | b = 1.46 gives a 0.742, K 0.47 | a 0.84, K 0.36 to 0.54 |
| disk wake, b fitted to a = 1.14 | K 3.8 | K 1.25 to 1.88 (**2 to 3× high**) |
| disk u′/U0 slope, x/θ 150 to 550 | +0.026 | −0.040 ± 0.007 |

Two codes: pipe, marching against a collocation boundary-value solver: the same five figures and U_c⁺ 31.33. Wake, finite volume against BDF method of lines: b = 1.4 gives a 0.735 in both; 9.8 gives 1.140 in both (K 3.64); 31.6 gives 1.425 in both. Halving grid and step moves a by < 0.001.

Births from 0.02 to 12 were run to x/θ 10⁵: **no runaway, no collapse.** Quiet births settle at a ≈ 0.67 to 0.68 (S ≈ 0.14, K 0.3): the floor that shear itself makes. Above b ≈ 1 the wake keeps its birth. The initial k still counts if it disagrees with b (b = 4, k0 = 0.1 instead of 1: a 1.06, not 0.95, at x/θ 10⁴).

**Jets (spatial, model only): no settled rate.** Half-width growth, round: 0.061 at x 600, 0.071 at x 2000; plane 0.056 and 0.077 to 0.083, widths of the nozzle = 1, the same on two grids. r̄ is 0.78 to 0.93, so the nozzle is half-remembered for a very long way. Which is wider changes with distance. This is a real fault: jets are expected to settle. **Two walls of unequal stress:** zero stress at the velocity maximum.

## The mark from the body (question 1)

Body at speed U, drag F, frontal diameter d, C_D on π d²/4. In the fluid's frame each unit length of wake receives momentum F/U and energy F. Take the wake born with width L. The mean deficit keeps F²/(2 ρ U² A), A = πL²/4; the rest goes to turbulence, of which a share η survives formation. Eddy size ℓ = c L. With F = 2πρU²θ², and b in units U²θ⁴:

- **Separated body, L = d:** k/U² = η C_D (1 − C_D/4)/2, ℓ = c d, **b = 128 η c⁴ (1 − C_D/4)/C_D**. Disk (C_D 1.17): b = 77 η c⁴.
- **Start from a Gaussian deficit with noise:** only the mean energy is there to convert; L = twice the half radius: **b = 16 ln2 η c⁴ = 11.1 η c⁴, whatever the initial width.**

**What m = 4 does.** kℓ⁴ has the dimension of (momentum per unit length/ρ)². It is the one exponent for which the birth mark needs only the drag and a shape ratio; any other leaves a power of θ in b.

η and c enter only as η c⁴: one number for all bodies, not one per body. From the disk width, η c⁴ = 0.131 (e.g. η = 0.5, c = 0.72, k0/U² = 0.21 behind the disk). Then, with nothing further adjusted:

| | b | a | S | measured S |
|---|---|---|---|---|
| disk | 10.2 (fitted) | 1.148 | 0.69 | 0.68 |
| noise start | 1.46 | 0.742 | 0.187 | 0.267 |
| sphere, C_D 0.47, L = d | 31.6 | 1.42 | 1.32 | not looked at; see exposures |

The noise start comes out 30% low in S (12% in a); it needs b = 2.5, a 15% larger c than the disk's. Not blind: I knew that number. A fourth power is sensitive: **the weak point is L and c, not the energy.** For a sharp-edged body L is geometry. For a smooth body it is the separated width, which this bookkeeping does not give. For a streamlined body or a flat plate nothing separates and the start is the boundary layers' own (the archive's trailing-edge mirroring).

## One surprising prediction

**A sphere's wake spreads, per unit of its own deficit, 1.9 times as fast as a disk's** (range 1.1 to 1.9 for a separated width from 0.8 d to d), at x/θ of 10² to 10⁵, in the same tunnel. The blunter, draggier body makes the weaker mixer per unit momentum. It comes with peak u′/U0 about 1.8 times the disk's. Someone with a memoryless model expects 1.0.

I hold it with little confidence, and say why: the implied sphere u′/U0 is near 3 at α = 1.5, implausibly large, and one unverified figure in an allowed file (0.51 for a sphere, at a Reynolds number the same file calls too low for this regime) is 2.6 times below. It is the sharpest thing F4 says about bodies, and a likely place for it to die.

Second, safer: with births matched to the two measured widths (b = 10.2 and 2.52) the ratio of growth rates is 2.54 at x/θ 10³, 2.48 at 10⁴, 2.46 at 10⁵. **The two wakes do not merge.** With the bookkeeping births it is 3.7 falling to 3.55.

## Question 2: one C_μ for wake and core

A point in the channel core lives on imports; its local P/ε is 0.03, but the layer as a whole pays its way (r̄ = 1). A point in the far wake lives on the past of the whole layer (r̄ ≈ 0.1). Local r cannot tell these apart, the section ratio can. So C_μ(r̄) gives 0.09 in the core and 0.17 (noise birth) to 0.25 (disk birth) in the far wake, from one curve. This takes the in-print use of the function (a layer average, Vera's fact 4) as the physics rather than a convenience. Costs: non-local (above); uv/k in the wake still wants checking against 0.244 (disk) and 0.321 (simulation), and the disk's K is high.

## Question 3: the runaway. My first card was wrong

I blamed ν_t|∇ln b|². That term is only the chain rule of linear diffusion of b, which obeys a maximum principle. Planar, uniform k: b_t = D (b^(1/4) b_x)_x is porous-medium spreading with a finite front, speed **V = 4 |∂ν_t/∂n|** (checked: 1.43 measured, 1.44 from the profile). With k varying, the mark is also carried outward, toward low k, at ν_t |∇ln k|. Nothing runs away, and a uniform mark stays uniform.

The cause was F1's **stamp**: its 7∇·(∇k)/k − 4∇·(∇ε)/ε are unbounded second derivatives at a turbulent front. Same birth (k0 = 0.257): with them b grows 6×10⁵-fold; without them it stays within 1.36-fold. A second trap (F4a, below): with a partial blend those terms fed the mark from the edge and answers hung on where I cut the edge off. F4 has no second derivative of k or ε.

## Question 4: is one invariant enough

Not if both data hold: grid 1.18 ± 0.02 means m ≈ 2.9 (Saffman, 3), wake means 4.0 to 4.3. m = 3 in the wake would raise u′/U0 as x^(0.2); measured −0.04. m = 4 misses the grid by 13%. What would decide: (i) in one simulation code, decay of uniform boxes started with and without net linear impulse, against the decay in a far wake's core with the mean deficit removed. If the box gives 6/5 and the cut-out wake gives 4/3, the exponent belongs to the birth and the mark needs two numbers (b and m), or the two invariants carried side by side. (ii) A grid and a single body in one tunnel. I have not built the two-invariant form: it adds a state and, so far, one number to set on each.

## Question 6: turning homogeneous shear, stated blind

Start isotropic, S k/ε = 18, k = 1, R = 2Ω/mean vorticity. **No form here contains a viscous term in homogeneous flow, so Re_λ = 32 does not enter.** Energy over its start:

| St | 2 | 4 | 6 | 8 | 10 | 14 |
|---|---|---|---|---|---|---|
| F3, R = 0 | 1.38 | 2.66 | 4.94 | 8.44 | 13.4 | 28.9 |
| F3, R = −1/2 | 1.39 | 2.82 | 5.68 | 10.5 | 17.9 | 42.1 |
| F3, R = −1 | 1.26 | 1.42 | 1.07 | 0.87 | 1.00 | 0.82 |
| F3, R = −3/2 | 1.08 | 0.84 | 0.89 | 0.72 | 0.76 | 0.66 |
| F3, R = +1/2 | 1.24 | 1.25 | 0.89 | 0.89 | 0.99 | 0.71 |
| F4, every R | 1.75 | 2.96 | 4.77 | 7.37 | 10.9 | 21.4 |

Two codes each (RK4; LSODA), agreeing to 10⁻⁷. F4 is blind to rotation and says so. F3 is the old form, unchanged.

## The other forms (kept, with equations)

**F1** (first card): local r = P/ε; w = min(r,1)⁴; ν_t = C_μ(r)k²/ε (F1a) or 0.09 (F1b);
D ln b/Dt = (1−w) H + w E, H = (1/k)∇·(kν_t∇ln b) + ν_t|∇ln b|², E = (7−4·1.5) P/k + 7∇·((ν+ν_t)∇k)/k − 4∇·((ν+ν_t/2.24)∇ε)/ε; k as F4. Pipe: F1b 5.67 4.40 3.10 1.78 0.51; F1a 5.28 3.99 2.66 1.31 0.24. Channel core C_μ 2.4× high (F1a); F1b's disk K 5× high; runaway band as above.

**F2** (two generations): ν_t = C_μ(r)(√k1 ℓ1 + √k2 ℓ2), ℓ2 = k2^(3/2)/ε2, ε1 = k1^(3/2)/ℓ1, r = P/(ε1+ε2);
Dk1/Dt = −ε1 + ∇·(ν_t∇k1); D ln ℓ1/Dt = √k1/(4ℓ1) + (1/k1)∇·(k1ν_t∇ln ℓ1) + ν_t|∇ln ℓ1|²;
Dk2/Dt = P − ε2 + ∇·(ν_t∇k2); Dε2/Dt = (ε2/k2)(1.44P − 1.92ε2) + ∇·((ν_t/1.3)∇ε2).
Parents born at bodies and inlets only. Standard k-ε in developed walls. Forgets: disk u′ slope −0.27 to −0.29 against −0.040. F2b (production shared by energy) also forgets (a → 0.52).

**F3** (stresses carried): DR_ij/Dt = P_ij + G_ij − 1.8(ε/k)(R_ij − (2/3)kδ_ij) − 0.6 dev(P_ij + G_ij/2) − (2/3)εδ_ij + ∇·((ν+0.09k²/ε)∇R_ij);
P_ij = −(R_ik ∂U_j/∂x_k + R_jk ∂U_i/∂x_k), G_ij = −2Ω_k(e_ikm R_jm + e_jkm R_im); b and ε as F1 (in homogeneous flow: Dε/Dt = ε[(1.75−0.25w)P − 1.75ε]/k). Near walls borrows the two-layer eddy viscosity; unfinished there. Without rotation: P/ε 1.50, b11 .174, b22 −.087, b12 −.179. Contraction with rotation: exactly no effect.

## What would kill it

- **F4:** a sphere wake, in the self-similar regime, spreading no faster per deficit than a disk's; two far wakes of equal drag merging; r̄ having no definition that survives a second dimension; jets failing to settle in the equations (my runs to x = 2000 have not settled); a far wake measured with uv/k and ε like a channel core's.
- **F1:** the channel core and wake C_μ, already against it. **F2:** already loses the disk's flat u′. **F3:** rotating shear at R = −1.
- **Core:** equal-drag bodies giving one far wake at one Reynolds number in one facility; or the disk-to-DNS gap being Reynolds number or facility.

## Reach

Free flows living on savings (wakes behind bodies, merging and decaying wakes, grids): that is where the mark acts. Wall flows: r̄ = 1, no memory by design. 2-D and 3-D: k and b are scalar transport equations; r̄ is the obstacle. Rotation and curvature: not in F4.

## Every form tried (12; F1, F2, F3 kept beside F4)

1 passive dye (diluted as x^(−2/3)). 2 k-ε with sliding C1 and ordinary ε diffusion (every birth ends at K ≈ 0.05). 3 relaxation to the local stride (homogeneous P/ε = 1). 4 cohorts (collapses to one-population answer). 5 organisation throttling the cascade (disk dissipation coefficient is higher, not lower). 6 Saffman m = 3 (wrong u′ slope). 7 F2b (forgets). 8 F1. 9 F2. 10 F3. 11 F4a: F1 with section-average r̄ blended as before: quiet births diverge and hang on the edge cut-off; dropped. 12 **F4**.

## Solves, slips, exposures

- Wall-flow solves through the row guard, all smooth pipe R⁺ 19778: 12 in round one, 4 in round two (3 marching, 1 boundary-value), none near a row for a converged result. Free-shear and homogeneous model solves unguarded, a few hundred. No channel solve.
- Slips: the wrong runaway cause in the first card; F4a's edge pathology; an earlier floor on k gave a false jet runaway.
- Exposures: the round-wake README quotes plane-wake growth values (closed), names a project result, and **quotes the sphere figure 0.51** (I saw it before making the sphere prediction, so that is not blind). Vera's facts gave earlier model numbers for this wake. The AGARD README describes closed cases' set-ups. The seed file shows seeds 1 to 3. Card names seen in a listing; none opened.
- Files read: round one's list, plus all `wall_budget_dns/zpg/bud_*`; the `zpg_sillero` files were opened by a script that could not parse them (no number used).

## QUESTIONS FOR THE LIBRARIAN

1. Has a cross-section or otherwise non-local production-to-dissipation ratio been tried as an argument of a coefficient? Any definition of it for more than one dimension?
2. Is there a sphere or other separated-body far wake on file with its Reynolds number (without telling me its spreading if it is kept for tests)?
3. Did any earlier transported-quantity wake solve start from the body's drag bookkeeping?

## Questions to colleagues

- Carla: can r̄ be replaced by a local field that integrates transport away (an elliptic average) without a new length?
- Jonas: is separated width a geometric quantity you can give me for smooth bodies?
- Freya: F4 is blind to rotation; what would your stir write into b?
- Ines: the disk's K is 2 to 3× high at the right width: it needs more stress per unit energy. Does lock-or-tumble give that?

---
*Added 2026-12-23 at Maya's invitation, after the librarian's answers; the rest of the card is unchanged. Ravi:*
"Not mine: the shape of C_mu(r) (published LRR-IP equilibrium, Rodi) and feeding it a layer P/eps (in print; used here before in integral form, at 1/0.78 times my level). Mine as far as I know: taking it as int P / int eps inside a solved closure with a carried birth mark, at C_mu(1)=0.09. That ratio is exactly 1 in a developed channel or pipe; a stress-weighted average, the printed choice, need not be, and I have not computed it."
