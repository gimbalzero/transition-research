# Lines for wall-layer ideas, round two (first draft: NOT READY)

> Examined and refused on 2026-12-23 ([report](edda_1/report.md)). Replaced by [version 2](wall_layer_lines_v2.md). Kept unchanged below.

Written by Clara, 2026-12-23, before any card of round two exists. **Not valid until an examiner who isn't Clara has tested them on forms whose fate is known and signed them.** *Not blind:* I know the friction errors of version 1 and of the stopped driving-eddy form in these flows ([S-DAMP-4](../v2_low_re_damping.md), section 15). So the limits are argued from sources, not from those errors.
Brief: [brief_wall_layer.md](../brief_wall_layer.md). What went wrong last time: [verdicts](../wall_layer_exam/verdicts.md); the lines tested local quantities only and passed a form that fails in friction.

## What a card must hand in
A **complete** length law for channel, pipe and flat plate, wall to centre. If the idea concerns the wall layer only, it says what holds outside. One constant may be set by the examiner, on the friction of the channel at Re_τ 5186 and nowhere else; all others stand as written on the card.

## Lines
Friction is compared at equal bulk Reynolds number. Every solve enters `tools/b1d_row_guard.py` before it is computed, search points and bracket ends included. No flow within 2% of a row.

| # | Quantity | Flows | Dead if | Why this limit |
|---|---|---|---|---|
| **W1** | friction, C_f | pipe at Re_b 11 700, 19 000, 37 700 (Re_τ 361, 550, 1000; El Khoury) | off by more than **2%** in any | the sources' limits for the neighbouring pipes are 0.74 to 0.95% in U_b, about 1.3 to 1.9% in C_f. A low-Reynolds-number repair must have faded here |
| **W2** | friction, C_f | channel at Re_τ 109, 150 (Iwamoto; files local); pipe at Re_b 5300 (El Khoury) | off by more than **3%** in any | plain-channel simulations differ by 3.1% at this Reynolds number |
| **W3** | turbulent shear stress at a fixed height as the wall stress goes to zero, stress gradient held | exact, no data | no finite limit | a rule needs a value there |
| **W4** | rise of the shear, mean of ln(S⁺/S⁺ at 5186) over y⁺ 10 to 40 | flat plate at Re_τ 252, 359 | more than 0.034 from the data | twice the scatter between simulations |
| **W5** | direction of the shear at y⁺ 10 to 40 on a thin cylinder that isn't an annulus, against a flat wall | open, see below | opposite direction, by more than the source's error | the wall stress falls there by geometry alone |

**W5 is open.** It needs a source that isn't a benchmark flow; a search is running. Without one it is dropped, not guessed. It may refute; nothing may be chosen on it.

*Undecided* is anything within 0.3 points of a limit in W1 and W2, or within 0.017 in W4. A card is **not excluded** if it dies on no line. It is **worth a judged plan** only if it also holds W2 in all three flows.

## Test of the lines themselves
| Control | Must |
|---|---|
| the driving-eddy form of S-DAMP-4 (card R of [the last examination](../wall_layer_exam/cards.md)), A set by the rule above | **die,** outside the undecided band |
| version 1 | hold W1 and W3; W2 should tell that it lacks the low-Reynolds-number part |
| the simulation's own length, read from each profile and put through the same solver | hold W1, W2 and W4. This tests the solver and the comparison, and shows how far a perfect length can be from "zero error" |
| a law with the right constant-stress shape and no low-Reynolds-number part (the length table at Re_τ 5186 inside, version 1's outside) | hold W1, to show that a sound high-Reynolds-number form isn't killed |

If a control does otherwise, the lines aren't ready. They are then changed **before** any card exists, with the reason, and tested again.
