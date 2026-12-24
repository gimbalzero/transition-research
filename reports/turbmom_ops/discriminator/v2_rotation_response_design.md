DISCRIMINATOR REPORT  mode=DESIGN  commit=bc4e52c (solver read at 12fffdab)

**CLAIM:** the SSG/LRR-omega friction deficit under rotation comes from its rapid-pressure term, a function of the stress alone, which cancels too little of the rotational source.

**Three facts that already strain it**
- **The channel deficit is largest on the unstable wall.** Friction velocity there is -38% at Ro 0.9 and 1.2, against -30% and -17% on the stable wall.
- **The other stress-only model errs the opposite way in the channel.** EB-RSM at Re_b 20000 (screen-grade) is about +24/+17% at Ro 0.9 and +24/+15% at Ro 1.2 (unstable/stable). Its Ro 0.9 point is "unconverged" because the second start failed.
- **The cancelled share runs the wrong way between the two models.** The pressure term cancels exactly C5/2 of the frame-rotation source: 0.10 with SSG constants (EB-RSM is the same), 0.289 with the LRR constants used where F1 = 1. In the pipe at N = 1 the shares are 0.20 and 0.44. So the model that cancels more has the lower channel friction.

The pipe at N = 1 is too low in both models. **Treat the channel and the pipe as two separate claims.**

## 1. RIVALS

| | Rival | Why it fits |
|---|---|---|
| H | Claim: cancelled share too small | pipe: measured u_θu_z is 0.04-0.08 of the EB-RSM value |
| B | Blending: F1 puts LRR constants near walls and at pipe/channel centres | homogeneous turbulence grows for Om/S -0.09 to +0.39 (LRR), -0.07 to +0.53 (SSG); a rotating core sits near 0.5 |
| S | Slow term too weak or blind to rotation | simulated slow term changes 0.24-1.69 times with rotation |
| W | Scale equation has no rotation term | needed Ce2 is 0.83 in the pipe, marginal |
| T | Transport | left out of the "95-105%" reading |
| L | Low-Re or laminar limit | worst plain rows are at low Re |
| R | Missing rolls | unstable wall only; cannot explain the pipe |
| M | Multiple or false states | coarse-grid holes are known; EB-RSM has no steady state near Ro 0.153 |
| N | No convergence is numerical: the omega variable is singular as k → 0 | both codes fail at Ro 2.5 and N 3 |
| Q | Constants, not the class, are wrong | see run 1 |

## 2. DISCRIMINATING RUNS

**Run 1. Equivalent-rotation sweep (published model, channel).**
- **Basis.** Ω enters the channel's stress equations only through F_ij and W. Multiplying the net rotational effect by κ is therefore exactly the published model at κ·Ro.
- **Do.** Solve Re_b 20000, 10000 and 5000 at Ro 0 to 1.5, up and down. Read κ = Ro_model/Ro_DNS separately on each wall, where the model equals Table I.

| | Ro 0.9-1.5 | Re_b 20000 → 5000 |
|---|---|---|
| H or Q (one missing fraction) | κ_u = κ_s = 0.75 ± 0.08 | change below 0.1 |
| B | walls differ by more than 0.15, or κ drifts with Ro | no firm prediction |
| L | no firm prediction | drifts by more than 0.15 |
| R | walls differ at Ro 0.15-0.65 only | - |
| M | up and down sweeps differ | - |

The 0.75 comes from the scored rows, so only its constancy is a prediction. A constant κ needs a share of 0.33-0.47, which a stress-only term can supply. **That outcome supports "too little" but not "stress alone".**

**Run 2. Constant swaps.** Set both columns of `COEF` equal for the named entries; leave the rest, F1 included, as published.
- **P-SSG, P-LRR:** C1, C1*, C2, C3, C3*, C4, C5.
- **RAP-SSG:** C3, C3*, C4, C5. **SLOW-SSG:** C1, C1*, C2.
- **SCALE-ε:** α, β.
- **Cases:** channel Re_b 20000, Ro 0, 0.45, 0.9, 1.2; pipe Re_b 44001, N 0, 0.5, 1. Each variant is read against its own unrotated solution.

Friction-velocity error, unstable wall, Ro 0.9 (published expected -35 ± 5%):

| | P-SSG | P-LRR | RAP-SSG | SLOW-SSG | SCALE-ε |
|---|---|---|---|---|---|
| H | -35% or lower | above -30% | as P-SSG | no change | within 5 points |
| B | **-5 to +25%** | -35 to -45% | most of the P-SSG shift | small | within 5 |
| S | shifts | shifts | small | most of the shift | within 5 |
| W | small | small | small | small | **above 15 points** |

Pipe N = 1, λ relative to own N = 0 (published expected about -40%):

| | P-LRR | P-SSG |
|---|---|---|
| H | -20 ± 15% | toward -59% |
| W, T | within 10 points | within 10 points |

H and B differ by at least 30 points in the channel, against 2.4 points of treatment noise. These ranges are my estimates from neighbouring rows and EB-RSM, not solves.

