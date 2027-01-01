JUDGE REPORT  mode=AUDIT  item="the kicks mind the roll; the streak feeds its kickers"  commit=5edbefb27940bef15ccc488a1a831a0b326936b5
Judge: Coraline. [O] my own run or sum, [R] read in committed files. Errors are one standard error, by 16 batches of 8 draws unless said.

**VERDICT: UPHELD WITH LIMITS.** The printed numbers are right and I get them again with my own programs. That a strong streak is followed by stronger swirls, partly because it hands them energy, holds. "Only through the strength of the other swirls" and "sets" don't hold.

| Claim | Ruling |
|---|---|
| A. breathing push ruled out in that form | **stands with limits**: the form includes a drag that doesn't depend on the streak |
| B. kicks 3.2 +- .3 times larger after a strong roll | **stands**, if "quarters" and "the past four time units" are said |
| C. they mind the roll *only* through E | **doesn't stand as worded**: true near lag 3 only |
| D. the streak moves first, by 3.8; 1.875 as foretold | **stands with limits**: the lag and the feeding yes; "as foretold" no |
| E. the streak *sets* the rest, the rest kicks back in proportion | **doesn't stand as worded** |

## Findings, most serious first
1. **DECIDES (C). The ratio near 1 belongs to lag 3, the one lag that was read.** q/q0 of f/E after the roll [O]:

   | lag | 0 | 1 | 2 | **3** | 4 | 6 | 8 |
   |---|---|---|---|---|---|---|---|
   | f/E after roll | 1.27 | 1.21 | 1.04 | **.87** | .76 | .66 | .60 |
   | f/E after streak | 1.16 | 1.15 | 1.06 | **.93** | .83 | .68 | .61 |

   Errors .02 to .05. It falls steadily through 1. Six units after a strong roll a kick is a third weaker (squared) for its E than after a weak one. So kicks over E do mind the roll. The page had read lags 1 and 6 for f the time before, but lists only lag 3 for f/E and doesn't show the others.
2. **DECIDES (C, E). In time E isn't the step between streak and kicks.** The kicks' strength matches E best 3.7 +- .2 units *later* (correlation .49; .43 at the same moment) [O]. Strong kicks come before the high point of E. The story "streak, then E, then kicks" has the last two partly the wrong way round. E is the total of all sizes; which waves do the kicking isn't known.
3. **DECIDES (E). Nothing singles out the streak.** E follows the *roll's* energy better than the streak's: .805 against .765 in the page's own read.txt, left off the page. Share of E's variance told 3.8 units ahead: roll .63, streak .57, difference .06 +- .014 [O]. "One number of the past, the streak's strength" could as well say the roll's. The influence also runs back: a large E goes with a weaker streak later (weight -.28; knowing E raises the share of the streak told two units ahead from .53 to .59) [O]. That is a loop, not one part setting another.
4. **LIMITS (D). "As held streaks foretold (1.97)" doesn't follow.** 1.97 takes the streak and E *at the same moment*. I confirm it with the true slopes (1.96 to 1.98). But D itself says E answers later. With an answer spread over 1 to 3.8 units the held line gives 2.1 to 2.3, with a plain delay of 3.8 it gives 2.64 [O]. Read: 1.87. And the free flow's own line is different: E = **1.06 +- .02 + 1.03 +- .03** times the past s^2, not .767 + 1.2 s^2 [O]. At weak streaks the free swirls are about 40% stronger than the held ones. The direction is foretold, the size only roughly.
5. **LIMITS (C). Near 1 comes easily.** See question 3. The division alone is no proof; a different test does support a weaker claim.
6. **LIMITS (D). Two of the three "predictions met" are one.** If kicks go as E, the known 3.35 gives E strong over weak = 1.83 before any run. Lines.md says so ("1.8 if kicks go as E^2"). So A and B of spells test one thing. Also the line for B (1.5 to 2.3) is met by a made-up flow in which the streak feeds nothing (1.6 to 1.7) [O].
7. **LIMITS (A). The page contradicts itself.** outcome.md, its lab book entry and the ledger say "and so are kicks that grow with the streak". Half an hour later such kicks were measured (claim B). What 2.04 excludes is *proportional or growing kicks together with a linear answer and a constant drag*. Nobody went back to correct it. The way out that was "closed beforehand" is what braking/ now takes up.
8. LIMITS. One net, one box with one longest streak, one viscosity. Net 40 isn't in; held-streak energies there are 16 to 24% higher [R]. No size is converged (rule 7).
9. MINOR. "About 9" is loose: the made-up sets have medians from 6.8 to 12.4, and single sets went down to 3.1, not "4 or more in nearly every set" [R]. It doesn't change the ruling: 2.5 is clear of all of them.
10. MINOR. "The whole past taken out" is the past four units.
11. MINOR. `read_resid.py` and `fourth.py` were first committed with their results; the formulas stood before in words and in quart.py and resid.py. read.py.txt reads files under names that aren't in the repository. `verify_logs.py` can't replay any of this.
12. MINOR. ".87 +- .05 for 1" is 2.3 errors off. The page says so; "all three predictions met" should carry it.

