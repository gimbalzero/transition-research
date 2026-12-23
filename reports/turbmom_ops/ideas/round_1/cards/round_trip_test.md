GROWER REPORT  idea=round_trip_test  commit=15a518590d796946ab09d3e6505b43060c363906

All numbers are screen-grade. Nothing was saved in the repository.

## 0. What a reader should know first
1. **Profiles and <uv> add nothing to the seed's existence test.** On flows that satisfy the momentum balance, the loop integral of ∫T dS equals a loop integral of global numbers only. So cycles and three-flow tests on a two-driving family can only test those global numbers.
2. **A sharper form exists and needs only one geometry: a channel with a weak body force.** Its right-hand side comes from calibration data already in hand.
3. **A published statement threatens the core.** Luchini (arXiv 1811.11877, a letter) says DNS of a zero-resultant volume force gives a flow-rate change of the opposite sign to what any positive eddy viscosity gives. If that is right, and because ∂U/∂G rises monotonically from wall to centre in channel DNS, the core is contradicted. See §6. I have not seen the DNS numbers or the force shape.

## 1. Core, restated
The turbulent shear stress T(y) = -<uv> is the derivative of one functional of the whole mean shear profile, T = δΦ[S]/δS, with S = dU/dy. The functional may depend on geometry and fluid, not on the driving. Convex Φ is the seed's version. "Some smooth Φ, convex or not" is what the symmetry tests probe.

**What must be true in nature.** How much a shear change at y' alters the stress at y must equal how much the same change at y alters the stress at y'. Convexity adds ∫ΔT ΔS ≥ 0. The stress must also be a single-valued function of the present mean shear, so no history and no multiple states. It therefore applies to statistically steady flows only; decaying and growing homogeneous shear are outside it.

**Everyday picture.** Press a spring mattress at A and read the sag at B. Swap A and B and the reading is the same, if the mattress stores energy.

**What is carried or given up.** The bookkeeping is one scalar. Given up: any local formula as the starting point, and every transport model whose equations do not come from the same scalar as the stress.

## 2. Forms (procedures), then rule instances

Momentum in parallel flow: νS + T = τ(y), with τ' = -(G + f). G is the pressure gradient over density and f any added steady force. A steady force does not enter the fluctuation equations, so T[S] is the same functional with or without it. That is why forcing is a clean probe.

**F1, pairs and cycles (seed).** For flows i and j require ∫(T_i-T_j)(S_i-S_j) ≥ 0. For every cycle require Σ∫T_k(S_{k+1}-S_k) ≤ 0.
- Inputs: S and T profiles.
- Verdict: "no" if any pair or 3-cycle violates by more than 4 standard errors, else "not broken". I coded pairs and 3-cycles only, not longer cycles.
- It tests convexity, not existence.

