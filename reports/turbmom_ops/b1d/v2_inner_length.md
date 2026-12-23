# Where the missing length at y⁺ 60 to 100 comes from (version 2, paper only)

Status: **for the judge (DERIVATION), not judged.** No fit, no solve of any law. Data reductions and algebra only. Branch base 7dc1603e.
Wall units throughout; S = dU⁺/dy⁺, β = y⁺S, l = √(−uv)/S, τ̂ = 1 − y/h.

## 0. Answer

1. **The target stands** (section 1): in all 8 profiles that reach far enough (Re_τ 3000 and up), outliers included, the slope at y⁺ 60 to 100 is 8 to 13% below that of the profile's own log layer. The slope itself is 2.29 to 2.46 in all 27.
2. **The 17 points split by an identity into about 10 of energy transport and 7 of dissipation** (section 2). In the simulation the
   length passes its log-layer value only through the transport part; the dissipation length is just below its own. In the
   model the transport part is missing and the dissipation length is about 10% below its own.
3. **The dissipation part is not a fault of the equations at y⁺ 60 to 100** (section 3, exact for this class). A law without the wall distance
   allows its whole log layer to be displaced by a constant distance, at no cost to its energy balance.
   That distance is set below y⁺ 60. So correcting the energy budget at 60 to 100 cannot be expected to remove it.
4. **One change follows, and only for the transport part:** one stress-diffusion constant, 0.22, everywhere instead of 0.0675 near the wall. It removes a constant.
   By the judge's own test it can bring at most about 5 of the 17 points.
5. **For the rest nothing follows.** I can name the assumption that produces a displacement of the right sign (molecular diffusion of ω as the
   only viscous term of its equation), but no sourced replacement. It is not shown that the stress-only class can't give it.

## 1. The target: rule, written before the bands were computed

**Not blind.** I had seen the judge's table of line 15a for every source and the misses of all six models
([audit](../judge/f_omega_audit.md)). The rule below is therefore argued from SPEC section 5 alone, and every choice
that could be bent is given with its alternative in the log. No model value is read by the script.

1. **Quantity.** Primary: **Q1 = mean of β over y⁺ 60 to 100.** It is one measured number, with no κ, no power of τ̂
   and no log layer in it. Secondary: Q1d = the smallest β between y⁺ 40 and 150, and **Q2 = Q1 over the mean of β in
   the same profile's own log layer, minus 1** (y⁺ 200 to 0.1 Re_τ, only where Re_τ ≥ 3000, so the window has at least
   a factor 1.5). Q3 = the old 15a with κ 0.401, for the link to earlier pages.
2. **Sets.** Every held profile with Re_τ ≥ 900, so that y⁺ 100 lies below y/h 0.11. Lower ones are printed, not used.
3. **Slope.** The source's own dU/dy where printed; otherwise the derivative of a cubic spline through U.
4. **Band, per flow** (SPEC section 5). Centre: channel, Lee & Moser; pipe, El Khoury; Couette, Hoyas & Oberlack;
   boundary layer, Sillero. a = the source's stated uncertainty, if any. b = the largest difference to an independent
   source of **the same flow**, within 2% in Re_τ or interpolated in ln Re_τ inside its span. c = the largest difference
   to the source's own second route, S from total stress minus −uv, where total stress is known exactly.
   The judge found that route poor (a small error of stress over a small S). It is still printed, and the band is given
   with and without it.
5. **The two outlying sets (Pirozzoli 2023 open channel, 2024 pipe) stay in.** Rule 8 has no ground for leaving out an
   independent source because it disagrees, and no fault in them has been shown. By point 4 the pipe set widens the
   *pipe* band. The open channel is another flow than the plane channel, so by the SPEC's words it sets no part b for it.
   Because the quantity should be nearly the same in all flows at high Re_τ, a **wide band over all flows, outliers in**,
   is printed too. Only a miss outside the wide band is called a miss without qualification.
6. **When the target is gone.** If the wide band, on Q2, reaches 0 (no excess over the own log layer), or if the wide
   band on Q1 is wide enough to hold the plain log law with the profile's own κ, the job stops here.
7. **Added before the file was opened: is the pipe's offset a grid effect?** The same group publishes its Re_τ 1132 pipe
   with twice the radial points (328 instead of 164) and with 30R and 45R length, CC BY 4.0. Reading: if halving the
   radial spacing moves Q1 by at least half of the distance to El Khoury's value (interpolated to the same Re_τ), the offset is a grid effect
   and Q1 of the coarse series is not used as a band of the pipe. If it moves by less than a quarter, the grid is not
   the cause and point 5 stands. In between: undecided, point 5 stands. The length runs show the sampling scatter.

### Outcome of part 1: the target stands, restated without κ

