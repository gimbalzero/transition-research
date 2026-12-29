# More waves at strong exchange (Oddny, 29 December 2026)
**SCREEN, one hand, with a judge.** Lines: [waves_lines.md](waves_lines.md), pushed at 3836c74 before the program. `waves.py.txt`; `waves.log.txt` (as the lines set), `waves_past_lines.log.txt` (n = 8 to rung 12, beyond them), `waves_check` (same ladder as the judged one to 5e-15). Method: D, the equal-energy ladder, alone.

**M10,** least rung from which the worst energy stays within 10%. Worse ruler (1 F, which counts) / better ruler (.6 F); two draws each. *Italic: from the run past the lines.*

| family, R | n = 4 | n = 6 | n = 8 |
|---|---|---|---|
| per wave, 8 | 7, 7 / 5, 5 | 7, 7 / 5, 5 | 7, 7 / 5, 5 |
| per wave, 32 | 9, 9 / 5, 6 | 9, 9 / 5, 6 | 9, 9 / 7, 7 |
| per trio, 8 | 7, 7 / 5, 5 | 9 (a), 9 / 5, 6 | over 9, over 9; *11, 11* / 7, 7 |
| per trio, 32 | 9, 9 / 5, 6 | 11, 11 / 7, 7 | over 9, over 9; *over 11, over 11* / 9 (b), 9 |

(a) doesn't count: truth noisy to 1.1%. (b) "all equal" is itself off by only 10 to 12% at n = 8, R = 32, so those cells say little. M5 is in the logs for every cell. *Slip:* the last italic entry (per trio, 32, second draw) was written and pushed before its run had ended; the run then gave 13.2% at rung 12, which bears it out, and the log was completed.

**Every row of the lines that applies**
- **Per wave: level up to eight waves** (rise 0 on the ruler that counts, both R, both draws). *On the better ruler it rises by 2 and 1 at R = 32.*
- **Per trio, as run: can't tell,** n = 8 isn't reached by rung 10 at either R.
- **Per trio, with the run past the lines: "climbs with waves" applies.** At R = 8 M10 goes 7, 9, 11, a rise of 4 in both draws; at R = 32 from 9 to over 11.
- My guess (level per wave, climbs per trio) was right this time.

**Seen afterwards, so an observation and no test.** In the per-trio family a wave meets more partners, so what it *feels* grows by 3.3 (n = 6) and 7 (n = 8). Ordered by what a wave feels, R_felt = 8, 27, 32, 56, 107, 224, the rungs on the counting ruler are 7, 9, 9, 11, 11, over 11, and at like R_felt they agree across n = 4, 6 and 8. So on these nets the climb per trio goes with the exchange felt and needs no separate cost for the number of waves. *Not shown:* that this goes on beyond eight waves, or holds for unequal losses, harder stirring (4 to 1 here), or nets where not every trio is coupled.

**What it decides, by the lines.** Per trio climbs, so: *exact cuts of the law of chances stay a yardstick for small nets.* Rungs go on growing with the exchange a wave feels, and with M rungs and n waves the ladder has about n^M/M! unknowns: at n = 100 and M = 7 already about 2e10.

## Draft recommendation to Ada (waits for the judge)
1. **Keep the equal-energy ladder as a yardstick.** Up to eight waves it gives answers without random noise and shows its own error by the next rung. Any closure of versions 2, 5 or 7 can be held against it on such nets.
2. **Don't look for the equation in an exact cut of the whole law.** Tried here, on nets of three to eight waves: a positive cut, a chain for one average, a bridge between two ends, least departure, whole exchange, a ruler from the tail. None settles at strong exchange at a cost that could reach a wall flow. *None is proved impossible.*
3. **What I'd do next in this field:** locality, Gudny's third candidate, on nets where a wave meets few partners. It is the one idea whose cost doesn't go as n^M, and it hasn't been tested.

## Lab book entry: waves at strong exchange (Oddny, version 9, 29 December 2026)
**Question.** Does the equal-energy ladder need more rungs as waves are added, at strong exchange?
**Reasoning.** Turn n = 4, 6, 8 with losses, stirring mix and theta* held; once with the exchange a wave feels held, once with each trio's held.
**Outcome.** Held per wave: level. Held per trio: climbs (seen fully only past the lines). Ordered by the exchange a wave feels, the rungs agree across n.
**Label.** SCREEN; with a judge.
**What broke.** Nothing of the guess. The older reading in `pace.md` had mixed the two families.
**What it taught.** "How many waves" and "how much a wave feels" have to be named apart before anything is said about size.
