JUDGE REPORT  mode=AUDIT  item=screen S-ROT  commit=37524e49 (amends a09e14f; both read)

**VERDICT: UPHELD WITH LIMITS. The statement "No flow on a scored row was solved" is NOT UPHELD.**
The numbers reproduce. The channel argument for eddy direction falls, and "pipe undecided" is right. But a scored open-channel row was solved under another name, and "the near-wall constant set" is too coarse a cause.

## FINDINGS

**1. A scored row was solved, and amendment 1 misses it (decides the "no row" claim).**
- The rotating channel at Re_b 20000, Ro = 0 is the same solution as the frozen row `open_channel` Re_b 19999.506 (Re_tau 994).
  - One case is wall to symmetry plane, the other wall to wall. Viscosity, drive and constraint are the same (`b1d_ssglrr_more.py`, `open_channel`, against `rotating_channel` at Ro 0).
  - The screen gives U_b+ = 1/0.0510083 = 19.6047. The scored column gives 19.6055 to 19.6057 for that row (`rsm_column/column.md`, open_channel.Ub.Re994).
- It was solved with the published set, all five swaps and EB-RSM, and it is still in 37524e49. The amendment's "by hand, across flow names" table compares it with plain-channel rows only.
- By the amendment's own 1% rule, Re_b 20000 at Ro 0.05 is also a near copy: its two-wall mean friction is 1.0% below that solution.
- Every E value divides by this Ro = 0 solve. The conclusion survives without it. Unstable wall, Ro 0.9, raw error:

| published | P-SSG | RAP-SSG | SLOW-SSG |
|---|---|---|---|
| -32.7 | -1.3 | -6.0 | -18.6 |

**2. Does this, or the Re_b 10000 / Ro 0.05 solve, taint anything? (limits)**
- *Ro 0.05:* no. The published model's column was opened at 05:44 (12fffdab), before this screen. No kappa used the point.
- The author's account checks out. The point is in ef06e6f and a09e14f and gone from script, solves and log in 37524e49. The runs were committed at 06:27, the amendment at 06:44, and it says it is not blind.
- *Open-channel row:* the published value taints nothing new. The five swaps do give new information: their unrotated errors (+5.2, +2.0, +7.6, -4.2, +21.4%) are now seen on a scored row outside the calibration list. A later law that picks SSG constants, or a mix, cannot call that row unseen. Register line 12 says "(not rows)", which is wrong.

**3. Plan and reproduction (no fault beyond 1).**
- Plan 0592796 precedes all numbers. Its predictions match the design and were not edited; amendment 1 is appended.
- `tools/verify_logs.py` at a09e14f: all three scripts OK, runs 1 and 2 solved fresh. The data script at 37524e49 is identical.
- Each variant changes exactly the constants it names, in both codes. C3 is equal in both columns, so it never changes. The bit-identity test passes.
- With my own patch, first code on 400 cells, P-SSG, RAP-SSG, SLOW-SSG and published reproduce every channel and pipe value within 0.1 point. My patch of the second code gives P-SSG 0.03339 / 0.02008 and SLOW-SSG 0.02755 / 0.01963 at Ro 0.9, also in agreement.

**4. What run 2 supports (limits).**

*Not blending.* I printed F1.
- Channel: at least 0.998 at Ro 0.45 and 0.9, falling to about 0.73 only mid-channel at Ro 1.2.
- Pipe: at least 0.87 at N 0.5 and 0.92 at N 1, core included.
- So in a rotating core the published model runs almost wholly on its near-wall (LRR) constants. The outer set is hardly used. Rival B's location is right; a mixture is not the cause.

*The shifts do not add.* +21.3 and +19.0 make 40.3, against 27.8 for both together.

*"Rapid" and "slow" are bundles.* My single swaps (first code, one start, 400 cells; screen-grade, after the fact), unstable wall at Ro 0.9:

| Swap from published | E | Shift |
|---|---|---|
| C1* only | -12.2 | +21.8 (second code agrees on friction) |
| C3* only | -12.9 | +21.1, but unrotated error becomes +37.5% |
| C4 only | -33.1 | +0.9 |
| C1 only / C2 only | -35.7 / -35.1 | about -1 |
| C5 only, to 0.2 | not converged | - |

- The "slow" shift is essentially C1*, which multiplies production, not dissipation. The "rapid" shift is matched by C3* alone. Neither term cancels the rotational source.

*The cancelled share is C5, and it is not the lever:*

| Set | C5 | E |
|---|---|---|
| SSG | 0.1 / 0.2 / 0.4 / 0.578 | +0.8 / -6.2 / -2.4 / +3.4 |
| LRR | 0.45 / 0.578 / 0.7 | -19.4 / -34.0 / -33.6 |

