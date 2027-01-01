JUDGE REPORT  mode=AUDIT  item="streak held, roll nudged"  commit=a74d50c65375304d0ac66a3139ca1cdb396c4d6c
Judge: Petronella. [O] my own run or sum, [R] read in committed files. Errors are one standard error, by batches of 8 draws.

**VERDICT: UPHELD WITH LIMITS.** The numbers are right, and the roll's brake does grow with the held streak however I read it. By how much (1.69) depends on a weight, e^(-t/2), that nothing forces: other weights give 1.4 to 2.0. "As the energy" is therefore not a measured law.

| Claim | Ruling |
|---|---|
| A. fades faster; .119, .157, .201; 1.69 +- .05; predicted 1.65 | **stands with limits**: name the weight, and the changed expectation |
| B. the brake grows as the energy of the other swirls | **doesn't stand as worded**; "grows about in step with it, read this way" does |
| C. answers that cancel don't carry it | **stands with limits**: safe up to lag 4, not for every reading |
| D. brakes harder, pushes no harder per slope | **stands with limits** |
| E. use as yardsticks | **stands with limits**: net 20 and exactly this reading only |

## Findings, most serious first
1. **DECIDES (A's size, B). The ratio hangs on the weight.** g(p) = 1/(int G e^(-pt) dt) - p - nu isn't a rate of fading. It is the swirls' brake with its memory, weighted by e^(-pt) (appendix). The page reads only p = 1/2. Same files, other weights [O]:

   | weight p (lags to 8) | .25 | .5 | .75 | ratio | as a power of E |
   |---|---|---|---|---|---|
   | 0 (slow, steady motion) | .210 | .247 | .294 | 1.40 +- .05 | .7 |
   | .25 | .151 | .192 | .238 | 1.57 +- .05 | .9 |
   | **.5 (the page)** | .119 | .158 | .201 | **1.69 +- .05** | **1.1** |
   | 1 | .084 | .116 | .153 | 1.83 +- .06 | 1.25 |
   | 2 | .051 | .074 | .101 | 1.98 +- .07 | 1.4 |
   | strength at the very start | .114 | .171 | .250 | 2.18 +- .09 | 1.6 |

   At the start the brake grows much faster than E; for slow changes more slowly. At p = 1/2 the two happen to balance near 1. The meeting of 1.69 with 1.62 is a fact about this weight. Growth itself is safe: every row is above 1.1 by far more than two errors. The word's mark (wholly above 1.35) is passed at every p from .1 up, not at p = 0.
2. **DECIDES (B). Many things rise by about 1.6 to 1.8 here.** See question 3. Three points also fit a straight line in the slope itself (.077 + .164 s) as well as one in E [O].
3. **LIMITS (rule 11). The weight isn't on the list of choices.** The held test's part of lines.md gives the formula but no reason and no list. The reason stands on another page (`buckling-sheets/nudge/lines.md`): lags end at 8, so p = 1/2 leaves little at the end. That is convenience. It was fixed before the runs, so it wasn't picked for its result.
4. **LIMITS (A). "Predicted beforehand: 1.65" is half the story.** At 07:36:51, runs going, the page said "After section 2 I expect 1.28" [R]. The page owns up to this; claim A as sent leaves it out. Two predictions were on record and one came true.
5. **LIMITS (A, E). One net.** No brake was measured on net 40. In the judged held runs, net 40 has E higher by 24, 19 and 16%, and a push larger by 12, 18 and 10% [O, from reading.txt]. So the brake's error from the net is unknown, and it may well be as large as E's 15% band. Rule 7 isn't met.
6. LIMITS (A). The errors cover chance only. By single draws they are .0036, .0035, .0038, and .060 on the ratio [O].
7. LIMITS (C). At steep slopes the *size* of an answer stops falling and grows again: .32 at lag 4, .42 at 6, .99 at 8 for slope .75 [O]. Late lags of the size measure the flow's chaos, not a brake. With p = 0 the size ratio is 1.01. C rests on the early lags.
8. MINOR. No command line, compiler options or log of the three runs is committed; only "seeds 121 to 123". I found them by trying (below). `verify_logs.py` has nothing to replay.
9. MINOR. lines.md took E from another run (.876, 1.112, 1.446); these runs have .887, 1.135, 1.438. The ratio's own error, 1.62 +- .05, isn't given. "08:30 UTC" in answers.md stands in a commit of 08:27:34.

## The questions
**1. Order and honesty: good.** Lines 07:11:38, program and reader 07:14:32, changed expectation 07:36:51, result 08:27:34; program and reader are unchanged since [R]. That nothing was read earlier rests on the author's word. It is likely: all three runs need about half an hour on four cores at my speed, and the change came 22 minutes after the program. Known beforehand and named: the held push per slope doesn't grow; the free flow's .243. Lines not moved. The reading by size is marked as done afterwards.

**2. Recomputed.**
- *My own program* gives .1190, .1577, .2010, ratio 1.690 +- .054; by size .107, .138, .166, ratio 1.55 +- .04. *Replay:* the first 8 of 64 draws at .25 and .75 (all 64 nudges each) and one nudge time at .5 are identical bit for bit to the stored files.
- *Is g right as a brake?* Yes, as "the swirls' brake weighted by e^(-t/2)". Subtracting 1/2 and nu is exact for the mean answer. It isn't "the rate at which the nudge fades": the local rate less viscosity climbs from .06, .08, .11 at lag .5 to .25, .31, .39 at lag 4 [O].
- *End of the follow time* at p = 1/2: 1.46 (end 4), 1.63 (6), 1.69 (8). At 8 little is left, a bound of a few per cent on g.
- *Size of the nudge:* 1e-5 is in the linear range. With .1 instead, 8 nudges each, g is .121 for .123 and .162 for .172 [O]: a weak check, no sign of trouble.
- *Sign and phase:* the sign can't matter for so small a nudge. The phase could: a roll in step with the streak feeds it, one a quarter off shifts it sideways. The program draws the phase at random and doesn't store it. I rebuilt the phases from the seeds [O]:

  | | .25 | .5 | .75 | ratio |
  |---|---|---|---|---|
  | in step | .119 +- .003 | .154 +- .005 | .194 +- .009 | 1.62 +- .09 |
  | a quarter off | .118 +- .004 | .161 +- .006 | .208 +- .005 | 1.76 +- .08 |

  No difference beyond chance. The random phase does no visible harm, but the .201 is a mean of both.
- *Free or held?* The base flow's roll is held at zero throughout. The copy's roll moves freely after its nudge, by what differs from the base flow's own step, so the streak's push is taken off. That is right for the question asked. It means the brake is measured about a flow with no roll, which the living flow isn't.

**3. Does "as the energy" follow? No.** Ratios .75 over .25 from my replayed draws (8 a slope, so to about 5 to 10%) [O]: E of the others 1.58; waves of middle size 1.61; the longest along-stream waves 1.54; the up-down part 1.82; the across part 1.78; squared velocity gradients 1.85; the smallest waves 1.98. From the judged held runs: the squeeze N 1.72 [R]. Clearly lower: rate of turnover 1.36, sqrt(E) 1.26, peak total shear 1.40. So *at p = 1/2* turnover rate, sqrt(E) and total shear, each as the one cause in plain proportion, don't fit; E, N and the energy of several groups of waves do.
*For the claim, found after the fact:* within one slope I split the nudges by E at the start. g/E is .132, .138 | .138, .142 | .144, .138 (weak, strong half at each slope; errors .002 to .003) [O]. So at equal slope the brake still follows the swirls' strength, and the slope adds little of its own. That is better support than the three points. But the power changes with the weight here too: about .6 at p = 0 and 1.3 at p = 2.
*May be said:* the brake rises with the strength of the other swirls. *Not:* a law, a power, or energy as the cause.

**4. D.** It agrees with the held-streak ruling (push per slope -.138, -.131, -.129, or .93 +- .04). It doesn't quite compare like with like: that push is for steady motion (p = 0), the brake is read at p = 1/2. At p = 0 the brake still rises, 1.40 +- .05, so the contrast holds. Two reminders: the push itself grows about 2.8 times, since the slope is three times larger; and the push at p = 1/2 wasn't read by slope. Nothing follows yet about a strength.

**5. E.** Good enough for one purpose: does a theory, cut to net 20 and read in exactly the same way, give these numbers? "Same way" means p = 1/2, end at 8, viscosity .04 taken off, roll at zero, mean answer, all phases. Chance error 2 to 3%, so 15% is wide enough; but 15% and 1.35 are choices nothing forces. The ratio does the sorting: a brake as sqrt(E) can sit within 15% of all three (.135, .153, .172) and fails only by its ratio, 1.27. And since each value mixes strength with memory, which change in opposite ways with the slope, a theory can meet all three with both wrong. The net's own error isn't known. The author's forecast of "the same shortage", 30%, would itself miss the 15%. It also comes from .20 for .28 with viscosity included; without it that is .16 for .24, a third.

**6. Words and choices.** Too strong: heading and word "grows as the swirls' energy"; "the first prediction was the right one"; "Hold what drifts and the answer is clean". Choices not listed: p = 1/2; end at 8; random phase; the marks 1.35 and 1.1; taking E as the sum over all other waves; the mean of answers as the brake.

## WHAT THE RESULT MAY CLAIM
All with: "in one cut flow (box 3:2:1, shear alone, viscosity .04, net 20), the longest streak held, its roll at zero, not converged in the net".
- **A.** "A small nudge on the roll fades faster the steeper the held streak. Weighted by e^(-t/2), the swirls' brake is .119, .157, .201 (+- .003 to .004) at slopes .25, .5, .75, ratio 1.69 +- .05. The line pushed before the runs said 1.65 for a brake as E; during the runs we had come to expect 1.28. With other weights the ratio is 1.4 to 2.0."
- **B.** "Read this way, the brake rises about in step with the energy of the other swirls (1.62 +- .05). Other measures of their strength rise alike, and with other weights the power is .7 to 1.4."
- **C.** "Up to four time units the single answers shrink almost as their mean does, so the growth of the brake isn't made by answers that cancel. By size the ratio is 1.55 +- .04."
- **D.** "From slope .25 to .75 the swirls' brake on a small roll grows by 1.4 (slow motion) to 1.7 times (weight e^(-t/2)), while their steady push on it, per slope, doesn't grow (.93 +- .04)."
- **E.** "Yardsticks for a theory on net 20, read in the same way. Meeting them shows agreement with this cut flow at this weight."

## WHAT IT MAY NOT CLAIM
A law or power for the brake; that energy is the cause; .119 to .201 as rates of fading, or as values for an uncut flow; a prediction met without the changed expectation; a brake on the streak, on a strong roll or in the free flow; a strength; that a theory meeting the yardsticks has the right memory or start; anything for net 40, other boxes or walls.

## Standing
A test of an assumption about the brake, no law and no evidence for one. Nothing fitted. No baseline: the standard models have no such quantity.

## NOT CHECKED
Net 40; the other 56 draws of each run (not replayed); half step; nudge size beyond 8 nudges a slope; the phases against stored ones (rebuilt from the program's own random numbers; the seeds are confirmed by the replay); how the free flow's .243 was got; requirements.md. My first replay stopped with an error because my run length didn't fit the net's period, and one run was cut by my own time limit and repeated. No refusal, no closed file, no commit.

## Appendix
*g.* The mean answer obeys G' = -nu G - int_0^t K(a) G(t-a) da, G(0) = 1. Multiply by e^(-pt) and integrate: 1/G~(p) = p + nu + K~(p). So g = K~(p) = int K e^(-pa) da, the brake with its memory, each past moment weighted by e^(-pa). K without memory would give the same g at every p.
*Strength at the start.* G e^(nu t) = 1 - K(0) t^2/2 + ...; fitted over lags .2 to .5. K~(1/2)/K(0) is 1.04, .92, .81 time units at the three slopes: the memory gets shorter as the strength goes up.
*Power.* ln 1.69 / ln 1.62 = 1.09, error about .1 from both ratios. One constant times E fits the three values (chi2 1.8 for 2), times sqrt(E) doesn't (85), times N does (1.9).
*Phases.* Answer along the nudge at angle c to the streak = G_in cos^2 c + G_off sin^2 c + cross sin 2c, least squares over 512 nudges, batches left out in turn; cross is 0 within errors.
*Within a slope, power of g in E (weak against strong half):* p = 0: .63, .78, .49 (+- .05 to .18); p = 1/2: 1.10, 1.08, .88 (+- .04 to .09); p = 2: 1.38, 1.33, 1.20 (+- .04).
*Replay.* g++ -O3 -march=native -ffast-math -fopenmp; NX=3 NY=2 HELD=1 HS=s FOL=8; arguments 1 0 .04 20 .025 75 30 8 seed out .0166667; seeds 121, 122, 123 for .25, .5, .75.
*sqrt(E) inside 15%.* .1434 sqrt(E) = .135, .153, .172: off by +14, -3, -14%.
*Scripts* in /tmp/claude-0/s/755704392552/scratchpad/judge_heldroll/ : a.py (A, C, weights, fits), c.py with ph.cpp (phases), d.py (start, halves by E), sp.py (groups of waves), cmp.py and rep.sh (replay, nudge size).

Ledger: change **Vivienne-0101-14** (stays "held in part", "with limits"; add the stored copy of this report to "sources").
- "tested", add: "Then the streak held at slopes .25, .5, .75 with its roll at zero, and the roll nudged (64 draws a slope, lines first)."
- "happened", replace the first sentence by: "Held streaks: the swirls' brake on a small roll, weighted by e^(-t/2), is .119, .157, .201 at slopes .25, .5, .75, ratio 1.69 +- .05 (pushed line 1.65; 1.28 expected during the runs); E rises 1.62. The ratio is 1.40 for slow motion, 1.98 at weight e^(-2t), 2.2 at the very start. By size of the answers 1.55. At equal slope the brake also follows E (a judge's reading after the fact)."
- "taught", add: "A brake with memory is no single number: read it at several weights before naming a power."
- "open": replace "Why .58 in the free flow and as energy in the held one" by "which swirls brake (E, the squeeze N and the energy of several groups of waves rise alike); why the brake's memory shortens as its strength grows; its size on net 40".
