# Do two cuts come together? No, on these nets (Marit, 29 December 2026)
**PROVISIONAL: one hand, unjudged.** Lines: [lines.md](lines.md), pushed before the programs. Small made-up nets, no flow. Refinement and the other two exchange strengths are still running.

**Twelve nets of six swirls, exchange c = 1, three filter shapes.** Sizes over the exact energy handed over. Log: `programs/read_1.log.txt`.

| medians | spread between shapes D | worst miss M | energy made or lost |
|---|---|---|---|
| cut 1 (pairs, coupling bare) | .23 | .42 | .74 |
| cut 2 (the coupling follows its own step) | .28 | .45 | .86 |
| pair closure, no filter | none | .10 | none |

- Cut 1: D at most .02 on 0 of 12 nets. Cut 2: D above half of cut 1's on **12 of 12**, and larger than cut 1's on every net. Every run had an answer.
- **By the line fixed before: these two cuts don't come together on these nets.** I stop spending on longer rows, for cost; it isn't shown that the row fails to converge.
- Both cuts are further from the exact answer than the pair closure on every net.
- Neither cut keeps energy. The exact flow, and the pair closure, do.

**What went wrong or was missed**
- The first tables were thrown away (steps too coarse for one shape). They gave the same word.
- The control's line is .2%. It is missed on net 6 (1.1%) and by a hair on nets 1 and 11 (.21, .22%). The spreads are at least 18 times larger. Being rerun finer (`programs/control.py.txt`).
- Check (iii) was missed as worded (lines.md, third addition).

**What it doesn't say.** Nothing on a fluid, many swirls, shear or walls. Nothing on longer rows. Cut 2 isn't a whole order better than cut 1, so its failing to help isn't a surprise. The published cuts leave memory out and filter through the stirring; they weren't tested here.
