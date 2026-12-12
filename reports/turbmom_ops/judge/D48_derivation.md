# Judge reports on D48 (stored verbatim)

## Report 1 (DERIVATION, b80ea10, 2026-12-12)

```
JUDGE REPORT  mode=DERIVATION  item=D48  commit=b80ea102bbe376016a18d56176ca3769e2b0a140
VERDICT: SOUND WITH LIMITS
The proof for C_f holds; I re-derived every step and found no gap. The headline, the claim that C_f is a "subclass" of D45's class C, the "infimum = 1" sentence and part of the numerical support for the full class say more than the committed evidence shows.

FINDINGS (most serious first)
 1. The status line says more than the evidence (derivations.md:4401): "for the full class C, numerically no member found at or below 1." The search over joint N(xi, f) has no output: `sketches/a4_joint.log` is empty (0 bytes), and so is `a4_random.log`. Outside C_f, the evidence for class C is N(xi) alone (a4_min_xi_m1/m2: 1.0059-1.0166) plus one hand-designed N(xi, f) member (a4_designed.log: 1.0027). These are sketch-lane numbers, yet the headline states them without the "screen-grade" tag. Sec. 8 itself is honest ("Whether some N(xi, f) gives <= 1 is open"). The title asks about "every local similarity closure", but the proof covers C_f only.
 2. "Subclass" is not accurate as written (4444-4447). C_f is said to carry "same ... hypotheses H1-H2" and then "No Lipschitz condition is needed". Without H2, C_f contains members (non-Lipschitz N(f)) that are not in D45's class C (D45 H2, line ~4015). The proof does not need H2, so the result stands. The wording should make C_f the defect-only members of C with H2 dropped.
 3. "The infimum of S_r/S_p over C_f is 1" (4494) is not proven. The theorem gives >= 1. Getting arbitrarily close to 1 rests on four numerical points (1.0255 down to 1.0017, check part 5). This is a conjecture and should be labelled as one.
 4. The margin is zero by construction. The theorem's bound (1) equals the row's upper edge (scorecard.py:115, band 0.82-1.0, pass if lo <= v <= hi, line 996). C_f members reach about 1.0017, a miss far smaller than any measurement spread. The two jet bands (0.100-0.110 and 0.086-0.102) allow a ratio of up to 1.02. The "fails the row" corollary therefore holds against the committed row only, not against the measured jet bands. The entry says so (4496-4498, 4528). Any later use must keep that limit. R18.md:26 gives a measured ratio of 0.85-0.94, which supports the row edge but was not used in the entry.
 5. Proof steps I checked by hand, since the script does not check them. These are: the integrated momentum equations (plane |tau|/U_s^2 = S F f/2, round S G f/xi, re-derived from the thin-layer equations and continuity); E2 and E3; the change of variable to q; strictness in (iii), which needs S_r > 0 (implicit in (i), "g > 0"); the set argument in (iv), whose closedness, left-openness and supremum steps are all valid, needing only continuity at q = 0 and differentiability on (0, 1/2]; and (v), the improper integral of a positive continuous integrand. Two facts are used without being stated: Phi is jointly continuous (standard, given that T is continuous, strictly increasing and unbounded), and S > 0. Neither is a gap.
 6. Consistency with the scorecard holds. At scorecard.py:944 the row is S:round_jet/S:plane_jet. sigma.similarity (sigma.py:1121-1144) fixes S by f(1) = 1/2 and uses w = I f/2 (plane) and I f/xi (round). These match E1 and E5.
 7. The check script is an illustration, not a proof. Part 3's margins for X_round - X_plane (1.9e-6 to 3.8e-5) are at the resolution of the interpolation grid (dt = 4e-5). The analytic steps (iii)-(v) are not tested. Replay: `tools/verify_logs.py --jobs 2 validation/turbmom_d48_round_plane.py` gave "OK". Every number in sec. 9 matches the log.
 8. SEEN is honest but incomplete. I grepped validation/*.log and got 31 files. Every committed round/plane value I found is for a closure outside C_f or is above 1. Not named: turbmom_scorecard_unified.log (Result 56 at 3.03*, Principle at 0.68), turbmom_r61_free_converged.log (0.817), and the prior-art report neg_plane_round_jet.md. None of them contradicts the theorem.
 9. Falsifiability: the statement is a theorem. It is falsified only by a converged counterexample in C_f, which would mean the proof has an error. Sec. 6 states this. It uses data only through the committed row edge. No constants are calibrated, and the statement holds for any T in the class.

WHAT THE RESULT MAY CLAIM: for every eddy viscosity, mixing length or power closure in which the scaled stress is T(f, -f') with no explicit y/y_half (continuous, strictly increasing and unbounded in the gradient, T(q, 0) = 0), S_round > S_plane whenever both similarity solutions exist. Every such member therefore fails the committed row ratio:round_plane (0.82-1.0).

WHAT IT MAY NOT CLAIM: anything about members with explicit position dependence, or about "every local similarity closure"; that the full class C was searched numerically; that the infimum is exactly 1; that the jet rows are failed; a margin against the measured jet bands.

NOT CHECKED: Pope 1978/2000 and Launder et al. quotes against the primary sources (I checked only that the prior-art report contains them); the lessons.md commit 4b31a3a; whether the plane-jet band's data sources support 0.100-0.110; the a4_* sketch scripts (not re-run, as they are screen-grade).
```

## Report 2 (DERIVATION re-check, revision 1 at 89d8c05, 2026-12-12)