[Script](../../../validation/turbmom_v2_inner_length_target.py), `.log` beside it. 27 profiles, 10 sources, Re_τ 934 to 12055.

| | Q1, mean of y⁺dU⁺/dy⁺ over 60 to 100 | Against own log layer, Q2 |
|---|---|---|
| Plane channel, centre Lee & Moser | 2.327 / 2.318 / 2.325 at 1001 / 1995 / 5186 | −9.9% at 5186 |
| its band | b: 1.2% at 1001, 0.6% at 1995; none within 2% at 5186 (4107 to 4179: 2.318, 2.327). c: 3.3% at 5186 | |
| All sets without the two outliers (18) | 2.29 to 2.37 | −9.6 to −10.8% (3) |
| The two outliers (9) | 2.42 to 2.46 | −8.3 to −12.7% (5) |
| **Wide band, everything in** | **2.29 to 2.46** | **−8 to −13%** |

- **The excess over the own log layer is the same in the outliers.** What differs is the level of the whole profile (their log layer
  lies higher too), not the dip. So Q2 is the sturdy form of the target, and the outliers don't touch it.
- The old line 15a (κ 0.401) spans 5.8 to 8.0% in the plane channel and 0.2 to 8.0% with everything in. The band 4 to 8% was too narrow for a pass and
  safe only for closing something outside the wide band.
- *Grid check (point 7):* halving the radial spacing moves Q1 from 2.462 to 2.494, **away** from El Khoury's 2.372. The two long pipes
  give 2.475 and 2.483. The grid is not the cause; point 5 stands. 1132 lies outside El Khoury's span, so the value at 999 was used.
- *Seen in passing:* the outlier's own budget file states that dissipation is 93.7% of production over the section, where 100% is exact. The gap sits at
  y⁺ below 30 and between 100 and 300. I don't claim that it causes the offset. Its k budget is not used below.
- Route c rests on small differences of stress (up to 17%, El Khoury; 40% in Bernardini). It is printed, and only b is used.

## 2. What the data give, term by term

[Script](../../../validation/turbmom_v2_inner_length_balances.py), `.log` beside it: Hoyas & Jiménez 934 and 2004 (all budgets), Lee & Moser 1001 and 5186 (k budget).

**Exact.** With P = −uv S, for any flow and any model:

    l = L_ε · (ε/P),     L_ε = (−uv)^1.5/ε

This is a definition rearranged. It sorts the points; it names no cause.

| Mean over y⁺ 60 to 100, Re_τ 5186 | Simulation | Model over simulation, 100 Δln ([F-omega](f_omega_result.md)) |
|---|---|---|
| −uv | from momentum | −0.5 |
| ε | | +7.0 |
| P/ε | 0.917 (1.06 to 1.08 at y⁺ 200 to 300) | +9.6 |
| S | β 2.325 | +17.3 |

**k budget** (Re_τ 5186; others in the log)

| y⁺ | 40 | 60 | 80 | 100 | 150 | 200 | 300 |
|---|---|---|---|---|---|---|---|
| P/ε | 0.958 | 0.893 | 0.915 | 0.949 | 1.018 | 1.055 | 1.079 |
| turbulent and pressure transport/ε | +0.027 | +0.098 | +0.081 | +0.048 | −0.018 | −0.054 | −0.078 |
| viscous diffusion/ε | 0.014 | 0.009 | 0.005 | 0.002 | 0.001 | 0 | 0 |
| L_ε/y, total stress τ̂^1.5/(ε y) | 0.386 | 0.396 | 0.404 | 0.409 | 0.414 | 0.415 | 0.409 |
| l/y | 0.363 | 0.417 | 0.422 | 0.415 | 0.396 | 0.385 | 0.374 |

- **The dissipation length is close to proportional to y from y⁺ 30 on** (0.389 to 0.415), and is 3% *below* its own level at 60 to 100. All of the
  excess of l sits in ε/P: energy arrives at y⁺ 40 to 130 and leaves beyond 150. The same holds at 934, 1001 and 2004.
- So "about 9 points with P/ε matched" are not a length the simulation has and P/ε leaves out. They are dissipation the model has in excess.

**Stress budget** (Re_τ 2004, share of production vv·S)

| y⁺ | 40 | 60 | 80 | 100 | 150 | 200 |
|---|---|---|---|---|---|---|
| pressure strain | 0.89 | 0.82 | 0.81 | 0.82 | 0.86 | 0.89 |
| pressure diffusion | −0.02 | 0.13 | 0.16 | 0.14 | 0.08 | 0.04 |
| turbulent diffusion | 0.07 | −0.02 | −0.04 | −0.03 | 0.00 | 0.03 |
| dissipation | 0.05 | 0.08 | 0.08 | 0.07 | 0.06 | 0.05 |

