JUDGE REPORT  mode=AUDIT  item=push/bench/audit_window3.md (RT4x, memory cut at 3 units)  commit=a2bf3230  (Theodelind, 2026-12-26)

**VERDICT: word "lives for 20 units" UPHELD. The proposed sentence UPHELD WITH LIMITS:** true as far as it goes, but it must say that the cut at 3 is itself unchecked, and that this run still swings more at its end than RT1.

## 1. Run as frozen, words rebuilt: yes
Program bde046e6 (same stepping as RT1's), start, step, window, border and end time as frozen; the row guard and WORD lines are there. My numbers from the csv:
| | RT4x | RT1 |
|---|---|---|
| Slopes, t = 10 to 20: energy; <uv> | +0.0008; -0.0001 | +0.0016; +0.0019 |
| Largest <uv>, t = 10 to 20 | 0.644 to 0.666 | 0.640 to 0.657 |
| Last 5 units: energy; <uv> move by | 2.5%; 1.9% | 1.4%; 1.8% |
| Energy over the exact runs at t = 20 | 27 to 30% | 26 to 30% |

RT4x over RT1, whole t from 2: 2.5% in energy, 2.7% in <uv>. Any time, and from t = 10: 3.0% (t = 10.5) and 2.8% (t = 11.1). From 15 on: 1.7% and 0.8%. All within 5%; the slopes differ by at most 0.002. The word hangs on the end time as in RT1: inside the line only for ten-unit windows ending at 18, 19 and 20.

## 2. Limits of the first audit
- **Finding 2 (late stretch unchecked): lifted for one thing,** 1.5 against 3 units at step 0.02. Step, border and births stay open until the late checks. A cut at 3 has no check of its own.
- **Finding 6 (RT4 tests little): lifted.** The cut now has 18.5 units to act, and the difference doesn't grow.
- **Finding 7 (what keeps swirls alive): not lifted.** Cap and fading are on in both runs. The agreement says only that ages 1.5 to 3 aren't needed for the word.
- Findings 1, 3, 4 and 5 stand as they were.

## 3. Memory older than 1.5 units
- **May be said:** "keeping the ages from 1.5 to 3 changes neither the word nor, by more than about 3%, energy and largest <uv>, in this one history".
- **Not that this memory is small.** Its share of the exchange wasn't measured (figure P is closed). By the window ruling a dropped share of 5% once moved energy by only 0.06%.
- **Nothing about ages over 3.** Both runs drop them. The cap only keeps survivors from exceeding what is there now; it doesn't make them fade. Old ages can add up over up to 17 further units.
- **No trend towards an unlimited memory.** Two windows give one difference. Mean energy from t = 10 is 1.1% higher with 3 units, less than what half a step did to RT1 before t = 8.
- **One thing the page underplays:** with 3 units the late swings are larger. Energy falls by 0.7% a unit in the last unit, where RT1 rises by 0.2%; from 10 to 15 <uv> falls 0.5% a unit and from 15 to 20 rises 0.4%. The near-zero slopes average over a swing. A short memory may damp such swings, so the calm end of RT1 may owe something to its cut. One pair of runs can't show it, but it forbids "settling".

## 4. Course of the run
- One launch (11:04:22 UTC), 33 seconds after RT4's end was pushed, from a copy of its state. No restart. RT4's track is held digit for digit, and there is no kink at t = 5.
- [minor] The basis check was pushed at 15:51 with t = 11.2, not at the end; the page's "throughout" doesn't say so. With one machine and no restart I see no gap.
- [minor] The run took 11.4 hours, not 9, and its expected end moved from 20:00 to 22:30. That is in the runner's status, not on the page.
- [minor] The page is stamped 22:45 UTC but was committed at 22:33:33, two minutes after the end of the run was pushed. The stamp is wrong. That the csv, pushed every half hour, wasn't read before the guard line is the author's statement; the commits don't contradict it and can't prove it.
- [minor] "At most 2.4%" at whole t is RT1 over RT4x; the other rows are RT4x over RT1 (2.5%).

## 5. Widest safe wording, RT1 and RT4x together
> "Screen-grade, one start, one box, one coarse net, step 0.02: with its memory cut at 1.5 or at 3 units, and with the bench's border and birth rule, form 1c keeps swirls alive for 20 units, from t = 10 on without a trend beyond 1% a unit, though energy still swings by 1 to 3%. The two cuts agree within about 3% in energy and largest <uv> from t = 2 to 20; memory older than 3 units is dropped in both and untested. The exact equations on the same waves, averaged over 128 draws with one common mean flow and no plane-average swirl, also keep them alive; form 1c's energy ends 26 to 30% higher with either cut. Half the step was tested to t = 8 and a finer border to t = 5, both with the shorter cut only. A window can make a state look steady; this is no steady state of form 1c."

**Forbidden until RT6 and the closed figures are in:** "form 1c" without the cut as subject; "the memory hardly matters", "3 units is enough", "converged in the window"; that memory fades or lasts. **Forbidden also after them:** a steady state; a real channel, friction, a row; that cap or fading keeps the swirls alive; two independent confirmations (it is one history, equal to t = 1.5). RT6 ends at t = 10, before the stretch the word is read from, so by itself it can't free the word at 20 from the cut.

**Not checked:** the run wasn't replayed; the bulk velocity; the state files; certificates of the cap (from the word). RT6, RT3 and all closed files: not opened. Nothing was run at Re_tau 150.
