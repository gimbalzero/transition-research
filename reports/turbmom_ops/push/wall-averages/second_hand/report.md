# The share of one trio in the wall kernel (Walburgis, 27 December 2026)
**HINT, second hand on design.md section 2, unjudged.** Derivation written at 19:20 UTC before push/wall-averages/ was opened (part 1 of derivation.md; I had read the candidate page, its ruling, the next-form page and the box audit). Made-up flows, linear answers; no benchmark flow, no exact turbulent run.

## Verdict
1. **The design's formula is right, but it is one of several choices.** For one kept trio it is the exact second-order rate of a reading (miss 1e-8), and the two signs add up to the judged kernel (1e-15). A second share, mine, does the same. The two readings differ *at second order*, by .3 to .7 of the second-order part in my one-leg cases.
2. **The planned wall test can be run as far as this point goes,** if the share is named and frozen as a choice.
3. **The finished box test: yes, its candidate used a wrong term, but the averages I could check hardly moved.** Its Z, as printed in next-form (7), is right only for (k,q) and (k,-q) together. For a lone trio the first term of Z has the wrong sign, *with real averages too*. The design's "real averages should hide it" holds for D and F, not for Z.

## What "read on nudged paths" means on a cut set
Nothing is carried on paths there, because the missing products are what would carry it. The reading is a definition. Only the terms with the bent swirl are forced by the leg; the rest (D, half of Z) can be shared in any way whose odd part cancels between q and -q. Each such reading has an exact rate, but most need an extra product that isn't in the form (5) to (8). Asking for no such product leaves my share P, the design's K, and mixtures of them. Asking also that F be the shift of the leg's *own* mean force, (eta'.grad)<(u*.grad)u>, leaves only P.

## Term by term (u = u_q, * its conjugate)
| Term | Design | Ruling |
|---|---|---|
| S, h | the leg's own | right, same as mine |
| D: T_ij, d with U'' T_yy | in time order | right, same as mine |
| Z | (eta'.grad)u put into a | right with its F. Mine: (eta'.grad)u* put into b |
| F | eta'_i<u*_j d_i d_j u + (d_i u_j) d_j u*> | right with its Z; not the shift of one mean force. Mine: (eta'.grad)<(u*.grad)u> |
| (8) | last field u* in a, u in b | right |

Mixing one's Z with the other's F is wrong. **Trap:** one2.py's header names only modes a and b, and b is *not* the design's formula: it misses by .62 to .68. The right one is mode c (replay.log: 2e-6, 4e-9).

## Checks
| One trio, walls (trio_wall.py; U0 = 0, 4, 9; 8 and 12 modes) | miss of the rate | with its extra product |
|---|---|---|
| P, mine | 2e-9 to 9e-8 | none needed |
| K, design | 3e-9 to 9e-8 | none needed |
| page's eta'1 kept whole (W) | .48 to .74 | 1e-9 to 1e-7 |
| D shared half and half, F as in P | .10 to .15 | 2e-9 to 9e-8 |
| paths of both signs, one product | .30 to .59 | 1e-9 to 1e-7 |

The expansion agrees with the cut equations solved at finite strength (1e-9 to 4e-8). Twice one leg isn't the judged kernel: off by .8 to 2.5.

**Box, one trio** (trio_box.py, real averages): P 4e-14 to 3e-9; the printed (7) for one q misses its own reading by .8 to 3, and P's by .2 to 3 with shear or viscosity. Without both it is P's exactly.

**Effect on the box test** (box_effect.py: the audit's engine, closures only, the sign turned):
- In its nets 70% of the kept trios have no partner, but only 4% (d = 1) by start energy.
- *One lifetime, or S tau0 = 2:* its averages move by .0002 to .0067, against its lines of .05 and .25. One run at d = 2 (5 steps, S tau0 = 4): .002. The summed uv part moves by up to .4% on net 4 with the cap, 1% without it, 3% on net 3.
- *S tau0 = 4 at 1.5 lifetimes:* .0013 to .0017 where the run stays finite. At other step sizes (16 to 40) the corrected form blows up, or shows .02 to .04. Where I looked, that began at the last ages in waves that are practically empty (energy 1e-15, viscosity times step 3 to 6); the full waves still differ by .0015. The printed form blew up once too, at 16 steps. **For these cells I can't tell.**
- So I see no reason for the outcome to change, but the corrected form wasn't run at the frozen 48 and 72 steps. S and Z stay untested there, as the audit said. The program check couldn't see it: both codes were typed from the same printed (7).

## What a single share keeps
- *Uniform slip:* yes. Shifted U: 1e-11. A large partner's carrying (q to 0) cancels leg by leg for P; with paths of both signs it doesn't.
- *Energy per trio:* yes, by algebra: one memory number per trio serves all three legs, whatever the share.
- *No slip:* as judged, no better. X vanishes at the wall, true P X slips (.03 to .13), its normal part doesn't. On no-slip modes the slip is hidden.

## Asked for
1. Freeze P or K with a reason, before any solve. I'd take P: its F has a meaning for one trio. Print the closures' distance between the two: it measures what this choice is worth on the net.
2. In cut nets without walls: Z's first term is - c_q(r,t) q^T where (k,-q) is missing. Add a note to next-form (7) and the box report.
3. Name mode c in one2.py's header.

## Not checked
How far P and K part on a real net with sums over many partners; full answers or the cap inside a share between walls; tiny.py; which share lies nearer to exact averages; the box at d = 2 beyond one coarse run. The box effect uses the audit's engine, not a program of mine.

**Withheld (coordinator, 27 December):** `where.log` printed a closure's exchange wave by wave in shear, which C1 (`push_12_26.md`) forbids. It was pushed for about an hour (50810414) and is taken out; it stays in the history. Nobody opens or quotes it.
