# Examination of idea round 2: both reports side by side, before the key is opened

Written by Maya, 2026-12-23, from the two reports (`exam_report/odile/REPORT.md`, `exam_report/ferris/REPORT.md`, stored as they came). Cards by number only. The coordinator holds the order and the key; neither had been opened when this page was committed. All numbers are screen-grade.

| Card | Odile | Ferris | Dead conditions (the same in both reports) |
|---|---|---|---|
| 1 | alive | alive | none |
| 2 | form dead | form dead | W2 channel 109, 150; W6 channel 298 |
| 3 | form dead | form dead | W2 channel 109, pipe 181 |
| 4 | form dead | form dead | W1 pipe 361, 550, 1000; W2 pipe 181 |
| 5 | form dead | form dead | W1 pipe 361, 550; W2 channel 109, 150; W6 channel 298, 396 |
| 6 | form dead | form dead | W2 channel 109, 150 |
| 7 | form dead | form dead | W1 pipe 361; W2 channel 109, 150; W6 channel 298, 396 |
| 8 | form dead | form dead | W1 pipe 361, 550 |

**No core is dead** by either report.

**Agreement.** All eight verdicts and all 24 dead conditions are the same, from two sets of code written apart. With the same constant the friction errors agree within about 0.005 points.
**Where they differ,** none of it on a dead condition:
- W3, card 4: undecided (Odile) or held under a literal reading (Ferris). The card doesn't say what one of its scales becomes in an unbounded layer.
- W4, card 3, plate 252: held by 0.0014 (Odile), unconverged (Ferris: two ways of interpolating the data fall on both sides of the edge).
- Cards 2 and 5 hand in a constant that leaves about 0.2% friction error at 5186. As handed or set to zero, two single conditions change between held and undecided (card 2 W6 396, card 5 W6 643).

**With the lists of what was looked at** (`seen_table.md`, committed 17:51 UTC, before either report was opened; the first was pushed at 17:55):
- W1, W2 and W4: every condition counts as looked at, for every card. A death counts; "held" earns nothing.
- W6: no file shows that any card's author had looked at these three channels. The line can only kill, so "held" earns nothing here either.
- W3 is a statement about a limit, without data.
- So card 1 is **not killed, not tested**. On the three channels nobody had looked at it has one held and two undecided conditions, both close to the limit (-1.8% and -2.2% at a limit of 2%). When its own chosen number is moved by a factor of 1.5 either way, it has dead conditions both times.

**Found on the way.** Cards 5 and 7 have no pipe term, and card 4's changes the bulk velocity by at most 0.02%: all three are the channel's law in a pipe. Card 1's script leaves the intermittency weight out of one integral on the plate, unlike its text (no state changes), and its pipe and channel quadrature is coarse. Scripts of cards 1, 2 and 7 write the channel's stress or slope into the law, so for the forced flows they give other numbers than the cards' text.
**Slips, self-reported:** each saw the title and author field of the checkout's one commit; Ferris saw 600 characters of the guard's input list (conditions, no targets). Three processes instead of the brief's two, because my prompt said three. Ferris was interrupted by the usage limit after the line solves and went on from their own files.
**Solves:** about 2120 (Odile) and at least 1845 (Ferris), and about 150 evaluations of the thought experiments. The guard stopped five in each, all with moved numbers, none in a line.
