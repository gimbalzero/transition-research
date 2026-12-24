JUDGE REPORT  mode=AUDIT  item=principle-c1r, scored run of the seven fully rough rows  commit=3ba5e73

**VERDICT: UPHELD WITH LIMITS.** The run is the frozen one. Every value, status, verdict and count reproduces. The limits: two of seven error predictions missed, the two passes separate nothing from S-A, and the versions table lacks a count that SPEC requires.

**FINDINGS, most serious first**

1. **limits. The channel prediction failed.**
   - The freeze page says any error outside its range "is reported as a miss of the prediction, whatever the row's verdict". Both channel errors are outside, with the opposite sign: -0.564 and -0.750, against +0.2 and +0.1.
   - Only the two channel rows had any claim to blindness, since the pipe part was declared not blind. So the README's "right on all seven verdicts" must not lead without that. No listed verdict-level falsifier fired: no pipe passes, no pipe error changes sign, and 6.65% at R/k_s 252 is below 8.68% at 15.

2. **limits. The two passes don't discriminate.**
   - S-A passes the same two rows, with -0.662 and -0.758. k-omega and SST miss both.
   - The passes use 71% and 84% of a limit that is the source's 5% doubled. With the undoubled 5% (0.399 and 0.445) both would fail.
   - S-A also passes pipes 126 (+0.7%) and 252 (-1.0%), which this version misses by 5.6% and 6.6%.

3. **limits. `versions.md` line "1r" omits a required number.** SPEC section 9 wants the passes on rows that at least one reference model fails. From the committed answer files I get:
   - **26 of 108**, of which 21 are its own calibration rows. Version 1 had 24, of which 19.
   - Passes that all three standard models miss: 5, unchanged. Both new rows are S-A passes.

4. **limits. Why the references are higher.** I worked this out from the profile file before reading the author's explanation (973649ab).

   | Averaged over 0.2-0.3 H | Re_tau 750 | 1000 |
   |---|---|---|
   | reference, expected / actual | 7.25 / 7.99 | 8.00 / 8.90 |
   | rough simulation below the source's fit (0.2 allowed) | 0.54 | 0.73 |
   | smooth simulation below the log law, expected / actual | 0.39 / 0.19 | 0.36 / 0.19 |

   - **The author's split is right:** 0.54 + 0.19 and 0.73 + 0.16. Their script reproduces its log.
   - The main error is using a shift read at one height as if it held in the window. The printed shifts are met only at about 0.57 H and 0.43 H.
   - **It is no fault of the run or of the row's construction.** SPEC section 4 defines this window, and the row's note already said the authors' number is a different measure.
   - **Two things their text leaves out:**
     - *Much of the fall with height is not special to the rough wall.* The smooth simulation also climbs away from the log law, from about -0.2 in the window to +0.34 and +0.38 at 0.8 H. Smooth minus rough falls only 0.12 and 0.17 across the window. From 0.2 to 0.8 H it falls 0.30 at 750, but 1.08 at 1000. The large fall at 1000 lies mostly above the window and is unexplained.
     - *A misplaced zero plane can't explain most of the fall higher up.* Its effect dies off as 1/y, so it would need a shift of the order of the roughness height or more. Inside the window it could: about 0.03 to 0.04 H would remove the fall. Raising the origin by 0.032 H lowers the references by 0.37 and 0.40, towards the rule. The source states d to 5%, which is about 0.06 in dU+.
   - So the fall is no evidence that the rows are wrong. It shows that the reference depends on window and plane by a few tenths. It gives no ground to move a centre.

5. **minor. An unresolved definition.** `rough_zero_planes.md` says the source's Re_tau uses H - k_md. The row builder divides (y-d)+ by Re_tau as if it used H. The files' last points (0.913 and 0.919 of Re_tau) fit H (0.908 expected) better than H - k_md (0.967). If H - k_md were right, both references would fall by about 0.19 to 0.20. No verdict would change.

6. **minor. R/k_s 126.** The rule is correctly applied: with a 0.46% lower centre the error is -5.13%, still a fail, so it is not "undecided". Neither README nor page states this outcome.

7. **minor. Permission and order of opening can't be checked from the repository.** The permission file lies outside it by design. The records commit (02f7b11, 11:20:11) precedes the publication (3ba5e73, 11:21:08), but the order of opening rests on the author's word.

**1. Gate conditions**

