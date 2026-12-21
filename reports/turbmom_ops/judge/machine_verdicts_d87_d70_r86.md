# Judge AUDIT: machine-dependent verdicts (D87.E4, D70 C1, R86)

JUDGE REPORT  mode=AUDIT (narrow)  item=D87.E4, D70 C1, R86  commit=a6f90d3

VERDICT: D87.E4 NOT UPHELD as stated (the substance holds within a stated range). D70 C1: UPHELD WITH LIMITS, only as a result for the AVX-512 machine class. R86: CANNOT JUDGE whether it reproduces; its decisive FAIL is the same in the one AVX2 runner log.

One-sentence reason: E87.4 is false in IEEE double arithmetic below |dU/dy| ≈ 2.98e-154, and the AVX-512 run passes only because of which samples were drawn. D70's frozen C1 has been shown to pass on one machine class only. R86's log has never been replayed at the current code on any machine.

FINDINGS
1. **D87.E4 is wrong in arithmetic, not just machine-dependent.** Sources: reports/turbmom_derivations.md:15830, claims/D87.json (D87.E4, "equals 0, tol 0"), validation/turbmom_d87_field_operator.py:102-111.
   - With scalar IEEE math in Python, b = 2.8248311357003794e-154 gives sqrt(2·2(b/2)²) ≠ b. The same happens for about 96% of b drawn log-uniformly in [1e-160, 2.9e-154], and for none in [3e-154, 1e150].
   - The two classes differ only in which b is drawn: `10.0**uniform` rounds differently. I regenerated the 5e5 draws under both classes. Each has exactly one sample whose (b/2)² is subnormal. The AVX-512 sample happens to pass.
   - verify_logs gives OK natively and the runner's DIFF under emulation; I ran both.
   - Correct bound: the identity is bit-exact for 2·sqrt(DBL_MIN) ≈ 2.98e-154 ≤ |dU/dy| ≤ sqrt(DBL_MAX) ≈ 1.34e154. Below that range g drifts from 1: g = 0.9 at 4e-162, and g = 0 below about 1e-163 because S:S underflows to 0.
   - Effect on substance: the root statement at line 15867 ("every node with dU/dy ≠ 0 is a root") holds with g ≥ g* = 2/3 down to about 4e-162. Below that it is false. That range is far from physical gradient scales. The D87 conclusion does not change, but line 15867, table row 15846 and the claim wording need this lower bound.
   - Action: reword the claim and its test, and regenerate the log natively. A class log would record a false "exact" claim as a machine variant, so it may not be committed.
2. **D70 C1 0.01 was a frozen criterion.** It appears in §9.7 at freeze 6a7b3ff8 (derivations line 8427), and §9.9 item 4 says a C1 failure stops the run and needs a re-freeze. The script applies it as |a−b| ≤ 0.01 against hard-coded AVX-512 R115 values (turbmom_d70_t2p.py:203-219). Under emulation I reproduced the runner exactly: m18n x1500 moves from 2.13 to 2.08, then C1 FAIL, and 6 lines instead of 86.
   - The reference rows are themselves values from one machine class. So C1 tests whether the arithmetic is the same, not whether the construction is correct.
   - The T2′ cell classes are never computed on AVX2. Their margins in the log are at least 0.37 points (Principle R1 b1n: E −5.10 against N threshold −5.47), against 0.05 of machine motion seen at a different cell. That suggests the classes would hold, but nothing shows it.
   - Changing the frozen control after the outcome is known would be post-hoc. That is allowed only as a disclosed, versioned re-freeze.
   - Honest action: add a disclosed limit to D70 §10: "T2′ is a single-class (AVX-512) result; on AVX2 the frozen C1 fails by 0.04 beyond 0.01 and T2′ does not run as frozen".
   - A class log saying "T2′ not run" is not a P0 case (nightly_drift.md: P0 is for "no verdict change"). It may be committed only if it is labelled as a failed control and the D70 limit is committed with it.
3. **R86's runner DIFF cannot yet be attributed to the machine.** The log was last committed at 7effc88 (2026-12-10). verification.md:52 says it was "not re-run after that edit", and row 118 lists it as "Not replayed". Since then sigma.py has +347 lines and scorecard.py +495. The runner ran at 301528c, whose script and src match a6f90d3.
   - The runner flips: principle sink 2.5e-6 N→Y and 2.75e-6 Y→N. Single runs move by up to 3 points (start B at 2.5e-6: +0.27 → −2.70; opt at 1.5e-6 dx0.005: −9.79 → −7.83). That is as large as the 2% and 5% thresholds.
   - No opt pass flag flips in the runner log. The "opt rows" wording in the prompt and in nightly_drift.md:314 is not supported.
   - Decisive criteria on the runner numbers: (1) principle 2 / opt 1, FAIL. (2) Sink 2.75e-6 differs by 2.96 points, FAIL. (3) Every C_f rises with K, met. So the decisive FAIL is the same.
   - The flips undercut R86's per-target statements: "Principle-only misses: sink K 2.5e-6 … start-dependent at 2.8%", the pass column, and "2.8 points". The grep finds no later result relying on which sink targets pass. The findings bullet uses the counts and the β39 numbers, which do not move.
   - Before R86 can be called reproducible: a native replay at a6f90d3 that matches the log; an emulated replay that matches the runner byte for byte; and R86 text saying the sink-flow pass membership depends on the machine. Until then, no class log.

WHAT THE RESULTS MAY CLAIM: D87.E4 within the stated range; D70 T2′ verdicts on AVX-512; R86 decisive FAIL and counts, with the caveat above.
WHAT THEY MAY NOT CLAIM: E4 "bit for bit" without a range; that D70 is independent of the machine; which sink targets R86 passes; that R86 reproduces at the current code.
NOT CHECKED: native replay of D70 at a6f90d3 (stopped by timeout after 10 min, no output); R86 on either class (67 min); R115's own script on AVX2.

Files: /tmp/claude-0/s/755704392552/scratchpad/judge_drift/runner_pool1_nightly.log, /home/user/transition-research/validation/turbmom_d87_field_operator.py, /home/user/transition-research/validation/turbmom_d70_t2p.py, /home/user/transition-research/reports/turbmom_results/R86.md
