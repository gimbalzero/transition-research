JUDGE REPORT  mode=AUDIT  item=push/bench/audit_whole_memory.md (RT6)  commit=d6f044e9  (Hartwig, 2026-12-27)

**VERDICT: UPHELD WITH LIMITS.** The run counts, its word is right, and "missed" is right for both cut runs. The proposed sentence is replaced by the one under 3. "The cut isn't what makes the excess" is too strong. One outcome in `rt6x_plan.md` can no longer happen.

## 1. The run counts; "ran to its end" is right
- Program, start, step, border, window and end as frozen (bde046e6; same `src/`, `tools/` at the restart). Log and csv equal those of 89a563d1. Guard and WORD lines there; ended before the 07:30 clock. From the csv no other line of section 3 fires.
- **Nothing was dropped, and it shows:** RT6 equals RT4x in every printed digit to t = 3.04, and RT1 to t = 1.50.
- **Restart: nothing wrong found.** Rows pushed before it stand unchanged; energy is smooth across 4.60. <uv> has a small kink at 4.66, but so have the other five tracks I looked at (4.66 to 4.70). Basis: no difference at 230 older births.

## 2. "Missed": right for both
Frozen line (4a): energy and largest <uv>, cut run over RT6, every whole t from 2 to 10, 5%.
| Off, %: energy; <uv> | t = 6 | 7 | 8 | 9 | 10 | Most |
|---|---|---|---|---|---|---|
| RT1 | 2.4; 2.6 | 3.9; 4.3 | **5.3; 7.4** | 3.2; **8.9** | -4.4; 4.7 | **8.9** |
| RT4x | 1.9; 2.3 | 3.2; 4.1 | 3.5; **5.8** | 2.5; **7.2** | -2.1; **5.6** | **7.2** |

The page's other numbers come out too. **Left out [limits]:** RT4x's energy never passes 5%, RT1's only from t = 7.64 to 8.46; RT1 is back inside the line at t = 10. On average over t = 5 to 10 the cut runs lie 2.7% and 2.2% higher in energy, 5.4% and 4.5% in <uv>.

## 3. The sentence
**"Depends on the cut" is earned for this one history as computed. Its exact size isn't, and "the level in the first ten units" is too wide.**
- **Cause.** RT6 and RT4x differ in nothing else, and are identical until births start to be dropped.
- **A shift in time: no.** After t = 5 the lowest <uv> is 0.571 in RT6; RT4x never goes under 0.606, RT1 never under 0.614, up to t = 20. No shift or stretch of time makes that. For energy (dips 3.29, 3.36, 3.38) timing explains a good part.
- **Chaos-like growth: no sign.** The equation holds averages and the program draws nothing at random. With the short cut a finer border made 0.03% at t = 1 and never over 0.06% to t = 20; half a step 1.4% at t = 1, at most 1.7% to t = 8. Neither grows. **Not shown with every birth kept.** What would show it: the pair, whole and cut at 3, both at half step or finer border, and their difference compared.
- **Size.** The misses lie 3.9 and 2.2 points over the line; half a step moved the short cut by up to 1.7. So 7 to 9% is well above every tested error, but RT4x's "over 5%" isn't safe against an untested step error. The largest misses (t = 9) lie past RT2's end.

**Faults of wording**
1. [decides, wording] "Drops no memory" is wrong: motions under the border have none. Say "keeps every birth".
2. [decides, wording] Missing: "at step 0.02 only" for times past RT2's end (t = 8), as frozen; the birth rule; the exact runs' lower energy.
3. [limits] "Rising faster" is a slope in mid-swing. The first births RT4x drops are those of the made-up, violent start: another start may differ.
4. [limits] "It isn't small for the level" is about an effect. The size of the dropped part is figure P, closed.

**Widest safe wording:**
> "Screen-grade, one start, one box, one coarse net, with the bench's border and birth rule, past t = 8 at step 0.02 only: a run of the bench's program that keeps every birth stays within 5% of the runs with the memory cut at 1.5 and at 3 units until t = 7.2 and 7.5. After that, up to t = 10, its largest <uv> is lower by up to 8% and 7%, so by the frozen line neither cut run agrees with it (8.9% and 7.2%); at t = 10 the cut at 1.5 is back within 5%. Its dip is deeper than any of the cut runs after t = 5, which no shift in time makes. So the course of this one history between t = 5 and 10, above all of <uv>, depends on where the memory is cut; the size of that wasn't tested at another step or border. It ends in the middle of a rise, with energy 28 to 31% above the exact equations on the same waves (128 draws on average, one common mean flow, no plane-average swirl). Whether its swirls last from t = 10 to 20 was not tested; 'lives for 20 units' is said of the two cut runs only."