| # | State |
|---|---|
| 1 | met: empty run list in 8596740 |
| 2 | met: the 83 entered, M = 666 |
| 3 | met: table of predictions unchanged since 009438f, also in 973649ab |
| 4 | met: text stands above the tables |
| 5 | met: five blobs identical at 009438f, 8596740 and 3ba5e73; version 1, runner, scorer, adapter and row files unchanged since 19a3702 |
| 6 | met as far as visible: 14 lines, 7 starts and 7 written, attempt 1, one output directory, no failure. All seven record hashes match the list. Permission not seen |

**2. Re-solve**
- At 8596740 all seven records are identical to the committed ones, field by field. Rebuilding the answers gives a byte-identical `answers.json`; the page differs only by the text added above.
- My own method (adaptive quadrature and root search, no repository code) agrees within 7e-6 relative in the pipes and 2.2e-4 in dU+. That is the 400-interval grid error. All seven verdicts are the same.
- No row was held: the largest Newton correction is 1.8e-12, against 1e-5.
- `verify_logs.py`: the check and prediction logs both reproduce.

**3. Counts: all confirmed**
- 32 of 115; 21 of 63; 11 of 52; 31 of 110 wall and 1 of 5 free shear.
- S-A 14, k-omega 9, SST 11 on the 52; 6, 3, 3 on the 13 roughness rows.
- First edition 29 of 117: I confirmed that the seven rows have the same centres and limits in both editions. The 27 is taken from version 1's published page.

**5. Exact corrections**
- **README, first bullet:** "The prediction gave all seven verdicts, but the pipe part was not blind, and it **missed** on both channel rows: errors outside the stated range, with the opposite sign. The rule's own numbers came out as predicted (7.42 and 8.15). The references are 0.74 and 0.90 higher than estimated, because the source's one-height fit was used for the benchmark's window (0.54 and 0.73) and the smooth simulations were put too low (0.19 and 0.16)."
- **README, add:** "S-A passes the same two channel rows, with errors of -0.66 and -0.76." And: "R/k_s 126 fails also with a 0.46% lower centre (-5.1%)."
- **versions.md, line 1r, add:** "26 of 108 that at least one standard model misses, 21 of them its own calibration rows; 5 that all three miss, as in version 1." Replace "audit pending" by this verdict.
- **Freeze page, "After the run" (973649ab):** say that the smooth simulations also leave the log law with height, so the fall to 7.4 and 7.5 is not all due to the rough wall, and that smooth minus rough falls by 0.12 and 0.17 inside the window.
- `page.md` contains nothing false. It needn't be republished.

**6. What the pipe miss supports**
- **Supported:** with this kappa, B_s, k_s, plane and outer flow, the bulk velocity is too high by 0.49 to 0.65 u_tau in all five pipes (0.535, 0.587, 0.579, 0.490, 0.645 from R/k_s 15 to 252). There is no clear trend with roughness. The rows scatter by -0.8 to +1.2% about Nikuradse's law, so the miss of 2.8 to 4.3 limits is neither scatter nor numerics.
- The miss equals an intercept of 7.86 to 8.01 in place of 8.5. That is arithmetic, not a measured B_s, and may not be used to set one.
- **Missing:** anything that separates B_s, k_s, the plane, kappa and the outer flow. These rows give friction only, with no velocity profile. They are now seen, so agreement of a later version with them is no test.

**WHAT THE RESULT MAY CLAIM:** "principle-c1r passes 32 of 115 rows, final check not run: 21 of 63 calibration rows and 11 of 52 others (S-A 14, k-omega 9, SST 11). It passes 2 of 13 roughness rows, all calibration rows; six cannot run. All five fully rough pipes miss, with friction 5.6 to 8.7% too low."

**WHAT IT MAY NOT CLAIM:** a successful or blind prediction of the channel rows; evidence for or against the wall form alone; failure of the outer flow; progress outside the calibration list; better than S-A on rough walls; that either channel row is faulty.

**DISCLOSURES:** I knew the seven centres from the published page. I solved only these seven rows. My count script loaded the committed answer files, which include the two held-back rows' reference-model results; I excluded those rows from the counts and printed none of them. An early unfiltered print of row data was limited to the rough-wall rows. My worktree is removed; nothing was committed or pushed.

**NOT CHECKED:** the source papers at first hand, including L_z, d at 750 and 1000 and the Re_tau definition; Nikuradse's scan; the full test suite; a second processor class; version 1's smooth rows (not re-solved, identity rests on unchanged files and the gate); the 27 of 117; whether M = 666 is complete.
