JUDGE REPORT  mode=AUDIT  item=B1D target consistency  commit=76f0e7b
VERDICT: UPHELD WITH LIMITS
The Corenflos Couette-type rows do contradict the Couette rows. Two Corenflos errors are too coarse or depend on the control, and a contradiction with KKH was missed.

FINDINGS
1. **[decides] The Couette-type contradiction is real.**
   - Re is defined the same way (half wall speed, half gap, 2475). My extrapolations from the lowest Couette rows (Re_c 3000) give Re_tau 143 to 144. Reaching 114.8 needs Re_tau ~ Re^2.05; the rows show 0.83 to 0.92.
   - A source-only check agrees. U+ cannot exceed y+, so the fixed wall's first two points need u_tau at least 11.7% and 9.2% above the table. A 0.1 mm position error moves the first by about 10%.
   - The small pressure gradient changes u_tau by a few percent, not 25%.

2. **[limits] Couette-type moving wall: "15.6%" is not a measurement.** Inverted point by point against DNS, the profile gives -9% at y+ 7, rising to +27% at y+ 46. No single u_tau fits. The page's "13 to 25% higher at both walls" holds only for the fixed wall.

3. **[limits] Poiseuille-type moving wall: "14.2%" is half control error.** Stress changes sign about 32 wall units from this wall, but the control is a Re_tau 180 channel. With KKH CP1, whose stress profile matches, the same fit gives -6.9%. The fixed wall becomes +5.5%, the intermediate +1.1%.

4. **[limits] Missed contradiction: Corenflos against KKH.** The page says "can't tell", using wall speed only. I carried KKH to Corenflos' flow rate and speed ratio:
   - Intermediate, fixed wall: 149 to 150 against 139.6 (+7%, gap about 4.7).
   - Poiseuille-type, fixed wall: 153 to 154 against 143.55 (+7%, similar gap).
   - Poiseuille-type, moving wall: about 4% the other way; KKH CP2's own 8.4% error weakens this.

5. **[limits] Validity as a 1-D row is doubtful.**
   - Equal wall stresses require Re_q = 4950; the table has 4800. Centre velocity is 0.47 U_w, not 0.50.
   - Stations 4 and 5 are only 3.4 gaps apart, so their agreement is weak evidence of developed flow.
   - Incomplete development may explain part of the gap to the Couette rows, but not a near-wall profile that disagrees with its own u_tau.

6. **[minor] The Poiseuille control is sound.** Three routes put the tabulated u_tau 2 to 5% low.

7. **[limits] Stress-balance uncertainty is not stated.** Changing the fit window gives, for Couette-type, -7 to +6% (fixed) and -14 to +1% (moving); for Poiseuille-type, +2 to +5% and -8 to -2%.

8. **Overrides.**
   - Couette rows: the recorded verdict must stay "contradictory", since g - u = 1.11. In substance I agree it is not shown: a quadratic in ln Re fits all six at 0.82.
   - Supersonic: "can't tell" is right, but the committed bridges were replaced, so the committed test was not run.

9. **[limits] Superpipe with pipe DNS: contradictory, narrowly.** Local interpolation, with no global law, gives U+ gaps of 1.7, 1.8 and 2.2% against summed limits of 2.0, 1.6 and 2.1%.

10. **[minor] Order.** Criteria were committed 3 min 48 s before results. Git cannot show nothing was computed first. The key number (near 144) was declared as known.

11. **[minor] Independent pass, F4 excluded.** No other contradiction found. Rotating-channel walls match their means. The least curved channel's mean C_f (0.00423) matches the channel law (0.00424), so "can't tell" was too cautious.

12. **[minor] Files.** All eight match the archive number for number. Source, licence (CC BY-NC-SA 4.0) and changes are stated; NOTICE excludes third-party data. Adequate.

LIMITS

| Row | Now | Source-only stress route | If a wall law is admitted | KKH |
|---|---|---|---|---|
| Fixed, Poiseuille-type | 1% | 3.9% | 4.7 to 5.5% | 7% |
| Fixed, intermediate | 1% | 1% (floor; route 0.7%) | 1 to 1.1% | 7% |
| Fixed, Couette-type | 1% | 1.1% (11.7% with the U+ bound) | 13.4% | none |
| Moving, Poiseuille-type | 1% | 5.6% | 6.9 to 14.2% | about 4% |
| Moving, Couette-type | 1% | 2.4% | 15.6%, ill-defined | none |
| Superpipe 4af, 8f, 11f | 2.2, 2.2, 3.2% | unchanged | - | - |
| Pipe DNS; Couette | 0.5 to 0.9%; 1% | unchanged | - | - |

**Does SPEC already require this?**
- Its principle does: a reference cannot be sharper than its self-consistency. Its text counts only routes printed by `turbmom_b1d_targets.py`, which prints none for Corenflos. Adding the stress route follows the KKH precedent but still amends a frozen limit.
- A wall law is outside knowledge, not "the source's own numbers". Admitting it needs a new decision.
- Part b needs a source within 2% of the row's parameter. KKH CP3 is 1.2% away in wall speed but 3.3% in flow rate; SPEC does not say which counts. Read by wall speed, KKH CP3's own limit also rises to about 7%.
- The Couette rows are outside 2%, so part b does not apply. SPEC-derived limits therefore do not remove that contradiction.

MAY CLAIM: the Couette-type rows cannot be met together with the Couette rows at present limits; Corenflos' friction velocities are not good to 1%, except possibly the intermediate case's agreement with itself.
MAY NOT CLAIM: 14.2% or 15.6% as measured errors; a cause (low X-wire stress); that the Couette rows conflict physically.
NOT CHECKED: Corenflos' thesis and paper; KKH's paper; hot-wire corrections; supersonic transforms; sink-flow, roughness and free-shear sources. No scores, run1 or F4 data opened. The script reproduces (verify_logs OK). My calculations were uncommitted scratch scripts.
