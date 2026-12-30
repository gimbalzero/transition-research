# The carrying exam for version 2.2: result (Ealhswith, 30 December 2026)
**Status: scored once, 04:48 UTC, PROVISIONAL, audit called.** Lines: [exam_22.md](exam_22.md), unchanged since the last ruling. Answers of the closures by hash before any draw; draws by hash before opening ([answers](exam_22/answers.md)). Print-out: `exam_22/scored.log`; beside: `exam_22/beside.log`. Draws: version 10, 645b27782; closures: 362b2bd4b.

**First sentence, by the lines: "Both fail, on opposite sides."** Energy of the small swirls (1.5 <= k <= 10) with carriers of equal strength over without:
| | t = .8 | t = 1.2 | off the draws at 1.2 | limit L | Verdict |
|---|---|---|---|---|---|
| Draws | +1.7% | +4.2% | | (e .21%) | |
| **Form** | +1.1% | +2.4% | **-1.7%** | .59% | **MISS -** |
| **Pairs** | +7.8% | +15.9% | **+11.3%** | .69% | **MISS +** |
| *Pairs, ride alone* | +7.0% | +14.6% | | | |

*Said with it:* in band energy at V = 1, in this box, at t = .8 and 1.2; carrying, the drain of the carriers, the form's fault without carriers and the box are not told apart, and errors may cancel. n is no bound; the second coder's check wasn't passed at the page's setting (cause: resolution).
**Told apart:** yes. **Nearer:** the form, at both times.
**Pairs' miss is "of the size that carrying alone would cause":** rho_ride - 1 = 14.6%, rho_pairs - 1 = 15.9%, d_pairs = 11.3%, rho_draws - 1 = 4.2%. This is no evidence of the cause and doesn't separate drain from carrying.
**Raw misses, energy itself,** t = 1.2: without carriers form -10.2%, pairs +.7%; with carriers form -11.8%, pairs +12.0%. **So with carriers the form's answer isn't nearer to the truth than pairs';** only its *change* is.

**Beside, no verdict: at V = 3 the picture turns.** Draws +34.2% at t = 1.2; form +21.5% (-9.5% off), pairs +35.4% (+.9% off). At t = .8 both are off by about 3.6%, on opposite sides. There the carriers feed the small swirls strongly, which the form gives too little of; pairs may be right there by two errors that cancel. Neither is shown.

## What follows, by the lines
- **The claim isn't supported as written:** the form misses too. It keeps its change under carrying within 1.7%, where pairs are off by 11.3%, but that is a size, not a pass.
- **The form's step is reopened** (row "opposite sides").
- *The limits were far tighter than I had expected* (e .2%, guessed 1%); written down before the values were opened. By them a miss of under one per cent would count.

*My reading, unjudged:* the draws' change at V = 1 is of the size of the hand-made drain (+6% as an upper figure). The form gives 57% of the change at V = 1 and 63% at V = 3. That would fit a form whose carrying is right and whose drain of a slow strain by small swirls is too weak. Not shown; the known fault without carriers may play in.

**May not be said:** see exam_22.md. This flow is now SEEN for versions 2.2, 3 and 10.

## Diagnosis afterwards (05:00 UTC; SEEN flow, no evidence, unjudged)
Hallveig: the band is fed by the carriers (V = 1, t = 1.2: +7.3% at k 1.5 to 2.5, +3.4, +1.5, +1.9% above; `ledger_D.md`, `by_size_D.log.txt`). So the band doesn't test carrying alone.
What the waves below k = 1.5 lose through the carriers, viscosity taken off (`exam_22/low_waves.py`, from existing logs):
| V | t | draws | form (share of the draws') | pairs |
|---|---|---|---|---|
| 1 | 0.8 | 0.0171 to 0.0193 | 0.0121 (63% to 71%) | 0.0123 (64% to 72%) |
| 1 | 1.2 | 0.0292 to 0.0329 | 0.0197 (60% to 67%) | 0.0144 (44% to 49%) |
| 3 | 0.8 | 0.1585 to 0.1791 | 0.1112 (62% to 70%) | 0.0481 (27% to 30%) |
| 3 | 1.2 | 0.2484 to 0.2805 | 0.1890 (67% to 76%) | 0.0704 (25% to 28%) |

- **Form:** passes on too little, about three fifths to three quarters of what the flow does. That fits my reading above.
- **Pairs** pass on under half at t = 1.2, and at V = 3 only about a quarter; yet their band energy there is right within 1%. So that agreement looks like two errors that cancel: too little coming in, too little handed on to viscosity.
- *Not shown:* why the form passes on too little; whether its known fault without carriers is part of it.
