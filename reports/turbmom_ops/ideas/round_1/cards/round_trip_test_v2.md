GROWER REPORT  idea=round_trip_test  commit=15a518590d796946ab09d3e6505b43060c363906
VERSION 2 (Carla), complete; store it beside version 1. All numbers are screen-grade. I saved nothing in the repository.

## 0. What changed since version 1
1. **Stress transport is now computed.** It has no potential once anything diffuses, but its flow-rate defect is only 1 to 5%. Forced-channel tests of the accuracy costed here would not exclude it.
2. **A version-1 statement was wrong.** R_ij = -δΦ/δS_ij cannot hold as a tensor law: it forces uu = vv in plane shear. The principle is, so far, a statement about the shear stress in parallel flow.
3. **Turning frame:** the three cases are derived, and each has its own test.
4. **F5** has predictions at Re_τ 550 with an uncertainty, and a costed four-run test.
5. **Error found and fixed.** My first stress-transport length scale was wrong in both codes (b^(-3/2) for b^(-3/4)). It gave defects of 30 to 50%. Those numbers are discarded.

## 1. Core
The turbulent shear stress is the derivative of one functional of the whole mean shear profile: T = δΦ[S]/δS, with S = dU/dy.
- Φ depends on geometry and fluid, not on the driving. Convex Φ is the seed's version; any smooth Φ is what symmetry tests probe.
- **In nature:** a shear change at y' alters the stress at y exactly as much as the same change at y alters the stress at y'. The stress is single-valued in the present mean shear, with no history. Convexity adds ∫ΔT ΔS ≥ 0.
- **Picture:** press a spring mattress at A, read the sag at B; swap, and the reading is the same.
- **Given up:** local formulas as the starting point, and any transport model whose equations do not come from the same scalar as the stress.

## 2. Forms
Parallel flow: νS + T = τ(y), τ' = -(G + f). G is the pressure gradient over density and f an added steady force. f does not enter the fluctuation equations, so T[S] is unchanged by it.

| form | procedure or equation | verdict rule | constants |
|---|---|---|---|
| F1 | pairs ∫ΔTΔS ≥ 0; cycles Σ∫T_k(S_{k+1}-S_k) ≤ 0 (pairs and 3-cycles coded) | "no" above 4 s.e.; tests convexity only | 0 |
| F2b | loop W = ∮Σa_k dq_k over drivings a, fluxes q (8 flows, Simpson); D = W/(area·√(J11J22)), J = ∂q/∂a. Two walls: W = ∮(G dq + τ_mid dU_w) | as F3b | 0 |
| F3b | D = (J12-J21)/√(J11J22) from 4+4 flows, Richardson | no if \|D\|>3σ; yes if \|D\|<2σ<0.01; else undecided. σ² = noise² + truncation² + grid² | 0 |
| F5 | one weak force f in a channel: δ∫U dy = ∫f ∂U/∂G dy. In wall units δU_b+ = ½∫₀¹ f̂ w+ dη, f̂ = f/G, w+ = U+ + ∂U+/∂ln Re_τ at fixed η | R = measured/predicted; no if \|R-1\|>3σ_R; yes(δ) if \|R-1\|<2σ_R<δ | 0 |
| F5b | F5 with both sides from one code: runs with ±force and runs with ±ΔG (which give w) | as F5 | 0 |

**Loop tests see only global numbers.** ∮∫T dS = ∮(G dq + τ_t dU_w), because the viscous part is exact. τ_t is the moving-wall stress. So profiles and <uv> add nothing to existence, and a k-driving family tests only a k-dimensional contraction. Checked on 9 laws to 5 digits. The seed's step 6 (building Φ) is then a path integral of the global form; I did not build it.

