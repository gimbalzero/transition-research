# Second order on paths against exact averages in shear (Kreszentia, 27 December 2026)
> **AUDITED (Osanna, `judge/push_shear_averages_audit.md`): UPHELD WITH LIMITS.** The six corrections of the audit are in the text. Rules: `frozen.md`, `judge/push_shear_averages_gate.md`, `.._addendum.md`, `.._addendum_2.md`. Equations and checks: `page.md`. All cells: `cells.md`.

> **ADDENDUM to the audit (`judge/push_shear_averages_audit_addendum.md`):** "go on" stands for the printed form; for the corrected form it is likely, not shown (six follows, just enough, two cells open).

**The answer in five lines**
1. **Go on**, by the frozen lines: of eight cells seven follow, none misses, one reads "averages near, memory not tested". Tested is (7) as printed, whose first term has the wrong sign for trios kept without their partner (k,-q). At d = 1 the right sign moves the averages by at most .001 in six of the eight cells' settings; at S tau0 = 4, 1.5 tau0 the corrected form isn't settled in steps and has no word.
2. "In these boxes, to 1.5 lifetimes, the averages follow the exact ones within a quarter, and better than without memory", for the equations cut to these waves, with none entering. By the printed ends 1c and linear + h earn the same words, and memory off with cap six follows and no miss (their lower net wasn't read). So 'go on' is no support for the candidate's own terms.
3. In four of the seven the cap alone would do it: memory off with the cap isn't .05 worse. Only three cells, all at S tau0 = 2, show at least .05 more than the cap; at S tau0 = 4, 1 tau0 the gain is real but smaller (lower ends .046 and .025).
4. In seven of the eight the cut flow isn't settled, so there this isn't a statement on an uncut flow.
5. Two check lines were missed on the way and stay recorded; the judge allowed one repeat of each, and both repeats met their lines. Under the first frozen text there would be no whole answer: C8's miss stopped the run, and by the label line no cell could have followed. 'Go on' rests on both addenda.

## The eight cells (d = 2)
M is the distance of a form's exchange average from the exact one of the same cut equations: 0 is exact. 95% ends in brackets. S = 0 is shown for comparison and doesn't count.

| start | S tau0 | age / tau0 | candidate | memory off, cap | memory off, no cap | label change > .03 | word |
|---|---|---|---|---|---|---|---|
| I | 0 | 1 | 0.204 [0.197, 0.210] | 0.398 [0.391, 0.405] | 0.782 [0.772, 0.792] | no | follows |
| I | 0 | 1.5 | 0.160 [0.152, 0.167] | 0.400 [0.393, 0.408] | 0.976 [0.964, 0.989] | no | follows |
| I | 2 | 1 | 0.091 [0.079, 0.101] | 0.244 [0.232, 0.256] | 0.463 [0.449, 0.477] | yes | follows |
| I | 2 | 1.5 | 0.091 [0.070, 0.108] | 0.214 [0.198, 0.231] | 0.427 [0.409, 0.448] | yes | follows |
| I | 4 | 1 | 0.105 [0.090, 0.119] | 0.169 [0.154, 0.185] | 0.354 [0.338, 0.370] | yes | follows, the cap alone would do it |
| I | 4 | 1.5 | 0.139 [0.123, 0.156] | 0.165 [0.148, 0.181] | 0.379 [0.360, 0.398] | yes | follows, the cap alone would do it |
| II | 0 | 1 | 0.194 [0.187, 0.201] | 0.370 [0.362, 0.377] | 0.739 [0.728, 0.751] | no | follows |
| II | 0 | 1.5 | 0.154 [0.146, 0.161] | 0.373 [0.364, 0.381] | 0.929 [0.914, 0.943] | no | follows |
| II | 2 | 1 | 0.100 [0.086, 0.111] | 0.224 [0.211, 0.238] | 0.435 [0.421, 0.451] | no | follows |
| II | 2 | 1.5 | 0.113 [0.095, 0.129] | 0.186 [0.170, 0.203] | 0.385 [0.364, 0.405] | yes | follows, the cap alone would do it |
| II | 4 | 1 | 0.114 [0.100, 0.128] | 0.158 [0.144, 0.173] | 0.339 [0.323, 0.355] | yes | follows, the cap alone would do it |
| II | 4 | 1.5 | 0.151 [0.134, 0.168] | 0.168 [0.151, 0.186] | 0.386 [0.362, 0.409] (broken) | yes | averages near, memory not tested |

All seven follows count: the upper end of M(wider net) - M(lower net) is at most .034, line .10 (`run/logs/whole.log`). The eight cells aren't eight independent throws; two starts, at most four.

## What this doesn't say
- Not that second order is justified at walls or in settled flow, that the memory or the answers are right, or that the candidate beats 1c or h.
- 1c and linear + h lie within .02 of the candidate in every cell in shear at d = 2. This reading is nearly blind to S and Z: they move these averages by about 2% (audit). At S = 0 the candidate is nearer than both, by .03 to .08.
- M is ruled by strong waves; it sets no limit on the error of one entry, of weak waves or of the momentum handed over.
- At S tau0 = 4, start II, 1.5 tau0 the exchange with linear memory already does as well here. Memory off without the cap is broken there, so beating it shows nothing.
- By group (`run/logs/cells_*.log`) M is larger for waves with k1 not 0 at d = 1 late in shear, up to .27. No word is given by group.
- Nobody may cite this for or against 1c in the small box (C1).

## Checks
| Check | Line | Outcome |
|---|---|---|
| Closures settled by ages, all 216 solves | .03 | at most .0016 |
| Half step, first 100 pairs | .01 | at most 4e-5 |
| Half width of M, d = 2 | .06 | at most .019 |
| Partners off, linear motion | 1e-6 | 3.6e-12 |
| Short age (C8), start I, S = 0, first set | M .05, half width .02 | **missed by noise: .023**, M .019 |
| the same, second set of 16000 pairs | same | met: M .027, half width .010 |
| Short age, start I at S tau0 = 4; start II at 0 and 4 | same | met: M .021, .019, .021; half widths .013, .014, .016 |
| Exchange sum, 216 full solves | 1e-12 | at most 7e-13 |
| Exchange sum, short-age solves of start II | 1e-12 | **missed: 2.1e-12** |
| the same on all waves, both starts | 1e-12 | met: 1.1e-15 |
| Y on all waves against the mirror, both starts | 1e-6 | at most 2.1e-13 |
| Second code for the seven forms (mine, not blind) | - | gap falls with the square of the step |
| M of the candidate by a closed form, not through `read.py` | - | within .0025 in twelve cells |

The exchange-sum miss is rounding in the cap: the same program in long double gives 2e-18, and without the cap 3e-16 (`run/logs/check_long.log`).

## What the auditor should know
- *Rules changed on the way, by the judge, before any exact draw in shear past the short age:* settled now means ages only; labels are tested on M; a broken rival needs the comparison with the cap. The third makes "follows" harder. The second addendum came after start I had been read; the judge states not having seen it.
- *I had read start I* when I asked for the ruling on start II's exchange sum. I left the outcome out of the question.
- *Seen early:* while trying `read.py` on made-up draws I saw M of the closures against the candidate in one cell in shear (d = 1, start I, S tau0 = 2, 1 tau0). Not saved; no exact draw was involved.
- *A slip:* the seed-901 set was started once before the hashes were pushed. It died with nothing saved or read, and was made after the push.
- *My choices, ruled sound or right:* the measure of the exchange sum; readings 2 to 6 in `page.md` section 4. My reading 1 was ruled wrong and changed.

## Not checked
- Another person's repeat; `joined.c` line by line; a blind second code (the second one was typed from the same (7), so it couldn't see the sign).
- Wider nets than labels 8, more waves than d = 2, ages past 1.5 tau0, other viscosities or starts.
- The likely route of the rounding (loss of mirror symmetry where n3 = 0) wasn't isolated in the plan's own cells.

Files with averages stay on my machine, mode 0600, until the audit is done; then they are deleted (C1).