**Ratios.** −uv/k at y⁺ 60 to 100: 0.249, 0.244, 0.220, 0.196 at Re_τ 934 to 5186. vv/k: 0.324 to 0.254. Neither is constant in y or Re_τ. The model has 0.305 and 0.438 in its log layer.

**The published near-wall closures evaluated on the simulated fields**

| Assumption | On the data, y⁺ 60 to 100 |
|---|---|
| Gradient diffusion of k, near-wall constant 0.0675 | +0.020 to +0.028 of ε; true +0.078 to +0.094. **A third of what is needed** |
| The same with 0.22 | +0.065 to +0.093, and the right fall with y (5186: 0.127, 0.094, 0.050, −0.026 at 60, 80, 100, 150; true 0.098, 0.081, 0.048, −0.018) |
| Pressure strain (LRR constants, no wall term) | 1.29 to 1.33 of the simulated; 1.15 at y⁺ 200. Less pressure diffusion counted with it, 1.07 to 1.13 |
| ω = ε/(C_μ k) obeys the ω equation | sources over loss 1.15, 1.18, 1.41, 1.76 at Re_τ 934, 1001, 2004, 5186: **no**, and worse with Re_τ, because k contains motion that carries no stress |

The pressure strain can't be turned into points of S: its rapid part takes 70% of the production, so an error of 1% in any term moves S by 3.5%
at fixed stresses, and in a solve the stresses move too. I give no share for it.

## 3. How a law on the ω frame comes up to its log layer

[Script](../../../validation/turbmom_v2_inner_length_log.py), `.log` beside it. Constant stress, published near-wall set, every field written as its log-layer value times (1 + d·y^−m).

### 3.1 Exact for the class

**The class:** steady, constant stress, equations that contain y only through derivatives. SSG/LRR-ω belongs to it where its blending is saturated (F1 = 1,
which it is here), and so does k-ω. S-A and version 1 do not: they contain the wall distance.

1. **Shift mode.** If f(y) is a solution above the wall region, so is f(y + a). Hence d ∝ 1/y is a free mode for *every* set of constants. In it S, ω and ε
   change together by −a/y, l by +a/y; k, the stresses and **P/ε do not change at all**. The script finds it as a null vector to 1e-15.
   So a displacement of the length is invisible in the energy balance, and no equation at y⁺ 60 to 100 opposes it. Its size a comes from below.
2. **Viscosity acts on the same power.** At first order it enters in two places only: −uv = 1 − S, and ν d²ω/dy². Both are resonant with the shift mode and give ln(y)/y:

       l/(κ y) − 1 = [ A ln(y/y₀) − 1/(2κ) ]/y,    y₀ free,    A = A_ω + A_uv

   By hand, A_ω = −2ω₀/(3σk) = **−3.30**: the molecular diffusion of ω shortens the length. The momentum part is +1.32. Sum −1.98.
3. **Transport mode.** The only other decaying real mode found (m up to 12) carries ε/P. It falls as y^−3.14 with the near-wall diffusion constant and as y^−1.74 with 0.22. From y⁺ 30 to 78, 5% and 19% of it are left.

*Check against numbers printed before this job (Re_τ 5186):* the model's own κ is 0.4195, and it lies 15.1% below that at y⁺ 60 to 100. With y₀ set by this
number, the tail law gives −4.4% at y⁺ 200 to 519. Printed: −5.2%. One free number, one check, and I knew both when I made it.

### 3.2 Which assumption each part belongs to

| Points of 17 | Where | Assumption | Standing |
|---|---|---|---|
| 9.6 | P/ε | the energy gain from outside is a gradient flux with constant 0.0675 | on the data that constant gives a third of the gain. *Causal share smaller:* the judge's test with the full measured transport closed about 5 |
| 7.0 | ε | (i) ω has one viscous term, ν∇²ω, and constant α, β; (ii) the state below y⁺ 60 that sets y₀ | (i) has the right sign and is the only viscous term here that has it. Its share isn't derived, because y₀ is free |
| 0.5 | −uv | follows from S | exact |

- Set against their own levels, dissipation lengths are −2.9% (simulation) and −10.4% (model). A law on this frame would need a displacement of its length about a quarter to a third of the published set's.
- k is far off (−24% at 1000, −45% at 5186 in 100 Δln) but the shift mode doesn't contain k. I don't assign any of the 7 points to it.
- **Not a new kind of term:** the usual extra ε source 2νν_t(d²U/dy²)² is, in the log layer, exactly as large as ν d²ε/dy² (both 2ν/(κy³)) and has the same sign. It would double A_ω and make the length shorter. Written in ε instead of ω, the
  viscous term is also the same at this order, since k is constant there.

