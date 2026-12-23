JUDGE REPORT  mode=DERIVATION  item=limit from idea 18  commit=2684e027

**VERDICT: UNSOUND as worded.** The number 1.07 is right for a narrower class. The claim omits the assumption that sets it: how birth energy splits between along-stream and cross-stream motion. An equal split gives 1.07; half as much along the stream gives 4.4.

**The restatement:** section 7 at 1aeeaa53 is unchanged (same file blob as 2684e027). The scope you describe is in section 0, item 3, so I judged that. It doesn't cure findings 1 and 2.

My code: /tmp/claude-0/s/755704392552/scratchpad/judge18_4fNJ (`a.py` to `d.py`).

## FINDINGS

**1. Unstated birth split (decides).** "Isotropic across the stream" doesn't fix ρ = u₀²/(v₀²+w₀²). The script sets ρ = 1. Same tolerances:

| ρ | 1.1 | 1 | 0.9 | 0.75 | 0.5 | 0.25 |
|---|---|---|---|---|---|---|
| largest β | 0.59 | 1.07 | 1.59 | 2.49 | 4.40 | 7.07 |

The full equations confirm four of these (1.06, 2.48, 4.40, 7.10). The symmetry about R = -1/2 also needs ρ = 1.

**2. Plain shear isn't matched (decides).** With ρ = 1 the class forces b₂₂ = b₃₃ = -b₁₁/2.
- Sources: b₂₂ -0.157 ± 0.035, b₃₃ -0.055 ± 0.020 (range -0.094 to -0.039). The optimum has b₃₃ = -0.131.
- With b₃₃ included, no mixture fits. The page doesn't say b₃₃ was left out.
- The seven-source mean is infeasible even in b₁₁ and b₁₂ alone. So are six of the seven sources taken singly.

**3. Arithmetic confirmed.** A direct integration reproduces the kernel. My programme gives 1.065. The dual closes exactly, so no life grid is needed:

β_max = (3/320)[18.75(k-1)/b₁₂² - (12-2k)²], k = 1/(2(2/3 - b₁₁)), if 12(k-1) ≥ (8 b₁₂ k)².

Lives are 1.316 and 7.246.

**4. Tolerances set the number (limits).** They are one standard deviation between sources, not the published range. The optimum sits in their corner.

| b₁₁ | b₁₂ -0.146 | b₁₂ -0.156 |
|---|---|---|
| 0.250 | 0.79 | 0.58 |
| 0.261 | **1.07** | 0.83 |
| 0.290 | 1.88 | 1.55 |
| 0.310 | 2.52 | 2.11 |

- β = 2.25 needs b₁₁ = 0.302. One source has 0.319; its own values give 2.69.

**5. "The stress then blows up" is not shown (decides question 3).** The "repair" changes two things: lives are fixed, and birth energy is fixed instead of production = loss.
- *Fixed lives, production = loss:* β is at most **1.73** however long the lives. At that optimum the stress at R = -1/2 is 6.2 times plain shear. That is above the page's limit of 3, but no blow-up.
- *Birth energy also fixed:* I reproduce 0.93 to 4.18, and 3.4 to 6×10¹⁹.
- So "can reach more" is true. The blow-up belongs to the second change.

**6. Assumptions carrying the number**

| Assumption | Does relaxing it raise β? |
|---|---|
| equal birth split | yes, strongly |
| all directions alike | yes: 1.32 if lives depend on direction, 1.38 for any births (1.01 on the same coarse grid) |
| life proportional to turnover | yes: 1.32 for its square root, 1.73 for fixed lives, 4.58 for its inverse |
| one turnover scale | yes: between 1.5 and 2 if each group may follow it or not |
| production = loss, constant dissipation length | not known; a fixed ratio other than 1 cancels |
| infinitely long | not known. On record, fully isotropic births miss plain shear (-uv/k ≤ 0.281) |
| linear, homogeneous | not known |
| first order in B = R(1+R) | about 1.05 at B = +0.01 to +0.1 (coarse); unresolved at -0.03 and -0.1 |

**7. Shares mislabelled (minor).** "3.5% of births" and "2% of births" are shares of *living* eddies. Of births they are about 0.8% and 0.4%.

**8. Section 5 overclaims (decides).** "A strong response isn't in the linear part or in memory" is false: ρ = 0.5 has only linear growth and memory, and reaches 4.4.

## WHAT IT MEANS
- **May not be tried again unchanged:** the finding 9 class below, as a route to β above about 1 within these tolerances.
- **Open:** other birth splits, direction-dependent lives, other life laws, shorter eddies, nonlinear return, transport, walls. The physical claim, few long-lived eddies among many, is **not** refuted.
- **Against 2.3 to 4.0:** the right kind of comparison (local, homogeneous), but only for ρ = 1. Those models have their own plain-shear states.
- **Against 7 to 10, or our fitted 2.3:** says nothing. The earlier ruling stands.

**Known?** From memory only: the linear solutions and the dependence on R(1+R) are standard. I don't recall this bound. No novelty may be claimed.

## 9. SAFE WORDING
> *Limit for one narrow class (algebra X; tolerances M; judge, 2026-12-23).* Take eddies uniform along the stream, with linear inviscid growth in homogeneous shear. They are born with equal energy along and across the stream and with all cross-stream directions alike. Lives are independent of direction and proportional to one turnover time; production equals loss at a constant dissipation length. Then, to first order in Ri = R(1+R), no distribution of lives gives a local length response β above 1.07, if b_11 ≤ 0.261 and |b_12| ≥ 0.146. The number depends on these tolerances (2.5 at b_11 = 0.31). The class does not match plain shear fully: it forces b_22 = b_33. With half as much birth energy along the stream as across it, the limit is 4.4. So this closes neither long eddies, nor spread lives, nor memory, and it is not to be compared with convex-wall values.

**MAY NOT CLAIM:** "once plain shear is matched"; "no distribution of lives" without the birth split; "blows up" as a general result.

## NOT CHECKED
- Committed scripts not re-run; I used my own code.
- Whether any birth split is physically right. ρ = 0.5 and 0.25 keep turbulence at R = +1/2, where simulation loses it.
- The 0.281 limit, the stress-model β values and the original plain-shear papers: taken from the record.
- Viscosity, walls, finite-length eddies, growing turbulence.
- Prior art: no search.
- No scored row or closed file opened; no repository file changed.
