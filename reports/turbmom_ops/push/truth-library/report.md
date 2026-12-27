# A plane channel held in full, Re_tau 150 (Bertrand)

**Answer in five lines.**
1. The team has an exact simulation of a plane channel, checked, with a page on [how to use it](howto.md); 4 cores give a main box of 1885 x 942 wall units in about 3.4 minutes per time unit.
2. Averages over 200 time units: the stress line holds within 0.14%, all budgets close within 0.3%, error bars are at most 1.3%. Against the published case 28 of 30 quantities lie inside 2%, none fails, two are undecided (rms v and -uv at y+ 5).
3. **It is not converged by the plan's own mark:** the coarser box B differs from A by 6% (rms v), 3% (rms w) and 7% (-uv) at y+ 5. One is undecided (rms v at 15); 26 of 30 agree within 2%.
4. So A may be used from y+ 30 up, with its label, "A: settled, not converged; near-wall values open (M3 fail, M4 undecided at y+ 5)"; everything below is open.
5. The data can only show where an idea is wrong. They set, choose and support nothing.

## What was run
| Run | Box (h) | State |
|---|---|---|
| A main, B coarser | 4 pi x 2 pi | done, t 10 to 210 |
| C half box, D quarter box | 2 pi x pi, pi x pi/2 | both done; released, each only against itself |
| E larger | 8 pi x 4 pi | done on Marisol's machine, t 10 to 50; read once |

## Marks, t 10 to 210 ([table](data/marks_t210.txt), PROVISIONAL)
| M1 stress line | M2 budgets | M3 two resolutions | M4 published | M5 its budgets | M6 error bars |
|---|---|---|---|---|---|
| pass | pass | **fail** | undecided | pass | pass, A and B |

At t 110 M6 had not passed, so both were extended once, as the plan says ([first table](data/marks_t110.txt)). The longer time changed no word but M6's and that of rms w at y+ 5 (undecided, now fail) and -uv at 15 (undecided, now pass).

**Twice the time didn't mend M3.** The bars halved and the misses at y+ 5 stayed (rms v 6.3 to 5.9%, -uv 7.3 to 6.9%), and rms w joined them. So the difference left there comes from the nets, not from chance.
*What a mend would cost:* a run with 1.5 times the waves each way (0..95, +-95, degree 128) takes 1.1 s a step and about 1100 steps per unit time, by the grid speed limit: some 20 minutes per unit, about three days on 4 cores for 200 units.
Even that might not pass at y+ 5: the joint bar of -uv would be about 1.9%, so the two runs would have to agree almost exactly, or both run longer. The same test in a small box is cheaper but blunt: D's bars on rms v there are near 3% after 300 units.

## Is the grid fine enough, is the box long enough? ([table](data/reach_t210.txt))
- **Grid.** The plan asks that the spectra fall at least 100 times from their top to the last wave. A: 168 at the least. B: 20, for v across the stream next to the wall. This is where B misses A, so B is poor there, which probably makes up part of the M3 failure, perhaps most of it. How large A's own error is, isn't known.
- **Box.** Two-point averages at half of A's box are at most 4% of their value at no distance, for u along the stream, and mostly below 3%. A small part of the longest motions is held back.

## How far are the small boxes from A? That is their result ([table](data/boxes_CD.txt))
| | bulk speed | U, largest | rms v and w at y+ 5 | rms u at y+ 150 | u at half the box length, y+ 5 |
|---|---|---|---|---|---|
| C, half box | +0.5% | 1.2% | -9%, -7% | +5% | 24% left |
| D, quarter box | -1.2% | 1.9% | -17%, -14% | -12% | 61% left |

- The mean flow and -uv from y+ 30 up differ from A by at most 2% (some bars reach past that); the swirls differ more, and not only at the wall: D's rms w is 10% low at y+ 30, its rms u 5 to 6% high at 15 and 30 and 12% low in the middle. **My plan called D "honest near the wall only": withdrawn.**
- The cause isn't separated: D's grid is finer too, so part of its -17% may be A's own error.
- C and D don't drift and pass the stress line and the budgets ([lines](data/steady_CD.txt)).
- D is a different flow with nearly the same mean. An experiment made in D compares D with D, never with A.

## Does a box twice as long and wide change A? **Undecided** ([table](data/box_E.txt))
*Forty time units can't tell.* That is the word for the whole, by the rules frozen before E was read. Of 30 averages, 22 are "not seen to matter", 8 are undecided, none is "it matters". The undecided ones: rms u, v, w and -uv at y+ 5, rms v and w at 15, rms u and w in the middle.
E passed what it had to: its odd waves hold 75 to 76% of the swirl energy in every block (at least 65 asked), no drift was seen (no proof that it is settled), stress line 0.09%, budgets within 0.26%. Its bars reach 2.9%: not settled.
E carries A's labels. It isn't released for anything else, and it isn't support for A. I ran the reading program again on the pushed files: the same text, byte for byte.

## What failed or was changed after the plan
- The finer run was dropped after the averages were seen: with 20 time units it could never have passed. My slip in the plan.
- The cost was counted at 400 steps per unit time; it took about 700. Box E went to a second machine for that reason.
- My first test of whether E has forgotten its start couldn't fail on a steady drift. Theodric found it; the repaired rule is in the [amendment](amendment_E.md).

## Not shown, not checked
- One low speed, one flow, no logarithmic range, nothing longer than the box. Whether A's box is long enough: undecided, above.
- The runs' logs aren't replayed by `tools/verify_logs.py`: a run takes hours. C and D were made again on another machine: the first 16 digits of their hashes agree.
- I know of no line-by-line reading of the averaging program by anybody else; the published case and the budgets are its test.
