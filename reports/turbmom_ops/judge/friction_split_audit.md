JUDGE REPORT  mode=AUDIT  item=friction split  commit=09f77f9
VERDICT: UPHELD WITH LIMITS for (a). NOT UPHELD for (b) "whatever the cut" and for (c).

The arithmetic is right and reproduces. But the "-2" depends on stopping the high-Re comparison near y+ 40, and it is largely Reynolds-dependent itself.

FINDINGS

1. **decides (b).** "Everything else" is stable only for cuts at about y+ 25 to 60. I ran the committed `split()` with other cuts (own reference, difference definition):

| cut y+ | ch 150 | ch 109 | pipe 181 | pipe 361 |
|---|---|---|---|---|
| 15 | -1.3 | +0.9 | -0.2 | -2.0 |
| 40 | -2.4 | -2.3 | -1.9 | -2.0 |
| 60 | -2.0 | -1.7 | -1.4 | -1.7 |
| 100 | -1.5 | -0.1 | -0.8 | -1.6 |
| full height | -0.5 | +0.1 | 0.0 | -1.0 |

   - It is not forced by construction: the outer part (-3.7 to -3.9) is a measured error.
   - The likeness across flows is partly built in, because "standing" is one reference curve reweighted.
   - Full height matches the outer flow at equal y+. That is debatable, but no less so than leaving it unmatched.

2. **decides (c).** The -2 is not shown to be a constant-stress error.
   - Version 1's whole error at the references is only -0.1% (channel 5186) and -1.0% (pipe 1000).
   - So about -2.2 (channel 150) and -1.0 (pipe 181) of the "rest" appears only at low Re.
   - friction_split_second.md lists this as not checked. direction_two_walls.md:129 still says "must" and "needs two repairs together".
   - v2_low_re_damping.md:328 already says wall layer and core "can't be separated there" for channels 109, 150 and pipe 181.

3. **decides (c).** The supporting example is selective. S-DAMP-4 left -2.0% at channel 150, but -0.2% at channel 109 and -0.6% at pipe 181 (-2.5% at pipe 361). It is no exact repair, but it does not show "about 2% low in each".

4. **limits (c).** Feedback is small, but the repair's form matters. I put the low-Re correction into the length instead of the shear and re-solved friction:
   - correction stopped at the cut (30 to 60): -1.3 to -2.3 remains;
   - correction held constant beyond the cut: -0.8 to -2.7 remains.
   The sign survives; "about 2%" does not.

5. **limits (a).** The sign is robust.
   - Channel 150: 4.3 to 5.5 for cuts 15 to 100, 3.5 at full height; always above the whole +2.95.
   - Channel 109: 7.4 to 10.6, below its whole +8.3 at cut 15 and level with it at full height. Her linear ratio definition gives 9.6.
   - Pipe 181: 4.7 to 6.8, level with its whole at full height.
   - Pipe 361: 0.3 to 1.6, not resolved from zero.

6. **limits (a, b).** The +-1 is one assumed shift (0.017, y+ 10 to 40).
   - It omits the reference's error, y+ below 10, and the definition.
   - With the total fixed, it moves "everything else" by the same amount the other way, so -2 is also +-1 or worse.
   - Plain-channel sources differ by 3.1% in C_f. Both low channels are one laboratory's; both pipes and their reference are one group's.

7. **limits. The missed line.** It is reported openly and the miss stays recorded.
   - The explanation is post hoc but verified: the ratio moves 5.32 to 5.12, the linear factor moves it to 5.00.
   - Status: arithmetic replicated; C1 missed; C2 and C3 held within pre-chosen cuts of 30 to 60. Not "confirmed".
   - Line and numbers were committed 14 seconds apart (16:29:08, 16:29:22). Git shows their order, not that the line preceded the computing.

8. **limits. Row guard.** The second script bypasses it.
   - `brentq` always evaluates its bracket ends. For channel 150 the upper end is Re_tau 188.1, **0.95% from row 0 (186.34)**. The guard sees only start and answer and prints "clear".
   - Its docstring requires search points to be compared. The near-wall reference evaluations are not passed either; I found none within 2%.
   - No row value was printed, compared or used, so the numbers stand. "No row" and the "50 solves compared" total are incomplete.
   - Clara's three solves are clean.

9. **minor.** versions.md:47 still says "hidden by the opposite error beyond y+ 40". "Exact split" is exact only after definitions are fixed.

USABLE AS A TARGET?
- The simulated shear on these channels and pipes is usable: they are on the calibration list and off the rows. A fit still needs its gated plan.
- The split numbers are version 1's own errors: a diagnostic, not a target. In particular, -2 may not be aimed at or compensated.

WHAT THE RESULT MAY CLAIM
- (a) "With the cut at y+ 30 to 60, version 1's near-wall shear deficit beyond its high-Re error costs about +5 (+-1, source shift only) in C_f at channel 150, more than the whole +3; about +10 at channel 109 and +6 to +7 at pipe 181. At pipe 361 it is not resolved."
- (b) "For those cuts the remainder is -1.4 to -2.6. It depends on the cut and on how the outer flow is matched."
- (c) "Removing only this near-wall part, with all else unchanged, would leave friction roughly 1 to 2.5% low. Whether the remainder is a constant-stress shape error or a low-Re effect is open."

WHAT IT MAY NOT CLAIM
- "Whatever the cut"; "exact" without the definitions; "must"; that two repairs are needed together; that S-DAMP-4 confirms it; a cause; any statement about annuli or scored rows.

RAN: both scripts reproduce their outputs identically, using Iwamoto files found in the shared scratch folder (`kas`). They are not in the repository, so the channel numbers cannot be replayed from it alone. My runs repeated the 188.1 evaluation.

NOT CHECKED: Iwamoto and El Khoury at source; their averaging errors; the origin of 0.017; whether the second script was truly written unseen; `verify_logs.py` (I compared outputs directly).

My scratch directory is removed; the worktree is unchanged.
Miriam
