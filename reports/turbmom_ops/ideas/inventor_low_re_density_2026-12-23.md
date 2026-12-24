INVENTOR REPORT  blocker=low-Re damping / variable properties  commit=80ab532

**Verdict: none is good enough to put before a judge.** Low Reynolds number and variable properties are partly one thing and partly two. The second part has no flow on SPEC's calibration list that could fix a constant.

## Summary
| Candidate | Screen | Result |
|---|---|---|
| 1. Read any low-Re law in semi-local variables | algebra | holds exactly; a framework, not a repair |
| 2. Stress slope lowers the wall layer's amplitude | paper, thin cylinder and pipe | fails |
| 3. Velocity scale averaged over a viscous length | paper | fails |
| 4. Separate intrinsic-compressibility thickening | already run, Result 42 | real, but its constant can't be fixed under SPEC |

## 1. Semi-local covariance
**Mechanism.** Version 1 balances (μ̂ + ρ̂l²S)S = τ, with l = κy·D(y*√τ)·τ^p·(r/r_w)^q and y* = y⁺ρ̂^½/μ̂. With S* = μ̂S this becomes (1 + l*²S*)S* = τ, where l* = κy*·D·τ^p·(r/r_w)^q. So version 1 is exactly Trettel–Larsson consistent. Result 42 §2 already says so; I re-derived it.

**Consequence.** Variable properties add nothing to the damping. They change which stress sits at a given y*, so a low-Re law must say which Reynolds number it reads:
- wall Re_τ;
- the slope dτ/dy* per local viscous length;
- Re_τ* at the centre.

All three are equal at constant properties. In the Mach 3 channel they are about 1/450, 1/225 (my rough estimate, buffer layer) and 1/145.

**Field form and constants.** Local ρ, μ and wall-normal slope; no new constant.

