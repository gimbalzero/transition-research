JUDGE REPORT  mode=DERIVATION  item=D85 rev1  commit=ab54a330

VERDICT, Part A (field form PT): SOUND WITH LIMITS. The reduction claim now has the right scope and is backed by computed checks. P3r is falsifiable. It is blind to PT's output but not to the step's data, and it tests T85.2 + A85.8 rather than the law. Its fail outcome is not defined when the two grids straddle 6.0, and it does not say which reading must be run.
VERDICT, Part B (paper negative): SOUND WITH LIMITS. As restated (under A80, A85.B1 and A85.B3; undecided under A85.B2's whole range; wall jet open), Part B follows from the log.

PREVIOUS FINDINGS
1 (l beyond edges): answered. Item 7a plus A9 give zero difference and l = 0 beyond the edge on 5 profiles plus the similarity form. A 2-D residue remains (new finding N3).
2 (separated-row fork): answered. The fork is declared at §11.4.
3 (L8 overstated): answered. §4's sentence still stands, but §11's supersede clause covers it.
4 (bands): answered. P2r is one 2.5% band with a budget, and the unfalsifiable §7 rows are removed.
5 (predictions cannot test the law): partly answered. P3r has the same structure as old P3. If it holds, PT fails a row. If it fails, what is refuted is T85.2/A85.8 (§11.4), and PT may even pass the band. That makes it an assumption test of A85.8, not a law test. "It tests the law" (§11.4) is overstated.
6 (A-1): answered. It is now ledger #119 (assumptions.md:248), with no R10/R11 claim.
7 (unchecked steps): mostly answered. A1c and A3d are symbolic and correct (I re-derived A3d: ∫−1/(Y−s) gives (Y−d)/Y). A4m matches sigma.balance_stress, and by reading I confirmed it equals march.geometry's inline tb. A7 now runs on the drivers' pipe grids. The draft registry exists. A5m is a tautology: `owner = np.where(valid, 0, np.where(..., 0, -1))` is 0 on both branches, and "(sigma.march: all)" is a printed string, not a computed comparison (validation/turbmom_d85_tensor_form.py:225-228).
8, 9 (Part B scope): answered. Every B6r and B7 number in §11.6 matches the log. Wall jet open.

NEW FINDINGS (most serious first)
N1. P3r is not blind to the target row. The step is a bar row, x_r = 6.26±0.10 (band 6.0-6.6) has been in data/backstep_driver1985/README.md since 2026-12-11, and the sign was reversed after T85.2 read the step's own LDV profiles, which already contain the reattaching flow. The "first two thirds of the bubble" split also uses the measured x_r. All of this is declared (§11.7), so it is a recorded limitation, not a failure. P3r is blind only to PT's output: no PT/Principle/textbook 2-D run exists (validation/turbmom_ladder.log:210-213).
N2. The P3r falsifier is incomplete.
 (a) Grids: it is sign only, with the threshold at the band edge 6.0. Nothing defines the verdict when the two grids differ by more than 2% or straddle 6.0. On this row, SA moves 1.34% and k-ω 6.58% between grids (validation/turbmom_scorecard_sep.log:15,27).
 (b) Readings: "PT under either reading" does not say whether both readings must be run, or what follows if they disagree.
 (c) Wall partition: the wall partition behind T85.2 is unstated. T85.2 takes d from the floor. If the upstream wall and lip form a separate valid wall, item 4 gives it ownership, with d of about x near the shear layer (the D42 vertex reading). By my reasoning (not run) the sign is unchanged and the ratios get smaller.
N3. Item 7a is defined along the chord. In 2-D, beyond the layer, n_x is set by the free-stream strain, or is undefined where ∇U is about 0, so the chord need not cross Γ_e. "l = 0 beyond an edge" therefore has no field definition off the marched and similarity rows, and that is where P3r would run.
N4. "Whether the reference models fall below 6.0 is not committed (not checked)" (§11.4) is wrong. Committed: SA 6.110/6.193 (in band), k-ω 6.698/6.284. Both are ≥ 6.0, so P3r does separate PT from them. No committed textbook mixing-length run exists. Under reading B, PT's shear-layer length is plain κd, so P3r cannot separate PT from the textbook mixing length.
N5. T85.2 samples only the −uv peak, so "same sign under both readings" holds only there. Near the floor after reattachment, the measured l is 2-4 times κy (validation/turbmom_d42_step_ownership.log:50-55), and PT's reversed-flow l goes to 0. These are opposing effects that A85.8 assumes away. #120 lists them as expected failures. T85.2's reading A uses U ≥ 0.99Ue, not item 9's 1% of max|U−U_s|. This is minor.
N6. A9 computes l_PT and l_code with the same SG.length, and code_layer is a transcription of march.geometry, not a call to it. What A9 shows is equality of edges and b±, not of the length formula. I checked by reading that the transcription matches sigma.py:748-770.
N7. Ledger #117 (assumptions.md:246) still says "the D85 B6 kill does not use it". §11.6 now rests Part B on A85.B3 (B6r ratio 1.025).
N8. B7's R3 argument excludes only maps from width to Y. It does not exclude c depending on a dimensionless state (velocity ratio, flow type). Claim B is correctly scoped to the conventions it examined.

§0: substantively byte-identical. The 601e703 vs 0a5650e diff is one trailing blank line, and 0a5650e→ab54a330 is identical. The only line removed in the derivations file is the D85 header.

WHAT IT MAY CLAIM: PT with item 7a reproduces today's inputs on the parallel rows and, as a witness, on one profile per marched and similarity type. Today's edge needs a split that rules out R10/R11. On the step's measured profiles, both readings overstate the peak shear-layer length over x/H 1-4. P3r is a conditional sign prediction of A85.8. Part B is negative under A80, A85.B1 and A85.B3.

WHAT IT MAY NOT CLAIM: P3r as blind to the step data, as a law test, or as a 2-D-defined rule. It may not claim discrimination from a mixing-length baseline. It may not claim exact reduction on all driver states. It may not claim a Part B negative under A85.B2 or for the wall jet.

NOT CHECKED: the 0.5% solver-to-solver figure behind P2r (solver audit not opened); the principle-c1 calibration rows; the hill, hump and airfoil (no sign is claimed for them).

RAN: tools/verify_logs.py --jobs 2 on validation/turbmom_d85_tensor_form.py at ab54a33 (OK). I also ran git diff and log on §0, the derivations file, the claims file and the ledger; an extraction of the §0 hashes; and read-only listings of the claims and the registry. Worktree: /tmp/claude-0/s/755704392552/scratchpad/j85r1 (registered by git worktree add, as the caller suggested). Nothing else was modified.
