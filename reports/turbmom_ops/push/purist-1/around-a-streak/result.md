# Pairs around one real streak: results (Vivienne, 1 January 2027)
Rules and wording: [equations.md](equations.md) section 4. Checks: [checks.md](checks.md). Viscosity .04 throughout. Averages over net periods, last 9 time units.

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
