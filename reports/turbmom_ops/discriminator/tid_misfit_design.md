DISCRIMINATOR REPORT  mode=DESIGN  commit=4fc1296
CLAIM: T-ID's misfit has no named cause. It sits in the fast runs and first shear times.

Disclosure: auto mode blocked one Bash call of mine, which bundled R = -1 pilot records (closed by your brief) with other files. I did not reopen those files.

**Headline.** A named cause would probably not bring us nearer to a rule, or narrow the response to rotation. "Memory in fast transients" gives no law (the structure carriers tried so far stopped), and a stated range of use collides with "no validity window". The best outcome is knowing which half (rapid, or slow plus dissipation) and whether the published fast runs can be trusted.

## Already excluded, as sole cause
| Item | Evidence |
|---|---|
| Time step, starts, bounds, log layer | tid_stage1; audit findings 2, 8 |
| eps input faults | audit 4 (still MISFIT, 1.51) |
| Uneven dissipation in HOM25 | audit 9 (unchecked elsewhere) |
| One quadratic slow term | 1.54, penalty 38 |
| Coefficients following P/eps, as physics of the rapid part | Exact: at one instant the rapid pressure is linear in the mean gradient. A step in S changes P/eps but not rapid/S. The same continuity bars P in the slow term (g1*, fitted 0). It can only be a proxy along a particular history. |

## Survivors, with a number in shear without rotation
| Rival | Why it fits | Predicts | Uncertainty / source | Odds it contributes |
|---|---|---|---|---|
| M1 rapid part has memory (structure) | ledger 141; Y falls 2.2 to 0.57 | principal axes of dimensionality D differ from those of b, 20 to 60 deg at S t 4 (linear theory 61) | my guess for the nonlinear reduction | 0.5 |
| M2 any function of b (nonlinear rapid) | coefficients drift as b grows | that angle is exactly 0 | theorem, if the closure holds for any mean gradient | 0.2 |
| M3 slow part plus dissipation nonlinear or with memory | ledger 142 untested | after stopping the shear, b11/abs(b12) is not fixed. Linear g1: 1.33 stays 1.33. SSG C2 = 4.2: 1.49 when b12 halves | made-up start (0.20, -0.15, -0.15) | 0.35 |
| A1 errors too small | paper error x2 passes; fast papers give b11 0.48 and 0.33 at S t 12 | identical set-ups scatter by 0.05 or more | chosen: 0.010 run, 0.026 paper | 0.4 |
| A2 box (HOM25) | without HOM25 it sits on both limits | b11 at S t 12 moves over 0.03 when the box doubles | guess | 0.25 |
| A3 start state | 110 of chi2 308 at S t <= 2 | two starts at equal Re and Sk/eps differ by 0.01 to 0.03 at S t 4 | guess | 0.25 |
| A4 Reynolds number | R&M runs separate | b22 rises 0.019 from Re_lambda 32 to 64 (0.007 with 1/Re^2) | T-ID's fitted trend | 0.15 |

Odds are not exclusive. M1 against M2 by D is near certain to come out M1's way (ledger 141 is already exact), so it shows the size of M1, not that M1 caused the misfit.

## (a) Committed data T-ID never used
- HOM05 (plane strain), HOM12a (contraction, no rotation). Irrotational, so D and b stay coaxial by symmetry and g5 is absent: they cannot separate M1 from M2. Same lab as HOM20, eps from balance.
- HOM26 (shear through a contraction, a change of mean flow half way): no eps column, the source warns about its uv plots. Weak.
- Gerolymos channel split: wall and non-uniformity mixed in, already seen.
- HOM25 and Brethouwer R = 0 splits: used by Test 1 and Test 2. No matched-b pairs, so M1 and M2 cannot be separated.

## (b) Published, from memory, availability and contents not checked
- Gence & Mathieu, JFM 93 (1979) and 101 (1980): a plane strain whose axes are switched suddenly. The cleanest rotation-free history experiment I know. Irrotational, so it tests only g3*, g4 and the slow part.
- Chen, Meneveau & Katz, JFM 562 (2006): strain, relax, reverse, PIV.
- Yu & Girimaji, JFM 566 (2006): periodic shear DNS.
- Isaza & Collins, JFM 637 (2009): a further shear DNS over shear numbers.
- HOM23 binary spectra on the AGARD server: may or may not give D.

