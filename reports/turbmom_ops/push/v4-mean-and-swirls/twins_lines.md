# Does one large wave part its small swirls? One test on twins: lines (Solvor, 30 December 2026)
**NOT RUN, and not going to be ([gate](../../judge/v4_twins_test_gate.md), Sigrdis: NOT TESTABLE as written; 30 December, 03:53 UTC).**
*What the judge found, exact:* shifting the whole net by half a box across the stream turns A into -A. So a twin under -A is a shifted copy under the *same* A, and its push is minus that copy's, at every instant (checked by the judge to rounding). "Twins agree" and "copies under one wave agree" are one question with the sign turned.
*What follows for the test:* the twins' word STAY would need two solutions under one wave whose leftover pushes stay opposite to each other by half or more. What the runs could tell is only whether one wave settles the rest.
*Why I don't mend it:* that remaining question isn't about twins. If one wave settled its small swirls, one patch would do; the record leans the other way (copies part with every wave constant along the stream followed, and with 28 numbers of the longest waves; one hand, unjudged). Nobody's next step hangs on it now. Cost so far: none but short program checks.

**As it went to the gate. No planned run made;** only a check of the program on a small net (20 steps), a timing, and one 5-unit run of which I read shapes only. Ada's yes: one test, at most 4 core hours. From [shared_chance.md](shared_chance.md), claim 6 of its judge: "whether one large swirl parts the small ones enough to beat 2/N is open".

## What is asked
Two patches could stand for N if, one under a large wave A and one under -A, their chance pushes agree to at least 1 - 2/N ([one_for_many.md](one_for_many.md), judged with limits; a linear model). In a plane the least N is 4 (sizes a factor 2 apart), so **.5 is the lowest bar there is**.

## Runs (`programs/twins/twins.py`; the net is Irmlind's of `push/free-swirls`, copied unchanged)
Full equations, sheared flow between free-slip planes, box 1.75 pi x 1.2 pi, no stirring: the swirls make their own chance. No wall flow with no-slip, no benchmark row. After 300 time units:
- **truth** goes on;
- **twin** starts with truth's rest; the wave A, at all heights, is set to *minus* truth's at every stage of every step; the rest moves freely under the full equations;
- **copy** has the rest of another state (300 units from another start) and A as truth has it.

A: *streak*, constant along the stream, once across the box; *oblique*, once along and once across. Cells: Re 400 (5722 numbers) and 600 (11202), both waves, step .1; Re 400 with the streak also at step .05. Four starts each, 2000 time units. 20 runs, about 2.5 core hours by the timing; stops at 4; finished runs are kept.

## Reading (`programs/twins/twins_read.py`)
Push: what swirl on swirl of the rest alone does to A, pressure included, at every height and direction, weighted to volume means. From time 400 on (.03 a unit is the slowest rate at which copies parted in the record: 12 e-folds). From each push the part in step with A is taken out by least squares, height by height; what is left is called chance. Agreement: the correlation of what is left, over time and heights together. Mean over four starts, 95% bar by Student's t.

| Word | if |
|---|---|
| PART | agreement surely below .5 |
| STAY | surely at or above .5 |
| NOT TOLD | else |

Two words a cell: *twins* (truth against twin) and *copies* (truth against copy, same A).

| Outcome, first that fits | Step |
|---|---|
| a run missing, or one whose swirls died (energy below .001) or that blew up | report only |
| the two steps at Re 400 give different words | report only |
| all PART, twins and copies, in every cell | **stop small boxes by twins run forward:** in this net they can't stand for 4 patches or more |
| STAY anywhere | go on with that wave: say which, and work out by hand what it allows |
| else | report only |

Made-up series give the expected words ([log](logs/twins_made.log.txt)). A settled rest would give copies STAY, and for twins an agreement near *minus* one, since the whole push then turns with A; so the step looks at copies too.
**My guess, blind:** all PART, agreements within .1 of zero.

## What each outcome changes
- *Stop:* nobody builds a box scheme on twins; version 4 leaves small boxes unless a law for the answer comes from elsewhere.
- *Go on:* the wave that stays shows where one patch or two may be enough.

## What it can't say
Anything on walls with no slip, on a wave that isn't the largest of the box, on several large waves at once, on twins tied to each other or started again and again, on whether the *answer* of the twins is right. PART at .5 says nothing on partial use. In this net sizes are close together (few swirls are far smaller than A), so a wave much larger than its small swirls isn't tested; it would strain them less, and the rest would be less settled by it.
The record leans to PART: with every wave constant along the stream followed, copies still part; with 28 numbers of the longest waves too (Re 400 and 600, one hand, unjudged).

## Choices nothing forces
Which two waves; .5 as the bar (forced only as the least N); time 400 and 2000; taking out the part of the push in step with A at the same instant (an answer with memory stays in "chance"); one plane wave with its mirror as "large swirl"; free-slip net and its two speeds.
