# Rows touched by the old low-Reynolds screens

*Nadia, 2026-12-23. Reading and arithmetic only: no old script was run and nothing was solved ([script](low_re_unguarded.py), [output](low_re_unguarded.txt)). I wrote none of these scripts. They and their outputs are unchanged.*

**Result.** One choice leaned on a row that had not been declared for it: **S-DAMP-4 (`low_re_refit.py`) fitted its constant A partly on the channel at Re_τ 1000.5, which is open-channel row 19.** The form failed and is closed. The other scripts met rows without a choice resting on them.

## What was declared, and when

The S-DAMP runs were made on 2026-12-22 between 21:47 and 22:00 UTC, by the commit times; `low_re_channel.py` ran the same day, before them. The row guard came later (889c4b8, 2026-12-23 09:05:48).

| Row | Before the runs | Named as a twin for later fits |
|---|---|---|
| plain channel, pipe (0 to 16) | **yes**: calibration list, SPEC section 9 (dd139cb4, 2026-12-22 04:08:51) | |
| open channel (17, 19, 22) | for **version 1** only, because of its exponent ½ (`constants/calibration/principle-c1.json`, 18cfdc30, 2026-12-19 00:22:25) | near fitted channels: 71ee2a0, 2026-12-23 07:58:18; all six: 9eb26b5, 09:16:56 |
| annulus 0.99 (28) | **no** | 9eb26b5, 2026-12-23 09:16:56 |

- **Version 1's own fit** (same file): κ, A and p on the plain channels at Re_τ 550, 934, 2000 and 4179, the exponent ½ on those and 186 (0.42, rounded), q on the pipe at Re_τ 1132. Not on the channel at 1000.
  Row 19 is named there as "open channel, Re_τ 994", since 18cfdc30. It was not fitted: open-channel errors were printed in the scan that preceded the choice of ½.
- **SPEC already said** that a version keeping a number of an earlier version keeps its calibration rows. The driving-eddy form keeps version 1's κ, p, q and exponent, so as a version it would have had to count the open-channel rows anyway. That does not declare row 19 for the fit of A: the page calls that channel "off-row".
- **SPEC also said** "No candidate is solved on a row in the 1-D solver before it is scored". The exception for a gated fit came on 2026-12-23 at 09:30:03 (414a15f). S-DAMP-1, 3 and 4 solved candidates at row 19, whatever its label.

## Flow by flow

Friction searches run from 0.7 to 1.4 times the starting Re_τ (0.8 to 1.2 in `low_re_channel.py`). "Clear" means no row within 4%. Search ends are estimates, good to 1 or 2%, so a range is given.

| Script | Flow | Nearest row within 4% | Declared before? | Outcome there |
|---|---|---|---|---|
| `low_re_eddy_damping` (S-DAMP-1) | channel 109 | search end: row 28, 2.6 to 3.9% | no | none kept |
| | channel 150, pipe 181, channel 10000 | clear | | |
| | **channel 1000, line L4** | **row 19, 0.4%** | version 1 only | printed (−0.73% from version 1), compared with a limit, not with data. Line held |
| `low_re_driver_damping` (S-DAMP-3) | channel 109 | search end: row 28, 2.6 to 3.9% | no | none kept |
| | pipe 361 | search end: pipe row 5 (17000), 0.9 to 3.1% | yes | none kept |
| | channel 150, pipes 181, 550, 1000, channel 10000 | clear | | |
| | **channel 1000, line L4** | **row 19, 0.4%** | version 1 only | printed (−0.57%), line held; quoted in the page's section 14 |
| `low_re_refit` (S-DAMP-4) | **channel 1000.5, fit of A and lines F1, F2** | **row 19, 0.3%** | version 1 only | **fitted to data; friction and profile printed and compared** |
| | channel 5186, fit of A and F1, F2 | clear (row 22 is 15.5% off) | | |
| | **channel at half-gap Re_b 2450** | **row 28, 1.8%** | no | predicted, compared with data, counted in lines B2 (held) and B3 (missed) |
| | annulus 0.5, R_b 4900 | row 27 (0.5, 5010), 2.2% | no | compared with data, lines B1 and B3 |
| | annulus 0.1, R_b 4900 and 6124 | clear | | |
| | channel 109 | search end: row 28, 0.1 to 3.4% | no | none kept |
| | pipe 361 | search end: pipe row 5, 0.9 to 3.6% | yes | none kept |
| | channel 100, 150, pipes 181, 550, 1000, channel and pipe 10000 | clear | | |
| `low_re_where` | the six flows at their own Re_τ | clear | | |
| `low_re_above30` (S-DAMP-5) | **channel 1000.5, version 1** | **row 19, 0.3%** | **yes, for version 1** | printed and compared with data: a diagnosis, no candidate |
| | the six flows, channel 5186 | clear | | |
| `low_re_channel` (version 1) | channel 150 | search end: open-channel row 17, 1.6 to 2.6%; row 0, 3.1% | yes, for version 1 | none kept |
| | channel 109 | clear | | |

