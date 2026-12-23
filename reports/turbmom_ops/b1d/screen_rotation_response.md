# Screen S-ROT: why the published SSG/LRR-omega responds too strongly to rotation

**Screen-grade, not judged, not evidence.** [Plan](screen_rotation_response_plan.md) committed before any number (0592796); design: [v2_rotation_response_design](../discriminator/v2_rotation_response_design.md).
No flow on a scored row was solved, no constant of our rule was set. Scripts and logs: `validation/turbmom_screen_rot_data.py`, `_budget.py`, `turbmom_screen_rot.py` (tables: `_report_common.py`); saved solves `screen_rot_runs.jsonl`.

## In one paragraph

**The channel half of "the pressure term cancels too little" does not hold.** Giving the published model the SSG pressure-strain constants everywhere, which cancels *less* of the rotational source (0.10 against 0.29),
removes 28 of the 34 points of the unstable-wall friction deficit at Ro 0.9. **The pipe half is undecided:** the data moment neither confirms nor excludes it, and the run that would have helped (relative to N = 0) was not run.
Separately, the rapid term alone does not fit homogeneous rotating shear with any one constant set.

## What happened against the plan

| Plan reading | Outcome |
|---|---|
| Check 3: one constant column with shear error ≤ 0.03 at every R (not H), or every column ≥ 0.05, varying with R, C5 spread > 0.3 (H) | **H** |
| Check 4: m > 5 also with ε doubled (H); m in 0.24-1.69 also with ε halved (S) | **undecided**, all 4 cases; T line (local differs from moment by > 20%) met in all 4 |
| Run 2: rival columns H, B, S, W of the design, each as a whole | **none met** |
| Run 1: H or Q (κ = 0.75 ± 0.08, little Reynolds-number change) | not met |
| Run 1: B (walls differ by > 0.15, or κ drifts by > 0.15 with Ro) | met, narrowly (0.164 and 0.17) |
| Run 1: L, M, R | not met (L: see below) |
| Channel reason for P1 falls if P-SSG removes most of the deficit, or κ constant, or check 3 is B-type | **falls** (first condition only) |
| Pipe reason falls if check 4 gives S at both N, or a required rapid share below 0.655 | not shown: no S; required share 0.62 in one case of four, 0.74 to 0.91 in the others |
| P1 strengthened if check 3 is H with C5 varying and check 4 gives H | no (check 4 is not H) |

## Check 3: rapid term alone (Brethouwer 2005, homogeneous rotating shear)

| Column | shear error, mean per R = -1.5, -1, -0.5, 0, +0.5 | largest |
|---|---|---|
| SSG with C1*P | 0.20, 0.04, 0.25, 0.05, 0.29 | 0.33 |
| SSG without | 0.20, 0.02, 0.08, 0.02, 0.29 | 0.32 |
| LRR | 0.14, 0.24, 0.21, 0.10, 0.24 | 0.27 |

C5 solved state by state has per-R means from -0.16 to 3.3 (spread 3.4). **Two limits found afterwards:** the large spread comes from the two decaying cases (R = -1.5, +0.5); between R = 0 and -0.5 it is only 0.29, and SSG without C1*P fits R = 0 and -1 within 0.03 in the mean.
So the test says the published form fails across the whole range, chiefly where turbulence is suppressed or decaying, not that it fails everywhere.
The sign and rotation conventions were checked afterwards on the data's own shear-stress budget: it closes (mean residual 0.004 to 0.09) and does not with the rotation sign flipped (up to 2.0) or the rapid term's (up to 0.8).

## Check 4: pipe moment

m is the factor on the slow constant C1 that balances the u_θu_z moment once the published rapid term is in.

| | Re_b 5300, N 0.5 | N 1 | Re_b 19000, N 0.5 | N 1 |
|---|---|---|---|---|
| m (blended constants, ε estimate E1) | 1.56 | 2.38 | 5.92 | 5.28 |
| share of production cancelled by the rapid term | 0.40 | 0.38 | 0.45 | 0.43 |
| share needed for m = 1 | 0.62 | 0.74 | 0.91 | 0.89 |
| factor on ε that would give m = 5 | 0.31 | 0.48 | 1.18 | 1.06 |

