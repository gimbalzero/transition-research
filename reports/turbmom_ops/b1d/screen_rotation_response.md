# Screen S-ROT: why the published SSG/LRR-omega responds too strongly to rotation

## After the audit (UPHELD WITH LIMITS; [report](../judge/v2_rotation_response_audit.md)). Read this first

**Not upheld: "No flow on a scored row was solved."** See section "Corrections after the audit" at the end.

**May say (screen-grade, off the rotating rows):** replacing the LRR pressure-strain constants by the SSG ones removes most of the unstable-wall deficit at Re_b 20000 (28 of 34 points at Ro 0.9), within a stress-only form.
The published model runs essentially on LRR constants in these rotating flows. "Cancels too little" is not the channel's explanation. The pipe is undecided.

**May not say:** that no scored row was solved, or that the cases were checked across all flow names; that blending, the slow term or the rapid term is *the* cause; that SSG constants would pass rotating rows
(the stable wall is +10% raw at Ro 0.9, and the unrotated error grows from 2.0 to 5.2%); that check 3 supports "too little" in the channel; that 0.89 to 1.11 is a measurement, or holds at every Reynolds number;
that eddy direction is required, or not required, by the friction rows.

**Screen-grade, not judged, not evidence.** [Plan](screen_rotation_response_plan.md) committed before any number (0592796); design: [v2_rotation_response_design](../discriminator/v2_rotation_response_design.md).
No flow on a scored row was solved, no constant of our rule was set. Scripts and logs: `validation/turbmom_screen_rot_data.py`, `_budget.py`, `turbmom_screen_rot.py` (tables: `_report_common.py`); saved solves `screen_rot_runs.jsonl`.

**Added 2026-12-24: the solver can land on a second state.** On one processor class the downward sweep on 400 cells at Re_b 20000 follows a low-friction state from Ro 1.5 to Ro 0, with
different friction on two equal walls at Ro 0. So "up and down sweeps agree" holds for the 800-cell runs only, not for the model in general. The table values (800 cells) don't change.
Details: [nightly_drift.md](../nightly_drift.md), last entry.

## In one paragraph

**The channel half of "the pressure term cancels too little" does not hold.** Giving the published model the SSG pressure-strain constants everywhere, which cancels *less* of the rotational source (0.10 against 0.29),
removes 28 of the 34 points of the unstable-wall friction deficit at Ro 0.9. **The pipe half is undecided:** the data moment neither confirms nor excludes it, and the run that would have helped (relative to N = 0) is not run, because N = 0 is a plain pipe row at every held Reynolds number.
Separately, the rapid term alone does not fit homogeneous rotating shear with any one constant set.

## What happened against the plan

| Plan reading | Outcome |
|---|---|
| Check 3: one constant column with shear error ≤ 0.03 at every R (not H), or every column ≥ 0.05, varying with R, C5 spread > 0.3 (H) | **H** |
| Check 4: m > 5 also with ε doubled (H); m in 0.24-1.69 also with ε halved (S) | **undecided**, all 4 cases; the design's T line (local differs from moment by > 20%) met in all 4, **but it does not measure transport** (below) |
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

C5 solved state by state has per-R means from -0.16 to 3.3 (spread 3.4). The verdict **H** is the plan's and is unchanged.

**Errors per R. The split into two groups was made after seeing the data.** Reading error of a digitised value below 0.01 (usually about 0.002); series A and B differ by up to about 0.02. Mean / largest |shear error| over St ≥ 4:

| R | | SSG with C1*P | SSG without | LRR |
|---|---|---|---|---|
| -1 | not decaying | 0.038 / 0.046 | 0.024 / 0.030 | 0.238 / 0.263 |
| -0.5 | | 0.248 / 0.302 | 0.078 / 0.103 | 0.209 / 0.255 |
| 0 | | 0.048 / 0.067 | 0.020 / 0.053 | 0.096 / 0.137 |
| -1.5 | **decaying** | 0.197 / 0.238 | 0.201 / 0.240 | 0.137 / 0.166 |
| +0.5 | **decaying** | 0.294 / 0.325 | 0.293 / 0.324 | 0.235 / 0.265 |

