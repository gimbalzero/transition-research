# Judge report, DERIVATION, D55 (11f9e7db, branch claude/principle-jets-derivation), 2026-12-15, stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D55  commit=11f9e7db
VERDICT: SOUND WITH LIMITS
The exact kinematics hold and reproduce, and the scoped negative is honestly labelled. But four conclusions reach past the class D55 actually examined: the ordering argument for q, the gain M, the boundary-layer q, and the claim that m̂ "cannot" raise S_wake/S_jet. The n-inclusive negative also rests on A63, which is untested.

FINDINGS (most serious first)
1. The q ordering argument covers only half of A64's "monotone" class. §5.2(ii) excludes g non-increasing in q. A64 (derivations, §4 table; assumptions.md row 64) admits any monotone g. Parallel rows force g(0)=1. The log, part 3, shows q_round > q_plane at every listed ξ. So a non-decreasing g (one that cuts only where q<0) gives the jets the correct order, and D55 never examines it. The plane jet's q is more negative than the round jet's at ξ≥0.75 (−3.5e-3 against −4.5e-4 at ξ=1).
2. The m̂ claim is contradicted by the entry's own log. §5.3 says "a g monotone in m̂ cuts the wake at least as much as the plane jet and cannot raise S_wake/S_jet". The log at ξ=1.5 gives jet +0.071 against wake +0.020, so a non-increasing g acting only on m̂>0 cuts the jet more there. The text's "at every ξ ≤ 1" is accurate, but the conclusion drawn from it is not. The ordering also depends on the chosen S_w=0.075. At the band's lower end (0.060) the wake values scale by 0.8 (−0.53, −0.27 at ξ 0.25, 0.5), roughly level with the jet's.
3. The gain M≈140–220 (§5.2 iii, abstract "needs a gain of about 140–220") is an artefact of the form chosen. q̄ is a stress-weighted mean of a quantity that changes sign across 0.2–1.5 (+0.033 at ξ=0.25, −0.012 at 1.5), so the mean is small partly because the signs cancel. With M=140, l(1−Mq) is negative at ξ=0.25 (1−140·0.033<0). The number says nothing about g acting on |q| or on one sign of q.
4. The boundary-layer q screen has the wrong sign. Part 3 uses q≈2(U_x/U_y)² and drops V_x. In the exact E4(d) form the U_x² term cancels exactly against U_yV_x, leaving (1−n)δ'²H/(nF'), which is positive since F',H<0. That makes q negative. I evaluated it (Coles, Π 0.55, δ' 0.014, n 0.85): q from −5e-6 to −8e-5 at η 0.3–0.95, against the screen's +3.5e-5 to +3.5e-4. So the ZPG "3.5–8%" figure and the APG 1e-3–2e-2 values (also without V_x) are unreliable. The "damages APG outer layers" claim rests only on E4(f) (q=1 at a pressure-gradient edge, where the stress is about 0) and is not established.
5. The n-inclusive negative depends on A63. The opening statement ("the Principle plus the exact normal-stress term") and §5.5 ("n alone stops at 0.157–0.182") use the frozen-shape response. I re-derived it (τ = u_c²S(w+ξn̂) for both the plane and round jets) and it is correct to first order. But ξn̂/w is about 6% near the axis and about 30% at ξ=1, so the response to a change in shape is not small. Check F1 (the `_shoot_f` `ns` option exists, sigma.py:1125) is needed before row 64's NEGATIVE may cover the n-inclusive class. Without F1, the negative may cover only the l·g(μ) modulations without n. Also, n is imposed from measurement (A62), not supplied by any rule, so "Principle plus n" is not itself a rule.
6. Unexamined members of the class. (a) Material acceleration DU/Dt: E3 lists it as free, but D55 never examines it. (b) Non-decreasing g(q), and g(|q|) or g on one sign of q (findings 1 and 3). (c) g acting only on m̂>0 (finding 2). (d) 5.1's "every quantity that is a function of the Principle's own local state" is shown for only one μ. Range coverage for composite or signed measures is asserted, not checked. (e) The "local signal" wording has no completeness argument.
7. Overclaims in wording:
   - The header says "Every local signal of that decay is either shared with the wake or of order S²".
   - §5.6 says "The missing ingredient is therefore not a property of the point".
   - The A64 table says "the class any local, objective, parallel-bit-identical modulation of the Principle falls into".
   None is shown beyond q and m̂.
8. Inconsistencies:
   - The A63 table gives the shooting condition as "f(½) = 1"; the ledger gives f(1)=½ (correct).
   - The question requires parallel rows to stay bit-identical. §5.5 instead tests "leaving the wall rows unchanged" (marched rows included), while E6 accepts that n alters marched rows by 1–2%. The q test is therefore held to a stricter standard than the n test.
9. E1's sympy residual of 0 is a tautology. The substantive claim (shape and edge closed under l→al, including the marched mixing layers) is in words. E2's "whole miss lies in the step" depends on D17b and on the wide wake band (a 0.929–1.229). I did not re-check D17b.

Verified: `verify_logs` OK on validation/turbmom_d55_principle_jets.py. I checked E1b (1.193) and §5.6 (0.70) by hand, re-derived E4(d) and the plane-jet w = fF/2, and found the stress peak at ξ≈0.75.

WHAT THE RESULT MAY CLAIM: The E4/E5 kinematics are exact, and parallel rows force g(0)=1. Any g non-increasing in q orders the two jets the wrong way (screen-grade, closed-form shapes). For ξ≤1 at S_w=0.075, m̂ in the wake is at least as negative as in the jet. The measured n with frozen shape gives the plane jet 0–13% (A62, A63, screen-grade).

WHAT IT MAY NOT CLAIM (wording changes):
- Row 64 Status: "NEGATIVE for g non-increasing in q and g monotone in m̂ over ξ≤1, without n; with n, conditional on A63 (F1 pending)".
- Row 64 Basis and the A64 Physics column: drop "the class any local, objective … falls into"; write "the measures examined: q, m̂".
- Header and §5.6: "every local signal examined" and "not captured by the point measures examined".
- Abstract and §5.2(iii): delete the APG-damage sentence and the M=140–220 figure, or mark them "linear form, sign-cancelled mean, BL estimate omits V_x (wrong sign)".
- Fix "f(½) = 1".

NOT CHECKED: D17b, D19, D45 and Result 18 derivations; claims/D55.json; the prior-art report; whether the Principle's own similarity path accepts `ns` as F1 assumes; F1 itself (not run: a judge does not run experiments).