- The sign of the measured u_θu_z that gives m > 0 is taken; the other sign gives the same sizes, negative.
- F1 is 1 over most of the outer pipe, so the published term is the LRR one there (share 0.40, not SSG's 0.20).
- The local balance at r/R 0.3-0.7 is far from the moment (median 15 to 20 at Re_b 5300, the design's H range): turbulent transport of u_θu_z is large. The design's local numbers would have read H; the moment, which removes transport, does not.
- **Weak points:** ε is not in the held data (estimated from production of k; holding it or not near the axis changes m by under 1%, which says nothing about its true size). The m value is set near the wall (r/R > 0.85).
  At Re_b 19000 the measured u_θu_z in the core is at the digitising noise and changes sign; local values there are meaningless.

## Run 2: constant swaps (channel Re_b 20000, unstable wall unless stated)

E is the friction-velocity error after each variant is divided by its own Ro = 0, in percent.

| | published | P-SSG | P-LRR | RAP-SSG | SLOW-SSG | SCALE-ε |
|---|---|---|---|---|---|---|
| E, Ro 0.45 | -9.8 | +0.1 | -9.8 | -1.7 | -4.4 | -11.2 |
| **E, Ro 0.9** | **-34.0** | **-6.2** | **-34.0** | **-12.7** | **-15.0** | **-40.4** |
| E, Ro 1.2 | -36.3 | -9.4 | -36.6 | -17.9 | -24.0 | -46.0 |
| E, Ro 0.9, stable wall | -12.0 | +4.6 | -12.0 | -2.0 | +12.4 | -21.0 |
| error of the unrotated channel itself | +2.0 | +5.2 | +2.0 | +7.6 | -4.2 | +21.4 |

Predicted (design) against found, at Ro 0.9:

| Rival | P-SSG | P-LRR | RAP-SSG | SLOW-SSG | SCALE-ε |
|---|---|---|---|---|---|
| H: says | ≤ -35 | above -30 | as P-SSG | no change | within 5 |
| B: says | -5 to +25 | -35 to -45 | most of P-SSG's shift | small | within 5 |
| found | -6.2 (shift +27.8) | -34.0 (shift 0.0) | shift +21.3 | shift +19.0 | shift -6.3 |

- **Published and P-LRR give the same friction** (to 0.3 points at worst). So in this channel the published model is effectively its LRR constants (inferred from this; the F1 profile was not printed).
- B misses its two ranges by about 1 point each and fails on SLOW-SSG and SCALE-ε; reported as not met. H fails on every entry. S and W fail too.
- Rapid and slow constants each remove more than half of what both together remove; the two shifts do not add.
- SCALE-ε changes the unrotated channel by +21%, so it is a large change of the model, not a clean test of the scale equation's rotation response.

**Pipe (Re_b 44001).** The predicted reading, relative to N = 0, is **not run**: N = 0 there is a scored row. Raw error of λ, beside the plan and not the prediction (percent):

| N | published | P-SSG | P-LRR | RAP-SSG | SLOW-SSG | SCALE-ε |
|---|---|---|---|---|---|---|
| 0.5 | +1.3 | -0.3 | +1.3 | -1.8 | -5.8 | +38.9 |
| 1 | -40.3 | -42.6 | -40.3 | -58.3 | -27.9 | -20.8 |

## Run 1: rotation sweep (published column)

κ = model rotation number over the simulation's at equal wall friction velocity.

| Ro_DNS | Re_b 20000 unstable / stable | 10000 | 5000 |
|---|---|---|---|
| 0.45 | 0.79 / 0.99 | 0.77 / 1.20 | 0.61 / 1.28 |
| 0.9 | 0.74 / 0.90 | 0.68 / 0.84 | 0.59 / 0.79 |
| 1.2 | 0.71 / 0.76 | 0.67 / 0.75 | 0.62 / 0.73 |
| 1.5 | 0.71 / 0.73 | 0.70 / 0.74 | 0.68 / 0.74 |

- Not one fraction: the walls differ at low and middle Ro, and κ falls with Ro on the stable wall. The two walls come together at Ro 1.5.
- Reynolds number: changes from 20000 to 5000 are at most 0.145 at Ro 0.9-1.5 (line for L: 0.15), 0.18 and 0.29 at Ro 0.45.
- Up and down sweeps agree to 6e-12; no second state was found. With both sides divided by their own Ro = 0 (20000 and 5000) the picture is the same.

## Controls

- Both starts agree on every case; 400 and 800 cells within 0.05% (sweeps 0.02%); no case needed more than 800; none hit the 20-minute cap.
- Second code (`b1d_ssglrr_tmr`, patched the same way) on all 36 variant cases: largest difference 1.8e-4.
- Published path bit-identical inside and outside the variant switch (`tests/test_screen_rot_variant.py`); `src/` unchanged.
- EB-RSM at the same channel points: E at Ro 0.9 is +23 (unstable) / +18 (stable), at Ro 1.2 +24 / +15, both marked unconverged (second start failed); pipe from screen S-RSM: N 0.5 +2%, N 1 -60%.

## Shown and not shown

- **Shown (screen-grade):** in this channel the published model's deficit under rotation is moved mostly by which pressure-strain constants it uses, within the same stress-only form. So the channel rows are no argument that the state must carry more than the stress.
- **Not shown:** that SSG constants would pass the scored rows (not solved, and the unrotated channel gets worse); anything about the pipe relative to N = 0; the cause in the pipe; anything on rolls, nonlinear stress-only terms or the stable wall at high Ro.
- **Stands apart, untouched by this screen:** the contraction-with-rotation effect (condition 8 of [what_a_rule_needs](what_a_rule_needs.md)).

## Departures from the plan

- b33 of Brethouwer's series A is hidden at 13 samples; taken from the trace (-b11 - b22).
- The shear-stress budget control of check 3 was added after its first run.
- "Highest rates" (marching in time) of the design was not part of the plan and was not run.

## For the coordinator

- `check_not_a_row` compares flow names, so a rotating case at zero rotation passes it although it is a plain-flow row. This screen guards it in its own script; the frozen module is unchanged.
- Open: whether the pipe's N = 0 may be had (plan section 2).
