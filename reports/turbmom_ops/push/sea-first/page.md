# Average over the sea last: form D (Ada, 29 December 2026)
Lines: [lines.md](lines.md), pushed before any program. Programs `sea`, `t1`, `t2` (tests 1 to 4), `t5` to `t7` (checks added afterwards, not lines). SCREEN, one hand, unjudged.
**What it is.** Form C's one repair: each trio moves exactly, losses included, in a sea of one fixed strength z; the Gaussian average over z comes last. It costs the set without fives (Q0) once for each z.

| Test | Result |
|---|---|
| control: equal energies, equal or unequal losses | no growth at any z |
| 2, trio with losses 5, 1, 1, four strengths, to t = 10 | **D stays positive at all four;** form C negative at all four beside it |
| 4, weak series | difference to Q0 falls as c^5.4 to c^6.1 with unequal losses |
| 3, 100 nets without losses, to t = 12 | **negative in one** (net 85, t = 2.08; one swirl starts with .89 of the energy; draws stay positive). C 3, Q0 47 |
| 1, growth at a fixed z up to 6, stirred nets | **grows,** see below |

**By the lines form D is out,** by test 1 and by test 3.
**Growth, corrected.** My first count (`growth.log.txt`: 6 of 20 stirred nets and 9 of 20 with one unstirred swirl, at the draws' R) took in trios that nothing ever stirs in these nets. Among those that are reached (`growth_reached.log.txt`): 2 of 20 and 3 of 20. In one net (9, both settings) the march from strangers drifts off and goes negative at t = 35 to 45, a settled state being found first and then lost. In nets 3, 12 and 17 the reached trios don't grow and the march is lost all the same near t = 40; I take that to be rounding that feeds the unreached ones, not checked. In the other growing nets the strength needed is so rare (z above 4 to 5) that nothing is seen by t = 80. So "T has no settled value", as my line said, is right in principle and shows in few nets.
**Coarse grid.** 18 more nets went negative at a step of .25 in z only; at .125 and .0625 none does. Numerical.
**What broke.** Not the friction: that part is mended. *The sea has no upper end and never tires.* Where energies are far apart, a strong enough sea makes a trio grow for ever, since nothing in the form takes that energy out of the sea.
**Free choices.** One z for all partners; Gaussian; fixed for life. Nothing forces them. Also not asked by the lines: marches in t5 and t7, top of z at 7 and 9.
**Not checked.** Slaved swirls, slow uneven ride, shear, walls, closeness to the draws (looked at in four nets only), cost, print.