**Check 3. Rapid term alone, homogeneous rotating shear (data only).**
- Put Brethouwer's b and R into C3-C5, with both constant columns, with and without C1*P. Compare with his rapid part for St ≥ 4. Solve each state for its own C3, C4, C5.
- No wall, transport, scale equation or slow term enters.
- **H:** the 12 error is at least 0.05 S k and varies with R; C5 spreads by more than 0.3.
- **B, S, W, T, L:** at most 0.03 at every R.
- Reading error is below 0.01. Series A and B differ by up to about 0.02.
- An inventor screen gave a turning factor of 1.17 for spanwise and 0.54 for streamwise rotation, so H may hold in the pipe only.

**Check 4. Pipe moment (data only).**
- Integrate r² × the u_θu_z balance from axis to wall. Turbulent transport drops out exactly, since it is (1/r²)(r²⟨u_r u_θ u_z⟩)'. Pressure diffusion is zero.
- Report m, the factor on C1 needed once the published rapid term is subtracted, for both signs of u_θu_z.
- **H:** m above 5 (12-25 expected). **S:** m within 0.24-1.69. **T:** the moment differs from the local balance at r/R 0.3-0.7 by more than 20%.
- Print F1 there, because it sets whether the share is 0.20 or 0.44.

**Highest rates (N).** March in time from the last converged state.
- **Channel:** DNS at Ro 2.4-2.7 is within 2% of laminar Re_tau, so collapse there is nearly right.
- **Pipe:** DNS friction at N = 4 is about 11 times laminar, so collapse there is a real failure.

**CONTROLS**
- Ro 0 and N 0 for every variant. The unmodified path must be bit-identical.
- Both starts, up to 3200 cells, 400/800 within 0.1%, second code on the published cases.
- `check_not_a_row` must pass on every case.
- EB-RSM at the same points as the second baseline. S-A, k-omega and SST have no off-row values here that I found.

**COST**
- Logged: 4-5 s per start to 3200 cells on one core.
- Run 2 is 6 columns × 7 cases × 2 starts, about 7 minutes. Run 1 is similar. Stiff cases can take far longer, so cap them.
- Checks 3 and 4 only read data.

**Order:** 3, 4, 2, 1.

## 3. DATA

**Held**
- `data/rotating_channel_dns`: wall friction only.
- `data/rotating_pipe_dns`: Re_b 17000, 44001 and 82500 are off-row.
- `data/rotating_pipe_ashton2019`: u_θu_z at N 0.5, 1, 3; its sign is not established.
- `data/rotating_homogeneous_shear_brethouwer2005`.

**Not present in this checkout:** the Kasagi files (only README, script and log). They cover Ro 0.14-0.16 only, and S-TERM2 found their noise about 0.25.

**Missing**
- Rotating-channel stresses and budgets at Ro ≥ 0.45.
- Pipe u_θu_z above Re_b 19000, and its budget.
- Dissipation by component in Brethouwer 2005.

## 4. WHAT WOULD OVERTURN P1

- **Channel reason falls** if P-SSG removes most of the unstable-wall deficit, or κ is constant, or check 3 gives at most 0.03 at every R.
- **Pipe reason falls** if check 4 gives m within 0.24-1.69, or a required rapid share below 0.655, the limit for linear stress-only terms.
- **Both must fall to overturn P1 on friction grounds.** Even then HOM12 stands: its measured exit effect is exactly zero in any stress-only model with rotation-blind coefficients.
- **P1 is strengthened** if check 3 fails with C5 varying in R, and m is above 5.
- **Likeliest outcome, my guess:** blending explains much of the channel, H holds in the pipe. P1 would then be justified by 5 pipe rows, not 17.

## RESIDUAL AMBIGUITY
- Stable wall: both constant sets have nearly the same lower limit (-0.07, -0.09), so run 2 may not separate rivals there. Only profiles at Ro ≥ 0.45 would.
- A nonlinear stress-only term is not excluded by any run here.
- Rolls are tested only indirectly.

## SEEN
- **Audited scored-row values and Table I.** Linear interpolation gives κ (unstable/stable) 0.73/0.79, 0.72/0.76, 0.76/0.78 at Ro 0.9, 1.2, 1.5. Pipe κ is 1.5, 1.1, 0.75, 0.48 at N 0.25, 0.5, 1, 2, so no constant share fits the pipe.
- **EB-RSM sweep log**, interpolated the same way: κ 1.26/1.38 at Ro 0.9, 1.13/1.19 at Ro 1.2.
- **Homogeneous growth windows:** my own time march with the published constants (inline script, removed). Swapping α, β did not move them.
- **Brethouwer's rapid and slow table**, printed. No model was evaluated on it.
- **Off-row logs:** Re_b 40000 at Ro 1.6 and 2.0; Re_b 150000 at N 1.4.

## NOT CHECKED
- None of the runs or checks above was carried out.
- F1 profiles in rotating solutions; whether the swapped variants converge.
- The papers themselves.
- `column.md` was filtered to rotation lines. No injection data or sealed file was opened.
- My worktree and scripts are removed; nothing was committed.
