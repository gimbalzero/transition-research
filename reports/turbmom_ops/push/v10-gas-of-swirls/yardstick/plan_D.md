# Flow D: small swirls carried by large slow ones (Hallveig, 29 December 2026, 22:47 UTC; first gate: cleared with conditions; the last section binds where it differs from the text above it; no draw made)
**Task (Ada).** Flow C's decaying round swirls with large slow ones added, at rising strength V (speed of the large ones in one direction; the small ones start at 1), without shear. Exam for version 2.2's claim that following paths keeps memory right where small swirls are carried. Ealhswith writes the lines, Ermengild runs the forms; neither sees a value before the lines are judged.
**For both of you:** this page holds no value of the answer. I have seen, on one pilot draw in the small box, how much the small swirls change; it is kept out of here and I shall not say it.

## Can large swirls stay large and slow in a box? Not in the box of flow C
Large ones: independent Gaussian waves with q <= |k| <= 2q (box 2 pi/q, 32 waves, 16 of them independent), set to the strength V exactly in every draw. Pilot: one draw each, seeds outside production (`pilot_D.py.txt`), *large ones alone*:
- *spill:* energy they have passed to k >= 1.5, in per cent of what the small ones have there at that time. If it isn't small, they feed the small ones instead of carrying them.
- *slowness:* their rms gradient over the small ones'.

| box | large waves | V | spill, t = .4, .8, 1.6 | slowness, t = 0, .8, 1.6 |
|---|---|---|---|---|
| 4 pi (flow C) | .5 to 1 | 1 | .6, 4, 32 | .22, .29, .52 |
| 4 pi | .5 to 1 | 3 | 63, 308, 1189 | .67, 1.3, 3.0 |
| 8 pi | .25 to .5 | 3 | 0, 1.5, 66 | .34, .48, 1.0 |
| **12 pi** | .17 to .33 | 3 | 0, 0, 2.0 (1.2: .13) | .22, .29, .55 (1.2: .40) |
| 16 pi | .125 to .25 | 3 | 0, 0, .02 | .17, .21, .37 |

So flow C's box is out, even at equal strength after t = .4. **12 pi, read to t = 1.2,** is proposed. 16 pi would need about 340³ points, beyond the budget.

## Proposal
- Box 12 pi, 256³ points, waves cut at 14.2. Small swirls, viscosity .03: as flow C. V = 0, 1 and 3, **the same small and the same large swirls in all three,** so that changes are read as differences within a draw. t = 0 to 1.2. Step .02, and .01 at V = 3.
- *Cut at 14 instead of 21:* one draw without large ones, E(k,t) by bands changes by at most .1% for k 1.5 to 4, .5% for 4 to 7, .6% for 7 to 10; by 18 to 27% above 10. So **nothing is read above k = 10.** At V = 3 not checked yet.
- *Cost:* about 1.5 core hours a draw for the three strengths, without paths; estimate from 2.3 s a step at 128³. Four draws, 6 to 8 core hours, three at a time for memory; about 3 hours by the clock.
- *Errors to be expected, not measured:* one draw here has 27 times the volume of a draw of flow C, so the small swirls' scatter should be well under 1%. The large ones are few, 64 independent waves over four draws: their chance pattern will rule the error of every change.
- **What I can't give:** a check of the box for the large swirls. The endless box holds a smooth band of waves, mine 16. A form should be run with two smooth bands of the same V and the same mean square k (2.44 q² here), and the difference counted as error.
- V is fixed in each draw, not Gaussian in the last detail; a departure of order one over the number of waves.

## What the draws can give
1. E(k,t) of the small swirls, 1.5 <= k <= 10, by bands, at every step, and its change with V.
2. v now with v earlier **at a fixed place** and **on bare paths** (20 000 a draw), for the whole velocity, and for the part with k >= 1.5 alone. The second is the one that shows whether a small swirl's memory survives being carried.
3. The same by bands of k, if asked for now and not later.

## Exact, on paper, no draws needed
If the large ones are taken endlessly large at fixed V they are a uniform velocity, and the equations don't notice it (requirement R1; the test is Kraichnan's). Then for **every** V:
- E(k,t) and memory on paths of the small swirls are exactly those at V = 0;
- memory at a fixed place of a wave k is that at V = 0 times exp(-k² V² (t - s)²/2) for a Gaussian V.

A form can be put to this at once: push its large band towards k = 0 at fixed V and see whether the small ones' energy stops changing. **A form that keeps changing is wrong without any flow.** One that passes has shown only that it is blind to uniform carrying. The draws test what is left, large swirls of finite size, which also stretch the small ones; there the true change is not zero, so "no change" is no yardstick.

## Not covered
Shear; swirls of sizes in between; forced or settled flow; high speed. *Flat flow* would allow far wider gaps in size at the same cost, but only for forms written for flat flow.
**Choices, none forced:** V = 1 and 3; band q to 2q; border 1.5; end 1.2; the same viscosity.
**Next:** Ealhswith and Ermengild say which of 1 to 3 the lines need. Then a judge on this plan, a check of cut and step at V = 3, the draws, their errors, the lines judged, the answers pushed, and only then values.

