# Judge DERIVATION on D70 rev 2 (T2′, at 2b55534), stored verbatim

JUDGE REPORT  mode=DERIVATION  item=D70 rev 2 (T2′)  commit=2b55534

VERDICT: UNSOUND

T2′ answers most earlier findings and its rivals now make distinct positive predictions. But three forks in the construction are still open, and between them they decide most cells, or stop the run. So two implementers could reach different verdicts.

FINDINGS (most serious first)

1. **Z_off6 is undefined outside the overlap of the DNS and LES** (derivations.md, §9.4 "Z_off6 is the mean of DNS and LES"; §9.9 item 3).
   - The two R0 sets overlap only for end Re_θ of about 1450–3300 (DNS starts 670–3030; LES starts 1376–8183).
   - The cells outside that overlap are: R1 (about 490–505), R2 b1n (1325), R3 (4499, 5503), R4 (about 8500), R5 m18n (about 3950), and the Z5 flag at 1000.
   - Reading A uses the single dataset that exists there, so those cells are classified. Reading B says "mean undefined", so they are I, which gives fewer than 5 classified cells and NO VERDICT.
   - Also unspecified: how Z_off6 is interpolated in Re_θ between R0 points, and how c_f,t is extrapolated past the last LES station (8183). Under the momentum-integral rule that run ends near Re_θ 8700, and R4 needs that range.

2. **x₀ = 600.6 and x₀ = 1500 are not Bobke profile stations.**
   - The npz holds profiles only at idx stations: 596.2/610.8 and 1489.7/1504.4. `_apg_inflow` takes the nearest station.
   - "`_apg_inflow` with x₀ as a parameter" leaves open which profile is used (nearest station or interpolated) and which x₀ sets x_end. The R2 ends, 718 and 734, are computed from 600.6.

3. **The grid conflicts with C1.** "ymax = 77 δ₉₉(x₀), which is Bobke's 4e5 ν" is not exact at x₀ = 347: it gives 3.97e5 for b1n and 4.24e5 for m18n. A literal reading changes the grid, and C1 (0.01 points) can then fail, which by §9.7 halts T2′.

4. **Predicted cells that do not follow from the rival as stated:**
   - **Z0g.** It is stated as a memory of "≥ 32 δ". The design measures distance as ∫dx/δ₉₉, which I recomputed from the data:
     - R2: b1n starts at 32.1 and ends at 37.5; m18n 29.9 → 34.6.
     - R5: starts at 59.5 (b1n) and 51.5 (m18n).
     - R4: 43.5–48 (the "?" cell).
     So the R5 N needs an upper bound of about 51 δ that is never stated, and the R2 D sits on the bound. The table implies a window of roughly 38–51 δ, not "≥ 32".
   - **Z0g's R0 = N is not derived.** A memory of at least 32 δ "behind any inflow" also reaches the low-Re_θ ZPG DNS and LES stations (about 34 δ at Re_θ 670, by my estimate).
   - **Z1's R1 = N** needs F to vanish at β ≤ 0.24. That β dependence is no longer stated (rev 1 had "β ≳ 1"). R1 is the only cell separating Z1 from Z0t, and it needs a u_x extrapolation below R0's range.
   - **Z2s and Z7 at R4 = D** rest on Coleman's β and Δβ₆, which §9.8 lists as not checked.

5. **The R0 flag is treated as exclusive between rivals, but they are not exclusive.** Every APG rival is assigned R0 = N. Z5 (a ZPG dip) can coexist with Z7, because E already subtracts Z_off6. If both hold, the outcome is NEGATIVE ("none of the listed"), which mislabels a defined case.

6. **The bands are only partly derived** (rev 1 judge, finding 5, partly unanswered).
   - The 6 comes from a SEEN Bobke calibration, and the 3 has no basis.
   - These are not carried into the thresholds:
     - the numerical error allowed by C3 (up to 2% of C_f, about 2 points);
     - the DNS/LES spread allowed in Z_off6 (up to 2 points);
     - the Bobke LES momentum-integral residual in x 400–700 (mean +0.12 to +0.20, turbmom_d69_x600.log). That region is where R2 sits.
   - σ_t is a smoothness residual, not a target spread. So prediction, target spread and numerical error are not separated.

7. **Blindness:**
   - Declared and acceptable as limitations: R5 is partly previewed by the x0900 log (§9.1, design SEEN; Z7's −8 to −12 is calibrated on it), and R2 continues D69's x₀ = 523 run.
   - I found no committed model march at x₀ = 200.7, 600.6 or 1500, nor any model run on Rkein or Coleman. The only scripts reading those data are diagnostics and sketches.

8. **Stale text:**
   - §7 (line 8195): "T2 (§8) is frozen for that".
   - §4 B-i (line 8094) ends on a dangling "So the lag shortens l,".
   - Ledger #87 still points to "Z0–Z3 in #90" and still rests on the x ≥ 1500 contrast that §9.1 declares confounded.

Earlier findings:
- Report 1: all answered.
- Report 2:
  - Answered: findings 1 (pairwise differences now ≥ 2 cells, no 7/8 fork), 2 (in-run R0) and 3 (Z0 now has positive D cells).
  - Finding 4: answered except the new forks in items 2 and 3 above.
  - Finding 5: partly answered (item 6).
  - Finding 6: residual text in item 8.
  - Finding 7: answered.

Data: all exist.
- Bobke npz files: U, uv, Cf, β, Reth.
- Rkein: profiles in y⁺/U⁺ with uv⁺ at 91.125, 178.875 and 310.0; evolution.csv.
- Schlatter–Örlü .prof files: uv⁺ and dU⁺/dy⁺.
- Eitel-Amor: profiles with dUdy_plus and uv_plus; cases.csv with c_f.
- Coleman C: surface file and a column at −3.9987.
- Checked numbers: x_end −1.636 = x_sep − 0.5 δ₉₉.₅(−4); R1 and R2 Re_θ and x_end; the R3 Δβ₆ inputs.

WHAT IT MAY CLAIM (once fixed): T2′ as an assumption test of ledger #90 only. It separates Z0t/Z0g/Z1/Z2s/Z7/Z5 on the frozen cells, with the limits in §9.8.

WHAT IT MAY NOT CLAIM:
- Any law.
- Separation of Z2s from Z3.
- Separation of a long rising-β memory from Z7 or Z0g.
- Blindness for R5 (Z7) or R2.
- That NEGATIVE excludes the rivals in combination.

NOT CHECKED:
- No outcome computed, by instruction.
- Whether C2 passes on the Coleman column (near-wall resolution).
- The Bobke trip location; Coleman's inflow method; the primary papers.
- turbmom_d70_t2p.py does not exist yet. turbmom_d70_apriori is unchanged since 127c69c, so I did not re-run it.
- Other branches and worktrees beyond a grep.
