# The smallest flow that lives and whose twin dies (Ada, 1 January 2027; unjudged)
**JUDGED 1 January 2027: upheld with limits** ([report](../../../judge/push_starving_and_speed_audit.md), Ortlinde; use its safe wordings only). **Stands:** sections 1, 3, 8 to 10 in numbers; on nets 20 and 40 pairs' total is right at .02 by two opposite errors. **Goes too far:** section 5's "cost nothing", since at .03, where nobody dies either, random signs take 14% of the energy and 18% of the stress (judge's run), so only the *death* is the edge's; section 10's "pairs miss something that makes the slower flow stronger" (on net 8 it is pairs that move). **Not converged:** the sizes for the wave and the roll (.94, .63, .51 and .83, .55, .46 over nets 8, 20, 40). **Step:** half the step moves pairs by 2.3% at .02, net 8. In section 6 the row without the wave should read .959 and .976.
Lines: [lines.md](lines.md) (502cd0e1), pushed before the runs. Box 3:2:1, shear alone, viscosity .04, net 8, (0,0,1) taken out: 280 waves.

## 1. Read: no word, and my guess was wrong
**My own check failed, so the lines give no word.** The exact flow had to give .744 over 90 to 180; it gives **.662 +- .023** (3.2 errors off). The reason is in the output: **the exact flow dies too, slowly.** 13 of 128 draws are gone at t = 180. The .744 was read over 30 to 75; there this run has .72 to .79. I had set a check for a later window than the yardstick's, and wrote "the flow lives there" for what is a long life, not an endless one.

| t | exact flow | twin, random signs | pairs (step .15; at half the step) |
|---|---|---|---|
| 36 | .793 +- .025 | .623 +- .019 | .646; .649 |
| 72 | .717 +- .022 | .419 +- .016 | .432; .435 |
| 108 to 126 | .70 | .268 to .204 | .26 at 120 |
| 144 to 162 | .66 to .62 | .163 to .133 | .18 at 156 |
| 90 to 180 | .662 +- .023 | **.195 +- .015** | |
| dead at 180 | 13 of 128 | **81 of 128** (half step: 41 of 64) | |

Pairs: energy of all but the waves (0,0,n); flow and twin: of all, which differs by half a percent.
- **I expected .7 for the twin. It is .29 +- .03.** By the numbers the second word, "the signs keep it alive", would have fallen on the count of the dead; I don't claim it, since the check in front of it failed.
- **Seen, without a line: pairs starve along the same curve as the twin.** So in this flow nothing points to a second fault of pairs beyond the random signs. (The twin's mean is made of living and dead draws, pairs' isn't; the agreement may be partly luck.)
- Half the step changes neither twin nor pairs.

**What it teaches.** In the large flow random signs cost a fifth of the stress. Here, with the longest wave gone, they cost the life. What keeps this flow going is which way trios push *together*: in loops, which no average of pairs holds.

## 2. Next: which trios' signs?
[lines_which.md](lines_which.md).

## 3. Read (09:15 UTC): this border isn't enough
Lines: [lines_which.md](lines_which.md) (ce1e5dd3). Output `A.txt`, `B.txt`.
| signs true | E, 90 to 180 | R, over the flow's .662 | dead of 128 | predicted | word |
|---|---|---|---|---|---|
| all | .662 +- .023 | 1 | 13 | | |
| **A: streaky trios only** | .342 +- .025 | **.52 +- .04** | 45 | above .7 | **none, the number** |
| **B: tilted trios only** | .224 +- .025 | **.34 +- .04** | 78 | below .45 | **"these signs aren't enough"** |
| none | .195 +- .015 | .29 +- .03 | 81 | | |

- **My claim isn't borne out.** True signs in the trios with a streak give back about a third of what random signs took (.29 to .52 of 1), though these trios are only a quarter of all. They aren't enough. The tilted ones' signs matter too: with them random half the energy is missing. They aren't "only drain and noise".
- So "keep real what the shear leaves standing, average what it tilts" doesn't have the life in it *in this flow, with random signs standing for the average*. That agrees with T0834.
- It bears on the plan of pairs about a real streak: keeping one streak real, or all of them, isn't likely to mend pairs by itself. Not shown for a closure, nor with the longest streak in.

## 4. Is it really life against death? A doubt of my own
Gains and losses almost balance here: the flow gets .175 from the shear and spends .176. What the twin gets per energy at *like* energy is only some 5% less (t = 36: .246 at E .62; the flow: .257 at E .62, t = 162). Near the edge where viscosity puts a flow out, a shortage of a few per cent is enough to kill. **Then the large contrast is a small fault seen through a strong glass, and no new one.** Test: half the viscosity, [lines_edge.md](lines_edge.md).

## 5. Read (09:20 UTC): away from the edge random signs cost nothing
Lines: [lines_edge.md](lines_edge.md) (83e3f5e6). Output `e02.txt`, `t02.txt`. Viscosity .02, longest wave out, net 8, 64 draws each.
| | flow | twin, all signs random | twin over flow |
|---|---|---|---|
| energy, 90 to 180 | 1.630 +- .011 | 1.620 +- .016 | **.994 +- .012** |
| stress | -.438 +- .003 | -.432 +- .005 | .986 +- .013 |
| dead | 0 of 64 | 0 of 64 | |

- **Word: "the death belongs to the edge".** I had predicted .75; it is .99. The rest of that word, "a shortage of ordinary size", is *not* borne out: away from the edge there is no shortage to see at all.
- So the headline of section 1, life against death, was a small thing at a place where little decides much. I take it back as a case for what pairs miss.
- **A trap named beforehand is there:** .24 of the .44 that the shear puts in leaves at the edge of the net, .20 by viscosity. This is a flow ruled by its cut.
- **What makes me look again:** *with* the longest wave random signs cost 17 to 20% of the stress (other net and viscosity). Without it, nothing. Next: [lines_longest.md](lines_longest.md).

## 6. Read (09:30 UTC): in this flow there is no fault to place
Lines: [lines_longest.md](lines_longest.md) (8d55408e). Viscosity .02, net 8. Pairs settled (30 to 60 against 60 to 90: 1.3%); a past of 12 gives the same digits to t = 60.
| over the flow's | without the longest wave | with it |
|---|---|---|
| twin: stress; energy | .986 +- .013; .994 | **1.012 +- .015; 1.019** |
| **pairs: stress; energy** | **.949 +- .007; .97** (without the wave's own, which only looks on) | **.989 +- .010; .995** |
| the roll's energy (up-down part of (0,0,1)): twin; pairs | | **.75; .82** |

- **Word: "no fault to place here".** My claim, pairs right without the longest wave and short with it, fails: with it they are right in stress within 1%, without it 5% short. Predicted .75 to .80 with the wave: wrong.
- **The roll is too weak all the same,** by a fifth to a quarter, and the stress doesn't feel it: (0,0,1) carries 6% of it here.
- *The flow is ruled by the cut* (named beforehand): more than half of what the shear gives leaves at the edge of the net. Such a flow may forgive any closure. So this says little for pairs.

## 7. What it does bring up
The 30 to 35% that pairs lack in this box were all read at viscosity .04, close to where the flow dies. `lines_321.md` named that rival reading on 31 December ("near the lowest speed at which this flow lives, a closure that is a little weak loses much") and wrote an addition for it, not run since "no answer would change what we do next". **Now one would:** [lines_speed.md](lines_speed.md).

## 8. Read (10:10 UTC): right by the lines, and not to be trusted yet
Lines: [lines_speed.md](lines_speed.md) (67cf5a67). Box 3:2:1, net 20, viscosity .02. Pairs settled (.3%); half the step for the flow: same within an error; nobody died.
| pairs over flow | viscosity .04 (31 December) | viscosity .02 |
|---|---|---|
| **stress** | .707 +- .009 | **1.011 +- .018** |
| of it, the wave (0,0,1) | .424 | .62 +- .04 |
| all others | .809 | **1.08 +- .02** |
| energy | | 1.07 +- .02 |
| the roll's own energy | | .54 +- .04 |
| *the flow's share carried out at the cut* | *.13* | *.30* |

- **Word by the lines: "most of the shortage at .04 belongs to the low speed"** (asked above .87; I had said .88; the cut's share is just under the third at which no word falls).
- **The right total is two wrongs:** the wave too weak by four tenths, the crowd too strong by 8%. The roll is as weak as ever.
- **Why I don't trust the word.** Pairs hardly moved (stress .394 at .04, .407 at .02). *The flow moved:* .557 to .403. And at .04 the finer net raises the flow's stress by 18% (.557 to .658, net 40), though only 13% leaves at the cut there. At .02, where 30% leaves, net 20 must be held down more. So what agrees with pairs may be a flow that its net has starved. The limit of a third was too kind; I set it, and I don't move it after the fact.
- **So:** the same at net 40, lines: [lines_speed_40.md](lines_speed_40.md).

## 9. Correction (11:30 UTC): two lines counted as zeros
My averages of the pairs' runs in sections 6 and 8 took the header and the last line along as rows of zeros, so the pairs' numbers were .5 to 1.5% too low. Redone with [rp.sh.txt](rp.sh.txt) from the full rows (`*.rows.txt.gz`). No word changes.
| | said | right |
|---|---|---|
| net 8, with the wave: stress; energy; roll | .989; .995; .82 | **.999 +- .010; 1.005; .83** |
| net 20: stress; energy | 1.011; 1.07 | **1.026 +- .018; 1.087 +- .019** |
| net 20: the wave; the others; the roll | .62; 1.08; .54 | **.63 +- .04; 1.10 +- .02; .55 +- .04** |

Net 20's settling is 1.2% in stress between the two windows, not .3% (limit 2%).

## 10. Read (11:30 UTC): the agreement stays on the finer net, and so do the two wrongs
Lines: [lines_speed_40.md](lines_speed_40.md) (2b565862). Box 3:2:1, viscosity .02, net 40. Pairs settled (.4%); nobody died; .148 of the gain leaves at the cut (limit .15).
| pairs over flow | .04, net 40 (31 December) | .02, net 20 | .02, net 40 |
|---|---|---|---|
| **stress** | .654 +- .012 | 1.026 +- .018 | **.991 +- .020** |
| the wave (0,0,1) | .402 | .63 | **.51 +- .02** |
| all others | .738 | 1.10 | **1.12 +- .03** |
| energy | | 1.09 | 1.07 +- .01 |
| the roll's own energy | | .55 | .46 +- .02 |

- **Word by the lines, on two nets: "most of the shortage at .04 belongs to the low speed".** I had predicted .80 and told the owner I didn't trust net 20. Wrong: the flow rose by 19% as I said it would, but pairs rose by 15% too.
- **It isn't agreement.** The longest wave carries half of what it should, its roll has less than half its energy, and the crowd carries 12% too much. The two cancel in the total. Nothing says they'd cancel at another speed: at .04 both are short. *A guess:* the total is on its way through 1, not at rest there.
- **What moved between .04 and .02 is the flow** (stress .658 to .480, net 40); pairs went from .430 to .476. So pairs miss something that makes the slower flow *stronger*.
- **Not shown:** why; other boxes, speeds or walls; a past longer than 6 on these nets; half the step for pairs at nets 20 and 40, or for the flow at net 40.