## 4. The subject: the last paragraph of 4a binds
It is later, stricter, and speaks of "every sentence". Its own subject ("memory cut") would be false for RT6, so:
- **Now:** "a run of the bench's program that keeps every birth". The page may say that the program steps form 1c's equations with the bench's border and birth rule; not "form 1c does ...".
- **After the owner's answer, and once the coordinator has lifted that paragraph in writing:** 4a's first point asks no figure for what RT6 itself shows. Then: "form 1c, from this start, in this box, on this net, step, border and birth rule, to t = 10".
- **RT1, RT4x:** cut subject for good, by the missed line, with the figure that missed. The page is right.

## 5. "What it changes"
1. **Stands, narrowed:** both forbidden phrases are contradicted for <uv>, between t = 7.5 and 10. Not that memory lasts.
2. **Not as written.** Energy over the exact runs, %:

   | t | 4 | 6 | 7.5 | 8 | 9 | 10 |
   |---|---|---|---|---|---|---|
   | RT6 | 14 to 19 | -3 to -1 | 2 to 3 | 4 to 5 | 14 to 15 | 28 to 31 |
   | RT4x | 14 to 19 | -1 to +1 | 6 to 7 | 8 to 9 | 17 to 18 | 25 to 28 |
   | RT1 | 16 to 21 | -1 to +1 | 7 to 8 | 10 to 11 | 17 to 19 | 22 to 25 |

   Around t = 8 the cut runs' excess is about twice RT6's; on average over 5 to 10 it is 9% against 6.5%. So the cut makes part of it there. The 26 to 30% of the earlier audits is a late level; RT6 gives one moment on a steep rise. **May be said:** "an excess of this size also appears at t = 10 with every birth kept, so it doesn't need the cut; whether it stays, and what makes the late one, isn't known."
3. **Stands as an observation.** Steepest one-unit rises of ln(energy) after the dip, to t = 10: 0.073, 0.088, 0.127, so it isn't only timing. RT6's rise isn't over.
4. **Launch condition met: yes. "The lines below are unchanged": they must change** (7.1). "Rising fastest" is no evidence for any word.

## 6. Earlier sentences
**Withdraw**
- audit_window3.md: "Agreement says that this one history hardly depends on the cut".
- audit_real_time.md: "Step and window errors are of one size (1.7% and 2.2%), and small against the line of 5%".
- real_time.md 4a, as a possible subject: "form 1c, as far as a memory of 3 units shows, checked against full memory". It needed RT4x to agree with RT6.

**Tighten**
- Joint wording, "memory older than 3 units is dropped in both and untested": "... is dropped in both; a run that keeps every birth, to t = 10 only, differs from them by up to 8.9% and 7.2% in largest <uv>, so neither may stand for the whole memory". The same addition to RT1's own wording ("twice the window ... to t = 5").
- audit_window3.md, "For the window that is now done": only 1.5 against 3. "Open: RT4x against RT6": missed.
- RT5x, "a finer border to t = 20": add "with the memory cut at 1.5 only".
- "So the level in those ten units depends on the cut" (audit_real_time.md, status.md): the wording under 3.

**Stay:** "lives for 20 units" for both cut runs; their 3%; RT5x's 0.06%.

## 7. To t = 20: conditions for its word to be worth anything
Committed and judged before the start, saying that RT6 to t = 10 is known.
1. **Line against the cut runs.** 5% "from t = 10 to 20 at any time" is already missed: RT4x is 5.6% off at t = 10. "Lives, within the lines of both" can't happen. Strike it, or write a new line openly as made after RT6.
2. **End time.** The cut runs got "lives" only for ten-unit windows ending at 18 or later. So: one end, 20, no extension; slopes for windows ending at 18 and 19 printed whatever they are; "still growing" or "fading" may be a swing and says nothing of the equation.
3. **Every outcome,** an end before 20 included: what is compared, what isn't said.
4. **Step, border, births** are untested with every birth kept: the word carries that. Fixed before RT2x and RT1w are used: what a miss of either does. RT2x missed: only the history of one run. RT1w missed: nothing of form 1c.
5. **Subject** by ruling 4; the plan's sentences already use "form 1c".
6. **Same run:** state by its hash, program by commit; going on shown bit-identical to one go; basis checked at every load; stops listed; no csv before guard and WORD line; RT6's own files kept.
7. **Permission:** real_time.md forbids extending any other run and has a clock; the gate must name both exceptions.
8. **Whatever comes:** exact runs' energy beside it; one start; no steady state; not that memory fades or lasts.

## May not be said
"Form 1c", for now, on RT6's evidence; "the dropped memory is large"; "the cut doesn't make the excess"; a trend with the window; anything past t = 10 with every birth kept; a steady state, a real channel, friction, a row; right or wrong.

## Not checked
No run replayed, no state read; budget, certificates and guard answer are from the log. `verify_logs.py` not run. P, Q, K, closed files and RT3 unopened; RT1w, RT2x not read. Exact runs: energy only. Scripts: `an.py`, `kink.py` here. No safety control refused anything.
