# Judge report, DERIVATION, D55 revision 1 §12 (N1) (1ecc797f, branch claude/principle-jets-derivation), 2026-12-15, stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D55 rev 1 §12 (N1) and the handling of report 1  commit=1ecc797f
VERDICT: UNSOUND
N1 cannot be frozen as written, for three reasons. Its "exact" similarity form X3 is a linearisation that two implementers would read differently. Its marched-row implementation is left open. Its prediction covers only the jets, which k-ω already passes, and leaves out the discriminating rows the term touches. The F1 check and the default bit-identity are sound.

FINDINGS (most serious first)
1. X3 is not exact, and the rule forks (derivations §12 X3; sigma.py `_shoot_f`, `w = w + ns`, "stress S w includes the term"). I worked through the plane-jet and round-jet momentum integrals myself. With n present, the closure stress is |τ̂| = S(w + ξn̂), not S·w. So n = a_n|τ| gives |τ̂| = S·w/(1 − a_n S ξ), not X3's S·w(1 + a_n S ξ). The two forms differ by about 11% in stress at ξ=1 (S 0.11, a_n 2.9). The exact form is singular at ξ = 1/(a_n S): about 3.1 at S 0.11, and about 1.9 at the Principle's starting S of 0.18.
   - Reading A: n is lagged from the Principle's own τ (literally "n = a_n|τ|"). This gives the singular fixed point.
   - Reading B: the X3 formula. This is what the A67 screen used to produce P1 and P2.
   The two readings give different S.
2. The marched rows are unspecified and unpredicted. §12 "Unresolved" leaves open how n enters `sigma.march` and `walljet.march`. X4 and P7 ("C_f changes by at most 3%") give no sign and no row-level effect. The Principle's passing margins are smaller than that change:
   - ZPG Re_θ 2537–4061: −2.2% to −0.1% against ±3%;
   - high-Re C_f: 0.0, +0.6 and +1.2% against ±1.5%;
   - APG m18n 1800 and 2100: −4.1% and −2.9% against ±5%;
   - mixing layer r=0: 0.0769;
   - marched wake: 0.0684;
   - wall jet and r_m rows.
   These are all from `turbmom_scorecard_k.log`. §12 itself says that the mixing layers, APG and the wall jet are "Not predicted". E6 says n's boundary-layer share "was absorbed into the Principle's boundary-layer calibration (c)", so N1 counts that share twice. The pass criterion covers only "wall row[s]". The mixing layers, the marched wake and the two ratio rows are outside it.
3. The predicted rows do not discriminate. k-ω 2006 passes the plane jet, the round jet and both ratio rows (all marked discriminating "no"). The discriminating rows N1 touches are the ones listed in finding 2, and they carry no prediction.
4. The calibration choice for a_n is not independent:
   - The channel at Re_τ 2000 is itself a scored row (drag +0.6%). That row stays bit-identical under N1, so this is correlation, not circular scoring.
   - The value was picked from four available Reynolds numbers. The screen log gives 2.246, 2.489 and 2.899 at Re_τ 550, 950 and 2000. `lozano_jimenez_Re4200.prof` is committed but neither used nor mentioned. The ratio rises with Re. No reason is given for Re_τ 2000 or for y/h 0.2–0.7.
   - A65's "Why" column cites GW76 (2.4–2.9), so free-shear anisotropy informed the choice. This contradicts "No free-shear data enter a_n".
   - The same commit's screen maps the jet S over a_n 2.2–3.5.
   - a_n is correctly labelled as calibrated.
5. The prior art undercuts a constant a_n, and §12 does not say so. From the prior-art report's Eisfeld values I compute (b_xx−b_yy)/|b_xy| = 0.222/0.150 = 1.48 in the boundary layer and 0.393/0.146 = 2.69 in the plane jet. Together with HCG (1.25–1.7) and Stanley's DNS (about 0), the constant assumption fails by about 2× in the round jet and in the boundary layer. The boundary layer is exactly where X4 and P7 apply 2.9. §1 mentions Eisfeld only in general terms. A65 and §12 omit the boundary-layer value.
6. The response map A67 is weaker than stated:
   - F1's uncounted Stanley-as-traced source has a frozen ratio of 1.002 but a solved ratio of 1.6–2.2. Both grids are flagged converged, yet they disagree by 35%. So the solved response is not a function of R, and p ∈ [1.88, 3.09] is not a bound. It also shows that the solver can stop at non-unique states.
   - P5 assumes the same p for both jets. F1 measured p = 2.56–3.09 for the plane jet and 1.88 for the round jet. With per-jet p at a_n = 2.9, interpolating the screen log, the round/plane ratio comes to about 0.84–0.90, inside the band 0.82–1.0. The "expected marginal FAIL" is therefore not what the committed evidence implies.
   - §12 "What a pass would show" calls P4 the failing row, which contradicts P5.
7. The prediction is not a single number:
   - P1 (0.101–0.134) contains the whole band 0.100–0.110.
   - The derivation can be falsified only outside that interval.
   - The pass criterion requires two grids agreeing within 2%. It does not define the case where the two grids give different verdicts, which F1's DNS row shows can happen.
8. Some revision-1 edits are incomplete:
   - §5.1 still asserts "Every quantity that is a function of the Principle's own local state … falls here", which §13 says is withdrawn.
   - §6 still says "A63 untested".
   - §8 still lists A63 as unresolved, and still describes the boundary-layer q as omitting V_x, which part A has since fixed.
   - F3 still compares against an "APG outer-layer q", a claim that has been withdrawn.
   - The header quotes F1 as 0.112–0.150 and omits that the traced DNS source raises S.

Verified:
- `verify_logs` OK on `turbmom_d55_f1_ns.py` and `turbmom_d55_rev1_screens.py` (separate worktree, 1 thread; removed afterwards).
- The `ns_src` diff is off by default: when it is None the code path is unchanged, so default runs stay bit-identical.
- F1 passes measured data only (`ns_src = xi*fn(xi)`).
- `git grep` finds no N1 solve.
- "A63 BROKEN" follows from the log: GW76 0.855 → 0.616 (S 0.1118 on both grids); HCG 0.912 → 0.841.
- X1 (∂n/∂x = 0 in parallel rows) and X2 hold.

WHAT THE RESULT MAY CLAIM:
- F1: with measured n imposed (A62), the Principle's similarity S moves to 0.1118 (GW76), 0.1502 (Stanley DNS with v′×0.8) and 0.104 (round jet), with the grids agreeing.
- A63 is broken.
- The n-inclusive negative is withdrawn.
- N1 is bit-identical on parallel rows.

WHAT IT MAY NOT CLAIM:
- That N1 is "READY TO FREEZE".
- That X3 is exact.
- That a_n is free of free-shear input.
- That P5 is the expected outcome.
- Any statement about marched rows.

NOT CHECKED: D55.json beyond its first entries; the Principle's marched solvers; Eisfeld's tables themselves (I used the values quoted in the prior-art report); whether Re4200 data covers u′v′; no N1 number computed (by design).
