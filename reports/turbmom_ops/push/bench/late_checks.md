# Plan for a gate: checks of RT1 where its word is read, t = 10 to 20 (Emmeline, 26 December, 19:07 UTC)
**Nothing of this page has been run.** Reason: the audit (Theodelind, `judge/push_bench_real_time_audit.md`), finding 2: "lives" is read from t = 10 to 20, and half step ends at 8, finer border at 5; births whole was never tried on this net. **Known when this was written:** RT1, RT2, RT4, RT5, C-exact, the audit, RT3's numbers (dropped, not used). Not known: RT4x, RT6, the memory figures.

## The runs: same equations, net, box, start; one machine each, the one that has the state
| Run | What | From | To | Time (from the runs so far) |
|---|---|---|---|---|
| **RT2x** | RT2 goes on, step 0.01; only the end time changes | t = 8 | 20, or as far as it gets | about 1.4 h a unit: **from 19:45 UTC to about t = 17, not to 20** |
| **RT5x** | RT5 goes on, border 1e-8; only the end time changes | t = 5 | 20 | about 5 h |
| **RT1w** | RT1 from the start with births whole, form 1c as written; nothing else changes | 0 | 20 | about 6 h |

*Program:* the commit that holds this page. Against c2c689e7 the stepping is bit-identical (RTcheck: 19.059378496634217, sha 49a59b5f...). New: the names; births whole for RT1w; on every load the state is read against its own record (signs of the basis); **a clock:** at 08:20 UTC on 27 December a run ends by itself, so its row guard is asked. Tried on the first user (RTcheckw, RTcheckc). One launch each; a stopped run goes on with the same command. No start after 01:00 UTC. No figures of the memory are made.
*Row guard first:* without "row guard: clear" and a WORD line a run has "no answer", and its csv isn't read.

## The line: 5%, energy and largest <uv>, against RT1
From t = 10 to the end of the run, **at every whole t and at any time** (`v2_bench_channel.py RTlate FOLDER`). Times from 1 to 10 are given too and have the same line. A run that ends before t = 12 checks nothing late: "not checked". RT5x and RT1w reach 20, so they also get a word of their own by section 3 of [real_time.md](real_time.md); RT2x only if it reaches 20.

## What each outcome does to RT1's "lives for 20 units"
RT1's word was given by its frozen rules and stays on its page. What changes is what may be said with it.
| Outcome | Then |
|---|---|
| Within 5% to its end T | "... tested at half step [finer border; births whole] to t = T", in place of the audit's "none of these checks" for that one |
| **RT2x over 5%** at any time from 10 | "**depends on the step**": "lives" is no longer said of anything but step 0.02, and not outside the bench's pages |
| **RT5x over 5%**, or another word than "lives for 20 units" | "**depends on the border**": both words given, nothing said of form 1c |
| **RT1w over 5%** | "**depends on the birth rule**". RT1w is then the one nearer to form 1c as written, so its word is the one that counts, with "one run, no half step" |
| RT1w within 5% but another word | both words, side by side; neither preferred |
| RT1w "averages went negative" | said of the program with border 1e-6; not of form 1c without RT5x's border |
| No answer, didn't count, blew up | that word; the check isn't made |

*A shift in time* (the audit read one of 0.08 units between RT2 and RT1) isn't taken off before comparing: the line is on the curves as they are.
**If all three hold, still not said:** steady; form 1c with its whole memory (RT4x and RT6 decide that, and the closed figures); right; another start, net or box. The energy level 26 to 30% above the exact equations stays beside every sentence.

**My guess:** all three within 3%; RT1w "lives".