## The questions
**1. Order and honesty.** Git supports the order: lines 06:09:58 and reading 06:13:15 for A; lines 06:40:42, reading 06:43:55 for B; lines 06:44:45, reader 06:45:39, reading 07:07:02 for C and D. Lines and spells reader weren't changed afterwards. That the run hadn't ended at 06:45:39 rests on the author's word. The author said beforehand that her own sentence would fail, and withdrew it: good practice. Partly known beforehand: the 3.35, its slow fade, the held line (finding 6). On A against B, see finding 7.

**2. Recomputed** [O].

| | theirs | mine |
|---|---|---|
| A: fourth moment, seeds 601 to 604; fresh seed 111 | 2.04 +- .05; not read | 2.04 +- .05; **2.04 +- .03** |
| B: q/q0, old series; fresh series | 3.21; 3.34 | 3.21; 3.34 |
| C: f/E at lag 3, after roll; streak | .87; .93 | .87; .93 |
| D: lag; correlation; ratio | 3.79; .765; 1.875 | 3.77; .757; 1.87 |

- *Replay:* the first 8 of 128 draws of seed 111, run anew to t = 33, are identical bit for bit.
- *Chance ratio:* right for waves that swing like chance (appendix). Here it is 1.04 to 1.05, so it hardly matters.
- *Kernel:* good enough. A kernel I made from the other program's own 128 nudged draws gives 3.28, 3.42 and .89. Scaling the kernel by .8 or 1.2 gives 3.55 and 3.13 (f), .92 and .84 (f/E). With no kernel: 4.2 and 1.10. B is safe. For C, the kernel can't remove the slide with lag: at 1.2 and .8 times it, lags 1 to 6 run from 1.18 to .62 and from 1.25 to .70; even with none, from 1.35 to .92.

