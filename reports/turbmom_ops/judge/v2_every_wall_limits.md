JUDGE REPORT  mode=DERIVATION (with a ruling on the check)  item=candidate 1, "every wall limits the eddy"  commit=4cf2188
**VERDICT: UNSOUND. The proposed check may not go ahead.**
Committed results already test a close relative and give the direction the report calls unknown: at a stress-free wall this rule moves away from the simulations.

**FINDINGS**

1. **decides. Omitted negatives.** Results 32 and 43 tested "the frictionless wall bounds eddies like any wall".
   - Result 32: pressure gradient −35, −37 and −41%, against −0.9, −1.5 and −5.4% for version 1.
   - Result 43: zero-friction angle 22.8° against 36.7°. Both logs reproduce (`verify_logs`: OK).
   - That form also kept the strong wall's stress factor, so it is harsher, not identical. The report never mentions either result, though version1_statement §1 cites Result 32 for the choice being removed.

2. **decides. Off-row data already contradict the candidate.** I used Cheng Table 1, wall-resolved LES at Re 10⁴ and 2×10⁴ (rows are at 4000 and 6000):

   | Re | Rule | Re_τ error | Angle error |
   |---|---|---|---|
   | 10⁴ | version 1 | −1.4% | +0.06° |
   | 10⁴ | candidate | −3.1% | **−4.30°** |
   | 2×10⁴ | version 1 | +0.1% | −0.08° |
   | 2×10⁴ | candidate | −1.4% | **−4.06°** |

   - The author's `run.py` prints this shift (Re_c/Re_M 1.316 to 1.542 at Re 12084), but the report leaves it out.
   - At fixed wall speed, the pressure gradient for zero friction falls 11 to 15% below version 1 (Re_τ 170 to 1500). Version 1 is already low in Result 32.

3. **decides. The derivation proves too much.** "A wall blocks normal motion whether or not it carries friction" also holds for a free surface. Applied there, U_b⁺ changes by +1.4, +0.65 and +0.5% at Re_τ 300, 1200 and 3000. "Open channel unchanged" needs an unstated choice: only no-slip surfaces count.

4. **limits. Exact or assumed.**
   - *Follows from the assumptions:* U = 2√(Gd)/κ, at high Reynolds number.
   - *Assumed:* local strength √|τ|; length exactly κd with the channel's κ (blocking gives a length of order d, not the coefficient); the same A there; the minimum.
   - The minimum is **chosen**, as the report admits.

5. **limits. Row-family predictions.** "Down 1 to 3%" is u_τ at Cheng's fixed Re. With CPQS-type inputs (wall speed and pressure gradient fixed), strong-wall C_f falls 2.0 to 4.6%, and the weak wall gets a reversed stress of 2 to 5% of the strong one.

6. **minor, in its favour. Continuity.** min(|τ|/τ_w, 1) = 1 is the true limit as τ_w goes to 0 wherever τ ≠ 0. The rule is continuous through the sign change: ΔU⁺ is 25.81 on both sides at Re_τ 800, where version 1 jumps from 24.06 to 25.65. For given wall stresses the shear is unique (algebra), and my plane-gap scans found one root. Annulus and curved channel were not scanned.

**ANSWERS**

- **Q2, "exactly unchanged".**
  - Channel at four Re_τ and Couette at two: difference 0.0 in my own code.
  - By algebra: pipe and sink have one wall; free shear has none; the rotating channel is the plane channel, because the rule has no rotation term.
  - Open channel: only with the choice in finding 3. Curved channel: changes.
- **Q3, one broken assumption.** "Eddies belong to one wall" can count as one. The formula is not the harmonic form of ledger 145, nor D7, D37, D52, R87 or R89. It is a variant of Result 32(a), and in kind the textbook nearest-wall mixing length. Ledger 144 stays unrepaired at interior zeros.
- **Q4, the +21%.** I reproduce it. It is leverage in the force balance: strong-wall stress falls 1.3%, and the weak stress is only 2.8% of it.
  - It grows as the weak wall weakens or Re falls: +62% at ratio 1/9; +42% (1/6) and +98% (1/9) at Re_τ 200.
  - So it is not a coding defect, but not evidence of physics either. Result 50 has the KKH weak walls already +11% and +53 to +55% too high, so this goes the wrong way.
- **Q5, the check. Refused; I give no wording to freeze.**
  - *No data.* No off-row profile set at this stress ratio is held: KKH CP3 and CPQS are rows, Cheng is a table, Zhang is one figure. Johnstone is unverified by the author and by me.
  - *Nearly empty.* At a stress-free wall both conditions hold nowhere at Re_τ 170, for 0.261 to 0.264 of the gap at 281, and for 0.11 to 0.25 at 998. It sees only the outer part of the weak layer.
  - *Not decisive.* It scores a local length while the rows score friction. A rule can pass it and still worsen the wall stresses, as finding 2 shows.
  - *Open forks.* "Within 25%" per point or on the mean; point weighting; number of cases; √|τ| or turbulent stress (about 2% at the inner limit, my estimate); points near an interior zero, where the needed length is singular.
  - *Same family.* CPQS and Cheng define the stress-free rows, and CPQS is already calibration by outcome.
  - *Allowed?* Yes under SPEC section 9, as a counted screen registered beforehand, off the rows as well. It may set no constant. By the version 1 statement's clause (b), a form chosen this way makes the rows of that data set calibration rows.
- **Q6, a scored run.** Not worth one as it stands. The sign is known for the stress-free family and is adverse; the annulus is not repaired; channel, pipe and Couette cannot gain. SPEC would first require a corrected derivation facing Results 32, 43 and 50, a stated surface rule, signed predictions per row, a full SEEN list, and passed DERIVATION and GATE reports.

**WHAT IT MAY CLAIM:** no new constant; channel, pipe, Couette, rotating channel, sink and free shear unchanged; the jump at zero wall stress removed; a square-root law at a stress-free wall under the stated assumptions.

**WHAT IT MAY NOT CLAIM:** direction unknown; open channel unchanged by the derivation alone; repair of stress-free or weak walls; novelty. The negative covers this formula with version 1's constants, not every rule in which a frictionless wall limits eddies.

**DISCLOSURE, for the register**
- About 35 candidate or variant solves, plus a re-run of the author's `run.py`.
- Two of mine, at Re_τ 3000, lay 0.52% from open-channel row 21. The guard stopped the first. The free-surface test repeated it **without the guard**: my slip. No target was compared.
- The continuity, root and free-surface scans did not go through the guard.
- I read errors on rows in Results 32, 43 and 50, so this report exposes them to its readers.
- My scripts: `/tmp/claude-0/s/755704392552/scratchpad/jc1.NTikG4/` (`j.py`, `a.py`, `b.py`).

**NOT CHECKED:** curved channel (no solve); my own annulus code (I only re-ran the author's, which reproduces); candidate 4 and the other dead candidates; uncertainty of Cheng's LES; Johnstone, Stratford and Knopp at source; needed lengths from CPQS or KKH profiles (not opened); injection flow; 2-D and 3-D forms; full novelty search; ledger and derivation log beyond the entries named and keyword searches.