## (c) Our code: the smallest set
| Run | Exact change | Metric | Separates |
|---|---|---|---|
| R1 | Brethouwer R = 0, series B (limits already committed), then a HOM25-matched start; 2 boxes, 2 start spectra, 4 seeds | b(S t), split | A1, A2, A3 against physics |
| R2 (no new run) | R1 output: T-ID's two frozen sets integrated with measured rapid, then with measured slow plus dissipation | e_R/e0, e_L/e0, as Test 1 | M1/M2 against M3 |
| R3 (no new run) | add D_ij = sum over k of (k_i k_j / k^2) * u_n(k) u_n*(k) | angle(D) - angle(b) | M1 against M2 |
| R4 | fork R1: S(t) = S0 for t < t*, 0 after, at S t* = 4 and 8 (rapid = 0 exactly) | b11/abs(b12), b22/abs(b12) until b12 halves | linear g1 against M3 |

**Cost (from hst_dns.md).** 9.7 machine-hours per 100 S t on 384x192x96, so about 1.6 h per run to S t 16, about 20 to 30 h in all; rough, since that timing is for developed flow at Re_z 1000.
**Limits.** Resolution and box growth in fast shear from Re_lambda 32 are unchecked. Check 5 has no result yet (due about 02:00 to 03:00 UTC on the 24th). S = 0 mid-run needs code (check dt and remeshing with a frozen tilt).
**Forbidden today.** "No simulation goes on without a new judged plan." The fourth decision allows the short Brethouwer repeats as a code check only, with no model compared. So R2 to R4 need a new gate. No 2% convergence claim; own data named as ours.

## Best test: R1 with R2
Computed: our split along a third fast source, and e_R/e0, e_L/e0 for both frozen sets. Limits to freeze: the Brethouwer limits as committed; Test 1's 0.5 rule; a box or start effect counts if b11 moves over 0.026 beyond 2 standard errors.

| Outcome | Names as broken | Allows / forbids for version 2 |
|---|---|---|
| We match Brethouwer, not HOM25; box or start moves b11 | the inputs (HOM25) or the chosen errors | a new source, one of the judge's two reopening conditions, but only via a judged rule for data that does not pick by T-ID's outcome. No automatic refit |
| Rapid carries it (e_R/e0 < 0.5 in both) | constant linear rapid term (140), not yet memory over nonlinearity | forbids a constant-set refit; allows a derivation with more state |
| Slow side carries it | 142 | a slow-term derivation, tested by R4 |
| Neither | interaction, or not decidable | nothing |

R3 and R4 then tell memory from nonlinearity. None of the four outcomes fixes a rotation constant. The D snapshot gives no response of a developed rotating state.

**Odds of a clear answer.** A1 to A3 settled 0.65; a half named 0.5; a cause named firmly enough to reopen a refit 0.15.

## CONTROLS AND BASELINE
Code checks 1 to 4 and 5 must pass. Slow-shear control: a run at S k/eps of 3 to 6 from isotropy, where T-ID's set should fit (slow runs 1.05); if the swap also "finds" a fault there, the metric is not specific. Baselines beside every number: T-ID's two whole-list sets, LRR and SSG (homogeneous pressure terms only).

## RESIDUAL AMBIGUITY
A general f(b) has enough free functions to mimic memory on any single path; only matched-b states, or D, separate them, and D does not show causation. Reynolds number needs a doubled-Re run (roughly 8 times or more the cost). Nothing here reaches walls or steady rotating states.

## FIX BEFORE ANYONE LOOKS
Sets, start fields, boxes, grids, seeds, sample times, t*, metrics and limits, the meaning of each outcome, what is printed sealed, and that no constant is fitted to our runs.

## SEEN
- tid_stage1.txt, T-ID page and audit, stress plan and ruling, swap audit (including its Gerolymos table and HOM25/Brethouwer numbers), Test 2 X/Y values, rapid-law page, hst plan and code pages, check-5 start notes, ledger 129 to 146 (143 states the R = -1 pilot's outcome), version2_direction (family counts, pilot outcome).
- Data: READMEs and file header text only; no values from HOM05 or HOM12.
- Computed, models only, no data: `OMP_NUM_THREADS=2 python /tmp/claude-0/s/755704392552/scratchpad/disc.ah1NbQ/rdt.py`.
  - Linear theory axes b / D (deg): S t 1: -32/-58; 2: -24/-66; 4: -13/-74; 8: -6/-81. One-rate renewal (rates 1 to 0.35 S): -24 to -11 / -64 to -76.
  - Stop-shear: ratios 1.333, -1.000 stay with linear g1; SSG quadratic gives 1.492, -0.841.

## NOT CHECKED
Any paper in (b), and whether HOM23 spectra give D. The solver source beyond its signatures. HOM25's box and start conditions against the paper. Grid needs for the fast runs. Ledger entries before 129. The hst plan's gate reports (only as quoted by the plan page). No scores, sealed, injection, stationary-shear or vault files opened.
