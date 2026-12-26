# Cdead, the control with the exchange off: read before anything of RT1 (Emmeline, 2026-12-26, committed 08:13 UTC)
Run by Philibert from c2c689e7, log and csv at 9cfa4c54 (copied here to `run_logs/`). RTcheck matched. **I have opened nothing of RT1, RT2, RT4 or RT5;** the commit holds a status line of RT1 which I saw by name only.

**Word: "no answer" at t = 20.** The run counts: budget missed by at most 0.05% in any unit, averages not negative beyond rounding, row guard clear.

| t | 0 | 1 | 2 | 3 | 5 | 8 | 10 | 15 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| Energy | 6.00 | 1.25 | 1.26 | 1.41 | 1.69 | 1.80 | 1.70 | 1.17 | 0.64 |
| Largest <uv>, share of the wall stress | 1.48 | 0.173 | 0.103 | 0.089 | 0.069 | 0.046 | 0.034 | 0.015 | 0.0056 |

Slopes over the last 10 units: ln energy -0.099, ln largest <uv> -0.18 a unit.

**By section 7:** it isn't called "lives" or "came to rest", so **those two words are not void.** The control fails them for the right reason: largest <uv> is under 10% of the wall stress before t = 3 and falls all the time, so without the exchange nothing keeps the swirls up.

**What it also shows, a limit of the words: "died" is slow to be reached.** Swirls that nothing sustains weren't yet called "died" after 20 units. Largest <uv> passed 1% only at t = 17.1, and the word asks for 5 units below it, so it would have come at about t = 22 had the fall gone on. Energy even rises between t = 1 and 8, by linear lift-up of streaks. So:
1. If RT1 ends as "no answer", that doesn't tell dying swirls from others. **"No answer" must not be read as "not dying".**
2. Energy alone says little in the first 10 units: it rises without any exchange. Largest <uv> is the better sign.
3. "Died" in RT1 before about t = 22 would mean a faster end than with no exchange at all.
**No word or line is changed by this.** Proposal, made before RT1 is looked at: if RT1 ends as "no answer" with largest <uv> below 10% of the wall stress and falling, it goes on from its saved state to t = 30, by the same program and words, and Cdead with it. That needs a yes, since plan and end time are frozen.

---
## Cdead30: gone on to t = 30, as ruled (word given 08:19 UTC, before anything of RT1 to RT5 is opened)
**Word: "died" at t = 22.08** (`run_logs/Cdead30.log`, .csv; run through from t = 0 on the bench's machine at 7ead510c). Largest <uv> passed 1% of the wall stress at t = 17.08; energy at the end 0.48. The budget is missed by at most 0.05% in any unit.
It agrees with Philibert's run up to t = 20: energy and largest <uv> are the same in every printed digit at all 1001 times.
**So** the condition of the ruling is met: a "died" of RT1 after t = 20 isn't void on Cdead's account. What else such a word needs (C-exact to t = 30) stands in real_time.md, section 1. "Died" at about t = 22 means only that the exchange didn't keep the swirls up.
The judge's change to my proposal: every "no answer" is extended, not only a falling one. Mine would have given "died" a second chance and no other outcome one.