**3. Is C forced?** *Partly.* A kick on the roll is a sum of products of two swirls, and every one of these swirls is in E. (Waves (0,0,n) can't push the roll directly; that term is zero.) So f/E is the kick in units of its own makers, and any change of overall strength cancels.
- *Made-up flow,* strength wandering by itself, streak feeding nothing: f 1.33 to 1.38, **f/E .98 to .99**. The lines say this themselves ("A alone can't tell feeding from spells").
- *Swapped control:* I gave each kick the E of another moment that had the same streak energy 3.8 before. This E knows nothing of the kick except through the streak. Result **1.06 and .91** (after roll, after streak), as "flat" as the true .87 and .93. Fully shuffled: 3.37.
- So the ratio can't tell "through E" from "straight from the streak". What can: at lag 3, E^2 at the moment tells .19 of the kicks' variance, streak and roll tell .13, all together .19. *So at that lag the past wave adds almost nothing once E is known.* But sorted into ten classes of equal E, kicks are still 1.29 +- .04 times stronger after strong rolls at lag 3, and .81 +- .04 at lag 6.
- Shown, then: about three units after, *most* of it goes along with E. "Only" isn't.

**4. D.**
- *E leaves out* every wave (0,0,n), so the streak's own harmonics aren't in it [R, program]. It does hold waves that are constant along the stream but not up and down.
- *Draw means:* they don't carry it. With each draw's mean removed: lag 3.75, correlation .760. Draws differ by only 10% of E's variance. With another draw's streak: .01.
- *Feeding in the literal sense:* **yes, and this is better evidence than the lag.** The series holds the force on the wave, so the energy it hands to all others can be summed [O]. Mean .139 a unit time. E's rate of change follows it with slope **1.01 +- .02** (E itself allowed for), correlation .59. When E rises fastest, the extra handed over is .150 of the .227. So break-up of the streak isn't a rival to feeding; it is how it feeds.
- *But* .139 is only about **a quarter** of what the swirls live on; the mean shear gives them the rest directly (.41, from the pushed log t20 with the same settings).
- *A common earlier burst:* E's own past doesn't explain it. Two units ahead it tells .72 of E, with the streak .885 +- .005. A hidden burst in some of the waves, which the series doesn't separate, can't be excluded. My made-up flows of that kind reached a lag of 1.2 and a correlation of .57, not 3.8 and .77. So the line "above .5: the streak feeds" was too easy, the numbers read are not.
- "Moves first" is a matter of order; the .77 is the best of 201 lags, which adds little here.

**5. E.** "Sets" doesn't follow (findings 2 to 4). The held streaks add the one thing a series can't: with the streak imposed and its roll at zero, the other swirls' energy rises from .767 to 1.446 on net 20 and .915 to 1.676 on net 40 [R]. So a strong streak *does* raise them, as a cause. They also show that swirls live without any streak at about half that strength. Within their ruling they carry a sign and a rough trend in a held flow, nothing on a living roll. They also show the push per swirl energy *falling* with slope, so "in proportion" isn't theirs either. By the series, kicks grow somewhat slower than E: about E^.9 (q/q0 = 1 at .9), or E^.83 by a straight fit.

**6. Words and choices.** Too strong: "only", "sets", "they know only how well they were fed", "foretell", "kicks back in proportion", and "whole past". Choices not listed: the single lag 3 for f/E; total E and not the energy of the waves that kick; E at the kick's moment and not earlier; 1.2 s^2 with E taken at once; leaving the roll's better correlation unsaid.

**One thing that speaks for A more strongly than the fourth moment.** A push b(t)a(t) with b real lies along the streak's own phase, whatever holds strong streaks back. At strong streaks I compared the kicks' scatter along that phase and across it, (along - across)/sum [O]: **.03 +- .02 and -.07 +- .03** on the two series. The author's own made-up breathing flow gives .57 to .70, kicks without regard 0 to .07. So the breathing form is gone even if the drag grows with the streak. My reading was made after the fact and has no line.

## WHAT THE RESULT MAY CLAIM
All with: "in one cut flow (box 3:2:1, shear alone, viscosity .04, net 20, 128 draws); not converged in the net".
- **A.** "A push on the roll in proportion to the streak, in a flow with linear answer and constant drag, would give the streak a fourth moment of roughly 7 to 12; it is 2.04 +- .05. That form is ruled out. Kicks that grow with the streak are not."
- **B.** "With the mean answer to the past four time units taken out, the squared kicks on the roll are 3.2 +- .3 times larger, beyond chance, three units after the strongest quarter of rolls than after the weakest (3.3 on fresh draws)."
- **C.** "About three time units after, most of this goes along with the total energy E of the other swirls: for f/E the ratio is .87 +- .05. It isn't constant: 1.27 at once, .66 after six units."
- **D.** "E follows the streak's energy by about 3.8 units (correlation .77) and the roll's by 3.5 (.80). Three units after strong streaks it is 1.9 times that after weak ones. Streaks held steady raise E too. Part of the rise is energy the streak hands over."
- **E.** "In this flow a strong streak and roll are followed by stronger swirls, and strong swirls by weaker streaks. The streak supplies about a quarter of the swirls' energy."

## WHAT IT MAY NOT CLAIM
That kicks mind the roll *only* through E, or know nothing else of it; that E comes before the kicks; that the streak, rather than the roll or both, sets the strength; that held streaks foretold 1.875; that kicks growing with the streak are ruled out; that this explains why pairs push in step; any size for a finer net, other boxes, several streaks, walls.

## Standing
A test of an assumption about the kicks, not of a law, and no evidence for one. Nothing fitted to experiment. No standard model is shown; none has such a quantity.

## NOT CHECKED
The other 120 draws of the run; net 40; the kernel's raw nudge file (not in the folder); the author's kernel errors (I used my own kernel instead); which waves do the kicking; whether changing the streak in the free flow changes E; the literature; whether the run was unread at 06:45. requirements.md isn't in the checkout. braking/ was seen in passing and not judged. One listing of mine came back too long and was cut; I read the files again in parts and didn't open the stored copy. No refusal, no closed file, no commit.

## Appendix
*Chance ratio.* For f and y jointly Gaussian with squared correlation r, `<|f|^2>` at given e = |y|^2/mean is (1-r) + r e. The mean of e is 1 + ln 4 = 2.386 in the top quarter and 1 - 3 ln(4/3) = .137 in the bottom one. Ratio (1 + 1.386 r)/(1 - .863 r). Right. For f/E, which isn't Gaussian, the formula is only a guide; raw q without it is .94 (roll) and 1.00 (streak).
*Kick and E.* F at (0,0,1) is a sum of s(u_p, u_q), p + q = (0,0,1). If p and q are both (0,0,n), k.u = 0 and the term is zero. So every pair that counts lies in E, and |f| is at most a constant times E.
*Energy handed over.* The program's energy of a wave is the sum of |u|^2 over its three parts. So the wave (0,0,1) gives T = -2 Re(a* F_a + v* F_v). Mean .1386 - .0035 = .135; streak part .139. Gain of this wave from the shear .149; total gain .557 [R, t20]; left to the others .41. Share .139/(.139 + .41) = .25. Some of T goes to (0,0,2) and higher, which isn't in E. dE/dt fitted on T, E, E^1.5 and a constant: T's weight 1.006 +- .021.
*Held line under delay.* E = .767 + 1.2 int g s^2, g exponential with mean 0, 1, 2, 3.8: ratio 1.98, 2.23, 2.28, 2.10; pure delay 3.8: 2.64. Free fit, weights at lags 0 to 12 left open: 1.061 +- .023, 1.028 +- .029, variance told .67.
*Regressions, 3.8 ahead, standard weights.* On streak and roll: .27, .56, told .65 (streak alone .57, roll alone .63). With E's own present: E .34, streak .37, roll .32, told .73.
*f/E^p after roll, lag 3:* p = 0: 3.34; .5: 1.71; .8: 1.14; .9: 1.00; 1: .87; 1.2: .67.
*Made-up flows.* Two linear equations (drag .3, lift-up 1); kicks of memory 1.4 and 2 times a strength exp(.37 z) or exp(.6 z), z chance with memory 4. "Spells": E = that strength, E *ahead* of the streak by 3.8 to 4.3, correlation .35 to .39. "Hidden burst": kicks at once, E through two filters of 2 to 4 each: f/E .59 to .64, E behind the streak by -.9, -.1, 1.2, correlation .54 to .57, B 1.59 to 1.66. They show what the readings can't separate; they aren't models of the flow.
*A try that failed:* a kernel fitted to the series itself is useless. The past of x, finely sampled, holds its own rate of change, so the fit swallows the force.
*Scripts* in /tmp/claude-0/s/755704392552/scratchpad/judge_feed/ : lib.py, a1.py (A, B, C), a2.py (D, regressions), a3.py (equal E, swaps, exponents), a4.py (held line, energy, made-up flows), a5.py (own kernel, lags), a6.py and a7.py (order in time, errors), a8.py and a9.py (phase), s.cpp (replay, the author's program unchanged).

Ledger: three lines to change, all "judged": "with limits", and add the stored copy of this report to "sources".
- **Vivienne-0101-11.** In "why", replace "Kicks that grow with the streak fall with it." by "That holds for a linear answer with constant drag. Kicks that grow with the streak are NOT ruled out; they were measured the same day (Vivienne-0101-12). A judge's reading after the fact: the kicks don't lie along the streak's phase (.03 +- .02, -.07 +- .03, where a breathing push gives about .6), so the breathing form fails also with a drag that grows."
- **Vivienne-0101-12.** "why": "shown, repeated on fresh draws (3.3) and with a second kernel". Keep "failed".
- **Vivienne-0101-13.** "outcome": "held in part". "why": "shown: E follows the streak by 3.8 units and the roll by 3.5 (correlation .77 and .80); E's rise matches the energy the streak hands over, about a quarter of what the swirls live on; held streaks raise E. Not shown: that kicks mind the roll only through E (kicks over E: 1.27 at once, .87 at lag 3, .66 at lag 6), nor that the streak sets the rest. One net." "taught": replace by "Dividing kicks by the energy of their own makers gives about 1 in any flow whose strength wanders; read such a ratio at several lags and with a swapped control." "open", add: "which waves do the kicking, since kicks run about 3.7 units ahead of E; whether streak or roll leads; why weak streaks have 40% more swirl energy about them than held ones."