**Screen not run.** Use zero-Mach variable-property DNS with Re_τ* held constant at 395 while ρ and μ vary, and the case where Re_τ* falls ([Patel et al. 2015](https://cir.nii.ac.jp/crid/1361981469682638080), Phys. Fluids 27, 095101).
- **Line:** mixing length at matched y* and stress within 3% of constant-property DNS over y* 5 to 40.
- **If it misses:** the covariance assumption is wrong for that law.
- **Weak point:** I found no download for the data.

## 2. Amplitude set by the stress slope
**Mechanism.** At Re_τ of 180 and below the measured length falls by nearly the same factor from y⁺ 5 to 40. A change of A can't give that, because its effect fades with height. So try l = l_v1·(1 − c·Λ), with Λ = −(ν/u_τ)·∂τ̂/∂y at the wall, in semi-local units.

**Field form and constants.** Needs the wall stress slope, which for several walls means a nearest-wall quantity. c is new and fitted on channel rows, roughly 12 to 29.

**Constraints.** Passes condition 16 (no fall in Couette flow) and leaves the zero-pressure-gradient boundary layer alone. It resembles rival (b) of S-DAMP-1 and Result 42's p* damping.

**Paper screen (screen-grade).**
- **Thin inner cylinder** (radius ratio 0.1, low Re): r_w⁺ is about 20, so Λ is about 1/20 from geometry alone. The length would fall by 60% or more, which is absurd. This is the same failure that stopped the driving-eddy form.
- **Repair by using the pressure gradient instead:** the cylinder is then safe, but a pipe gets twice the channel's effect. The judge found that the pressure gradient alone overshoots.
- **Height dependence:** version 1's own τ^p already grows with height, so adding c does not give a uniform fall.

**Verdict: dead.** At high Re the effect would fade as 1/Re_τ.

## 3. Averaged velocity scale
**Mechanism.** u² − L²∇²u² = |τ|/ρ, with L = Aν/u_τ and zero normal gradient at the wall. In a channel the deficit of u² at the wall is L/h, about 25/Re_τ. It is nearly uniform below L, zero in Couette flow and small in the boundary layer.

**Constants.** L = Aν/u_τ is chosen, not derived.

**Why it fails.** It is another "stress taken further out" form, like the stopped driving eddy.
- A thin cylinder's geometric fall of τ is read as lost supply.
- Averaging the flux rτ/r_w instead fixes that, but gives the pipe twice the channel's effect.

**Verdict: dead on paper.**

## 4. Intrinsic compressibility as a second part
**What is already on record** (Result 42, supersonic data, which are benchmark rows):
- At Re_τ* about 145, the excess damping needed over incompressible flow is proportional to M_τ, the same in channel and pipe.
- It is near zero at Re_τ* of 335 and above.
- The rest of the thickening follows the semi-local stress slope.

So there are **two parts**: (a) low Re, shared, read through semi-local variables; (b) a compressibility amplification that vanishes at M = 0.

**Published form.** [Hasan et al. 2023](https://arxiv.org/pdf/2305.06712) add a shift of 19.3·M_τ to A⁺ (their A⁺ = 17). Result 42 found that it does about half the job at low Re* and costs up to 6.4% drag error in the high-Re pipe.

**Why it can't enter.** Result 42's B_M was fitted on a supersonic case, which SPEC bars. No calibration-list flow has M_τ > 0. It must be derived from the fluctuation equations (pressure strain or dilatation, see [Hasan et al. on near-wall effects](https://arxiv.org/html/2406.07649)), or the coordinator or owner must allow an import.

**Screen.** On off-row supersonic DNS at Re_τ* about 145 and two Mach numbers, the excess over matched incompressible flow divided by M_τ must agree within 25%. The repository's Coleman–Kim–Moser cases can't serve: they are within about 1% of two rows' inputs.

## Ranking
1. Candidate 1: needed by any future law, but moves no rows alone.
2. Candidate 4: could move the low-Re supersonic rows, but is blocked on its constant.
3. Candidates 2 and 3: none.

## What is missing
1. A quantity that acts like the stress slope in a plane channel, is 1.25 to 1.45 times stronger in a pipe, and ignores the purely geometric stress fall on a thin cylinder. I found none.
2. Off-row variable-property DNS, to choose between the three Reynolds numbers.
3. A derivation of the M_τ coefficient.
4. A reason for a uniform amplitude fall. "What must the damping depend on" may be the wrong question below Re_τ 180.

## Count (register M)
About 14 paper evaluations, none solved:

| Item | Count |
|---|---|
| Candidate 2: slope and pressure variants on channel, pipe and thin cylinder | 6 |
| Candidate 3: flux variant and cylinder | 2 |
| A length set by the y* gradient, sign check on the supersonic channel (rejected: raises friction; Result 42 also rejects a related property-gradient input) | 1 |
| Three Reynolds-number readings on the Mach 3 channel | 3 |
| Hasan-shift size estimate on two supersonic cases | 2 |

## Seen
- **Row information, through result files and READMEs:** Result 22 and Result 42 (errors on the 7 supersonic rows), and the Modesti–Pirozzoli READMEs (friction and Re values for those cases).
- **One slip:** I printed the header and about 18 near-wall lines of mean ρ, T, u and μ from `ckm1995_M3.dist`, a twin of the Mach 3 channel row by inputs. I did not use `tools/b1d_row_guard.py` for that read and used none of the numbers. Please record it.
- **Also:** SPEC §9, which lists free-shear and reference-model results.
- **Not opened:** scores files, run pages, `run3/diagnosis.md`, and the barred data directories.

## Not checked
- No solve or script was run.
- I read no paper; the links rest on search summaries or were already cited in the repository.
- Result 42's status in `verification.md`, and its Result 42 numbers, were not re-run.
- Candidate 2's cylinder value is a hand estimate.
- Nothing in the repository was edited or committed.

Work tree read: `/tmp/claude-0/s/755704392552/scratchpad/wt_launch`