- The published SSG term (without C1*P) is within 0.03 in the mean at R = 0 and -1 (largest single sample 0.053 at R = 0). At R = -0.5 it is off by 0.08.
- Most of the C5 spread comes from the two decaying cases; between R = 0 and -0.5 the per-R means differ by only 0.29, under the 0.3 line.
- The sign and rotation conventions were checked afterwards on the data's own shear-stress budget: it closes (mean residual 0.004 to 0.09) and does not with the rotation sign flipped (up to 2.0) or the rapid term's (up to 0.8).

## Check 4: pipe moment

m is the factor on the slow constant C1 that balances the u_θu_z moment once the published rapid term is in.

| | Re_b 5300, N 0.5 | N 1 | Re_b 19000, N 0.5 | N 1 |
|---|---|---|---|---|
| m (blended constants, ε estimate E1) | 1.56 | 2.38 | 5.92 | 5.28 |
| share of production cancelled by the rapid term | 0.40 | 0.38 | 0.45 | 0.43 |
| share needed for m = 1, the sign of m > 0 | 0.62 | 0.74 | 0.91 | 0.89 |
| *after the fact:* the same over both signs, all constant sets, E1 and E2 | 0.62 to 1.38 | 0.74 to 1.26 | 0.91 to 1.09 | 0.89 to 1.11 |
| factor on ε that would give m = 5 | 0.31 | 0.48 | 1.18 | 1.06 |

