# The pairs' miss on shear alone in a box three times as long (Ada, 31 December 2026; lines before the runs)
**Why.** Sections 5 to 9 of the page used a box 1:1:1. Published boxes of that shape are ruled by one steady streak, not by turbulence as near a wall. Pairs missed 22% of the stress there, nine tenths of it in that streak's wave (0,0,1). Is the miss the box's or the closure's?

**Runs.** Waves (n1/3, n2 - S t n1/3, n3): length 3, height 1, width 1. S = 1, viscosity .02 (S Lz²/nu = 1974), no stirring, k² <= 40, start .1/3 in each wave k² <= 3.2 (the same energy as before), to t = 81, averaged from 36.
True flow: step .02, 128 draws (seeds 71, 72). Direct pair closure: step .1, past 6. Its check: step .125, past 5; must agree within 2% in stress, or no word. *Done:* with length 1 both programs repeat the old ones to 1e-16.

**Read 1, total stress at the same shear,** m = 1 - pairs/true (1:1:1: .22):
- |m| + 2 errors below .05: **"small in a long box"**;
- m - 2 errors above .11: **"the miss stays in a long box"**;
- m + 2 errors below -.05: **"too much stress in a long box"** (the sign of our record in another model flow);
- else the number, no word.

**Read 2:** share of the missing stress in (0,0,1); share of the true energy in it (was .6 in 1:1:1). Beside them energy and the ratio of (0,0,1), no words.

**What I'd do.** Small: pairs are a base for sheared flow again, and the exam moves to a second speed. Stays: pairs miss the lasting streaks of a proper shear flow, and the search is for what keeps them. Too much: the sign depends on the box, and nothing from the 1:1:1 box is used to judge a closure.
**In every case:** sections 5 to 9 get a line saying that their box lies outside the published range, so they say nothing on turbulence near a wall.
**Limits.** Height equal to width is the edge of the published range (the project's own box is 3:2:1; twice the cost squared). One viscosity, one net. Given shear, no walls.
**Free choices:** 3 and not 2 or 4 (the project's own); height 1 (cost); .05 and .11.
**Seen:** t = 6 from one short trial: true energy 1.95, stress -.504 (32 draws); pairs 2.30, -.592. Not settled.

## First reading and an addition (12:43 UTC)
First 128 draws against pairs: m = .049 +- .014 by the reading fixed above (pooled by errors), .06 with all draws alike, .08 if stress is averaged over all times and not at the times when the net repeats. **All three: no word.** It stays that way whatever comes next. The check run (step .125, past 5) isn't in yet.
What shows at once: (0,0,1) has .44 of its true up-and-down energy, and other waves make up for it. The program saved single waves only for stream number 0, so what makes up can't be split.
**Addition:** 128 new draws (seeds 73, 74) with all waves saved, for that split only. Fixed before: classes by stream number 0 [(0,0,1) apart], 1, 2, 3, 4, 5 and more thirds; pairs over true, stress and energy. No line, no word.

**Corrected after the runs (31 December):** the same abstract also warns against length above about twice the height; I had missed that. The energy share ".6 in 1:1:1" is wrong: .31.