```
JUDGE REPORT  mode=DERIVATION  item=D48 (revision 1, re-check)  commit=89d8c051ebd52d80aad24dfc872559bbce32070f
VERDICT: SOUND WITH LIMITS
Revision 1 resolves all six findings from report 1. The identity in §10 holds for the round wake and matches the scorecard's similarity definitions. The "Consequence" paragraph of §10 says more than D48 proves, and the SEEN note in §10 leaves out Result 61.

FINDINGS (most serious first; derivations.md line numbers are at 89d8c05)
 1. The §10 "Consequence" paragraph (derivations.md ~4583-4588) claims more than is proved. It says the jet row "needs the round flow's eddy-viscosity level below the class-C value (D48)". D48 proves S_r/S_p > 1 only for C_f. For full class C the evidence is screen-grade sketches (§8). The geometry-factor argument works like this: multiply T by k, and every S scales exactly by k (I checked this: w does not contain S). The jet row then needs k·r_jet ≤ 1 and the wake row needs k ≥ 2.6. The contradiction follows only when the base closure has r_jet > 1/2.6 ≈ 0.38. That is proved for C_f bases, not for class C. The same paragraph calls 2.6-9.4 "the round/plane wake row", but scorecard.py has no such row: only ratio:wake_jet and ratio:round_plane, lines 113-115. The band is Result 62's criterion d2, not a scorecard row.
 2. SEEN in §10 is incomplete. It names only "Result 62, RESTART.md". It does not name Result 61, which used the round wake as a held-out check (R61.md:66-68, d2 against 2.6-9.4). R61 also already states the identity: R61.md:70 "(ξ g)′ = S (ξ² f)′, so −uv/u0² = S ξ f: the same stress shape as the plane wake", and R61.md:85 says the two equations "are identical except for the axis factor". The wildcard STATE.md says "R62 notes it". §10 presents the identity as new ("Identity first") and does not credit either. data/round_wake_johansson2003/README.md, where the band comes from, is also not named.
 3. The band is right, but the plane-wake range behind it is not stated. 2.6-9.4 follows README:26-28 and R62.md:10 (Wygnanski 0.072-0.103). The scorecard's plane-wake band is 0.060-0.105 (scorecard.py:104), which gives 2.57-11.3. The conclusion does not change, because the class gives 1.
 4. The identity is right. I re-derived it by hand.
    - Plane: U_s∝x^-1/2 and b∝x^1/2 give -(U_s/2x)(ηf)′ = -U_s²S(ηf)′/b, so S = U∞b′/U_s.
    - Round: U_s∝x^-2/3 and b∝x^1/3 give -(U_s/3x)(η²f)′/η = -U_s²S(η²f)′/(bη), so S = U∞b′/U_s again.
    - Both integrate to g = Sηf.
    - It matches sigma.py: _shoot_f (1086-1087) uses w = ξf for both wakes, and the comments at 1017 and 1026-1027 say the same. The tests test_r61_model_and_round_wake_identity (tests/test_scorecard.py:83) and test_r62_round_wake_transported_identity (:153) check it.
    - Class C fixes S by T(ξ,f,−f′) = Sξf, f(0) = 1, f(1) = ½ on [0,1] (D45 §4). The two problems are the same, so their solution sets are the same.
    - "Exact" means exact within the small-deficit, thin-layer similarity reduction. §10 states that reduction just before the word, so this is acceptable.
    - Check-script part 6 confirms only the PDE residual for the assumed exponents. It does not check the boundary terms, which are trivial.
 5. Scope is stated correctly. Covered: class C, and functionals that use only dη. Excluded: the metric, transported fields, non-local operators, U∞, finite deficit. One gap: the identity does not need H2, so C_f members without H2 are covered as well. §10 cites "class C (with H1-H2)", which is narrower than it needs to be. Use of the band: it is marked SEEN, called "a negative constraint on a class, not a held-out test or a prediction; nothing is fitted", and nothing is fitted to it. That part complies.
 6. Report-1 items:
    - Title and status: resolved (line 4401: C_f only, "fails ... at its committed upper edge", second opinion pending).
    - "Subclass": resolved ("defect-only members of C with H2 dropped ... not a subset of C").
    - Infimum: resolved ("Conjecture (not proved)").
    - Zero margin: resolved ("Zero margin ... fails the committed row edge only, not the measured jet bands"; R18.md:26 gives 0.85-0.94, which I verified).
    - Implicit facts: resolved (joint continuity of Φ and S > 0 are now stated).
    - SEEN: resolved (the unified scorecard log, r61_free_converged and neg_plane_round_jet are now named).
 7. §8 is out of date at this commit. It says the joint and random logs "were empty when this was written". At 89d8c05, a4_joint.log contains two screen-grade seeds, 1.00179 and 1.00589, and the first is lower than the 1.0027 of the hand-designed member that §8 cites. a4_random.log is still 0 bytes. Neither number is ≤ 1, and both are outside the claim.
 8. Replay: `tools/verify_logs.py --jobs 2 validation/turbmom_d48_round_plane.py` returned OK, including part 6.

WHAT THE RESULT MAY CLAIM: Every C_f member gives S_round/S_plane jet > 1 and fails the committed row edge of 0.82-1.0. Every class-C member, and every metric-free functional of the profile, gives S_round wake = S_plane wake exactly, so round/plane wake = 1, against the public band 2.6-9.4 (seen). A constant geometry factor applied to a C_f closure cannot pass both ratio criteria.

WHAT IT MAY NOT CLAIM: the jet ordering, or the geometry-factor impossibility, for full class C; a round/plane-wake scorecard "row"; novelty of the wake identity (R61 and R62 state it); any held-out or blind status for the round wake; a margin against the measured jet bands; an infimum of exactly 1.

NOT CHECKED: the a4_* sketch scripts (screen-grade, not re-run); the primary literature behind the round-wake data; the second opinion.
```
