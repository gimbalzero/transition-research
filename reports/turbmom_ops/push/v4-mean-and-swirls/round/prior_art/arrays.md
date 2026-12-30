**Jofridr: vortex-wave arrays as a rule for the mean flow (BEFORE; branch claude/v4-mean-and-swirls).**

**Read marks**
- [full] Blackburn, Deguchi & Hall 2021 (BDH), all 37 pages, from [the author's page mirror](https://webpage-a360a5.gitlab.io/pdf/BDH-JFM-924.pdf).
- [part] Montemuro et al. 2020 (pp. 1-10, 19-28). McCormack et al. 2024 (pp. 1-2).
- [abs] Hall 2018, Deguchi 2015, Deguchi & Hall 2016. No open copy of Hall 2018 found (Cambridge paywalled, Monash portal 403). What I say of it beyond the abstract is BDH's account.
- Not read: Hall & Sherwin 2010 (as quoted in BDH), Ozcakir et al. (search summaries only).

**1. Equations (BDH §2, §4)**
- Cell problem, Reynolds number scaled out. Streamwise velocity is y + U(y,z), with U = O(1). Rolls are (V,W)/Re. One streamwise Fourier wave has size Re^-7/6 outside a critical layer of thickness Re^-1/3.
- Streak and rolls (2.7a-d), steady, x-averaged: V(1+U_y) + βWU_z = ∇²U; the y and z roll equations with pressure and unit viscosity; continuity.
- Wave (2.7e), inviscid: (p_y/(y+U)²)_y + (β²p_z/(y+U)²)_z − α²p/(y+U)² = 0.
- Coupling is only through jumps across the critical layer y+U=0 (2.8-2.10): [∂V^s/∂N] = J′(s), [P] = −χJ, with J ∝ ρ²|p_s|²/(α(y+U)_N)^(5/3).
- Dropped as Re → ∞: wave harmonics, wave stress on the streak, rolls in the wave equation, x-derivatives of the mean.
- Assumed: a steady or travelling wave; periodicity in x and z; one repeating cell in y (equal local spacing); one wave per cell; chosen symmetries.
- Slow level: y = O(1/ε) in wall units. Cell depth is O(ε^-3/5), with δ = ε^(2/5) from a distinguished limit (p. 22). WKB in Y = εy.

**2. The logarithm (pp. 22-28)**
- (4.7): ū_YY + (ū_Y σ)_Y = 0, with σ = −⟨UV⟩. This is the Reynolds-averaged momentum equation with the stress taken from the cell.
- (4.13), a solvability condition: e1(α/Θ_Y)_Y + e2(β/Θ_Y)_Y + e3 Θ_YY/Θ_Y = 0. Θ_Y is the inverse cell depth.
- Self-similarity uses spanwise-isolated cells (σ → σ0β/Θ_Y) and constant α/Θ_Y. (4.13) then reads (1−B2)Θ_YY = 0, so B2(α†) = 1 is required.
- **If B2 = 1, any Θ(Y) satisfies it.** Θ_Y = 1/(Y−Y0) is chosen, from the attached-eddy idea. Y0 = 1/(σ0β) is also chosen. The authors call the linear size and this choice "assumptions to yield the log-law" (p. 27).
- B2 = 1 is **not shown to have a solution**: the adjoint problem was not solved.
- **κ is not computed.** They say it needs matching to the buffer and wake layers, which is not done (pp. 27-28, 33).

**3. Count**
- Per cell: for given α†, β† the fields, amplitude ρ and speed c follow from (2.6)-(2.10) and normalisation. Solutions lie on branches with folds.
- Slow level: three unknown functions (ū_Y, Θ_Y, α), two equations. **One function is free.**
- Also free: β; symmetry (mirror, sinuous, chevron); branch; phase between neighbouring cells; waves per cell; C1, C2, Y0.
- No selection rule is used: not greatest stress, not the fold. Neutrality of the wave follows from steadiness and fixes amplitude, not size. They note upper-branch states would widen the log range, but pick nothing by it.

**4. Size of the stress**
- **Stress is σ times the local viscous stress**, with σ fixed by cell shape and independent of speed. This follows from (4.7).
- On the sinuous branch at β† = 4, σ runs from about 0.2 (lower) to about 8 (upper) (Fig. 5).
- For the isolated cell used for the log: σ0 ≈ 0.437, valid to β† ≈ 1.5, so Yc/Y0 ≈ 1.66 (p. 29).
- **My arithmetic, not in the paper; please check.** Integrate (4.16) with total stress 1 in wall units (pressure gradient neglected). Then du/dy = 1/(1+σ) = Y0/Y. So σ lies between 0 and 0.66, du/dy stays between 1 and 0.6, and κ = εσ0β, which is small with ε. The paper takes ε ≲ 10^-3. This is a logarithm in form, not the measured one.
- There are infinitely many waves, but one cell size at each height. Unlike sizes do not interact; neighbours of nearly equal size do, and all share the slow mean. Each cell dissipates its own energy by viscosity. There is no cascade.

**5. Strength and size**
Wave amplitude comes from the cell eigenproblem. Size is not fixed by the equations. The ε^-3/5 factor is a scaling; its variation with height is prescribed. The eddies are detached and much smaller than their height (Fig. 8).

**6. Flows, comparisons, failures, stability**
- Solved: infinite uniform shear (compared with plane Couette states), then a wall-unit layer. Hall 2018 claims arbitrary shear flows [abs].
- No channel, pipe or Couette mean profile. No rotation. No comparison with a measured mean velocity. Likeness to uniform momentum zones and intermittency is qualitative.
- Stated limits: no claim about the log law of any particular flow (p. 5); body force neglected; chevron mode poorly converged; matching unsolved.
- Stability: BDH does not treat it. VWI states are unstable, on three time scales (Deguchi & Hall 2016 [abs]).
- No claim that they give turbulent averages. They are offered as "building blocks" and a possible mechanism.

**7. Cost**
Each cell is a 2-D nonlinear roll-streak problem plus a 2-D wave eigenproblem, iterated, with an artificial Reynolds number of 10^4 to 2.8×10^5. The upper branch used up to 640 Chebyshev modes by 42 harmonics. Cost does not grow with flow speed. The slow level needs σ, e1, e2, e3 tabulated over (α†, β†), then an ODE. The e_i have not been computed.

**8. Critics and followers**
- [Montemuro, White, Klewicki & Chini 2020](https://arxiv.org/abs/2006.15801): states with rolls O(1/Re) keep viscous forces in the mean balance. They cannot give the inertial layer or its thinning shear sheets.
  - Their rival has rolls O(Re^-1/2), uniform-momentum zones, sheets Re^-1/4 thick and a short-wave instability.
  - Amplitude, wavenumber and cell width are inputs; roll vorticity comes from a roll energy balance. Unbounded Couette only.
  - For curved profiles they expect unequal spacing. Their sheet thickness exponent differs from the measured one.
  - My count from their Table 1: stress at most O(Re^-1/2) u_tau², so above viscous but still not u_tau².
- BDH reply (pp. 11, 31): that family has a continuum of amplitudes, and their searches did not find it.
- [McCormack, Cavalieri & Hwang 2024](https://arxiv.org/abs/2306.16944): in a two-scale Couette reduced model, none of 96 equilibria reproduces the turbulent energy balance.

**Untried** (low to medium confidence)
- Computing B2.
- A physical condition that fixes Θ(Y).
- Any regime carrying u_tau² stress (I found none).
- A channel, pipe or Couette mean profile from these equations.
- Pressure gradient, rotation, unequal sizes acting on each other.

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 1 (BDH 2021; Montemuro 2020 and McCormack 2024 in part)
nearest: Blackburn, Deguchi & Hall 2021 (self-similar VWI array, log law), extending Hall 2018 (arrays in shear flows, mean equation as closure)
difference: a claim of a fully closed rule for every 1-D flow; the published construction leaves a function free and kappa unfixed
would_change: Hall 2018 in full (an arbitrary-shear-flow closure stated there as general moves it to N0)
```

The rating measures overlap only. The published version is not closed (items 2 and 3).

**papers.md** (replace the BDH "wanted" row)
| BlackburnDeguchiHall2021 | Blackburn, Deguchi & Hall (2021), Distributed vortex-wave interactions, J. Fluid Mech. 924, A8 | https://webpage-a360a5.gitlab.io/pdf/BDH-JFM-924.pdf | vortex-wave array check (Jofridr); read in full | open (author copy) |
| Montemuro2020 | Montemuro, White, Klewicki & Chini (2020), SSP theory for uniform momentum zones, J. Fluid Mech. 901, A28 | https://arxiv.org/abs/2006.15801 | same; pp. 1-10, 19-28 | open |
| McCormack2024 | McCormack, Cavalieri & Hwang (2024), Multi-scale invariant solutions in plane Couette flow | https://arxiv.org/abs/2306.16944 | same; pp. 1-2 | open |
| Hall2018 | Hall (2018), Vortex-wave interaction arrays, J. Fluid Mech. 850, 46-82 | doi:10.1017/jfm.2018.425 | same; abstract only | wanted |
| Deguchi2015 | Deguchi (2015), Self-sustained states at Kolmogorov microscale, J. Fluid Mech. 781, R6 | doi:10.1017/jfm.2015.514 | same; abstract only | wanted |
| DeguchiHall2016 | Deguchi & Hall (2016), On the instability of vortex-wave interaction states, J. Fluid Mech. 802 | https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/on-the-instability-of-vortexwave-interaction-states/D97F4062D8AF79B2F498147561FA4EFD | same; abstract only | wanted |

**Handling note:** my only download tool saved the PDFs in the harness's tool-results folder under /root/.claude/projects/, not in the scratchpad directory you named. I ran no code on them and wrote no repository files.

**What a grower must know first**
1. BDH (4.7): the array's mean equation is Reynolds averaging with stress = σ × viscous stress; σ does not depend on speed (p. 22; Fig. 5).
2. The second slow equation (4.13) leaves one of ū_Y, Θ_Y, α free (pp. 22-25).
3. The log rests on a chosen Θ_Y = 1/(Y−Y0) and chosen Y0 (4.19, 4.22; p. 27).
4. B2 = 1 is assumed to have a root; the adjoint is unsolved (p. 27).
5. κ is not computed (pp. 27-28, 33). My own reading gives κ = εσ0β, small (unchecked).
6. The isolated cell has σ0 ≈ 0.437 and a log range Yc/Y0 ≈ 1.66 (p. 29).
7. Unlike sizes do not interact; cell size is O(ε^-3/5), asymptotically less than height (p. 28, Fig. 8).
8. Rolls O(1/Re) leave viscosity in the mean balance (Montemuro §2); stronger-roll theory exists only for uniform shear, with three inputs.
9. The states are unstable (Deguchi & Hall 2016, abstract).
