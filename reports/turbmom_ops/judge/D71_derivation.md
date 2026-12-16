# Judge DERIVATION on D71 rev 1 (+ D70 §10 rewrite), at c390fc5, stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D71 rev 1 (+ D70 §10 rewrite)  commit=c390fc5
VERDICT: UNSOUND
A1's estimator is not the Principle's equilibrium near the wall, P1 rests on an unproved assumption that the march adjusts monotonically, P2 has open forks and is largely settled by seen data, and both entries keep withdrawn claims.

FINDINGS (most serious first)
1. **The estimator breaks in the buffer layer** (derivations.md:8801-8803). ΔU_e⁺ = ∫√τ⁺(1/l_P⁺ − 1/ℓ_t⁺) uses S_P = √τ/l_P "where the eddy viscosity dominates", but the integral starts at y⁺ = 5, where viscous stress dominates.
   - I checked this on a generic law of the wall (Reichardt; no project data, no A1 quantity), using the Principle's κ = 0.401 and A = 25.2. The naive form overstates ΔU⁺ by 4.1 over y⁺ 5–30. The consistent root of (1 + l⁺²S⁺)S⁺ = τ⁺ gives −0.5. That gap is about 30 C_f points.
   - Under APG, D depends on √τ̂, so the artefact differs between cases and does not cancel in X.
   - The linearisation dC_f = −200 ΔU_e⁺/U_e⁺ is also used at the 20–40 point scale without justification.
   - No check script checks either step.
2. **P1's premise is assumed, not derived** (8811-8814). "A 6δ march adjusts only partly toward the equilibrium" assumes a unique local equilibrium approached monotonically. Committed evidence argues against it: the Principle's long march at x≈1800–1930 sits at −5.1/+3.6 (R115, quoted at 8680), while the 6δ march from x₀ = 1504 ends 14–25 points low.
   - P1 is one-sided. A |X| far larger than |E| still "passes" and is read as "sufficient" (8827). No upper bound is given.
3. **u_A1 is not derived and merges sources** (8807-8808). It is a gradient-method difference plus a fixed 2 points.
   - It omits the error of the frozen-stress approximation (finding 1), E's own per-cell U (0.16–1.86, t2p.log:64-82) and the choice of ZPG reference.
   - Baselines differ: E is referenced to Z_off6 (DNS/LES mean, interpolated, 6δ march; 8366), X to a single DNS station via the frozen-stress estimate.
   - The 60% in P2 and the "5-point smoothed gradient" (method unspecified) are not derived, although §5 (8761-8763) promised thresholds from measured spread.
4. **Forks left open.**
   - (a) P2 denominator: y⁺ 5–30 and 0.9–1.0 δ₉₉ are inside the integral but in no region. Reading A counts them in the total; reading B drops them.
   - (b) "60% of ΔU_e⁺": a signed ratio exceeds 100% when the outer part is negative. A share of absolute values does not.
   - (c) P2 runs on the raw APG ΔU_e⁺, which includes the ZPG-level deficit, not on the excess over ZPG.
   - (d) Y = c·δ₉₉ from the dataset, or from edges() on the LES u.
   - (e) τ̂ in l_P uses the measured u_τ, whereas the march uses its own balance stress and τ_w (sigma.py:736-745).
   - (f) P3: the full 4-way rank, or the partial order in the parenthesis (8818-8819). E for R2 m18n and R5 m18n differ by 0.29, within U.
   - (g) The verdict rule does not say what follows when P1 or P2 holds at some stations and fails at others.
5. **A1 is not blind for P2, and one exposure is undeclared.**
   - D65 (`validation/turbmom_d65_apg_length.py`:1-19) uses the same l_P construction against l_m = √(−uv)/S. So r = R². At x = 1504 (R5's x₀ profile) it logs outer R = 1.28 for b1n and 1.45 for m18n. The outer contribution is therefore negative, which makes P2 at R5 near-certain under reading (b). The entry says only "partly expected" (8835).
   - `validation/turbmom_d67_aposteriori.log` gives region-wise dU⁺ at b1n and m18n x 1500/1800 (m18n: inner +2.72, log +1.84, outer −2.80). This is related exposure and is not declared.
   - The D70 a-priori log has x = 600 rows for the R2 profiles; it was declared as a method only.
6. **No assumption table or claims file is committed.**
   - Closure assumptions are stated as fact: frozen τ, monotone adjustment, local equilibrium, the ZPG reference match. None has a table entry, physics justification or expected failure.
   - No `reports/turbmom_ops/claims/D71.json` exists. A1 names no ledger assumption (ledger.md ends at #87–#90).
7. **(a) is not separated from the alternatives.** §7 says (a) is "the only route" for the Principle (8784). Yet the verdict rule's alternative ("momentum adjustment itself", 8824) also acts only through l_P²|S|. A1 therefore tests the size of a frozen-stress estimate, not one rival against another.
   - That (a) exists is already seen (D65 inner r ≈ 0.35–0.52).
   - Calling the start "no transient" is true only for stress. u₀ is out of equilibrium with ν_t.
8. **D71 §1 and the title still carry withdrawn claims** (8684, 8688-8691): "started each closure from the measured Bobke state", "the size follows the local β", "from a measured ZPG state they do not dip". §7 supersedes only §3–5.
9. **D70 §10 keeps a withdrawn sentence.** Line 8635, "So a short relaxation from a measured ZPG state does not dip.", is the sentence the audit (finding 5) said overstates the result, and it is false for the Principle by F1.
   - The rest of §10 matches the audit's MAY CLAIM. I checked the E values, 7.5–23, Z7 at 0.241, and the R115 numbers against the t2p log.
10. **Minor.**
    - F4 calls the log-layer equilibria "the same", but κ is 0.401 (Principle), 0.41 (S-A) and about 0.40 (k-ω).
    - The nearest-Re_θ picks (1410, 1410, 2540, 3970) are correct for end Re_θ 1315, 1562, 2764 and 3956. The rule was changed 8 s after freeze commit ebfb26c, and no A1 script exists on any branch (git log --all).

WHAT THE RESULT MAY CLAIM: that F1/F2 code facts are correctly stated, and that for the Principle the stress-start rivals (b1) and (c) cannot act.
WHAT IT MAY NOT CLAIM: that X is "the C_f the Principle tends to"; that P1 holding makes (a) "sufficient"; that A1 is blind at R5 for P2; any region attribution under the current integral; that it separates (a) from a momentum-adjustment rival.

NOT CHECKED: verify_logs runs (there is no D71 script, and I did not rerun the D65/D67/D70 logs). How Schlatter–Örlü profiles are near-wall resolved at y⁺ 5. Whether D67's ℓ_t equals A1's ℓ_t.
