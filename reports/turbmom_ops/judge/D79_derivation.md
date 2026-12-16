JUDGE REPORT  mode=DERIVATION  item=D79  commit=80a177e
VERDICT: SOUND WITH LIMITS
The model algebra is exact and reproduces, and K2 may be run as frozen once the method forks below are closed. But "fitted 0" is not yet earned (σ* and the source inputs are mislabelled), K1 was decided before the freeze, and the K2 band is a chosen tolerance rather than a measured spread.

FINDINGS (most serious first)
 1. σ* = 0.5 is labelled "chosen". The registry draft gives only "Wilcox 1988 value kept". The project precedent in constants/baseline_textbook.json is that a literature constant from a fitted model (κ 0.41, A⁺ 26) is registered as fitted. From memory and unverified: Wilcox set σ = σ* = ½ by computational tests against boundary-layer data. Unless a committed source shows otherwise, this is a fitted constant in disguise, and the fitted count is 1, not 0.
 2. The theory inputs are partly reference-flow numbers.
    - The EDQNM run starts from the Rogers & Moin St 0 state.
    - The window St 8-14 is the DNS scoring window of fp31.
    - The state is a transient: in fp29_run_N48_kp6.log Sq²/ε rises from 8.42 to 9.88. So a₁ and Sk/ε are continuous values picked along a trajectory, not conventions. goal.md defines "chosen" as "a convention".
    - The 4.73 and 29.8 initial-state numbers are run-specific DNS values, not "universal measured inputs" as goal.md defines measured. Putting them under "measured" hides this.
    - The registry also leaves out choices upstream of these numbers: K_o 1.72 (sets λ), the k⁴exp spectrum shape, kp 6, N 48, the window bounds and the averaging rule. "Chosen 5" is an undercount.
 3. The source fails its own checks. fp31_edqnm_score_N48_kp6.log ends "VERDICT: FAIL as frozen (self-check 3)". fp30 shows lattice transfer up to 36% from the EDQNM kernel, and "convergence runs not available". So the numbers are not shown to be outputs of the closure they are attributed to, and their numerical error is unknown. That breaks the hard rule (two resolutions within 2%), and the error is missing from P79's uncertainty. They are admissible only as labelled screen inputs. No wording may credit EDQNM theory for any K2 outcome.
 4. K1 was decided before the freeze and is near-vacuous. By hand:
    - α = ε/(nP), β* = a₁²ε/P, and β/β* − α = (1/n)(1 − ε/P). Admissibility is therefore just P/ε > 1, and P/ε 1.32-1.55 was seen (scout table at 4247ccf, five minutes before f9f8110).
    - The R7 test is vacuous: m(m−1) = 6n gives m + 2 ≥ 4 for any n > 0.
    - The script commit (168 lines) lands 64 s after the freeze, so git cannot show the order of evaluation.
    "NOT KILLED AT K1" carries no evidence. The 29% σ spread does not decide K2 on paper, because B depends on all the constants jointly. I did not integrate.
 5. The decay exponent was selected to match a fitted value. Saffman was made primary knowing it equals Wilcox's 6/5, which is the goal.md pattern "picked because it lands on a fitted value". Two things weaken it further:
    - The theory source's own spectrum is k⁴ (EDQNM_SHEAR_FREEZE.md), which is not Saffman.
    - n = 1 (Speziale & Bernard, Baumert) is excluded only because it arrived after the freeze.
    Loitsyansky in the kill rule is a partial guard only.
 6. The K2 band is not grounded in committed data.
    - The tolerance ±0.3 is chosen (scout, then the coordinator).
    - The "±0.1 measured spread" rests on (0.384, 4.17), which D78 §12.2 calls "illustrative" with no attribution. data/bl_zpg_oilfilm_nagib2007 gives C = 4.127 of a C_f relation, not the log-law B.
    - Lee & Moser's B is fitted over y⁺ ≥ 350, but K2 averages over 50-300.
    - The prediction is a band, not a number with an uncertainty derived from the assumptions. Its uncertainty, the range over the eight sets, is not stated before the test.
 7. The K2 method leaves forks open:
    - The grid type and N are not given.
    - The averaging over 50-300 is unspecified (in y⁺, in ln y⁺, or by node), and the printed max − min has no threshold.
    - The y_a and N used for the verdict value are not given.
    - The numerical error is undefined: one-at-a-time changes or all eight combinations.
    - What follows a "void" result is not stated.
 8. Choosing κ is not a fit on B: B is not computed anywhere committed, and κ and B_req were fixed at f9f8110 with "no other κ" for the verdict. But B depends on κ through σ, and the measured pairs span κ 0.37-0.42 with B co-varying. A pass would hold for the Lee & Moser pair only. No reference constant set is put through K2, so its power to discriminate is unknown.
 9. Prior art:
    - Rubinstein 2011 is quoted honestly.
    - Baumert's parameter-free k-ω-like closure is recorded but not read, so the nearest rival has not been engaged.
    - §1 calls RNG's κ-set β "fitted", while D79's κ-set σ is called an "exact map". The labels are asymmetric.
 10. Checked and correct:
    - E1-E6 by hand: the fixed point, a₁, Sk/ε, n = 2m/(m+2), κ² = (β/β* − α)√β*/σ, ω = 6ν/(βy²) and m(m−1) = 6n.
    - `verify_logs` on validation/turbmom_d79_canonical_constants.py: OK.
    - §0 is unchanged from f9f8110 to 80a177e. The only later addition is the labelled n = 1 reading.
    - R1-R11 is honest on R3 and R9 (free-stream ω), L5 and L9.

REQUIRED FIXES
 1. Reclassify σ* as fitted, or commit a source showing that Wilcox did not set it from data.
 2. Do not count the DNS initial state as "measured". Register a₁ and Sk/ε as theory outputs at a chosen window from a DNS-initialised run. Add K_o, the spectrum shape, kp, N and the window bounds to the registry.
 3. State that K1 was determined by values seen before §0.
 4. Close the forks in finding 7 in a dated amendment before any B is computed.
 5. Re-source the measured spread of B or drop the "±0.1" claim, and label ±0.3 as chosen.
 6. Report B at n = 1 at K2 as a labelled reading.

K2 MAY RUN after fix 4. A K2 pass does not by itself make D79 a zero-fitted tier-0a candidate. It may go to ladder step 2 only with these counts: fitted 1 (σ*) unless fix 1 shows otherwise; measured 1 universal (κ) plus 2 reference-flow numbers listed separately; chosen at least 10 plus the skeleton.

WHAT THE RESULT MAY CLAIM: the exact canonical-state algebra of the k-ω 1988 skeleton. If K2 passes: within a chosen ±0.3 tolerance, at κ 0.384, for these screen-grade inputs.
WHAT IT MAY NOT CLAIM: constants "derived" or "from theory"; zero fitted while σ* stands as it is; robustness across measured κ; that K1 is evidence; that the decay exponent is fixed; that EDQNM theory predicts B.
NOT CHECKED: the K2 integration (not run, and I am not permitted to write code); the Lee & Moser and Nagib values (not in committed data); Wilcox's provenance for σ*; claims/D79.json beyond its first entries; whether any B computation existed outside git.