**Rule instances** (all with Φ = max over q ≥ 0 of Ψ, hence convex):
- **F4:** Ψ = ∫[lqS²/2 - q³/(6l) - (A/2)νq²/l² - (γ/2)lq q'²], T = qlS, l = κy.
- **F4b:** stress coefficient qR/(R+A), R = ql/ν.
- **F4c:** coefficient q(1-e^{-R/A})², l = κy(1-y/2h). Constants κ = 0.364, A = 6.69, γ = 8.8, set a priori on channel DNS (Re_τ 550, 950, 2000).

A priori errors in T: F4 about 0.5 to 0.65 u_τ² maximum; F4b about 0.5; F4c 0.20 to 0.24 (rms 0.08 to 0.09). None is a usable rule.
γ multiplies q-gradients, which vanish in a uniform constant-stress layer. The calibration list sets it poorly (correlation with A -0.96).

- **F4d (paper only): a stress transport that has a potential.** See §4.

**Limits**
- **Wall:** T ~ y⁴ (F4) or y⁸ (F4b); F4c has a zero-stress sublayer unless diffusion reaches in. The principle itself says nothing about the wall.
- **Zero shear:** F4 to F4c give T = 0 wherever S = 0, a real defect. The principle allows stress there.
- **No shear:** reflection makes Φ even.
- **No viscosity:** the A terms vanish.
- **Change of frame:** Galilean invariant; for rotation see §5.

## 3. Blind trials of F1 to F3b (made-up periodic flows, no walls)
- **Laws:** with a potential: power law, mixing length, Kᵀφ(KS), local-total-stress damping, variational one-equation. Without: wall-stress damping, filtered-viscosity, a look-alike identical to mixing length on every single-driving flow, k-l.
- **Honesty:** designs were changed after seeing early failures (a loop centre that hid the look-alike; a trapezoid that gave a wrong "no"). The frozen F3b was then run once on 60 random laws. I wrote both the laws and the rule.

| F3b holdout | yes | no | undecided |
|---|---|---|---|
| noise 1e-4, with potential (30) | 12 | 1 wrong | 17 |
| noise 1e-4, without (30) | 6 | 19 | 5 |
| noise 1e-3, with (30) | 0 | 0 | 30 |
| noise 1e-3, without (30) | 0 | 11 | 19 |

- All 6 wrong "yes" had |D| < 0.01. Of 11 non-potential laws with |D| > 0.05: 10 "no", 0 "yes".
- F1 passed 3 of 4 non-potential laws (wrong yes); no wrong no on 5.
- The first trapezoid loop had wrong no 0.2 and wrong yes 0.5 and was dropped.
- On the fixed set of 9 laws, F2b and F3b had wrong yes 0 and wrong no ≤ 0.002.
- s.e.(D) ≈ 20 × relative flux error (F3b, ±25% steps) or ≈ 5 × (F2b, half-width 30%).

## 4. Which classes have a potential
| class | potential? |
|---|---|
| any algebraic T = φ(y,S), fixed or geometric length, damping on **local** total stress | yes |
| Kᵀφ(KS) | yes |
| damping or length set by the flow's **wall** stress | no |
| T = F(y,S,S'), e.g. von Kármán length | no unless ∂F/∂S' = 0 |
| ν_t from filtered \|S\| times local S | no |
| one carried quantity | only if its equation is the q-gradient of the same Ψ |
| k-l, SA, k-ω, one-length stress transport with diffusion | no |

**One equation.** Ψ = ∫[lqS²/2 - q³/(6l) - (γ/2)lq q'²], k = q², gives standard k-l plus one definite sink:
ν_t S² - k^{3/2}/l + γ[(ν_t k')' - (3/4)ν_t k'²/k] = 0.

**Stress transport** (production, linear return C1, linear rapid C2, one length, ε = k^{3/2}/L).
- *Homogeneous or local equilibrium.* T² = b vv k with b = (1-C2)/C1, and it reduces to T = b₂^{3/2}L²S|S|, b₂ = b(2/3)(C1+C2-1)/C1. That is a mixing length. **It has a convex potential for every constant set** with C2 < 1 and C1+C2 > 1.
- *Turbulent diffusion, exact case.* At C1 = 1 (viscous terms aside) vv = (2C2/3)k. In one-signed shear T = βk solves the system. Then δT/δS = βL_k⁻¹diag(βk), not symmetric unless k is uniform.
- *General constants (hand-derived short-wave argument, not checked on its own).* The leading antisymmetric part of δT/δS cancels only if (1-C2)∂_y vv = ∂_y(T²)/(4k) at every y in every flow. vv obeys its own equation, so no constant set enforces this. **So: never, once it diffuses.** All 7 constant sets tried are asymmetric, including C1 = 0.5 and 1.
- *Size (a priori, two codes agreeing to 0.6%).*

| Re_τ 180 and 550 | R, sheet y+15 | R, sheet y+100 | R, force U²-<U²> |
|---|---|---|---|
| stress transport, 6 sets with turbulent diffusion | 0.98 to 1.00 | 0.99 to 1.02 | 1.00 to 1.05 |
| stress transport, molecular diffusion only | 1.00 | 1.00 | 0.98 to 0.99 |
| k-l | 1.00 | 1.00 | 0.99 to 1.00 |
| SA | 1.08 to 1.09 | 0.99 to 1.06 | 0.58 to 0.63 |
| k-ω 2006 | 1.17 to 1.25 | 0.98 to 1.12 | 0.45 to 0.66 |
| mixing length (code check) | 1.000 | 1.000 | 1.000 |

The weighted asymmetry of the stress-transport kernel is 3 to 13%, but it largely integrates out of these forces.

**The repair (F4d).** With b = (1-C2)vv, replace T's diffusion by b(ν_d T'/b)', so the T equation is δΨ/δT = 0 of
Ψ = ∫[TS - C1√k T²/(2Lb) - ν_d T'²/(2b) + Ξ(k,vv)].
The k and vv equations must then be δΨ/δk and δΨ/δvv, so they carry terms in T² and T'² that standard models lack. Ξ is not chosen, and nothing was run.

**Tensor form: an obstruction.** Let Φ(S,Ω) be isotropic and R_ij = -∂Φ/∂S_ij. In plane shear, rotation about the flow normal turns (S11-S22, S12) into each other and leaves Ω12 alone. So ∂Φ/∂(S11-S22) = 0 where S11 = S22, that is uu = vv. Plane shear has b11 - b22 = 0.37 (packet: +0.212, -0.157).
- So the full stress is not a gradient in 2-D or 3-D (requirement R11).
- In parallel flow the normal stresses do not drive the mean flow, so the 1-D statement survives.
- A possible escape, untested: only the mean Reynolds force is conjugate to U. In 2-D, mean convection also makes the whole flow's response unsymmetric, so the test must act on the stress operator alone.

## 5. A turning channel (derivation, no data)
Spin Ω about z. The mean Coriolis force goes into the wall-normal pressure, so νS + T = τ still holds and T = T[S;Ω]. Write J = δT(y)/δS(y').

**(a) Reciprocity at fixed spin,** J(y,y';Ω) = J(y',y;Ω).
- Φ[S;Ω] exists and spin is a setting.
- F5 holds at each spin with ∂U/∂G at that spin.
- ∂J/∂Ω is symmetric, which ties the effect of rotation at different shears to one scalar.
- Every local rotation-corrected law φ(y,S,Ω) does this automatically.

**(b) Onsager-Casimir type,** J(y,y';Ω) = J(y',y;-Ω).
- No potential exists at Ω ≠ 0. The part of J odd in Ω is antisymmetric and does no work.
- Geometry alone (y → 2h-y) maps Ω to -Ω. So (b) means J(y,y';Ω) = J(2h-y',2h-y;Ω), testable at one spin.
- For flow rate it gives q(f) = ∫f(2h-y) ∂U/∂G(y) dy over the whole gap: a force sheet on one side acts as w at the mirrored height.
- For a local law this needs the same ∂φ/∂S on the two sides. A rule that treats the two sides differently in that derivative cannot satisfy (b).

**(c) Neither.**
- The principle is confined to Ω = 0, where asymmetry may grow linearly in Ω.
- Rotating rows cannot be tied by a potential; a rule needs a non-variational spin term.
- Rotating tests then say nothing about the core at rest.

**What theory expects.** I know no theorem for (a) or (b). Time reversal would flip S and Ω together, and it is not a symmetry of viscous, driven turbulence. So (c) is the honest default; (a) is what the core would assert if it is to cover spin.

## 6. Predictions
Sheets are Gaussian in ln y+ (width 0.2) in each half, carrying a fraction ε of the wall stress. The U² force is f/G = U²/<U²> - 1 times ε.

| δU_b+/ε | Re_τ 550 | Re_τ 1000 | frozen eddy viscosity (1000) |
|---|---|---|---|
| sheet y+ 15 | **7.65 ± 0.19** | 7.75 ± 0.15 | 10.8 |
| sheet y+ 100 | 9.45 ± 0.15 | 9.48 ± 0.1 | 16.6 |
| U² force | 0.354 ± 0.014 | 0.33 ± 0.01 | 0.69 (at 1000) |

**R's uncertainty from the prediction side** at Re_τ 550: 2.5% (sheet y+15), 1.6% (y+100), 4% (U²).
- These are the full range over three DNS sources and several derivative stencils.
- Between the three sources alone, at one stencil, it is 0.7%, 0.7% and 1.2%.
- The files held give no sampling error, so I used source spread. It includes code differences (one code sits about 0.15 lower in U+).
- Two independent scripts give the 550 values to 0.001.

**The surprise:** the flow-rate response to any weak force is read off the Reynolds-number drift of the unforced profile.

## 7. The cheapest decisive test
**Noise estimate.**
- Under constant pressure gradient, Quadrio, Frohnapfel & Hasegawa (arXiv 1509.04877; Re_τ 200, box 4πh×2h×2πh) show the bulk-velocity trace. I read an rms of about 0.18% by eye from their Figure 1.
- A momentum balance with their forcing trace gives 0.17% and a relaxation time of about 1800 ν/u_τ².
- So a run averaged over T+ has s.e.(δU_b+) ≈ 1.6/√T+. This could easily be wrong by 1.5 times; a short run should check it first.

**Design (F5b).**
- Re_τ 200, the same box, 256×128×256 points (Δx+ 9.6, Δz+ 4.8), Δt+ 0.2.
- Four runs: a sheet at y+15 with ε = ±0.1, and ΔG/G = ±0.1.
- Signal (δ+ - δ-)/2 ≈ 0.78 wall units.
- Each run: discard 10,000 ν/u_τ² (5 relaxation times), average 10,000 to 20,000.
- σ_R = 0.021 at T+ = 10,000 and 0.015 at 20,000.

**Cost.** 1.26e12 point-steps per run at the longer length. At an assumed, unmeasured 1 µs per point-step per core that is about 350 core-hours per run, 1400 for four (about 930 at the shorter length). Box size does not change the cost for a given noise. Holding the flow rate constant instead may shorten the transient.

**What it decides at σ_R = 0.015, if the truth is like each model:**

| truth like | distance from R = 1 |
|---|---|
| k-ω | 11σ |
| SA | 6σ |
| one-length stress transport or k-l | 0.7σ or less: **not decided** |

**A cheaper sign test** for the threat in §8: two runs with the U² force at ε = ±0.3 and T+ = 10,000. The predicted signal is about +0.11, roughly 9σ from zero.

I computed neither grid-resolution error nor linearity.

## 8. What would kill what
- **F1:** a violating pair or cycle removes the convex version.
- **F2b, F3b:** D ≠ 0 removes the core.
- **F5, F5b:** R ≠ 1 removes the core.
- **F4c:** missed friction in a wall solve, or measured stress where S = 0.
- **Core:** any asymmetry of the stress response, or two statistical states at one mean shear.

**The open threat (unverified).**
- Luchini's letter (arXiv 1811.11877) says a zero-resultant volume force gives, in DNS, a flow rate opposite to the laminar one, where every positive eddy viscosity gives the laminar sign.
- That requires ∫_y^h f dy of one sign. The core then predicts the laminar sign, since ∂U/∂G rises monotonically in channel DNS.
- The underlying paper is not on file, and by instruction I did not look for its numbers.

## 9. If the core fails: what that tells a rule-builder
**Removed as exact descriptions of the response:**
- every local algebraic shear-stress law, including mixing length and any damping on local quantities;
- every Kᵀφ(KS);
- every variational carried-quantity law;
- the local-equilibrium limit of stress transport.

This is wider than the variational rules.

**Left:** laws with δT(y)/δS(y') ≠ δT(y')/δS(y). Each needs at least one of:
- a quantity carried or diffused through a non-uniform state;
- a dependence on a wall or global quantity;
- a filtered shear outside a symmetric composition;
- history.

**What it must match:**
- **The measured R for named forces.** At the sheet and U² forces above, models differ from 0.45 to 1.25.
- **The antisymmetric part does no work** (<δS,(J-Jᵀ)δS> = 0). Energy-budget and production arguments cannot set it; only two-force experiments can.
- **If the sign is reversed:** the flow-rate sensitivity to a point force, w†(y), must fall over much of the outer flow. Local laws have monotone w†. In my a priori runs, mixing length and k-l are monotone; SA, k-ω and stress transport have only partial drops (1 to 12% of maximum). All still give a positive U²-force response. None of the classes I computed would reproduce the reversal.

**If instead R = 1 is measured,** that is not proof. It would set a 2% limit on the response asymmetry for those forces and would count against SA-like and k-ω-like responses.

## 10. Reach
- **Within reach:** parallel flows with several drivings or added forces.
- **Possibly:** rotation and curvature as settings, only under case (a).
- **Not reached:** different geometries, stress levels, decay, transients, memory. 2-D and 3-D need a new idea for the tensor (§4).

## 11. Forms tried: 11
- **Kept:** F1 (convexity only), F2b, F3b, F5, F5b, F4c (instance), F4d (paper only).
- **Dropped or superseded:** F2 (trapezoid loop), F3 (no truncation estimate), F4 (buffer overshoot), F4b (outer overshoot).
- **Also dropped, not counted:** a separate profile three-flow test (identical to the global one); tensor conjugacy R = -∂Φ/∂S (§4).

## QUESTIONS FOR THE LIBRARIAN, AND FOR COLLEAGUES
1. Has any idea or test here relied on normal stresses following from a scalar of the strain? §4 excludes it.
2. Is a measured a-priori stress-transport kernel, or any forced-channel DNS capacity (about 1400 core-hours at my assumed speed), available? Spending it is a matter for the coordinator and the owner.
3. To Tessa: is there any fluctuation-response argument for a driven shear flow that gives, or forbids, reciprocity of the mean response?
4. To Jonas and Freya: does your round or spin construction give the same response on swapping y and y'? If it is built from transport with diffusion, expect not.

## Files read (both rounds)
**Repository**
- `ideas/round_1/grower_packet.md`, `seeds/invented_method.md`, `datapack.txt` (first 150 lines).
- `tools/b1d_row_guard.py`.
- `data/channel_dns_lm2015` (180, 550, 2000 and README).
- `data/channel_dns` (Hoyas 180, 550, 950, 2000; Lozano 4200; README).
- `data/channel_dns_bpo2014` (180, 550, 1000, 2000, 4000 and README).
- `data/wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat`.

**Web** (with search summaries): [Luchini](https://arxiv.org/pdf/1811.11877), [Russo & Luchini abstract](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/linear-response-of-turbulent-flow-to-a-volume-force-comparison-between-eddyviscosity-model-and-dns/68E0E46EBB3B6AD0A04CCF9BD68E17C6) (round 1), [Park & Mani](https://arxiv.org/pdf/2108.10898), [Gattere et al.](https://re.public.polimi.it/bitstream/11311/1297513/2/GATTF06-25.pdf) (round 1), [Quadrio et al.](https://arxiv.org/pdf/1509.04877).

**Disclosures (unchanged):** I saw by accident a Couette-Poiseuille profile comparison in Luchini's letter and used it in nothing. The guard's stop message told me a channel row lies within 0.6% of Re_τ 550.

## Solves
- **Wall-flow solves through the guard:** 164, all in round 1 (smooth channel, Re_τ 1200). None this round.
- **Round 2, not through the guard:** closure equations solved at fixed measured shear (Re_τ 180, 550), then linearised. No mean flow or friction was computed. The row guard's scope is wall-flow solves; if you count these as such, say so, since Re_τ 550 is near a row. About 100 base solves in one code; about 1,700 perturbed re-solves in the other; this includes failed and discarded runs.
- **Round 1:** 2026 made-up periodic flows and about 414 a priori q-equation solves.

My scratch directories are removed; others' were not touched. The repository head moved during my work (now 3bda863). The untracked file under `ideas/round_1/librarian/` is not mine.
