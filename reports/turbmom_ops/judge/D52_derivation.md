# Judge reports: D52 (derivation)

## Report 1 (DERIVATION, commit fb451c0, 2026-12-12)

JUDGE REPORT  mode=DERIVATION  item=D52  commit=fb451c0
VERDICT: UNSOUND
The algebra replays, but D52 does not show the mechanism it relies on. Its own equations allow, and its own linearisation favours, a Couette core with no departure from equilibrium. On top of that the prediction is a benchmark band rather than a number, and one of its three cases was seen and is already passed by the incumbent.

FINDINGS (most serious first)
1. The E6 mechanism is not derived (derivations.md, D52 §3 E6, §6 "direction follows from E6"). With τ = τ_w held constant, k = τ_w/a is an exact core solution of the E6 equation: the source and the flux are both zero, and L_a drops out. E6 tells the same story about τ = a k, so it contradicts itself. I linearised it on paper: with δ = k − τ_w/a, L_a = κy and ν_t = L_a√τ, I get y(yδ')' = (2aσ_k/κ²)δ, so δ ∝ y^(−m) with m = √(2aσ_k)/κ (≈1.7 for a = 0.25, σ_k = 1). The only thing that drives a departure is the near-wall layer, and that layer is the same as in the channel. Even the sign (whether the solved k ends up above τ_w/a) is not established. The clause "given that the solved k exceeds τ_w/a" carries the whole prediction.
2. There is no predicted number (§6). The prediction uncertainty is "not reduced to a number", and the ±3% band is the benchmark band, not derived from A1-A5. The derivation never reconciles itself with R99 (R99.md:139-146): the uncapped k-L model gives −7.15/−6.43% at Re_τ 509/989, and the DNS-length oracle gives −3.88/−2.91%.
3. Most of the "exact consequences" are not exact. §3 is headed "no closure", but E2 needs A3a-c, and E3-E6 need A1 and A3. E1 only defines L_a. E4's κ_a = κ holds inside the model only.
4. The link is the standard constant-C_μ k-ε relation. τ/k = a√(P/ε) with P = τS is the same as ν_t = a²k²/ε (C_μ = a² ≈ 0.0625). Under A3c (constant ⟨vv⟩/k) it is the v2f/MDM link with v²/k frozen. MDM's finding (ν_t too low even with P, ε and advection right) therefore applies directly. §5's claimed difference ("lowers τ/k where P/ε < 1") is what every constant-C_μ k-ε does, which is Menter's point about his eq. 18. The closest neighbour, the Wolfshtein/two-layer k-l_ε model (named in the prior-art report, line 9), is missing from §1 and §5. §1 says "not found: an always-on wall L_a inside a transport closure", which overstates the novelty.
5. Limits are wrong or missing:
   (a) Centreline (E5). ν_t = τ/S ∝ (1−η)^(−1/2) goes to infinity, and so does ν_k. DNS ν_t is finite there, and the DNS S falls like (1−η), not (1−η)^(3/2). "No singularity" is false.
   (b) Wall (requirement R7, laminar R5). These are not treated. The model's ε = τ^(3/2)/L_a goes to 0 at the wall, unlike the DNS, so k''(0) = 0 and k'(0) > 0 is generic. τ then falls slower than y³.
   (c) Hard requirement R10 is broken: L_a has no free-shear form (§8). requirements.md says this rejects the idea.
6. The case is not blind and does not discriminate well.
   - At Re_τ 1975 the friction target, the budget and τ/k were all read (i16_steps23.py, i16_link.log: Couette τ/k 0.18-0.23).
   - The committed scorecard shows all three targets implicitly (validation/turbmom_scorecard_unified.log:55-58).
   - The principle already passes Re_τ 1975 (−2.7%), and so does Result 53 (−2.0%).
   - The falsifier lets one row out of three fail, so a pass needs only one of 509/989.
   - The scorecard's Couette rows at 170, 258 and 1033 are dropped without a reason.
   - "Above the equilibrium limit" has no margin against numerical error. "At any of them" reads two ways: fail if any one row is below, or fail only if all three are.
7. The entry exam is ill-posed (§6).
   - "a and σ_k" are fixed in one sentence, but the next says "(a, σ_k, A⁺, κ) fixed by the entry exam". These are two different sets.
   - "Log-layer k⁺" has no y⁺ range, although the DNS k⁺ is not constant in the log layer.
   - There is no fit metric, and no outcome is defined if no (a, σ_k) passes.
   - σ_k may barely move channel friction. If so, it is not identified there and is effectively free for Couette.
   - Implementation forks: κ = 0.41 here against 0.401 in R61, although A⁺ = 25.2 was fitted together with 0.401; whether D carries √min(τ̂,1) as in R61:23; whether τ̂ uses the total or the Reynolds stress; the k wall boundary condition.
8. Constants and choices: a and σ_k are new and calibrated; A⁺ was calibrated for a different model; κ is measured; the exponent p = 1 on τ̂ was picked after audition step 3 on channel DNS; the pipe's (r/R)^q is dropped. The p = 1 choice is not listed as a choice.
9. Measurement spread (§6): the units are wrong. The README gives 0.07-0.31 as a shift in drag-error percentage points, not points of U⁺, and gives no spread for Hoyas–Oberlack at 1975. The labels 507/986 differ from the files' 509.5/989.4.

REQUIRED FIXES
1. Derive the Couette core departure (sign and size) from the closure, or drop the claim that the mechanism exists.
2. State a predicted Couette friction value with an uncertainty that follows from A1-A5. Keep that uncertainty, the DNS spread and the grid error separate.
3. Put E2-E6 under the closures they depend on.
4. Name the link as ν_t = C_μ k²/ε. Address MDM 1996 and Wolfshtein/two-layer directly.
5. Correct E5, and add the wall and laminar limits (R5, R7).
6. Declare that R10 is not met and scope every claim to wall flows.
7. Rebuild the criterion:
   - justify which Couette rows are included;
   - state how the seen Re_τ 1975 row and the incumbent's pass there are handled;
   - set a margin for "above the equilibrium limit" and choose one reading of "any";
   - define the equilibrium-limit solve.
8. Make the entry exam unambiguous: which constants are free, what targets and range, the fit metric, κ, the form of D, which stress τ̂ uses, the boundary conditions, and what happens on failure.

WHAT IT MAY CLAIM: as written, nothing beyond correct algebra for E1-E6 under A1-A3. I replayed tools/verify_logs.py on validation/turbmom_d52_algebra.py and it returned OK.
WHAT IT MAY NOT CLAIM: that the Couette prediction is blind or derived; any direction of the drag change; novelty of the link; that the law is defined on free-shear or separated rows.
NOT CHECKED: no solver was run. Finding 1 is my own linearisation on paper. I did not read the principle's σ-transport equation (the scorecard models 'Principle' and Result 53 both run on the 'sigma' path), the D38/D42/D43 texts in full, the MDM or Menter papers themselves (I relied only on the prior-art report), or ledger #2b beyond its row.

Files: /tmp/claude-0/s/755704392552/scratchpad/wt_d52/reports/turbmom_derivations.md (lines 4868-4996), /tmp/claude-0/s/755704392552/scratchpad/wt_d52/validation/turbmom_d52_algebra.py, /tmp/claude-0/s/755704392552/scratchpad/wt_d52/reports/turbmom_results/R99.md, /tmp/claude-0/s/755704392552/scratchpad/wt_d52/validation/turbmom_scorecard_unified.log, /tmp/claude-0/s/755704392552/scratchpad/wt_d52/reports/turbmom_ops/lines/wildcard/sketches/i16_link.log

## Report 2 (DERIVATION, revision 1, commit 2ab088d, 2026-12-12)

JUDGE REPORT  mode=DERIVATION  item=D52 (revision 1)  commit=2ab088d
VERDICT: UNSOUND
The qualitative negative holds: the Couette core is autonomous, its fixed point is a saddle, and any departure there is inherited from the wall layer. The headline numbers do not hold. The σ_k "bounds" come from a linearisation applied where δ is of order 1, which makes them 4-7 times too tight. The Re_τ trend rests on a Re_τ 1975 production value that another committed file from the same authors contradicts by 40%.

FINDINGS (most serious first)
1. The bounds are not bounds (§4, §5; script lines 87-97). The exponent m = √(2μ) is valid only for δ ≪ 1, but the script applies it from δ_w = 1 down to δ_c = 0.26-0.48. I took the exact first integral by hand. With p = u²u_s, p dp/du = μ(u²−1), and the one-wall separatrix is u²u_s = −√(2μ/3)(u−1)√(u+2). Comparing the two integrands, the nonlinear one exceeds the linear one by the factor √3u²/√(u+2), which is ≥ 1 for u ≥ 1. So decay is always slower than linear, and the σ_k needed is always larger.
   - In closed form the factor on σ_k is 6.96 at δ_c 0.48 and 4.97 at δ_c 0.26.
   - One wall becomes ≈0.39-0.58 (Re_τ 500) and ≈0.07-0.09 (Re_τ 1975).
   - Both walls (the turning-point integral, done by trapezoid quadrature, about ±3%) become ≈0.72-1.07 (500) and ≈0.21-0.27 (1975).
   - Against ledger #1, the margins shrink from "5-16" to about 1.3-3.9, and from "6-31" to about 1.1-5.7. At 1975 the margin over the mid-gap value of 0.3 nearly vanishes.
   - §4 itself says the exponents are "an estimate of the decay rate", but §5 still calls the numbers bounds.
2. The Re_τ 1975 P/ε is not established (§5).
   - In the Hoyas files, uu production (all of the k production) falls 18-40% below −uv·dU/dy from the committed Cou2000.16pi.avg.txt at y/h 0.5-1.0, while it matches within 1% at y/h ≤ 0.1. At the centre the values are 1.420e-3 against 2×1.1777e-3. (I read both files with awk.)
   - The Lee & Moser budget at Re_τ 500 matches its mean profile exactly at the centre (3.392e-3).
   - Using the mean-profile production with the budget ε gives a centre P/ε of 0.757, not 0.456. On that reading, non-equilibrium does not deepen with Re_τ.
   - The Hoyas budget files also fail to close. The trace of the pressure-strain is about 0.48 of Σε in the core; the k residual is about 50% of ε at y/h 0.6-1.0. The uu file gives y⁺ = 2013 at the centre, against 1976 in the vv/ww files.
   - None of this is disclosed.
3. The trend is confounded (§5, header). Re_τ 500 comes from Lee & Moser 100π and Re_τ 1975 from Hoyas & Oberlack. Ledger #1 says explicitly "Re vs source not separated"; the entry omits this. The Lee & Moser 20π box gives a centre P/ε of 0.600 (last row of the 020PI file), against 0.631.
   - "The gap widens with Re_τ" depends on range endpoints. At the low end the ratio goes from 5.3 to 5.9 even with the linear numbers, and ledger σ_eff itself falls with Re_τ.
4. Generality (§6):
   - "Decays as a power of y_w/y whose exponent is set by the diffusion constant" holds only in the linear regime.
   - Condition 3 gives the other closures only the same linearisation, so only the linear statements carry over to them.
   - The list omits the restoring-sign condition, d(ε−P)/dk > 0 at the fixed point.
   - Monotonic decrease of δ_c with ln(Re_τ/y_w⁺) in the nonlinear problem is asserted, not shown.
5. The scorecard is misattributed (§5). Lines 55-58 are correct, but the "two k-ω columns" are Result 56 (path 'sigma', closure 'region', log line 7) and k-ω 2006. Only one of them is k-ω.
6. Minor:
   - The ww header is at line 84, not 85.
   - The header's "m ≈ 1.4-2.9 for ledger #1's σ_eff" omits the ledger's 0.3, which gives m = 0.94.
   - The bound is really on aσ_k. It is taken at a = 0.25; E2's a = 0.298 scales it by 0.84. This is not stated.
   - δ_w ≤ 1 at y_w⁺ 30-50 is an assumption, not a result of the closure, and in the nonlinear regime the bound is sensitive to it.

REPORT-1 FIXES
- Met: fix 1 (mechanism withdrawn, negative shown); fix 3 (table); fix 4 (C_μ k²/ε, MDM, Wolfshtein); fix 5 (E5 corrected, script part 8; wall limit stated; laminar declared not addressed); fix 6 (R10, scope); finding 9 corrections.
- Moot: fixes 2, 7 and 8, with the prediction withdrawn.

VERIFIED
- verify_logs returned OK at 2ab088d.
- I re-derived the reduction d/ds(u²u_s) = μ(1−u⁻²), μ = σ_k a/κ², by hand. u = 1 is the only fixed point, m = √(2aσ_k)/κ, and δ_c ≤ 2δ_w(y_w/h)^m holds in the linear case.
- Lee & Moser header line 73 and row 202 are as cited (0.631).
- The Hoyas lines 388 and 402 are as cited, and the ratio is 0.456 as computed.
- Ledger #1's ranges (1.4-2.8; 0.65-1.2; 0.3-0.8) are quoted correctly.
- Scorecard lines 55-58 give the numbers as quoted.

REQUIRED FIXES
1. Replace the linearised σ_k numbers with values from the nonlinear first integral (or the full BVP), checked in the script, or stop calling them bounds. Restate the factors against ledger #1.
2. Resolve or declare the conflict between the Hoyas budget and mean-profile production, and the budget's non-closure. Carry the P/ε range (0.456-0.757) through the 1975 bound.
3. Drop "deepens with Re_τ" and "gap widens", or qualify both as two-source comparisons not separated from Re.
4. Restrict §6 to linear statements, or prove them nonlinearly; add the sign condition.
5. Correct the k-ω attribution, the ww line number, the header's m range, and the dependence on a and δ_w.

WHAT IT MAY CLAIM: within A1-A4, the Couette core equation is autonomous in ln y with a single saddle at P = ε. It has no departure mechanism of its own, and any departure is inherited from the wall layer. At Re_τ 500 a gradient-diffusion σ_k ≲ 1 is needed, against ledger values ≥ 1.4 (pending fix 1).
WHAT IT MAY NOT CLAIM: the stated bounds or factors; a widening gap or deepening non-equilibrium with Re_τ; power-law decay for departures of order 1; anything outside wall flows.
NOT CHECKED: no solver was run. The both-wall nonlinear numbers are my hand quadrature. I did not determine which Hoyas file is correct. I did not open the papers.

Files:
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/reports/turbmom_derivations.md (4868-5055)
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/validation/turbmom_d52_algebra.py
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/data/couette_budget_hoyas2024/
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/data/couette_dns/Cou2000.16pi.avg.txt
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/data/couette_dns_lee_moser2018/
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/validation/turbmom_scorecard_unified.log
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/reports/turbmom_ops/discriminator/assumptions.md (line 10)

## Report 3 (DERIVATION, revision 2, commit f6ca5c0, 2026-12-12)

JUDGE REPORT  mode=DERIVATION  item=D52 (revision 2)  commit=f6ca5c0
VERDICT: SOUND WITH LIMITS
The §4.3 lemma is correct, and it excludes the measured core P/ε shape for the closure as a whole (A1-A4), for every σ_k, a and δ_w. But the data do not single out gradient diffusion as the assumption that broke. Read directly, the measured k already has the shape the lemma allows. The link A3 is what the data contradict.

FINDINGS (most serious first)
1. The departure in §5.2 is not a measured departure of k, and the broken assumption is misattributed (derivations.md §5.2 last three sentences, §6 hypothesis, §10).
   - δ = (P/ε)^(−1/2) − 1 uses E3, so it assumes the link A3 holds on the DNS.
   - Read directly from the committed fluctuation files, u = ak/τ_w is already in the allowed shape: it falls monotonically toward the centre, so u ≥ u_c, which is the lemma's shape for any a.
     - LM 100π (vel_fluc col 9): k⁺ goes 5.14 → 4.35 from y/h 0.2 to 0.994.
     - HO mean file (k⁺ = ½Σu′²): 5.48 → 4.42.
   - The closure's τ/k = a/u is then largest at the centre, as measured: τ/k goes 0.190 → 0.229 (LM) and 0.182 → 0.228 (HO).
   - What fails is the link, by about 50%. τ/k / √(P/ε) goes 0.191 → 0.288 (LM 100π) and 0.172 → 0.262 (HO, mean-file P).
   - A1 also drifts. εκy⁺ goes 0.97 → 1.10 (LM) and 0.94 → 1.26 (HO) between y/h 0.2 and the centre.
   - This is the MDM pattern that §1 itself cites. "A gradient-diffusion closure of this class cannot generate a departure there" is true only of the conjunction. The §6/§10 pointer toward non-gradient transport is not supported by these data.
   - Script: /tmp/claude-0/s/755704392552/scratchpad/j3.py and j4.py, run with -I on the committed files.
2. §6 is missing a condition. "Hence P/ε largest at the centre" needs P/ε to be a decreasing function of u, which conditions 1-4 do not give. Also, two-equation k-ε with transported ε is not named among the exclusions, although §1 identifies the closure with the C_μ k²/ε form.
3. The headline overstates its data base.
   - "Every committed Couette DNS": only the LM 500 and HO 2000 budgets carry ε. The Pirozzoli files (coue*.dat) and Cou1000 do not.
   - "P/ε about 1 at y/h 0.2-0.5" is false for the HO budget-P reading at 0.5 (0.845).
   - The two HO readings share one ε, from a possibly different sample (audit H1). The mean-file reading combines two samples. That makes them two readings of one dataset, not independent sources.
4. Residual wording: log line 23 and script line 122 still say "the bound is on a sigma_k".

VERIFIED
- verify_logs returned OK at f6ca5c0.
- §4.3 holds, re-derived by hand:
  - p dp/du = μ(u² − 1) gives p²/2 − μF = const.
  - With p = 0 at u_c > 1, F(1) = −2/3 < F(u_c) forbids crossing u = 1, and F′ > 0 then gives u ≥ u_c.
  - u is strictly monotone: dp/ds > 0 for u > 1, so p cannot vanish twice.
  - P/ε = u⁻² follows from E3 with τ = τ_w.
  - The restoring sign H′(1) > 0 is required, and it is stated.
  - The symmetry assumption is harmless. Without it the trajectory crosses the centre with p ≠ 0, u is monotone from wall to wall, and the data shape is still excluded.
- Data reading: every number in the §5.1/§5.2 tables matches the log and my recomputation.
  - Centre rows: uu 388, vv 402, ww 401; mean file 401; headers 71/85/84.
  - Ratios: 0.456 and 0.757 (HO); 0.631 and 0.600 (LM).
  - The y/h 0.2-0.3 rows are at y⁺ ≥ 100, where D ≈ 0.98 and A2 applies.
  - The contrast is far outside the LM sampling spread: the stdev files give about 1% on P and ε.
  - Mixing Re_τ 500 and 509 in y⁺ placement is negligible.
- Report-2 fixes:
  - Fix 1 met: values labelled non-bounds, shooting check reproduces δ_w = 1.0000.
  - Fix 2 met: conflict declared, both readings carried.
  - Fix 3 met: no Re trend claimed.
  - Fix 4 met except finding 2 above.
  - Fix 5 met: Result 56 is path 'sigma', closure 'region' (log line 2), with −12.3 to −7.6%; ww line 84; a scaling 0.84; δ_w stated as an assumption.

REQUIRED FIXES (text only, before the ledger entry)
1. Rename the §5.2 δ as the P/ε-implied departure. State that the measured k obeys the lemma's shape and the link A3 drifts by about 50% (A1 by 10-26%). Name the conjunction A1-A4 as what is refuted, and do not name A4 alone. Remove or requalify "cannot generate a departure there" and the §10 question.
2. Add to §6 that P/ε must be decreasing in u, and add transported-ε closures to the exclusions.
3. Narrow "every committed Couette DNS" to the committed budgets (LM 500 in two boxes, HO 2000), and fix "about 1 at 0.5".
4. Remove "bound" from the script output.

WHAT IT MAY CLAIM: within A1-A4 with L_a = κy to the centre, the core equation is autonomous with a saddle at P = ε. Any centre with P < ε forces the closure's P/ε to be largest at the centre, for every σ_k > 0, a > 0 and wall state. The committed LM 500 and HO 2000 budgets show the opposite, in each box and on both HO production readings, so the closure as a whole is refuted on those data.

WHAT IT MAY NOT CLAIM: that gradient diffusion (A4) is the assumption that broke; that a k departure is generated in the outer half; any σ_k bound; any Re_τ trend; anything about closures outside §6's conditions (including transported ε) or outside wall flows.

NOT CHECKED: no solver was run. I did not check the Pirozzoli or Cou1000 k profiles, or whether k-ω or the principle reproduce the measured P/ε shape. I did not open the papers.

Files:
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/reports/turbmom_derivations.md (4868-5070)
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/validation/turbmom_d52_algebra.py
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/data/couette_dns_lee_moser2018/
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/data/couette_budget_hoyas2024/
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/data/couette_dns/Cou2000.16pi.avg.txt
- /tmp/claude-0/s/755704392552/scratchpad/wt_d52/reports/turbmom_ops/hoyas2000_budget_audit.md