- SSG constants with the full LRR share give +3.4, against -34.0 for the published model with the same share.
- This supports the channel conclusion better than the report's own argument. "Improves although it cancels less" changes six constants at once and proves little alone.
- EB-RSM uses the SSG share and gives +23 (unconverged), against -6 for P-SSG. So the constant set is not the only control.

**5. Check 3: H is earned by the plan's letter, not as support for "too little" (limits).**
- Without the decaying cases, two of three conditions still hold (errors up to 0.10, varying by 0.06). The C5 spread is 0.29, or 0.22 with C1*P removed, under the 0.3 line. That would read "undecided". 37524e49 says most of this but not the consequence.
- *The sign is not reported.* The rapid term opposes the shear stress. For LRR, the set active in the channel, my model-minus-data values are +0.24, +0.21 and +0.10 at R = -1, -0.5 and 0. It opposes **too much**. Only R = -1.5 (-0.14) and +0.5 (+0.24, data -0.26) miss the other way.
- SSG without C1*P is within 0.02 in the signed mean at R = -1 and 0, and -0.08 at -0.5.
- The data sit at S k/eps of about 7 to 30, far from near-equilibrium channel turbulence.

**6. Check 4: "undecided" is right (limits).**
- No case meets H or S. The 0.655 line is crossed in one case of four (0.62); 37524e49 now states this.
- Withdrawing "transport is large" is correct.
- *Is 0.89 to 1.11 sound?* The arithmetic is, as a conditional number:
  - It holds at Re_b 19000, N = 1 only. Re_b 5300 gives 0.74 to 1.26 at N 1 and 0.62 to 1.38 at N 0.5.
  - The two ends are the two possible signs of u_theta u_z, not an error bar.
  - It assumes the published slow term, no dissipation of u_theta u_z, and estimated eps. The exact statement is only that pressure and dissipation together cancel the whole source.
  - It is fairly robust to eps. At the lower end, doubling eps gives 0.78 and tripling 0.67. At Re_b 5300, doubling gives 0.48.
  - At Re_b 19000 the slow integral comes almost wholly from r/R above 0.85, where a homogeneous slow term is least trustworthy.
- The published share is 0.38 to 0.45. It is short of the need in all four cases, conditionally.

**7. Run 1 (minor).** "The picture is the same" with both sides over their own Ro = 0 is not quite true. The Reynolds-number change at Ro 0.9, unstable wall, is then 0.162 (0.724 to 0.562), over the 0.15 line for L. The raw value is 0.145. B also passes narrowly.

**8. Pipe swaps (minor).** P-SSG leaves the N = 1 raw error at -42.6 against -40.3. What removes the channel deficit does not touch the pipe's. This was not a planned reading.

## CONSEQUENCES FOR CARRYING EDDY DIRECTION

| Reason | State |
|---|---|
| Channel friction (12 rows) | **Gone.** A stress-only form moves most of the unstable-wall deficit |
| Pipe friction (5 rows) | **Open.** Neither confirmed nor removed; rests on the conditional share |
| "No stress-only law can do the pipe" | **Not shown.** The 0.655 limit covers models linear in the stress; quadratic terms are untested |
| Homogeneous rotating shear | One published constant set fails over the full range. This does not show that direction is needed |
| Contraction with rotation (condition 8) | **Untouched.** It has its stated exception, coefficients that depend on rotation |

By the plan's section 8, P1 is neither overturned nor strengthened.

## MAY SAY
- Off the rotating rows, screen-grade: replacing the LRR pressure-strain constants by the SSG ones removes most of the unstable-wall deficit at Re_b 20000 (28 of 34 points at Ro 0.9), within a stress-only form.
- The published model runs essentially on LRR constants in these rotating flows.
- "Cancels too little" is not the channel's explanation. The pipe is undecided.

## MAY NOT SAY
- That no scored row was solved, or that the cases were checked across all flow names.
- That blending, the slow term or the rapid term is *the* cause.
- That SSG constants would pass rotating rows. The stable wall is +10% raw at Ro 0.9, and the unrotated error grows from 2.0 to 5.2%.
- That check 3 supports "too little" in the channel.
- That 0.89 to 1.11 is a measurement, or holds at every Reynolds number.
- That eddy direction is required, or not required, by the friction rows.

## NOT CHECKED
- The run 1/2 script was not replayed at 37524e49. I compared its saved solves instead: only the Re_b 10000 sweeps and the low-Ro start changed.
- My single swaps have no second start and no 800-cell grid. Only C1* was checked in the second code.
- Brethouwer and Ashton digitisation against the papers; the sign of u_theta u_z; the true eps.
- EB-RSM's failed second start beyond its replayed status.
- Injection/suction data and sealed files were not opened.
- **Disclosure:** my own runs repeated the Re_b 20000, Ro = 0 case for 16 constant sets (14 converged) before I saw that it equals the open-channel row. The unrotated errors I quote, such as +37.5%, carry the same limit as finding 2.
- My worktrees and scripts are removed. Nothing was committed.
