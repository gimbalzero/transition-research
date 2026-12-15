# Judge DERIVATION on D70 rev 3 (T2′, at 4866c95), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D70 rev 3 (T2′, §9.12)  commit=4866c95
VERDICT: SOUND WITH LIMITS

Rev 3 closes the three construction forks from rev 2, and T2′ can now be run mechanically to one verdict per model. But two predicted cells for Z0g, the R3 baseline and Z0t's distance origin do not follow from how those rivals are defined. That limits what some outcomes can be used to claim.

FINDINGS (most serious first)

1. **Z0g's conditional R1/R2 cells are not derived** (§9.12 item 4, Z0g "Conditional").
   - The rule says: if the Z5 flag is Y, Z0g's R1 and R2 cells become "?".
   - The Z5 flag compares Z_off6 with the long-march offset at the same DNS targets (§9.4). An artefact in those targets enters both numbers and cancels in the flag.
   - So the flag does not detect what the condition is meant to detect: an inflow artefact in the ZPG stations near Re_θ 1410 or below.
   - Possible result: the artefact is present but the flag is N. Z0g then keeps D at R1/R2, E cancels to N, and Z0g gets a miss it should not get.
   - The rule is mechanical, so it is not a fork between implementers. But a Z0g miss at R1/R2 does not refute Z0g.

2. **The R3 run lengths are not 6 δ, but E subtracts a 6 δ baseline** (§9.3 "x_end = x₀+6δ… except where §9.4 names the end"; §9.4 R3).
   - From evolution.csv I get 6.6 δ₉₉(x₀) for r91 and 7.8 δ₉₉(x₀) for p179.
   - Z_off6 comes from 6 δ ZPG marches. Z5 and Z7 are relaxation effects that depend on distance, so E at R3 carries a mismatch that is not stated.

3. **The Rkein distances in the entry are wrong.** I integrated ∫dx/δ₉₉ over data/apg_bl_dns_rkein2023/evolution.csv:
   - r91: 8.1 → 14.0 δ.
   - p179: 14.0 → 20.9 δ.
   - The entry says "r91 ends 14+6≈20, p179 ≈27" (§9.12), and §9.4 gives 14 and 21 as the start distances.
   - All four values are still ≤ 40, so no cell changes.

4. **Z0t is defined from the Bobke first station, not from the trip.**
   - §9.2 and ledger #90 name it a "trip artefact … counted from the trip". §9.12 measures the distance from the npz first station (x = 200.7).
   - The trip location is listed as not checked (§9.8).
   - The R2 ends are at 35.0 and 37.3 δ, only 2.7–5 δ below the 40 bound. A trip a few δ upstream turns R2 into "?" for Z0t and Z0g.
   - So the rival being tested is a "first-station artefact".

5. **Exposure when Z5 = Y.**
   - Z0g then has only 4 cells that are not "?".
   - Z0g and Z2s then differ on one cell only (R3 p179). The claim "every pair differs on ≥2 cells" holds only when Z5 = N.
   - The result in that case is a defined UNSEPARATED, but it is weak.

6. **The windows and thresholds were set after the layout was known.**
   - The thresholds are 40/50 δ, β 0.25/0.5, Δβ₆ 0.15/0.30 and Re_θ 2400. They were chosen with the §9.12 layout table in view, to reproduce the rev 2 class table.
   - The table contains no outcomes, so this is not peeking. But the rivals are defined to fit the design; they were not derived on their own.
   - Some cells sit close to a bound: R1 m18n β = 0.241 against 0.25; r91 Δβ₆ = 0.333 against 0.30.
   - The "6" is SEEN and declared.

7. **The bands are mostly answered.** U = u_x + u_num + s_off + σ_t, and the −3 and ×3 terms are dropped. Remaining:
   - The R0 runs' own numerical error is not in U.
   - σ_t is still a smoothness residual, not a measurement spread. No independent spread exists for Bobke, Rkein or Coleman, and the entry does not say so.

8. **Residual fork (minor): "covers".**
   - Reading A: a dataset covers the span of its R0 end Re_θ values. Then only the DNS covers Re_θ 1410.
   - Reading B: it covers the span of its start stations. Then the LES covers 1410 too, which needs extrapolation (my estimate: the first LES end is about Re_θ 1500).
   - This affects only the Z5 flag at 1410.

9. **Stale text:**
   - §9.2 and ledger #90 still say "memory ≥ 32 δ" for Z0g.
   - §9.9 item 3 ("undefined → I") lies outside the "supersedes §9.3–9.6" clause and contradicts §9.12 item 1.

Rev 2 findings, one by one:
- 1 (Z_off6): answered; item 8 above is what remains.
- 2 (x₀): answered. I reproduced the Bobke table (x₀, δ₉₉, x_end, β, Δβ₆, Re_θ, distances) from the npz.
- 3 (ymax): answered. `_apg_inflow` uses 4e5.
- 4 (cells): answered, except items 1, 4 and 6 above. R4 for Z7 and Z2s is computed from the target, by a stated rule.
- 5 (Z5 exclusivity): answered.
- 6 (bands): mostly answered (item 7).
- 7 (blindness): accepted as limits. There is no turbmom_d70_t2p script or log on any ref (git log -S), and no new validation file touches these data.
- 8 (stale text): §7, §4 B-i and #87 are fixed; item 9 above remains.

Implementability:
- The data exist. Bobke npz, the Rkein evolution/profiles, the DNS .prof files, the Eitel-Amor cases.csv and the Coleman surface/columns files are all committed.
- The non-Bobke start builders are not committed code yet. They follow determinately from §9.3.
- The long-march offsets match the logs: Principle −6.28/−5.34 (r106_R0); S-A −6.996/−4.366 (r113 base column).

WHAT THE RESULT MAY CLAIM: T2′ as an assumption test of ledger #90 only. It gives a per-model class pattern over the nine APG cells, with Z5 reported separately.

WHAT IT MAY NOT CLAIM:
- Any law.
- Blindness for R5 or R2.
- That a Z0g miss at R1/R2 refutes Z0g.
- That a Z0t result concerns the trip.
- That an R3 E is free of the run-length mismatch.
- Separation of Z2s from Z3, or of a long memory from Z7 or Z0g.
- That NEGATIVE excludes combinations of rivals.
- That Z0g is separated from Z2s when Z5 = Y.

NOT CHECKED:
- No outcome was computed, by instruction.
- C2 on the Coleman column.
- The Coleman Λ, Re_θ and distance values.
- The Bobke trip location and the primary papers.
- Exact R0 end Re_θ (my figures are estimates).
- Worktrees beyond the git log search.
