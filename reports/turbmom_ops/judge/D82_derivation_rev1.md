JUDGE REPORT  mode=DERIVATION  item=D82  commit=1337227 (freeze a296235, values c9a0994; checkout /tmp/claude-0/s/755704392552/scratchpad/hc)
VERDICT: UNSOUND
Reason: the algebra is right, but the "measured" labels on β*, α and σ go further than goal.md allows. The window that sets the numbers is a free choice wider than the band. P82 is not blind, and with numbers already committed in the repo it can hardly fail.

FINDINGS (most serious first)
 1. **The "measured" labels for β*, α and σ.** goal.md:13 says "No number in the rule may be set by matching data, even once and on one reference flow". goal.md:31 defines measured as "a universal input taken from experiment, such as κ". The 22:35 ruling (goal.md:35) makes a number *read* from a DNS table measured. It says nothing about a model coefficient set so that the model's own state reproduces that number. Setting β*, α and σ from the homogeneous-shear a₁ and Sk/ε is a calibration on one reference flow, and the two values have only as many conditions as unknowns. The entry itself denies that a₁ and Sk/ε are universal: A82.2 says the window is chosen and the flow is not stationary, and A82.3 says they depend on Re. The repo's judged precedent classed the same kind of input as "reference-flow", not measured, and called taking a₁ or Sk/ε from DNS "fitting on a reference flow" (derivations.md:11644, 11866-11869; judge/D79_derivation_rev1.md:11,52). D82 §1 says the ruling "supersedes" this. The ruling's text does not support that. Under the written rules the honest labels are reference-flow/chosen or fitted, unless the owner rules otherwise.
 2. **The window is a free parameter, and the band leaves it out.** I recomputed √β* with the §0 rule from the committed tables (python -I, read only). St 4-12 gives 0.272, St 6-12 gives 0.259, St 8-12 gives 0.2498, St 10-12 gives 0.244 and St 12 alone gives 0.238. Within the window, C128U alone drifts from 0.257 to 0.241, and C128W settles near 0.21 to 0.23 at St 14-28. That drift is two to five times the frozen u = 0.0068, so the band does not follow from A82.2. The author had seen the rows for St 0-16 of hom23uU before choosing the window (§0 SEEN). By goal.md:22 ("a condition picked afterwards…") the window is chosen and value-informed. It is declared as seen, but its effect is not carried into the uncertainty.
 3. **P82 is not blind, and its outcome is close to fixed by committed numbers.** The SEEN list omits these:
    - validation/turbmom_d5_width_length.log:3 gives channel Re_τ 2004 a₁ = 0.239 at y/h 0.1 (y⁺ about 200, inside the target range).
    - Line 6 of the same log gives Re_τ 4179 a₁ = 0.223 at y/h 0.1, inside the m-reading range.
    - derivations.md:185 and R08.md:6 give channel −uv/k as 0.22-0.26.

    From these, m is about 0.016 and the target is about 0.24. The fail threshold u + m is then about 0.023 around 0.250, so the test fails only if the target is below about 0.227 or above about 0.273. "Semi-blind" understates this. I did not open the target files.
 4. **m is not a measurement spread.** §0 defines m as |Re2000 − Re4200|. That is a Reynolds-number trend, not the scatter of repeated measurements. It roughly triples the tolerance, and the prediction uncertainty, the spread and the trend end up merged into one threshold.
 5. **Inconsistent labels.** α = 1/(nP/ε) and σ ∝ 1/n depend on the chosen invariant exactly as β does. Yet α and σ are registered "measured" and β "chosen" (drafts/d82_host_constants.json, the α, σ and β entries).
 6. **"Exact" hides assumptions.** n = 6/5 also needs ε ∝ u³/L, and the skeleton's free decay has to equal the decay class of real turbulence (§5). Neither assumption is in the A82 table. The inverse map for α and σ needs the fixed-point identification A82.2. Only β* = a₁/(Sk/ε) is an instantaneous Boussinesq identity.
 7. **The HOM24 data source is unsettled.** Its Mach number and its compressible ε definition are not checked (§8), and it is low Re_λ (about 20-50 per its file). It changes the primary by 0.002.

Verified:
- `verify_logs.py --jobs 1 validation/turbmom_d82_host_constants.py` gives OK.
- I re-derived M1 by hand and it is correct: a₁ = S/ω = √(β/α), Sk/ε = a₁/β*, log layer S/ω = √β*, σ = √β*(β/β* − α)/κ², and the wall coefficient 6.
- The RM ε column is consistent with dk/dt = P − ε at St 8 (18.9 against 19.2).
- The freeze commit contains no values (grep). The values came 3 minutes later. The order of the commits is correct.

What the entry may claim: the exact inverse algebra E82.1-E82.5. Baumert's set is equivalent to P/ε = 2, a₁ = 0.45 and n = 1, and committed uniform-shear DNS do not support those values. σ* cannot be fixed by states H, D or L.

What it may not claim: that β*, α or σ are measured or non-fitted under goal.md, that P82 is blind, or that a pass of P82 would be evidence for A82.5.

REQUIRED FIXES
 1. Relabel β*, α and σ: reference-flow/chosen or fitted, or get a written owner ruling that covers model coefficients set from transient DNS statistics.
 2. Put the window dependence (the St drift) into u, or re-freeze a window rule that is not informed by the values, and state the window range that was seen.
 3. Add the D5 log lines 3 and 6, R08:6 and derivations.md:185 to SEEN, and state that P82 is not blind.
 4. Redefine m as a true measurement spread, keep the Re trend as a separate term, and restate a fail condition that can actually be triggered given the committed values.
 5. Make the labels of α, σ and β consistent with respect to n.
 6. Add ε ∝ u³/L and the identification of model decay with real decay to the assumption table.

NOT CHECKED: the P82 target files (deliberately not opened); Sarkar 1995's Mach number; claims/index.md beyond the D82 row.
