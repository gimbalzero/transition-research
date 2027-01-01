# Pairs around one real streak: results (Vivienne, 1 January 2027)
Rules and wording: [equations.md](equations.md) section 4. Checks: [checks.md](checks.md). Viscosity .04 throughout. Averages over net periods, last 9 time units.

## Net 20, s = .25: the failing wording does not apply; **go on**
t = 90, step .15, past 8.1 (`net20_s25_first_part.txt` to 51.9, resumed from the save at 45: `net20_s25.txt`).

| | theory | exact | ratio | settled (C1) |
|---|---|---|---|---|
| E | .816 | .876 | .93 | yes |
| **push per slope** | **-.1226** | -.138 | **.89** | yes |
| brake, weight 1/2 | .0938 | .119 | .79 | yes |
| brake, weight 0; 2 | .184; .023 | .210; .051 | .88; .46 | yes; no (2.8% over the last 30) |
| `<v'^2>-<w'^2>` | -.0489 | -.070 | .70 | yes |
| push per E | -.150 | -.158 | .95 | |

**By the lines:** push above .65, so "doesn't mend the push at net 20" is not said. Push and E lie in the first row (.85 to 1.15, .9 to 1.1), but that wording needs **all three slopes**, and the errors wholly inside the row. Two errors of the exact push (.004 each; I first wrote .003) make .84 to .94: the lower end crosses the line before any error of the theory's own is added. So nothing is claimed.
**Against the theory:** the brake misses its line (within 15%) at this slope, by 21%; the squeeze is 30% short.
**Brake and push are too small together,** so the roll's balance could come out better than either. That is a remark, not a reading.

**How the remaining errors are judged (written 13:58 UTC, before these runs):**
- *Step:* the same run at step .3; the error at .15 is taken as a third of the difference. If that, with two errors of the exact value, moves push or E over a line, the half step is run from the settled state.
- *Past:* step .3 with past 10.8 against 8.1.
- *Exact push:* if the row hangs on its error, more draws of the exact run, not a word.
- *Slopes .5 and .75:* `slope.sh`, same settings, each on its own machine, read by me with `settle.py.txt`.
- *Companion s = 0* (C2) after that, so no ratio here is yet beside its companion.

## Net 20, s = .5 (Ingunn's run, `slope50/`, t = 90, no resume; 15:40 UTC)
| | theory | exact | ratio | settled |
|---|---|---|---|---|
| E | 1.215 | 1.112 | 1.09 | yes, to .03% |
| **push per slope** | **-.1308** | -.131 +- .003 | **1.00** | yes |
| brake, weight 1/2; 0; 2 | .143; .230; .053 | .157; .247; .074 | .91; .93; .72 | yes |
| `<v'^2>-<w'^2>` | -.0665 | -.096 | .69 | yes |

**Step** (`slope50/step_0p3/`): at .3 E 1.1991, push -.1287, brake .1399. A third of the difference added: E 1.220 (**1.097** of exact), push -.1315 (1.00), brake .1445 (.92). The exact E has errors of about 1%, so at s = .5 **it isn't decided on which side of 1.1 E lies.** No word; that waits for s = .75.
The brake at weight 2 hangs on the step through its own sum over lags: carried the same way it is .070 (.94) here and .039 (.77) at s = .25; the raw .053 and .023 aren't to be quoted alone.

**Checks at s = .25, step .3:** E .8104 for .8162 at .15, push -.1208 for -.1226: the error at .15 is about .2% in E and .6% in push, both toward too small. Past 10.8 against 8.1, equal times up to 48: E .01%, push .1%, brake .2%. Neither moves a row.

## Net 8: the theory against the exact net-8 flow (no word can come from here)
| s = .25, t = 150, step .15 | theory | exact | ratio | settled (C1) |
|---|---|---|---|---|
| E | .667 | .877 | .76 | yes |
| push per slope | -.1108 | -.115 | .96 | yes |
| brake, weight 1/2 | .0824 | .122 | .68 | yes |
| push per E | -.166 | -.131 | 1.27 | |
| `<v'^2>-<w'^2>` | -.0269 | -.019 | 1.4 | yes |

Brake at weight 2: .017, not settled by C1 (2.7% over the last 30).
**Companion s = 0:** no settled state found up to t = 150. E .193 and still falling 8% per 9 units (exact .744), brake .013 (exact .110).

**What it shows, in numbers only:** with the streak held, pairs keep this small flow alive where without it they starve. The push has nearly the right size, out of swirls a quarter too weak, so push per energy is 27% too large; the brake is a third too small.
**Not checked yet:** the step's error at net 8 (half step queued; at t = 6 the step .15 was 2% low in E), a longer past than 8.1, other starts. The first reading (old run, one phase per period: E .668, push -.1103, brake .0822, N -.0123) agrees except in N, which swings within the period.
**Not said:** that the streak mends the push. That is for net 20.
