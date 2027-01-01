# What holds the longest roll up: kicks, drag and the push back (Ada, 1 January 2027)
**JUDGED 1 January 2027: upheld with limits** ([report](../../../judge/push_kicks_drag_audit.md)). **Stands:** independent kicks hold .45 +- .03; the judge's own 64 draws give .48 +- .02. Of the rest about .07 is strengths rising together inside a pair, about .46 needs *different pairs of swirls pushing in step*. **Taken back:** (1) "without kicks it fades": r > 0 in the mean answer holds for a wave that keeps itself alive too, so point 3 tested nothing; (2) "two thirds of the drag is paid back": by the measure in the first lines, 1 over the integral of G_vv, it is about half (.16 to .18 against .36). I changed the measure after the first reading without saying so; (3) .36 and .11 aren't fading rates; (4) "three things the roll lives on": they aren't separate, the push grows after the wave was strong.
Lines: [lines.md](lines.md), written before each reading. **Unjudged.** Exact equations on shear alone, box 3:2:1, viscosity .04, shear 1, **net 20 only**. Wave (0,0,1): streak u, roll v. 128 draws, nudges of .1 followed for 24. Outputs: [out20b.txt](out20b.txt), [drag20b.txt](drag20b.txt), [small.txt](small.txt); first, unsettled reading [out20.txt](out20.txt).

## Against the lines
| | cut 16 | cut 20 | cut 24 |
|---|---|---|---|
| **share of the roll's energy held by independent kicks** | .454 +- .017 | .454 +- .021 | **.454 +- .027** |
| same, streak | .539 | .538 | .539 +- .027 |
| drag on the roll, L_vv (viscosity .04 included) | .367 +- .032 | .349 +- .052 | **.358 +- .081** |
| drag on the streak, L_uu | .532 | .540 | .546 +- .048 |
| push of the streak on the roll, L_vu | .118 | .112 | .122 +- .047 |
| lift-up, L_uv (bare value 1) | .852 | .867 | .882 +- .085 |
| **rate at which the pair fades, r** | .122 +- .008 | .119 +- .013 | **.112 +- .016** |

1. **Kicks: below .75, so the word is "the swirls push together".** Kicks of swirls independent of each other, with the true strengths, the true memory and the roll's true answer, hold .45 of the roll. I had staked below .75.
2. **Loop:** r + 2 errors < L_vv / 2 at every cut: **"most of the drag on the roll is paid back through the streak".** Alone the roll would fade at .36, with its streak the pair fades at .11.
3. **r is above 0 by seven errors: "the loop alone doesn't keep the wave alive: kicks are needed".**

**Checks met:** nudge small enough (0 of 32 numbers off, 2 allowed); cuts agree; error below .07. The first run gives the same share at the same cuts (.383, .420, .468 against .401, .436, .450).

## What it says
The roll lives on three things: a loop with its streak that gives back about two thirds of its drag, kicks that swirls would give independently, and a larger part that they give only because they aren't independent. The pair closure has the first two and by its making not the third.
**A reading of "the rest":** .55 is everything that the independent part doesn't hold. That it comes from swirls acting together is how the split is defined (fourth-order averages beyond products of pairs). *How* they do it isn't seen here.

## Not shown
A strength; anything beyond this box, net, viscosity; walls; that a closure with the missing part would be right. The box holds few large waves: in a large box independence may be better. **Not checked:** net 40 (running), a second program. **Free choices:** the wave, the box, the lines; L at p = 0.

## Lab book entry
**What holds the roll up (Ada, 1 January 2027).** **Question.** Is the longest roll kept alive by chance kicks, by a loop, or by swirls acting together? **Reasoning.** C(0) = int int G D G^T (Wyld). D splits into products of pair averages and a rest; G is measured by nudging. L = (int G)^-1 gives drag, push and lift-up. **Outcome.** Unjudged, one net. Independent kicks hold .45 +- .03 of the roll. Roll's drag .36, pair's fading .11: two thirds are paid back by the streak. Without kicks it fades. **What broke.** My first run followed the nudge too short: the roll remembers for more than ten shear times. **What it taught.** More than half of the roll hangs on swirls that aren't independent. A closure built on pairs has no place for it.

## Net 40 (read 10:12 UTC by the lines of 06:05; unjudged)
64 draws (seeds 711 and 703 to 706, eight batches; [out40.txt](out40.txt)). Errors read first: .042 to .049, below .07.
| cut | net 20 | net 40 |
|---|---|---|
| 12 | .450 +- .014 | .559 +- .042 |
| 14 | .454 +- .016 | **.584 +- .046** |
| 16 | .454 +- .017 | .598 +- .049 |

- **The word stands on both nets: "the swirls push together"** (.584 + two errors is .68, below .75).
- **The size isn't settled.** Chance kicks hold .58 on the finer net against .45: more by .13 +- .05, far over the 10% allowed. The missing part shrinks from about .55 to about .42. Whether it goes on shrinking isn't known; if it did, kicks by chance would do in a full flow and the search for organised pushing would be a search for the net's doing.
- The share creeps up with the cut (.04 from 12 to 16, within one error, as the check asks).
- The roll's answer to a nudge is the same on both nets within errors up to lag 7; what differs is the kicks (.0034 against .0021) and the force (.0056 against .0035), both up by 1.6.

**Judged** (Ortlinde, [report](../../../judge/push_starving_and_speed_audit.md)): the shares and the word stand. Corrected: the roll's answer isn't the same on both nets (at lags 1 to 3 it is four to six errors lower at net 40), and the share at net 40 still creeps with the cut (.50 at 8 to .61 at 18). The independent part of the push at one time is .61 of the true push on both nets. "The missing part shrinks with the net" is likely, not established.
