JUDGE REPORT  mode=DERIVATION (re-review)  item=D78 revision 1  commit=d67991670d4989ad3e6944458527739a57113bf4 (branch claude/d78-marginal-stability; diffed against 601275c)
VERDICT: SOUND WITH LIMITS
All six required fixes are resolved in substance. The new W1 quadrature reproduces exactly and agrees with my own closed-form derivation. Four wording leftovers remain in places the revision did not reach. None of them changes a number or the scoped negative.

FIX-BY-FIX (diff 601275c..d679916, reports/turbmom_derivations.md)
 1. M5 / W1 B: RESOLVED. In E-k (l.~11348), the §5 M5 row, §6, §7.1, §10 and the header, M5 on M1-M4 is now marked "not evaluated". The extremum is reported on the M8 root only, as B = (ln 4κ − 1)/κ = −0.136 and −0.329. ln κ/κ is labelled as the undeclared illustrative family. I re-derived B by hand: W1 inner limit ν⁺ = ½ + ½√(1+4κ²y⁺²); with s = 2κy⁺, U⁺ = κ⁻¹[asinh s − (√(1+s²)−1)/s] → (ln 4κy⁺ − 1)/κ. This matches. The script's reference integral ln(1+κ²Y)/κ, and hence the B = q + ln κ²/κ step, is also correct. W1's inner limit matches common.py:58 and channel.py:124. Monotonicity of B in A is proven by sympy only for the illustrative family. For W1 it follows pointwise (ν⁺ increases with the damping factor), which I checked by hand. The text does not state it.
 2. Not-claimed list: RESOLVED. §7 now lists Malkus 1956, Sen & Veeravalli, M5 on M1-M4, the round jet and novelty over R&T, Lessen and energy theory. claims/D78.json coverage lists the same items.
 3. Screen-grade: RESOLVED, with one leftover (R2). "Mis-orders the jets" is gone. S 0.137 is stated as not used. The M2 free-shear numbers are labelled screen-grade in §5 and §6. No claim in D78.json uses M2 free-shear or os_solver numbers.
 4. Wording: RESOLVED, with leftovers (R1). These are now in place: "planar", the chosen-structure list replacing "depends on nothing" (§5 paragraph), "zero fitted constants", and the Galilean-invariant limit on E-d (text and JSON).
 5. Re_τ 2000 bracket: RESOLVED by qualifying it, not by refining it. "20-80×" and "falling" have been removed. The new 22-34× follows from the logged 0.0119-0.0176 against 0.38-0.41 (21.6-34.5×).
 6. Prior art and stale lines: RESOLVED. Malkus 1979, Ierley & Malkus, Iyer and Lessen have been added. R&T is marked as a relayed summary. F2 is now M2, the §1 "pending" line is fixed, and E-c's 15-20% is now marked as cited.

NEW CLAIMS, SCOPE OR NUMBERS: none found. The only changed numbers are B −0.136/−0.329 (from a rerun log) and the claims-file windows, now Mmodal 0.0115-0.018 and Menergy 0.75-1.07. Those windows are evidence tolerances drawn from the logged values (0.0119-0.0176; 0.7605-1.0621), not rule constants. No constant was chosen by looking at data. The ladder files in the diff come from main (b61d2a8, via merge d5a2f50), not from D78.

REPRODUCTION: I extracted d679916 with git archive to /tmp/claude-0/s/755704392552/scratchpad/d78r1 and reran turbmom_d78_exact.py and turbmom_d78_compare.py with OMP_NUM_THREADS=1. The output is byte-identical to the committed logs. Blob hashes of channel, channel2000, common, freeshear and loglayer (.py and .log) and of src/turbmom are identical to 601275c, whose runs I reproduced earlier. check_claims.py shows no D78 failure. The only failure is D76, from the archive's missing history. `--write` regenerates claims/index.md identically.

REMAINING REQUIRED FIXES (wording only; they do not block the ledger entry)
 R1. Leftovers of fixes 4 and 5. In the §5 table, l.11395 and l.11396 (M1, M2 at 2000) still give "converged N 160/220" with no coarse-grid qualifier. l.11403, the M8 "depends on" column, still says "nothing else", which contradicts the corrected paragraph. l.11420 still says "κ ≈ 0.005-0.018" without the qualifier.
 R2. Leftover of fix 3. l.11490: "So none of these conditions can be posed as one rule over wall and planar free-shear flows" follows directly from the screen-grade modal mixing-layer statement. For the modal conditions, the committed wall results alone already support this.

WHAT THE RESULT MAY CLAIM
- Within L_mol, L_ev0 and L_ev1 (linear, parallel, modal or energy): B is invisible to Galilean-invariant growth-rate and energy conditions on a pure log layer (exact).
- In W1, the extremum on the M8 root gives B = (ln 4κ−1)/κ, which is −0.14 or −0.33.
- In W1 and W2′ at Re_τ 180-550, modal neutral members have κ 0.012-0.018 (TS boundary).
- Log-layer energy κ is 0.624 or 0.564, with zero fitted constants and with the operator, criterion, wall condition and the ν→0 limit chosen.
- Channel-family energy κ is 0.76-1.06.
- There is no energy-neutral state for the planar mixing layer (exact) or for the plane jet and plane wake (numerical witness).
- WKB marginality is empty.

WHAT IT MAY NOT CLAIM
- That marginal stability cannot set κ or B.
- Any result for M5 on M1-M4.
- B = ln κ/κ for W1.
- Anything about the round jet, pipe, Couette flow, boundary layers, other families, Malkus's own construction or anisotropic operators.
- Any free-shear modal number (screen-grade) as evidence.
- A modal κ at Re_τ 2000 beyond a coarse bracket, or the absence of a second neutral member there.
- Novelty over R&T, Lessen or classical energy theory.

NOT CHECKED: the literature, including the newly added prior-art items (no PDFs read); os_solver.py internals; and I did not rerun the unchanged scripts (hashes only).
