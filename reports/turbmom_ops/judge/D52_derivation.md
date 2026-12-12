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
