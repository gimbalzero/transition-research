# Pairs around one real streak: results (Vivienne, 1 January 2027)
**JUDGED 1 January 2027 (Richlinde): upheld with limits** ([report](../../../judge/purist_1_around_a_streak_audit.md)). Table, lines and "no success wording" stand. **Not upheld as worded, corrected below:** that a real streak "doubles the push", and "what ordinary pairs would say". The push is to be read beside the push per energy.

**What may be claimed (the judge's words):**
- "In this cut flow (3:2:1, viscosity .04, net 20), with the longest streak held from outside, pairs about that streak give the push on its roll as .99, 1.00 and .98 of the exact one at slopes .25, .5, .75 (two errors about .03, at .25 perhaps .07; step of the exact runs not settled to this level). Their energy is .95, 1.10 and 1.16 of the true one, so push per energy is 1.04, .91 and .85. The squeeze is short by a third, the brake by 21, 8 and 3%. No success wording."
- "In the same swirls, the first-order answer to one more weak wave, with the swirls' averages left as they are, is .51 to .56 of the exact push; the full answer to the held streak is 1.7 to 1.9 times that. Seen after the runs; settled size of the first reading checked by no second program."
- "Without a streak no settled state was found up to t = 90 at net 20, nor up to t = 150 at net 8."

**What may not:** that a real streak mends pairs or the push in general; that ordinary pairs would give half in this set-up; anything of a living streak, a finer net, another viscosity, box or wall; starving at net 20; a cause for the energy's rise.
**Left open by me:** the plan (C6) asked for the half step on the settled state if a row hangs on it; it did at .25 and .5, and it wasn't run (no word hangs on it, .75 misses by more). Longer past: only to t = 48 at .25. Exact push at net 40 is 8 to 24% larger than at net 20.

Rules and wording: [equations.md](equations.md) section 4. Checks: [checks.md](checks.md). Viscosity .04 throughout. Averages over net periods, last 9 time units.

> **WARNING on the exact push at s = .25 (17:40 UTC; chance is the best reading, not proved: the three sets sit together with a chance of .6%, by batches the first two were 3.8 errors apart).** New draws (256, seed 72) give -.118 +- .0035 where the yardstick below is -.138 +- .005 (128 draws, seed 71; errors by draws). The old run repeated by the new program on another machine gives the same file, byte for byte: no program is at fault; seed 71 was an unlucky set (3.2 errors apart).
> **Rule for the yardstick, fixed before the draws still running are read** (seed 73: 512 at s = .25, 256 at s = .5): all draws of all seeds together, each once, errors by draws (`budget/push.py`). No more are added afterwards. The ratios below are then given anew beside the old ones. So far: -.1249 +- .0029 at .25, -.1314 +- .0016 at .75.
> The same seed 71 stands behind the judged held-streak page (`buckling-sheets/page.md`): its -.138 and the ratio rho = 2.25 there are likely too large by about a tenth.

## With the pooled yardstick (18:25 UTC, rule fixed at 17:45; all seeds 71, 72, 73)
Exact, net 20 ([push.txt](budget/push.txt)); theory carried to step 0; in brackets two errors of the exact value.

| s | draws | exact push | theory/exact | exact E | theory/exact |
|---|---|---|---|---|---|
| .25 | 896 | -.1251 +- .0019 | **.98** (+-.03) | .861 +- .006 | **.95** (+-.01) |
| .5 | 384 | -.1309 +- .0018 | **1.00** (+-.03) | 1.111 +- .009 | **1.10** (+-.02) |
| .75 | 256 | -.1314 +- .0016 | **.98** (+-.02) | 1.438 +- .010 | **1.16** (+-.02) |

**Push per energy,** theory over exact: **1.04, .91, .85.** So at the stronger streaks part of the right push comes from swirls that are too strong.
**Push:** within 3% at every slope, wholly inside .85 to 1.15 with errors. **Energy:** outside 1.1 at .75, undecided at .5. So the word stays: **no success wording; the numbers.** The brakes weren't drawn anew; their exact values come from nudged runs of their own (512 nudges a slope).
Half-step draws at .25 (seed 71, `held/sealed/`) exist and aren't in the pool. **Everything below this line is the first reading, by the old yardstick, kept as read: its .89, its push per E of .95 and its "running" are overtaken.**

## The companion without a streak (C2), net 20 (20:18 UTC)
s = 0, step .15, t = 90: **no settled state found up to t = 90.** E .578, falling 1.9% per 9 units (exact .767); brake at 1/2 .063, falling (at net 8 the exact one is .110; net 20 not measured). As the plan says, no ratio is given beside it. At equal times, called that: t = 90, pairs' E without a streak .58, with s = .25 .82.

**A first-order reading in the same swirls** (looked at afterwards, no line set): the steady push per slope that the program's kernel gives for a further weak wave laid on the swirls that already live around the real streak. *It isn't what ordinary pairs would say: their swirls would be others.*

| state of the swirls | first-order kernel | streak kept real | exact |
|---|---|---|---|
| s = 0 (falling) | -.054 | | |
| s = .25 | -.064 | **-.123** | -.125 |
| s = .5 | -.071 | **-.131** | -.131 |
| s = .75 | -.074 | **-.128** | -.131 |

*Withdrawn: "keeping the streak real doubles the push".* What can be said: in these swirls the first-order kernel is about half the push they really give. Whether ordinary pairs would give half isn't shown here; the kernel has no check of its own (in the free flow pairs gave .56 of the push at p = .5, `buckling-sheets/nudge/`, judged).

## The word, net 20, viscosity .04 (16:30 UTC)
Theory over exact, step .15; in brackets two errors of the exact value, and the value carried to step 0 where known.

| s | push | E | brake, 1/2 | squeeze |
|---|---|---|---|---|
| .25 | .89 (+-.05; .89) | .93 (+-.04; .93) | **.79** (.79) | .70 |
| .5 | 1.00 (+-.04; 1.00) | 1.09 (+-.03; **1.10**) | .91 (.92) | .69 |
| .75 | .99 (+-.03; .99) | **1.14** (+-.02; **1.15**) | .96 (.97) | .66 |

**Success wording: not earned.** It asks for E within .9 to 1.1 at all slopes; at s = .75 E is 1.653 for 1.446, outside by more than two errors. **Failing wording: doesn't apply** (push .89 at s = .25, line .65). So, by the lines, *the numbers*:
> In this cut flow, with the longest streak held, pairs about that streak give the swirls' push on the roll within 11% at three slopes (at .25 the exact value's two errors reach 16%). The swirls' energy grows too fast with the streak, from .93 to 1.14 of the true one. The brake is 21% short at the weakest streak, 9 and 4% at the others; its rise from .25 to .75 is 2.07 where the exact one is 1.69 (line: above 1.35). The squeeze is short by a third at all three.

**What doesn't fit:** the push is right out of a squeeze that is a third too small. So the push isn't got right by way of the squeeze, and a right push may still come from two faults. What the excess energy at strong streaks comes from isn't known.
**Open before it is used:** companion s = 0 at net 20 (running); net 40 (exact push there is 12 to 18% larger); one viscosity; no judge yet.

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

**Checks at s = .25, step .3** (`net20_s25_step_0p3.txt`, `net20_s25_step_0p3_past_10p8.txt`): E .8104 for .8162 at .15, push -.1208 for -.1226: the error at .15 is about .2% in E and .6% in push, both toward too small. Past 10.8 against 8.1, equal times up to 48: E .01%, push .1%, brake .2%. Neither moves a row.

## Net 20, s = .75 (Halldis's run, `slope75/`, t = 90, no resume)
E 1.6525 (exact 1.446 +- .014), push -.1277 (-.129 +- .002), brake at 1/2; 0; 2: .194; .279; .085 (.201; .294; .101), `<v'^2>-<w'^2>` -.0786 (-.119 +- .003). All settled to .01%. Step .3 (`slope75/step_0p3/`): E 1.6248, push -.1261, brake .1892; carried to step 0: 1.662, -.1283, .1954.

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