**F2 and F2b, loop circulation (seed's mend; F2b is my repair).** W = ∮Σ a_k dq_k over a closed loop of drivings a_k with conjugate fluxes q_k. For two walls, W = ∮(G dq + τ_mid dU_w) in p = q - U_w h/2 and U_w.
- F2: trapezoid on corners, with a "yes" floor of |D| < 0.05.
- F2b: 8 flows, Simpson, with |W8-W4|/3 as the truncation error. D = W/(area·sqrt(J11·J22)), where J = ∂q/∂a.

**F3 and F3b, local reciprocity (seed step 7).** D = (J12-J21)/sqrt(J11·J22) by central differences.
- F3: 4 flows.
- F3b: 4+4 flows at steps e and e/2, Richardson, with the difference as the truncation error.
- Frozen rule: σ² = noise² + truncation² + grid². **No** if |D| > 3σ. **Yes(0.01)** if |D| < 2σ and 2σ < 0.01. Otherwise **undecided**.

**F5, flow-rate reciprocity (new).** Add a weak force f to one channel. Symmetry of the response, taken between f and a uniform force, gives exactly

  δ∫U dy = ∫ f(y) ∂U/∂G dy   (over the half channel)

- ∂U/∂G is the Reynolds-number dependence of the unforced mean profile, at fixed h and ν.
- In wall units, δU_b+ = (1/2)∫₀¹ f̂ w+ dη, with f̂ = f/G, η = y/h_half and w+ = ∂U/∂u_τ = U+ + ∂U+/∂ln Re_τ at fixed η.
- Statistic R = measured/predicted. **No** if |R-1| > 3σ. **Yes(δ)** if |R-1| < 2σ and 2σ < δ. Otherwise undecided.
- It needs no second driving, no moving wall and no <uv>. It holds for any smooth potential, convex or not.

**Constants.** F1 to F5 have none.

### What the loop tests can and cannot see (derivation)
∮∫T dS dy = ∮∫τ dS dy - ν∮d∫S²/2 = ∮(G dq + τ_t dU_w). Here τ_t is the total stress at the moving wall, taken with q and U_w as variables.
- The viscous part is exact and drops out.
- Checked numerically for 9 laws: the profile loop and the global loop agree to all 5 printed digits.
- So a k-parameter driving family tests only a k-dimensional contraction F(drivings). A law with no profile-level potential whose contraction is symmetric passes every such test, whatever profiles are measured. More independent forcing shapes are the only way to see more.
- The seed's step 6 (build the potential from the data) is then a path integral of the global form. I did not build it.

## 3. Blind trials on made-up flows
**Testbed.** Periodic domain, no walls, two forcing shapes (cos y, sin 2y), 48 and 96 points, position-dependent length scale.
- Laws with a potential: power law; mixing length l(y); nonlocal Kᵀφ(KS); damping on local total stress; a variational one-equation law.
- Laws without: damping on a wall stress; l²·(filtered |S|)·S; a "look-alike" identical to mixing length on every single-driving flow; standard k-l.

**Honesty on blindness.** The first designs were changed after seeing their failures:
- A loop centred at equal drivings hid the look-alike, whose defect has zero derivative there.
- The trapezoid loop gave a wrong "no" to mixing length.

The frozen F3b rule was then applied once to 60 random laws and parameters. I wrote both the laws and the rule, so this is blind to the draws, not to the families.

**Frozen F3b on the 60-law holdout**

| flux noise | law | yes | no | undecided |
|---|---|---|---|---|
| 1e-4 | with potential (30) | 12 | 1 (wrong no, 3%) | 17 |
| 1e-4 | without (30) | 6 | 19 | 5 |
| 1e-3 | with potential (30) | 0 | 0 | 30 |
| 1e-3 | without (30) | 0 | 11 | 19 |

- All 6 wrong "yes" had a true |D| below 0.01.
- Of the 11 non-potential laws with |D| > 0.05: 10 "no", 0 "yes", 1 undecided.
- Some laws with a potential computed |D| of 0.10 and 0.16 from grid error alone (kink in |S|S). The grid term kept them "undecided".

**Fixed set of 9 laws**

| procedure | wrong no | wrong yes | note |
|---|---|---|---|
| F1 | 0/5 | 3 of 4 laws, at 0, 1% and 3% profile noise | caught only the wall-damping law; the look-alike passes |
| F2 (first design), noise 1e-4 | 0.20 | 0.50 | dropped: truncation and a bad loop centre |
| F2b, noise 1e-5 to 5e-3 | ≤0.002 | 0 | look-alike and wall damping "no" at every level; k-l (D=-0.021) mostly undecided |
| F3b, same | 0 | 0 | at noise 1e-4, k-l "no" 100%; at 5e-3, look-alike "no" 77% |

**Accuracy needed.** With steps of ±25% of the driving, s.e.(D) ≈ 20 × the relative flux error (F3b). For F2b with half-width 30% it is ≈ 5 ×.

**Standard k-l has a small defect** (D = 0.001 to 0.03 across draws). A two-driving test would have little power against one-equation laws of that kind.

## 4. Classes of turbulence law, on paper and checked
| class | potential? | reason or check |
|---|---|---|
| any algebraic T = φ(y,S), fixed l | yes | Φ = ∫∫φ dS dy; convex if ∂φ/∂S ≥ 0 |
| damping on **local** total stress | yes | implicit, but still T = ψ(y,S) |
| damping or length set by the flow's **wall** stress | no | rank-one asymmetric Jacobian; channel R = 1.165 on the force U²-<U²>, 0.84 on a sheet at y+15 |
| T = F(y,S,S'), e.g. von Kármán length | no, unless ∂F/∂S' = 0 | δT = F_S δS + F_S' δS' is self-adjoint only if F_S' = 0 |
| Kᵀφ(KS) | yes | symmetric by construction |
| ν_t from filtered \|S\| times local S | no | testbed D = 0.03 to 0.05 |
| one carried quantity | only if its equation is the q-gradient of the same Ψ whose S-gradient is T | derivation below |
| Spalart-Allmaras | no | channel R = 0.67 (U² force), 1.09 (sheet) |
| Wilcox 2006 k-ω | no | channel R = 0.46, 1.32 |
| stress transport, SST | not derived, not computed | |

**The one-equation statement.** With k = q², ν_t = l q and Ψ = ∫[l q S²/2 - q³/(6l) - (γ/2) l q q'²], the carried equation is

  ν_t S² - k^{3/2}/l + γ[(ν_t k')' - (3/4) ν_t k'²/k] = 0.

It is the standard k-l equation plus one definite extra sink, -(3γ/4) ν_t k'²/k. So a potential rule is possible with a carried quantity, and it fixes that term.

**Channel check, two codes, Re_τ 1200.**
- Laws with a potential (two mixing lengths, the variational law) give R = 1.000 to within 4e-4 on four force shapes. This checks the code and the identity.
- SA and k-ω values agree between the two codes to about 0.3%.

**What would follow for a rule**
- Damping and length scales may use geometry and the local total stress, not the wall stress of the flow.
- A carried quantity must be variational, as in F4.
- The response to any body force is then fixed by the Re-dependence of the unforced profile. A rule that gets the profiles at all Re right gets the flow-rate response to every weak force right.

### Rule instances (a priori on channel DNS, Re_τ 550, 950, 2000: measured S in, T compared with -uv)
All have Φ[S] = max over q ≥ 0 of Ψ. Ψ is convex in S for each q, so Φ is convex.
- **F4:** Ψ = ∫[l q S²/2 - q³/(6l) - (A/2)ν q²/l² - (γ/2) l q q'²], T = q l S, l = κy. Fails: maximum error about 0.5 to 0.65 u_τ²; T(y+10) is 0.63 to 0.83 against 0.42 to 0.44 (range over the two fits). The failing assumption was damping by viscous dissipation alone.
- **F4b:** stress coefficient damped, l Q S²/2 with Q = qR/(R+A), R = ql/ν, T = Q l S. Still fails: rms 0.18 to 0.26, maximum about 0.5. The failing assumption was l = κy out to the centre.
- **F4c:** Q = q(1-e^{-R/A})², l = κy(1-y/2h). Fitted κ = 0.364, A = 6.69, γ = 8.8. rms 0.08 to 0.09, maximum 0.20 to 0.24 u_τ², T(y+10) 0.38 to 0.40. It is not a usable rule yet.
- **Constants, 3.** All set a priori on the smooth channel. γ multiplies gradients of q, which vanish in a uniform constant-stress layer, so the list sets it poorly (correlation with A is -0.96).

**Limits of F4 to F4c**
- **Wall:** T goes as y⁴ (F4) or y⁸ (F4b). F4c has q = 0 below a threshold unless diffusion reaches in.
- **Zero shear:** T = 0 wherever S = 0, so it cannot carry stress across a velocity maximum. This is a real defect.
- **No viscosity:** the A-terms vanish.
- **Frame:** tensor form q l S_ij with S_ij S_ij in Ψ; Galilean invariant.
- **Not tested:** no friction was compared and no wall solve of F4c was made.

**Limits of the principle itself**
- It is silent on wall behaviour, on the zero-stress point and on friction.
- Reflection symmetry makes Φ even.
- Momentum and energy integrals are untouched.
- In 2-D and 3-D, R_ij = -δΦ/δS_ij (deviatoric), with frame rotation as a setting of Φ. The symmetry belongs to the stress operator only: mean convection breaks symmetry of the flow's total response, so it must be subtracted first.

## 5. The prediction
At Re_τ = 1000 in a smooth channel, add a weak steady streamwise force in a thin sheet at y+ = 15 in each half (Gaussian in ln y+, width 0.2), carrying a fraction ε of the wall stress. Then

  **δU_b+ = (7.75 ± 0.15) ε.**

- Two routes from calibration DNS give 7.68 (one profile) and 7.83 (two Reynolds numbers). No constant is used.
- Freezing the eddy viscosity at its DNS value gives 10.8.
- A sheet at y+ = 100 gives (9.48 ± 0.1) ε, against 16.6 frozen.
- For the zero-net-force field f/G = U²/<U²> - 1: δU_b+ = (0.33 ± 0.005) ε, against 0.69 frozen.

The ± covers the two routes, not the DNS sampling error.

For comparison, the models' own responses on the sheet at y+15, at Re_τ 1200 (not 1000):

| model | δU_b+/ε |
|---|---|
| mixing length, wall-stress damping | 6.29 |
| SA | 8.39 |
| mixing length, nominal damping | 8.84 |
| k-ω | 9.49 |

**The surprise for a user of the usual models** is that the response to any force is read off the Reynolds-number drift of the unforced profile, exactly.

**What a test needs.** Forced channel DNS at Re_τ near 1000, or lower with two nearby unforced runs for w. Use ±ε pairs and check linearity.
- With ε = 0.05, the signal is δU_b+ ≈ 0.39.
- Getting σ_R = 0.05 means resolving 0.02 wall units, about 0.1% of U_b.
- At σ_R = 0.05 on the sheet, a truth like k-ω (R=1.32) is rejected with probability about 1.0, like the wall-damped mixing length 0.58, like SA 0.12. σ_R = 0.03 gives 1.0, 0.99 and 0.51.

**What the outcomes mean**
- **R ≠ 1:** the whole family is excluded.
- **R = 1:** not proof. It does separate the principle from SA and k-ω as computed here.

**Two-driving test (Couette-Poiseuille, closed to me).** It needs 8 flows around a loop with both U_w and p away from zero, or 4+4 about one point. Each flow gives four numbers: G, q, U_w and mid-gap total stress.
- To see D = 0.1 at 3σ, F3b needs flux errors near 0.17% and F2b near 0.7% (with small truncation).
- A loop on a symmetry axis passes for any law.
- I did not compute what D the standard models give there.

**On calibration data alone** the existence test cannot be run. Channel and pipe are one-driving families, where S and T rise together.

## 6. What would kill each form, and the core
- **F1:** a violating pair or cycle removes the convex version only.
- **F2b, F3b:** D ≠ 0 removes the core.
- **F5:** R ≠ 1 removes the core.
- **F4c:** a wall solve missing friction on channel or pipe, or a measured stress where S = 0.
- **Core:** any asymmetry of the stress response, or two statistical states at one mean shear.

**The open threat (unverified).**
- The letter says a volume force F with zero resultant gives, in DNS, a flow rate of the opposite direction to laminar, and that every positive eddy viscosity gives the laminar sign. For the sign to be provable for every ν_t, ∫_y^h F dy must be of one sign.
- The core gives δq = ∫ w' (∫_y^h F) dy. Here w' ≥ 0 in the channel DNS at Re_τ 1000 (to 2e-5).
- So the core predicts the laminar sign, and the reported DNS would contradict it.
- The source is Russo & Luchini, JFM 790:104 (2016). I could read its abstract page only.
- To check: the force shape, Re_τ, the DNS flow-rate change and its error bar. This is the first thing a tester should do.
- My guess that the force is ∝ U² - <U²> is my own reconstruction from slow wall undulation and is unchecked. For that force SA and k-ω also give the laminar sign (0.19 and 0.135), so they would disagree with such a DNS too.

**Other weaknesses, as facts**
- Turbulence is far from equilibrium and I know no argument for reciprocity.
- The passive-field kernel of Park & Mani (arXiv 2108.10898, Re_τ 180) is reported as not symmetric in its tensor indices. It does not address symmetry in y and y'. It is also not the self-consistent response.

## 7. Reach
- **Within reach if it holds:** any parallel flow with several drivings or added forces (two walls, forced channel or pipe, transpiration-free mixed driving). One potential would tie their responses together. Rotation and curvature enter as settings of Φ.
- **Not reached:** comparisons between different geometries, absolute stress levels, transients and decay, anything with memory.

## 8. Forms tried and dropped: 9
| form | status |
|---|---|
| F1 pairs and cycles | kept as a convexity test only; wrong "yes" 3/4 |
| F2 trapezoid loop, floor threshold | dropped: wrong no 0.2, wrong yes 0.5 |
| F2b Simpson loop with truncation error | kept |
| F3 four-flow reciprocity | superseded by F3b (no truncation estimate) |
| F3b Richardson | kept; this is the frozen holdout rule |
| F5 forced-flow reciprocity | kept; strongest form |
| F4 variational one-equation | dropped: buffer overshoot |
| F4b damped stress coefficient | dropped: outer overshoot |
| F4c two-wall length | kept as an instance, not a rule |

Also dropped, not counted: a separate "profile three-flow" test (identical to the global one, §2), and a kink-free-loop assumption that the mixing length broke.

## QUESTIONS FOR THE LIBRARIAN
1. Has the project held or computed a turbulent channel's mean response to a body force (Russo & Luchini 2016 or any forced DNS)? Is the full paper in the owner's Drive or `papers.md`?
2. Has any earlier idea proposed a variational, potential or reciprocity principle, and what happened to it?
3. Has a symmetry check of a nonlocal eddy-viscosity kernel in y and y' been made?
4. Is there a set of two-driving parallel flows with G, q, wall speed and wall stress on a closed loop? (I ask only whether it exists.)
5. Has a wall-stress-damped closure ever been separated here from a local-total-stress-damped one?

## Files read
**Repository**
- `ideas/round_1/grower_packet.md`
- `ideas/round_1/seeds/invented_method.md`: Seed 1 and its second pass. The command output also showed the other seeds' second passes and the start of seeds 1 to 3.
- `ideas/round_1/datapack.txt`: first 150 lines.
- `tools/b1d_row_guard.py`: whole file.
- `data/channel_dns_lm2015`: mean profiles, Re 180, 550, 2000.
- `data/channel_dns`: Hoyas 550, 950, 2000 and Lozano 4200 `.prof`.
- `data/wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat`
- Directory listings of the data folders.

`CLAUDE.md` was in my context.

**Web** ([Luchini letter](https://arxiv.org/pdf/1811.11877), [Russo & Luchini abstract](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/linear-response-of-turbulent-flow-to-a-volume-force-comparison-between-eddyviscosity-model-and-dns/68E0E46EBB3B6AD0A04CCF9BD68E17C6), [Park & Mani](https://arxiv.org/pdf/2108.10898), [Gattere et al. slides](https://re.public.polimi.it/bitstream/11311/1297513/2/GATTF06-25.pdf), plus search result summaries).

**Disclosures**
- The Luchini letter shows a figure and text comparing Couette and Poiseuille mean profiles at Re_τ 1000. Couette flow is closed. I saw it by accident and used it in nothing.
- The row guard's stop message told me a channel row lies within 0.6% of Re_τ 550.

## Solves
- **Wall-flow solves through the guard: 164.** All smooth plane channel at Re_τ 1200: 132 in the first code, 28 in the second, 4 that failed while the second code had a bug. 12 further attempts at Re_τ 550 were stopped before solving.
- **Periodic made-up flows: 2026.**
- **A priori q-equation solves on measured shear:** 414 counted, plus one run that crashed before printing its count.

My scratch directory is removed. Other agents' directories in the shared scratch folder were not touched. `git status` shows changes under `reports/turbmom_ops/ideas/round_1/` (`log.md`, `librarian/`) that are not mine.
