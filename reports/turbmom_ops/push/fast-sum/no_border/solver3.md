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

# Result (16:50 UTC): K1, K3 and K4 hold; K2 and K5 miss. Word: doesn't hold
[Log](solver3.log), [why K2](solver3_why.log).

| Kind | Found | |
|---|---|---|
| K1. Two or three, growing on their own | "not settled" 30 of 30 | holds |
| K2. Two or three, 0.5 or 2 times 1 on their own | "not settled" 30 of 30 | **misses:** line wanted "settled" |
| K3. One, at random | "settled" 14, "not known" 1 | holds |
| K4. None | "settled" 15 of 15 | holds |
| K5. Two and three at random | same word as 8 changes in 13 of 29 counted; 11 "not known"; **5 said "settled" where 8 changes lie 0.06 to 0.8 apart** | **misses** |

**K2: my "known beforehand" was wrong, not the program.** A general small change of A mixes a little of the strong motions into the empty ones, as large as they are themselves; then S isn't E²R there. Changed only inside each group, the memories agree to 7e-5; changed in any way, they lie up to 0.9 apart. **That holds for one empty motion too, if E keeps it apart from the rest** (0.006 to 0.7). With E at random one empty motion was settled in all 15. So "one empty motion has one limit" needs a motion that the others feed.
**K5: two changes are too few.** The memory hangs on the way R goes to zero only in some directions, and two random ones can miss them. So the word "settled" can't be trusted; "not settled" can: it is a difference seen.

**Use for now:** only the word "not settled". Every answer states the smallest r/r_max per block and says nothing on memory below 1e-12, as Ada ruled. A better test would look for the worst direction instead of drawing two; not written.