## 4. What follows, and what doesn't

**Follows (transport part): one diffusion constant, 0.22, for the whole layer.** The model already uses it in its outer set; the near-wall value 0.75 C_μ goes, so there is one constant fewer.
Source: Daly & Harlow 1970 by way of the published SSG set. *I have not read Daly & Harlow, so where 0.22 was set is to be checked before use.*

| Must stay true | By algebra |
|---|---|
| log layer | κ, −uv/k, vv/k unchanged: the stresses are constant there, so D drops out (0.4195, 0.305, 0.438 in both runs of the script) |
| homogeneous shear, decay | no gradients of stress, D drops out |
| laminar | R = 0 is a solution, unchanged |
| wall | the flux goes with vv, which vanishes there |

It was chosen from the energy budget at y⁺ 60 to 100, which is a use of these data, though the value is not fitted. P2's set used 0.21 and had transport of the right sign, and still missed at Re_τ 1000. So this is **not** a cure, and P2's record makes it a weak novelty.

**Doesn't follow (dissipation part).** What a replacement must do is now definite: change the viscous-order source of ω, c ν ω/y² with c = 2 now, or the state below y⁺ 60.
A free c, or a free wall state, would be a constant set by this very excess, so I propose none. A source outside these profiles would be the simulated budget of ε
itself, whose viscous-order terms fix c. It is published at low Re_τ and **not held here**.

**Not claimed:** that the class can't give the length. The amplitude is free, and P2's set reached 8.9% over its own log layer at Re_τ 5186. Also not claimed: any gain in friction. The audit found this miss largely compensated.

## 5. Blind predictions and the cheapest test (written, NOT run)

All on SSG/LRR-ω with published constants. None is a row; the cases go through `check_not_a_row` first. Two grids within 2% of each stated change.

| # | Run | Prediction | Fails if |
|---|---|---|---|
| **B1, decisive** | Channel Re_τ 5186, as published, plus a sink of ω that acts **only below y⁺ 30** (smooth to zero), sized to change S at y⁺ 78 by about 5% | At y⁺ 60 to 100, y·Δ ln S is constant within 15%, and P/ε changes by at most a tenth of S | P/ε moves by more than a fifth of S, or y·Δ ln S varies by more than 30%. Then the shift mode does not carry the change, and section 3.2 falls |
| B2 | Plane Couette flow at Re_τ 100 000 (constant stress), as published | y(κ y S − 1) rises by 2.4 ± 0.7 from y⁺ 300 to 1000 (1.98 ln 3.33) | a rise below 1 or above 4. A plain 1/y tail gives 0 |
| B3 | Channel Re_τ 5186, D = 0.22 throughout | ε/P − 1 at y⁺ 60 to 100 goes from −0.01 to between +0.01 and +0.07; line 15a goes from −11.2% to between −10 and −6%: **still a miss** | ε/P − 1 stays below 0 (the change is useless), or 15a comes above −4% (then the split of section 3.2 is wrong) |

- **Order:** B1 first. It separates "the rest is made below y⁺ 30 to 60" from "the rest is made at y⁺ 60 to 100". If it fails, B3 loses its reason.
- **Cost:** about three solves of a committed code on two grids, plus one option for the sink. B2 may not be reachable with the grids in use; then Re_τ 30 000 and y⁺ 300 to 600, rise 1.4 ± 0.7.
- *How blind:* I know the published model's numbers at 1000 and 5186 and P2's transport. I have not seen any run with a wall-side sink, any D = 0.22 run of this set, or a Couette solve above Re_τ 3000.

## 6. Assumed, not checked, seen

- First order in 1/y. At y⁺ 78 the deviation is 15%, so second order is one to two points.
- The stress is taken as constant; at Re_τ 5186 it falls 1.5% by y⁺ 78. The check in 3.1 mixes this with the factor τ̂^0.639.
- Complex modes were not searched. A growing mode is excluded by asking for a log layer.
- Dissipation is the pseudo-dissipation in Lee & Moser and in Hoyas & Jiménez; the uv budget at 934 is out of balance by 3% (0.3% at 2004).
- The tie between A_ω and the model's 7 points is a reading. B1 and B2 test the mode, not that tie.
- *Known before:* a log law with shifted origin, ln(y⁺ + A⁺), comes from the same translation argument for the exact equations (Oberlack 2001; Khujadze & Oberlack 2007, A⁺ = 5, opened). Its use as a diagnosis of a model's
  length on the ω frame I have not found, and I have made no proper search. A novelty check is for the prior-art agent.
- No scores file, sealed file, injection/suction or rough-wall source was opened. No row values were seen beyond those in the pages named in the task.
