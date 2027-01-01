# Does a wall's flatness turn with a streak? (Ada, 1 January 2027; paper, one hand, unjudged)
**JUDGED: sound with limits as one worked example** ([report](../../judge/push_turning_at_wall_derivation.md), Gerberga; its wordings bind). The integral stands. What falls:
- **Beside a wall -<v'w'> isn't "the push on the roll".** The slopes in y of <v'^2> - <w'^2> push too, as much or more under a wide streak: a low roll can be pushed *against* feeding it.
- **"Only the shear-made part turns" is refuted as an equation.** It holds at birth and rules at short life; by life 4 pressure gives 1.4 times as much <v'w'> as its own flatness would.
- **The sizes hang on choices nothing forces.** Ratio .55 here; .90 to .55 for births that also keep no slip, .35 to .44 for other streaks, .42 to .69 for viscosity .1 to .01, .72 at life 8. With no-slip births the sign is the other way near the wall at short life.
- "Push per energy hardly knows the wall", "push and stress part ways", "about twice": for this streak and these births only.
Claim and lines: [lines.md](lines.md), pushed at 22408bbb before the program existed. Output: [out.txt](out.txt). Linear swirls over a no-slip wall, sums over wave vectors; no flow run.

## Against the lines (S T = 4, height 1/k)
rho at the wall .535, far off .975: **ratio .55. Between the lines (.5 and .85): the number, no word.** I staked .5 or less: missed by a little.
Grids: .538, .537 (finer in y), .534 (finer in waves), .538 (half step), .536 (higher lid), .536 (b = .1 k); all within .8%.
**Push keeps its sign at every height read,** down to .25/k, and every life. Staked, met.
**Checks:** far off rho .97 to 1.00, flatness -.334 and stress .291 of the energy, where the endless sum has -.322 and .293 (`two-brakes/out2.txt`, S T = 4). Flatness is 4% off at the far point and .4% with the lid higher (y = 8).

## By height, S T = 4
| height times k | rho | (v^2-w^2)/energy | push -<v'w'>/g per energy | stress per energy |
|---|---|---|---|---|
| .5 | .31 | -.94 | .29 | .04 |
| **1** | **.54** | **-.69** | **.37** | **.13** |
| 1.5 | .75 | -.50 | .38 | .21 |
| 2 | .86 | -.41 | .35 | .25 |
| 3 | .93 | -.35 | .33 | .28 |
| 8 | .97 | -.33 | .33 | .29 |

## By life, at height 1/k
| S T | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| rho | .12 | .29 | .46 | .54 |
| push per energy, wall / far | .066/.060 | .185/.176 | .313/.275 | .370/.325 |

## Reading
- A rule that reads the push off the flatness gives about twice the true push at height 1/k, three times at half that height, in this model; and worse for short-lived swirls.
- **Not foretold:** push *per energy* hardly knows the wall down to half a swirl (within 15%), while stress per energy falls to under a half there. Seen afterwards, no line.
- So beside a wall push and stress part ways: what fixes one doesn't fix the other.
*Why* is only argued at birth (lines.md): the wall's flatness doesn't ask which way the shear points. For later lives it is a reading, not shown.

## Choices and limits
Births by kicks projected on no-crossing; one size; equal lives; viscosity .04; streak growing in proportion to y (so the slope at the wall is zero); even shear; "height 1/k" from the lines. Real near-wall streaks are as narrow as their swirls: at b = k rho is .48 against .86 far off, ratio .56, the same. Nothing on real walls, nothing on how swirls act on each other.
