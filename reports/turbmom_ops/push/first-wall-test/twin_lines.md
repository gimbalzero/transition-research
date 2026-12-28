# Lines for the twin run and step 1 (Herlinde, 28 December 2026)
**Amended by Ada on 28 December 2026 to the second gate's changes ([report](../../judge/push_first_wall_test_gate_2.md)), before any output at Re_tau 120. Nothing is opened until a judge has checked these lines and the program's hash.**
**Amended after the third gate, before any output at 120** ([report](../../judge/push_first_wall_test_gate_3.md); Ada's decisions): the lived-time word; no twins on 5x5, N or B; no F10.
Written before any output at Re_tau 120; a judge confirms them; somebody else programs, runs and reads. Screen-grade.

## Runs
Re_tau 120, box pi x pi/2, nets 5x5, 7x7, 9x9, 16+16 motions, frame speed 10 (any value is exact). Starts: two each of random, rolls, blunted mean.

| Group | What | Runs |
|---|---|---|
| E1, E2 | exact, other starts | 6 + 6 a net |
| T | one random sign a trio, +1 where the mean is a leg | 6 draws on 7x7, 9x9 *(amended after the third gate, before any output at 120)* |
| F5 | exact, swirl-on-swirl x 1.05 | 6 on 7x7, 9x9; F10 dropped *(amended after the third gate, before any output at 120)* |
| D | E1 and T at 24+24 | 6 + 6 on 7x7 |
| N, B | fine exact (21x21, 24+24); E1 at twice the width | 6 each (B on 7x7) |

**Program:** `chdns.py` for all; T through its `nonlinear` hook, summing signed trios at each height. My trial with all signs +1 equals the built-in term to 3e-16. Checks: exchange among swirls below 1e-12; a 5x5 twin equals the copies program (M = 1, same signs) to 1e-3 at t = 1.

## Measures (group averages X, Y; halves folded)
Every measure is divided by the mean over all 12 runs of the pair of groups (the pooled mean, written P), never by one group alone.
- d = (U_b(X) - U_b(Y)) / U_b(P).
- A = (1/2) int |y| |U'_X - U'_Y| dy / U_b(P). It covers the stress too.
- A_u, A_v, A_w = int |<u_i²>_X - <u_i²>_Y| dy / int <u_i²>_P.
- Reported, no words: signed changes in y+ 0-5, 5-15, 15-30, 30-60, 60-120; share of -<uv> by k_x.

## Test
Pool the 12 runs, form all 462 unordered splits into 6 + 6. **V** = 95th percentile of the measure (of abs(d)) over splits. No noise is subtracted.

| Word | Line, per measure |
|---|---|
| **Differs on a net** | the true split is the largest of 462 |
| **Twin differs** | so on 7x7, 9x9 and D; d with one sign |
| **Can't tell** | all else; quote V. V over 1% in d or A: "too blunt" |
| **Must pass** (E1, E2) | the true split is not the largest of 462, else that measure is void on that net |
| **Must fail** (F5, E1) | "differs", else that measure carries no word there. F5 is the size of the recorded excess in exchange (4 to 6%), not of the excess in stress. Its shift may have the other sign than the twin's: compare sizes only |
| **n** (E1 against N) | abs(d) <= 1%, A <= 2%, energies <= 10%: "net adequate". Else "on this net" |
| **Motions** (exact D, E1) | d within .25%, or within V |
| **Box** (B, E1) | d over .5%: "in this box only" |

A run whose energy falls below .1 is dead: counted, not replaced. **d, A and the energies carry words only if every run of both groups lives to the end;** one death and only the counts are given. If the exact flow dies on a net, that net is out.

**Lived time** *(amended after the third gate, before any output at 120)*. Lived time = time to death or to the end. If the difference between T and E1 is strictly the largest of the 462 splits: "the twin dies sooner" (or "lives longer") "on this net, in this box"; else "can't tell". Void if E2 against E1 is the largest too (D uses 7x7's). Given also where a production death puts the net out. Nothing on d, A, channels or pairs.

**Chance.** One measure on one net gives a false "differs" in .2% of cases, any of 5 measures on 3 nets in up to 3.2%, with D 4.3%: quoted with every single-net "differs". "Can't tell" never means "no difference".

**For pairs, frozen now because the twin forecasts them:** pass needs abs(e) + 2s <= the smaller of .5% and half of F5's abs(d); Stop needs abs(e) - 2s > 1% on 7x7 and 9x9. Noise counts once; "falls by a third" is dropped.

**Blind guess:** the twin's bulk speed is .5 to 2% lower.

## What is opened when
1. Lines, program, hashes pushed; judge confirms.
2. **Step, per net (N, B and D included):** a settled exact and a twin state go on for .5 time units at h and h/2, from h = .005. Only relative changes are printed. Accept h if total energy moves <= .1%, the outermost waves' <= 1%; else halve. Not below .000625; no twins on 5x5, N or B *(amended after the third gate, before any output at 120)*.
3. **Pilot,** thrown away: 6 exact and 6 twin runs (own sign draws) on every net, N, B and D included, 300 units; no twins on 5x5, N or B *(amended after the third gate, before any output at 120)*. No twin is compared with an exact run; deaths are counted; the later of the two settling times counts. Prints scatter in per cent, and yes/no: do the kinds of start agree (F test, p > .05) after dropping 50, 100, 200? First yes is the settling time; none: 200, said so.
4. **Length:** one T per net for all groups, for a noise 2s in d of .25%, within 500 to 1500; where there are no twins (5x5, N, B) from the exact scatter counted twice *(amended after the third gate, before any output at 120)*. Pushed.
5. Production, sealed, hashes pushed. Then one reading of everything. No added runs, windows or draws.

**Guard:** closes every run, pilots included, before anything is printed; its lines go to the sealed file (they carry Re_b). After a stop that net gives no numbers and isn't rerun; the stop is recorded as seen.

## Hours
Timed on one core (made-up fields, single timings), step .005, per 1000 units: exact .04, fine .21; twin .08, .48, 1.15 on 5x5, 7x7, 9x9, .44 at 24+24. The copies program needs 9 on 9x9.

| T = 1000 + 100 | step .005 | .0025 |
|---|---|---|
| twins, three nets | 11 | 23 |
| twins at 24+24 | 3 | 6 |
| exact, F, N, B, pilots, checks | 6 | 11 |
| **Core hours** | **20** | **40** |

If short: drop the 5x5 twins, then shorten T equally. Never drop E2, F5 or D.

**Is 1% visible in bulk speed? By noise, yes:** Solveiga's scatter (Re_tau 90, 8+8) gives 2s in d of about .17% on 5x5, .09% on 7x7; 9x9 taken alike. **Not known:** scatter between sign draws. Above about .8% (one draw, 1s) 1% can't be seen; then A and the energies by height are read by the same test, and d is "can't tell".

## May be said
"On these nets, in this small box, scrambling the trio signs changes [measure] by .., beyond both scatters." Nothing on which rings, a real channel, or pairs.