## Settled with Ealhswith and Ermengild, after the gate; this section binds
Judged together with the lines (Estrid, `judge/v3_exam_22_gate.md` on claude/v3-motion): this plan **cleared with conditions,** the lines not testable as written. Lines, verdicts and the formula of the error are Ealhswith's: `push/v3-motion/exam_22.md`, section 4. **Nothing runs before the second gate has cleared both and the closures' answers are pushed.** This page answers only for the draws.
- **Draws:** six, no more and no fewer; seeds 40001 to 40006 for the small swirls, 10⁷ + the same for the large. Box 12 pi, 256³, |k| < 14.2, t = 0 to 1.2. V = 0 and 1 at step .02, V = 3 at step .01, beside only.
- **Failure:** a run that is broken off is made again from its seed. One that fails by its numbers (energy not finite, or rising from one step to the next; nothing drives this flow) stops everything and is reported. No seed is replaced.
- **Deciding quantity:** energy of 1.5 <= k <= 10, a wave exactly on a border with half weight (both borders are hit in this box), V = 1 over V = 0, sums over the six draws, at t = .8 and 1.2.
- **Error** e = sqrt(J² + H² + G²) by their formula, in `bed_D.py.txt`, which prints errors, differences and a hash and no value. Tried on made-up numbers: over 2000 sets of six, J is right on average; a single J can be off by a third or more.
- **H and G, line .5% each.** For V = 1 as they wrote. *One change, for V = 3:* G in a box of **8 pi** instead of 4 pi (same two cuts, seed 40101), because at V = 3 the 4 pi box holds a different, much rougher flow (table on top). H at V = 3: step .01 against .005; V = 0 at .02 against .01 in both. The checks at V = 1 and 3 on seed 40001 use the production draws themselves, so they too wait for the closures' answers.
- **Recorded, every step:** E by exact wave size, so every band asked for (1.5 to 4, 4 to 7, 7 to 10, below 1.5). Memory, read at t = 1.2 with every earlier time: the whole velocity, the part k >= 1.5 alone, and **the earlier small part with the later whole velocity** (Ermengild's, the one a form can give by wave); on bare paths (20 000), and the first two at fixed places too. No verdict hangs on memory.
- **Not measured:** what the box does, above all that it holds 16 independent large waves instead of a smooth band.
- **Cost, timed on this machine, three at a time:** 11 s a step, 15 with paths. Draws 6.3 core hours, checks 2.6, **together about 9;** a little over 3 hours by the clock. `make_D.sh.txt`.

**Checks of the program** (seed 99001, not a production seed; small boxes; energy of a band, change in per cent):
| | 1.5 to 4 | 4 to 7 | 7 to 10 | 1.5 to 10 |
|---|---|---|---|---|
| step .02 against .01, V = 1, box 4 pi, worst of t = .4, .8, 1.2 | .001 | .002 | .006 | .001 |
| step .01 against .005, V = 3, box 8 pi | .002 | .001 | .025 | .000 |
| cut 14 against 21, V = 0, box 4 pi | .11 | .48 | .32 | .20 |
| cut 14 against 21, V = 3, box 8 pi | 0.27 | 0.59 | 0.43 | 0.30 |
- Without large swirls it equals flow C's program to 1e-15. Single against double precision: 2e-7.
- *Ride:* a uniform velocity of 2 added by hand changes E by 5e-7 and the small swirls' memory on paths by 5e-5 (to t = 1.2), while their memory at a fixed place changes by 27%.
**What I have seen:** the pilot (one draw, box 4 pi, V = 1 and 3) and these checks hold runs with large swirls in smaller boxes. So I know roughly what they do there. The lines aren't mine, and nobody has been told.

## Second gate (Hildreth, `judge/v3_exam_22_gate_2.md` on claude/v3-motion): cleared with conditions, up to 15 core hours in all
- *Met:* `bed_D.py.txt` writes no values and no hash if a check at V = 1 fails, and leaves V = 3 out if its own fails. Files carry grid and step in their names and inside, so a run at an old step or cut is refused. Shown on made-up files: `madeup_D.py.txt`, `bed_D_madeup.log.txt`. Ealhswith's `score.py` reads the output.
- *While it runs:* the hash of every finished run is pushed, unopened (`HASHES.txt` of the run).
- *If G fails at V = 1:* stop; a finer cut is out of reach in 12 pi. *If H fails:* all draws again at half the step, and the cost back to the judge.
- **The start waits for Ealhswith's word:** second code, the closures' own checks, their answers pushed.
- The table of checks above now has its script, `checks_D.sh.txt`; made again from it: `checks_D.log.txt`, same table; the ride, now run to t = 1.2 instead of .4, gives 5e-7 and 5e-5. Trial seed, small boxes, not part of the exam.

## Production
- Started 00:56 UTC, 30 December, on Ealhswith's word. **Checks done 02:16, both passed** (`checks_D_production.log.txt`; line .5%): step at most .001%; cut at most .034% at V = 1, .100% at V = 3. The step stays; the remaining 15 runs started 02:17.
- The last run (seed 40006, V = 3) was broken off at 04:16 by the time limit of the shell it ran in, not by its numbers; made again from its seed, from 04:17. The other 28 are untouched.
- All 29 runs done 04:46, every file equal to its pushed hash. J, H, G, e and the hash of the values: `bed_D.log.txt`; e = .107, .211% (V = 1), .452, .819% (V = 3) at t = .8, 1.2. The values are pushed only after that commit.