- The sign of the measured u_θu_z that gives m > 0 is taken; the other sign gives the same sizes, negative.
- F1 is 1 over most of the outer pipe, so the published term is the LRR one there (share 0.40, not SSG's 0.20).
- The local balance at r/R 0.3-0.7 is far from the moment (median 15 to 20 at Re_b 5300, sign changes and values from -707 to +229 at 19000). **This meets the design's T line but does not measure transport:** local m has C1 ε a_θz below the line,
  which passes through zero in the core, and it varies with radius whenever the tested rapid term is wrong, with or without transport. Transport was not measured.
- The after-the-fact row reproduces the range in finding 1 of the judge's report on P1 (`judge/v2_p1_carrier.md`, on the session branch) at N = 1. It holds for this slow term (Rotta, with the SSG quadratic part) and estimated ε only.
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

**Pipe.** The predicted reading, relative to N = 0, is **not run**: N = 0 is a plain pipe row at 44000, and also at 82500 and 17000, where the coordinator's ruling would have moved it ([plan, amendment 1](screen_rotation_response_plan.md)). At Re_b 44001, N = 0.5 and 1. Raw error of λ, beside the plan and not the prediction (percent):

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
- EB-RSM at the same channel points: E at Ro 0.9 is +23 (unstable) / +18 (stable), at Ro 1.2 +24 / +15, both marked unconverged (second start failed). Its pipe values are not quoted: they rest on an N = 0 solve on a row.

## Shown and not shown

- **Shown (screen-grade):** in this channel the published model's deficit under rotation is moved mostly by which pressure-strain constants it uses, within the same stress-only form. So the channel rows are no argument that the state must carry more than the stress.
- **Not shown:** that SSG constants would pass the scored rows (not solved, and the unrotated channel gets worse); anything about the pipe relative to N = 0; the cause in the pipe; anything on rolls, nonlinear stress-only terms or the stable wall at high Ro.
- **Stands apart, untouched by this screen:** the contraction-with-rotation effect (condition 8 of [what_a_rule_needs](what_a_rule_needs.md)).

## Departures from the plan

- b33 of Brethouwer's series A is hidden at 13 samples; taken from the trace (-b11 - b22).
- The shear-stress budget control of check 3 was added after its first run.
- "Highest rates" (marching in time) of the design was not part of the plan and was not run.
- The coordinator's ruling reached me after the runs: amendment 1 of the plan is not blind, and the order "amendment before any run" was not kept.
- Run 1 at Re_b 10000 had solved Ro = 0.05, a near copy of the plain channel row at Re_τ 547; removed, no κ used it.

## Open defect

- `check_not_a_row` compares flow names, so a rotating case at or near zero rotation passes it although it is a plain-flow row. Guarded in this screen's script; the frozen function is unchanged.

## Changes to this page since a09e14f

The first version is at commit a09e14f (`git show a09e14f:reports/turbmom_ops/b1d/screen_rotation_response.md`). Where the text was changed in place afterwards, it said:

- Check 4: "turbulent transport of u_θu_z is large. The design's local numbers would have read H; the moment, which removes transport, does not." **Withdrawn:** that comparison does not measure transport.
- Check 3: "So the test says the published form fails across the whole range, chiefly where turbulence is suppressed or decaying, not that it fails everywhere." Replaced by the per-R table with the decaying cases apart.
- EB-RSM pipe: "N 0.5 +2%, N 1 -60%" (rests on an N = 0 solve on a row; no longer quoted).
- Run 1 at Re_b 10000 and its saved solves included the point Ro = 0.05 (removed, amendment 1 of the plan).

## Corrections after the audit

**1. A scored row was solved (corrects "No flow on a scored row was solved").** The rotating channel at Re_b 20000, Ro = 0 (half gap 1, two walls) is by symmetry the half channel to a symmetry plane with the same viscosity: the frozen row
`open_channel` Re_b 19999.5 (Re_τ 994). This screen gives U_b+ = 19.605; the scored column gives 19.605 to 19.606 there. It was solved with the published set, all five swaps and EB-RSM, and is still in the script, so a replay solves it again.
My check compared it with plain-channel rows only; neither did the ruling on the hand comparison name this case. Re_b 20000 at Ro = 0.05 is a near copy (two-wall mean friction 1.0% below). The published model's column had been opened before the screen.
**Consequence:** the five swaps' unrotated errors (+5.2, +2.0, +7.6, -4.2, +21.4%) are now seen on a scored row outside the calibration list; a later law that picks SSG constants, or a mix, cannot call that row unseen.

**2. Raw errors at Ro 0.9, unstable wall** (every E divides by that solve; the conclusion holds without it):

| published | P-SSG | P-LRR | RAP-SSG | SLOW-SSG | SCALE-ε |
|---|---|---|---|---|---|
| -32.7 | -1.3 | -32.7 | -6.0 | -18.6 | -27.6 |

**3. What run 2 supports.**
- *Not blending.* The judge printed F1: at least 0.998 at Ro 0.45 and 0.9 in the channel (about 0.73 only mid-channel at Ro 1.2), at least 0.87 (N 0.5) and 0.92 (N 1) in the pipe.
- *The shifts do not add:* +21.3 and +19.0 make 40.3, against 27.8 together.
- *"Rapid" and "slow" are bundles.* The judge's own single swaps (his screens: first code, one start, 400 cells, after the fact; not rerun here), E at Ro 0.9: C1* alone -12.2; C3* alone -12.9 (unrotated error +37.5%); C4 alone -33.1; C1 or C2 alone about -35;
  C5 alone to 0.2 did not converge. C1* multiplies production and neither C1* nor C3* cancels the rotational source. Varying C5 alone within each set (same report) moves E by less than the change between the sets, so the cancelled share is not the lever.
- EB-RSM uses the SSG share and gives +23 (unconverged) against -6 for P-SSG: the constant set is not the only control.

**4. Check 3.** H is earned by the plan's letter, not as support for "too little". Without the two decaying cases, errors reach 0.10 and vary by 0.06, but the C5 spread is 0.29 (0.22 with C1*P removed), under the 0.3 line: that would read **undecided**.
The sign, not reported above: the rapid term opposes the shear stress, and the LRR set (the one active in the channel) opposes **too much** at R = -1, -0.5, 0 (model minus data +0.24, +0.21, +0.10), not too little; only R = -1.5 and +0.5 miss the other way or at another sign.
SSG without C1*P is within 0.02 in the signed mean at R = -1 and 0, -0.08 at -0.5. The data sit at S k/ε of about 7 to 30, far from near-equilibrium channel turbulence.

**5. The integrated share 0.89 to 1.11 is a conditional number:** Re_b 19000, N = 1 only (5300: 0.74 to 1.26 at N 1, 0.62 to 1.38 at N 0.5); the two ends are the two possible signs of u_θu_z, not an error bar; it assumes the published slow term,
no dissipation of u_θu_z and estimated ε (at the lower end, doubling ε gives 0.78, tripling 0.67); the slow integral comes almost wholly from r/R > 0.85, where a homogeneous slow term is least trustworthy. The published share, 0.38 to 0.45, is short of the need in all four cases, on these conditions.

**6. Run 1:** with both sides over their own Ro = 0 the picture is not quite the same: the Reynolds-number change at Ro 0.9, unstable wall, is 0.162 (0.724 to 0.562), over L's 0.15 line; raw it is 0.145. B also passes narrowly.

**7. Pipe swaps** (not a planned reading): P-SSG leaves the N = 1 raw error at -42.6 against -40.3. What removes the channel deficit does not touch the pipe's.
