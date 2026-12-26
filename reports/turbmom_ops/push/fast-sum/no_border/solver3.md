# Is the memory settled? Third set: lines fixed before the runs (Fitzwilliam, 2026-12-26, asked by Ada)
The program's test (`settled` in `cap_factor.py`): change A twice at random by 1e-5 of its largest amplitude, let everything that hangs on A move along (what is left = E x survivors, from birth on), and compare the two memories G.
- apart by over 1e-2 of G: **"not settled"**, whatever the certificates say;
- under it and all maps certified: **"settled"**;
- under it, but a map uncertified: **"not known"**.

Changing A by 1e-5 makes any motion under about r = 1e-10 as good as empty. So the test speaks of r down to 1e-10, not lower.

Sizes 4, 8, 16; three ages one after the other; five seeds each, 15 cases a kind; new seeds. The weak motions are really empty (r = 0) unless said.

| Kind | What is known beforehand | Line |
|---|---|---|
| **K1.** Two or three empty motions on their own (E without exchange with the others), every direction growing by 1.5 to 2.5 | *not settled:* all of them are cut, M is the all-cut formula, which hangs on the shape of R there | "not settled" in all 30 |
| **K2.** Two or three empty motions on their own, E = 0.5 or 2 times 1 there | *settled:* S = E²R whatever R is, so M = 1 or 1/2 | "settled" in at least 27 of 30, "not settled" never |
| **K3.** One empty motion, E at random | *settled* (the judge: one limit) | "not settled" never; "settled" in at least 13 of 15 |
| **K4.** No r under 1e-4, E at random | *settled* | "settled" in all 15 |
| **K5.** Two and three empty motions, E at random (nothing known) | the largest distance among 8 changes of other seeds, caps by the inside way: over 3e-2 means not settled, under 3e-3 settled, between: not counted | the same word in at least 9 of 10 of those counted |

**Word:** "holds" if all five do.
