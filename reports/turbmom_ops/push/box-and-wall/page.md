# Which findings from the small box may hold beside a wall? First pass (Ada, 1 January 2027; paper, one hand, unjudged)
**Judged in brief** ([report](../../judge/push_turning_at_wall_derivation.md)): right in the main. Corrected: "one drag" falls near the wall through the wall's own direction, already in even shear (ratio 2.0 at height 1/k, 1.05 at 2/k), not through (a). The .02 box is like y+ 21, only the .04 one like 30 to 50. "The exact demands carry over" is too general: that one doesn't.
Asked because most benchmark rows have walls and this week's work had none. No flow run, no benchmark value used. Numbers: [map.txt](map.txt).

## 1. Where is the box, in a wall's terms?
One number compares them: **shear x span^2 / viscosity**, span = room for one streak pair (Lz).

| place | the number |
|---|---|
| box at viscosity .04 | 987 |
| box at viscosity .02 | 1974 |
| wall, span 100 wall units, slope at y+ 5; 10; 15 | 9000; 5300; 3100 |
| same at y+ 20; 30; 50 | 2100; 1100; 570 |
| layer above, slope 1/(.4 y): a span of 3y has 987 at | y+ about 44 |

Used as a ruler only, in no equation: streaks some 100 wall units apart, the common wall curve (.4, 26). From memory, to be cited before anybody quotes this.
**Reading:** by this number the box is like y+ 30 to 50. Where the wall makes its streaks (y+ 10 to 20) the number is two to five times that of our usual box (.04), one to three times that of the .02 one. *One number can't make them alike:* beside a wall the shear halves within a streak's own height.

## 2. What a wall changes that the box hasn't got
a. Shear that changes over a swirl's height, so "turned even shear" and every symmetry in y are gone. b. No slip and no flow through: up-and-down motion is held down, pressure is thrown back. c. Swirls of a size set by y. d. Energy carried in y from one height to another. *Still there:* sliding along the stream and across, mirror across, energy kept by every trio.

## 3. Sorted
| Finding | Rests on | Beside a wall |
|---|---|---|
| Carrying counted as forgetting is wrong (T0769) | exact, for an even ride along the wall | **holds** |
| A steady streak pattern may slide across; no spring may hold it | sliding across | **holds** |
| Kicks with energy kept in each copy can't be drawn blindly | energy bookkeeping | **holds**, with its conditions |
| One drag for mean flow and wide weak streak | turning about the stream, even shear | **falls** (a) |
| Roll braked less, by pressure | endless linear sum, even shear | **open**: the wall adds its own pressure |
| Scrambled trios cost 70% at .04, nothing at .02 | one box, two speeds | **open**; can't be carried over by the number alone |
| Held streak: pairs push right | one box, streak slope in z only | **open** |
| Largest swirls stand up and down | one box | **open**; b works against it |
| Sizes, "half", "a third", all percentages | net, box, speed | **don't carry over** |

## 4. What this says for the plan
The exact demands carry over, the measured sizes don't. So box numbers may sort out *wrong* closures, they can't show a right one. The gap in the record: **no finding of this week has a partner beside a wall.** Cheapest next step on paper: shear alone beside a no-slip wall (linear swirls, slope changing with y), the same questions of brake and push as in `two-brakes/`. Its prediction is to be written first.
*Choices:* Lz as the span; slope at one height for the whole swirl (not forced, and the weakest step).
