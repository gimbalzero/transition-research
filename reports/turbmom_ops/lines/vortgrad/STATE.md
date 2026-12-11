# State of audition `vortgrad` (backlog I7, scout's "I6")

Run by the (benched) `nonlocal` lead at the coordinator's proposal of 2026-12-11. Sketch lane: every number here is
screen-grade and never evidence. Branch `line/vortgrad` from main 9361532. Newest entry last.

## Now
- Lane: audition (sketch). Prior-art check on KSKL requested from the coordinator (pending).

## Is this the door S3/S4 closed (line `nonlocal`)?
No, not by construction. S3/S4 asked whether a span measured on the mean profile alone collapses wall and free flows,
and it did not. Here the length is L = (q/(c|∇×Ω̄|))^½, so it uses the turbulence intensity q as well as a profile
derivative. q is the one quantity that separates the temporal and spatial plane jets on nearly the same profile
(R79: k_peak/u_c² 0.128 against 0.085), so the rule lies outside D45's class (local, scaled on U_s and y_1/2) and
outside D46's profile-only remark. The n = 3/2 member (von Kármán's length) is profile-only times q⁰... it is
ν_t ∝ S³/|U″|², a pure profile functional, and is expected to fail like S4's von Kármán column did.

## Audition A1 declared (2026-12-11, before running)

**Family.** ν_t = C_n q^(3/2−n) S^(2n) G^(−1/2−n), n ∈ {0, ½, 3/2}; q = k^½ (k = ½ u_i′u_i′); S = |dU/dy|;
G = |∇×Ω̄|: planar |U″|; pipe |U″ − U′/r| (y from the wall, r = R − y); round jet |U″ + U′/r| (r radial).
In a log layer every n gives a constant C_n (no discrimination there); the test is the outer layer and free shear.
**Measured coefficient.** C_n(y) = ν_t,DNS / (q^(3/2−n) S^(2n) G^(−1/2−n)), ν_t,DNS = |u′v′|/S. Derivatives by
np.gradient on the committed grid (screen-grade; a 5-point smoothing check on U″ is printed for the channel).
**Mask (declared).** Keep points with |u′v′| ≥ 0.3 of its peak in the profile, G ≥ 0.1 of the maximum of G over those
points, and y⁺ ≥ 50 in wall flows.
**Data (committed only).** Wall: channel Re_τ 2000 (Hoyas-Jiménez) and 4179 (Lozano-Durán-Jiménez); pipe Re_τ 2000,
6000, 12000 (Pirozzoli) restricted to η ≤ 0.4; ZPG BL Re_θ 6000 (Sillero); APG BL Re_θ 6002 (Rkein). Free: round jet
(HCG 1994 LDA fits, the only free set with measured U, u′v′ and k together); temporal plane jet (van Reeuwijk &
Holzner 2014: U fit, digitised u′v′ and e^½), as the free flow nearest the wake. The plane wake and mixing layer
have committed normal stresses only (digitised); they are evaluated with model shapes (Gaussian deficit, erf) and
u′v′ from the exact identities with S = 0.060 (MRE unforced) and S = 0.085 (mixing layer, Pope's S, band midpoint),
labelled "shape-assisted".
**Kill rule (scout's, declared).** For an n to survive: (a) in the wall flows, C_n within ±20% (max/min ≤ 1.5) over
η 0.1-0.7 in each of channel, BL, APG and pipe (η 0.1-0.4), and (b) the median C_n of every free flow within a
factor 1.5 of the wall median. Kill the idea if no n meets (a) and (b).
**Blind sub-test (evaluated last, printed separately).** With the surviving n (or the best n by (a) if none
survives), C_n frozen at the channel-2000 median: predicted ν_t/ν_t,DNS for the pipe at η 0.5 and 0.7 (Re_τ 2000,
6000, 12000) and for Couette Re_τ 986 at η 0.2-0.6 (lower half). Pass if within ±20%. I have not looked at these
ratios.
Script `sketches/a1_kill_test.py`. Time box two hours.