**Can't be known without a run:** the inner points of each search, and which values of A the fit tried. Trial values between 18 and 34 at Re_τ 1000.5 move Re_b by several per cent, so some lie outside 2% of row 19; the chosen one does not.

## Conclusion per script

| Script | Conclusion |
|---|---|
| `low_re_eddy_damping` | Hit at row 19. The line there held and decided nothing: the form fell on L1 to L3 |
| `low_re_driver_damping` | Hit at row 19. The line there held; the form missed two others (L1, L2). The pass is quoted once as a sign that high Re_τ is not harmed |
| **`low_re_refit`** | **A choice leaned on a row not declared for it**, see below |
| `low_re_where` | No hit of its own |
| `low_re_above30` | Hit at row 19, declared for the rule solved. No constant or form was chosen from it. Section 16 of the page does read the length's shape there |
| `low_re_channel` | At most a search end; nothing used |
| `low_re_length_cause` | Data only. It reads the simulation at Re_τ 1000 and prints it; its line uses other flows |
| `pipe_channel_factor`, `buffer_uniform_fall` | Data only. Not affected |
| `low_re_shear_to_friction` | Not affected: guarded, three solves, all clear |
| `p2_lines` | Not affected by these scripts; its own search is in [the earlier note](p2_lines_search_points.md) |

**Passed-on solves.** These import an older script and so rerun its solves with the output hidden: `low_re_driver_damping`, `low_re_where`, `low_re_refit`, `low_re_above30`, `buffer_uniform_fall`, `pipe_channel_factor`, and `low_re_length_cause` when the local files are there. The rows are the ones above, and nothing hidden was read. **Running any of them today solves candidates at row 19 again, unguarded.**

## What came of S-DAMP-4

- **Form:** the driving-eddy damping. **Constant:** A, 25.2 to 24.9 (24.944 before rounding). **Page:** [v2_low_re_damping.md](../../ideas/v2_low_re_damping.md), section 15. **Register:** the line "44 | 12-22". **Result number:** none.
- **The verdict does not need the undeclared rows for its test.** H1 missed on pipes 361 and 550, C1 on channel 150 and pipe 361. Those use A, but with A at 25.2 (S-DAMP-3) the same pipes were already worse than version 1.
- **Where A = 24.9 went:** into card R of the [wall-layer exam](../../ideas/wall_layer_exam/verdicts.md), a control that was known to have failed, and not into the candidates P and Q. For the second round the control's constant was set anew on the channel at 5186 alone (25.05); this is from Clara's message, since I have not opened that folder. I found 24.9 in no version.
- **If the form is ever taken up again,** row 19 counts among its calibration rows, and row 28 as seen.
- **Wording to correct** (not mine to edit): "off-row" in section 10 of the page, and "not rows" in the three register lines of S-DAMP-1, 3 and 4. The S-SHAPE line ("2 | 12-22", channel 1000 and 5200, "not rows") has the same slip.

---
**Closed off, 2026-12-23** (Clara, on the coordinator's word). `low_re_eddy_damping.py`, `low_re_driver_damping.py` and `low_re_refit.py` now stop with the reason as soon as they are run or imported; nothing else in them changed. The five that import them stop too: `low_re_where`, `low_re_above30`, `buffer_uniform_fall`, `pipe_channel_factor`, and `low_re_length_cause` when the local files are there. The last three only read data: whoever needs their numbers again copies the reader, as `low_re_shear_to_friction.py` did. Committed outputs are unchanged and belong to commit b9253d58. No script in `validation/`, `tools/` or `tests/` imports any of them, so CI replays none.
