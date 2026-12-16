# Judge AUDIT (assumption test) on D70 T2′ §10 (be38d13, main 8750fbe), stored verbatim

JUDGE REPORT  mode=AUDIT (assumption test)  item=D70 T2′ §10  commit=be38d13 (main 8750fbe)
VERDICT: UPHELD WITH LIMITS. The mechanical verdicts (Principle NEGATIVE, S-A NO VERDICT) and the cell classes stand. The "Reading" and "Status" text is overclaimed and must not be cited. Two code facts make "relaxation from the measured state" false for the Principle and for k-ω.

FINDINGS (most serious first)
1. F1 confirmed: the Principle never receives the measured stress. I ran `SC.MODELS['principle']`, which gives closure="principle" with inflow unset. `_inflow_kw(m, σ0, l0)` then returns {} (scorecard.py:301-307). So the Principle starts from its own equilibrium stress on the measured u, not from σ₀/l₀.
   - The script follows the letter of §9.3 (it calls `_inflow_kw`, and C1 matches R115 for that reason). It does not follow §9.3's stated start profile (σ₀, l₀). This was not disclosed in §10's implementation notes.
   - Verdicts: the classes are unaffected, because R0 and every cell use the same construction.
   - Reading and Status: sentences that say the closures "drop from the measured state" or "lose in the first few δ of a march from a measured APG state" (§10 Reading bullets 1 and 3, Status) are false for the Principle. Only S-A starts from a measured quantity (ν_t0 = −uv/S).
2. F2 confirmed: k-ω gets no measured stress either. Script line 104 passes no sig0/k0/w0. sigma.py:845-858 then sets σ = ν_t|S| from the initial equilibrium and k = σ/0.3. This deviates from §9.3 ("k-ω 2006 with the same construction") and was not disclosed. No verdict depends on it (k-ω is report-only).
   - The Status sentence "…which k-ω 2006 does not lose" is wrong. k-ω and the Principle start from essentially the same equilibrium-on-u state, so the contrast between them concerns the closures, not a lost measured state.
3. The Reading goes beyond §9.13.
   - "Long-march agreement at x≥1500 is not the closures holding the measured APG state; it is where their own 50+δ evolution happens to end." T2′ does not test this. It conflicts with F1, because the Principle never held a measured state. A start-state mismatch under APG would also produce a short-march dip while leaving the long-march agreement genuine. Z5 rules out such a dip only for ZPG, and only at 6 points or more.
   - "A start-relaxation dip set by the local β is now the best-supported description." Under the frozen rule Z7 fails for the Principle and is unrefuted on only 4 cells for S-A (NO VERDICT). The R5 cells it rests on are not blind, and Z7's magnitude was calibrated on the x0900 log (§9.12, §9.13).
   - "The size follows the local β" rests on two cases per station. At those stations Re_θ, distance and dataset are confounded with β.
4. The numbers in the long-march comparison are wrong or mixed. "−3 to +4 (F8)" at R5 does not match R115 (validation/turbmom_r115_rescore.log, default B′). At x=1800 the Principle has b1n −5.06 and m18n +3.58; S-A has −3.76 and −5.74. The comparison also mixes Δ (long march) with E (short march).
5. "So a short relaxation from a measured ZPG state does not dip" overstates the result. The flag tests for a dip of 6 points or more only. S-A's Z_off6 at 1410 is −5.73 against a long-march −4.37. For the Principle, the start is not measured (F1).
6. The C1 note says "R115 has no other run with the default caps at x₀=347". That is inaccurate: R115 §2 has default-setting F8 cells at apg_dx 0.01/0.005. C1 also checks S-A at dx 0.02, while the cells use 0.005. In R115, S-A moves 1–2.7 points between dx 0.02 and 0.01. So C1 does not validate S-A at the step the cells use; C3 covers it per cell. I did not test the alternative reading of C1.
7. The NEGATIVE verdict is thin. With R4 degenerate, Z7's informative miss is R1 m18n alone: β(x_end) = 0.241 against the 0.25 bound (I recomputed it from the npz), and E = −7.95 against a D threshold of −6.87. R1 b1n is N by only 0.37 points. The §10 text is honest about this and keeps the frozen verdict.
8. Fork in C3, no effect. If "2% of C_f" is read against the target C_f instead of the model's, the Principle R4 cell becomes UNRESOLVED (u_num 35 points). Z7's misses then drop to 1, and the verdict is still NEGATIVE.

What I checked and found as frozen:
- §9 is unchanged between 6a7b3ff8 and be38d13 (git diff).
- My recount of the classes against U = u_x + u_num + s_off + σ_t and of the misses reproduces the log rows exactly: Principle Z0t 3, Z0g 3, Z1 3, Z2s 5, Z7 2; S-A Z7 0 on 4 classified cells.
- C2 and C3 failures are set to UNRESOLVED as frozen.
- The Coleman target C_f,e is 5.35e-5 at −1.636, and its sign changes at −1.4393. So the R4 end rule is satisfied, and the degeneracy belongs to the frozen rule.
- The Rkein u_τ source and the Coleman Re_θ basis are disclosed and are within the frozen wording.
- `tools/verify_logs.py --jobs 2 validation/turbmom_d70_t2p.py`: OK (13 min 19 s).

WHAT THE RESULT MAY CLAIM: ledger #90 is tested. The Principle is NEGATIVE as frozen: no listed rival has zero misses; Z7 has 2, one at a bound and one on a degenerate cell. S-A has NO VERDICT. In 6δ marches started at x₀=1504, the Principle (starting from its equilibrium on the measured u) and S-A (starting from the measured ν_t) end 7.5–23 points below their ZPG 6δ offsets. Z5 flag is N.

WHAT IT MAY NOT CLAIM: anything about relaxation from a measured stress state for the Principle or k-ω; any k-ω contrast as a property of the start state; that long-march agreement is coincidental; that Z7 is supported or best-supported; that the deficit scales with the local β; blindness for R2 or R5; plus the rest of the §9.13 list.

NOT CHECKED: the aborted first run (not committed); the C1 alternative reading at dx 0.005; Coleman's inflow; the Bobke trip location.
