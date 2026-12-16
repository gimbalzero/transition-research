# Judge DERIVATION on D72 rev 2 (§8, at 1828819), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D72 rev 2 (§8)  commit=1828819d95e04a6e614eb8b8f98ea67bb5432a44
VERDICT: SOUND WITH LIMITS

Rev 2 removes the τ̂ = 1 jump with no new constant, both failed freezes are disclosed, and I found no held-out computation. But the restated A72.1 is not the literature's closure, and the rule now also acts where τ̂ < 1, which the entry calls "very low stress"; that understates it.

FINDINGS (most serious first)

1. **The rule acts where τ̂ < 1, not only under APG.**
   - Rev 2 drops rev 1's τ̂ > 1 condition. The H√τ̂ branch therefore wins wherever τ̂^{p−½} < 1−η below y_s.
   - Near the wall that threshold, (1−η)^7.19, tends to 1. So any stress deficit larger than about 7.2η triggers it, not just a "very low stress" (derivations.md §8, C3 and its row).
   - Hand example, favourable gradient: τ̂ = 0.5 at η = 0.045 gives H√τ̂/(y τ̂^p) = 0.676/0.642, i.e. l is 5% longer than the Principle's.
   - The A72.1 row says "under APG", but the rule applies it in FPG and ZPG wherever the condition holds.
   - In the check script, C3 uses only τ = 1−y/Y and τ = 1−0.8(y/Y)². Neither reaches the condition boundary, so the condition is shown on paper only. I re-derived it by hand and it is correct.
2. **A72.1 (rev 2) is not the literature's resilience, nor the Principle's ZPG ℓ_U.**
   - Galbraith and Bi use ℓ_U = κy. Rev 2 uses κDy(1−η), which is up to 13.4% shorter at y_s and 7–12% shorter at y⁺ = 100 on Rkein. It also inherits c, which was calibrated on one ZPG station.
   - The Principle's own ZPG ℓ_U is l/√τ̂_ZPG = κDH/√τ̂_ZPG, not κDH. So "ℓ_U = the Principle's ZPG inner length" equates an APG ℓ_U with the ZPG *mixing length*, not with the ZPG ℓ_U.
   - The justification given ("reduces continuously at τ̂ = 1") is mathematical, not physical.
   - Ledger #92 still says "form published (Galbraith, Bi; N1)". For rev 2 that is an overstatement.
3. **The fix is constant-free but was chosen after the gate failures.** It was chosen on ZPG-only diagnostics and on no held-out number. For τ̂ > 1 it scales rev 1's APG length by (1−η), which shifts X_in,72. This is a disclosed post-freeze rule change, not tuning to a target.
   - Not declared: X_in,P on all 21 ZPG reference profiles (the X_ref values) was printed in both stopped logs before rev 2 was decided.
4. **P72c at 0.01: the τ̂ > 1 side follows; the τ̂ < 1 side does not.**
   - τ̂ > 1 side: C6 holds. Crude bound: about 128 points of ∫S_eq, times e/2 ≈ 8e-6, gives ≈ 1e-3, below 0.01.
   - τ̂ < 1 side: the gain in l is bounded only by (1−η)τ̂^{½−p} − 1. Whether that stays under 0.01 on the measured ZPG profiles is untested. "Expected to hold" is honest, but it is not derived.
   - P72c is now a tolerance check and no longer an implementation bit-identity check.
5. **Jump at y_s.** C4 gives l(y_s−)/l(y_s+) = √τ̂(y_s) exactly when τ̂(y_s) > 1 (I checked this by hand). It grows without bound as τ_w → 0. "Smaller than rev 1's" means only by a factor of 1−η_s.
6. **Scope.** The branch requires an edge Y, plus δ and β. Under rev 2 every internal flow, including Couette–Poiseuille with τ̂ > 1, is outside A72.1 by construction. That is a flow-class switch.
   - Fork for any solver: sigma.length has H(b−, b+) for internal flows too, whereas principle.py has no edge term.
7. **Freeze history.**
   - git log --all shows only 0479b69 and 7b6ec41 touching turbmom_d72_t72.*. At both, sys.exit(0) comes before `RK =` (line 93 vs 103).
   - No commit since 52efdbc touches the Rkein or Coleman data or computes X on them.
   - The script's docstring cites a freeze "1aa8ba0d", which is not a valid object; the derivation names f3733f3.
8. The t72 script still implements rev 1. The rev 2 implementation has not been seen by any judge.

WHAT WAS RUN
- verify_logs on validation/turbmom_d72_rule_check.py: OK. C1, C2, C4, C5 and C6 are reproduced.
- verify_logs on validation/turbmom_d72_t72.py: OK. It reproduces the ZPG-only stop.

WHAT IT MAY CLAIM
- A frozen-stress, fixed-u_τ, screen-grade a-priori test of l = κD·max(L_P, H√τ̂) below y_s on held-out APG profiles, against the Principle's ZPG proxy.
- The rule is continuous in τ̂.

WHAT IT MAY NOT CLAIM
- A derived law, or the published Galbraith/Bi closure (the (1−η) factor and c are the project's own).
- Resilience of ℓ_U in the literature's sense.
- An APG-only modification (it acts at τ̂ < 1 under the stated condition).
- Any test of the cut-off, the jump or A72.3 on Rkein (y_s⁺ ≥ 111).
- That √τ̂ alone causes a pass.
- Superiority over Kays–Crawford.
- Continuity in y.
- Any statement about internal flows or solver C_f.

NOT CHECKED
- Whether measured ZPG τ⁺ meets the C3 condition below y_s, i.e. whether P72c actually passes under rev 2. I ran no new computation.
- Bi eq. 17 and his δ/β conventions.
- Uncommitted local runs; only git history can be checked.
- Branches other than those reached by git log --all.
