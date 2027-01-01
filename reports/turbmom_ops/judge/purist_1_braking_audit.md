JUDGE REPORT  mode=AUDIT  item="do strong swirls brake the streak and its roll"  commit=fa4d4c5768a36b6368658391a3f61728a9931ed7
Judge: Melusine. [O] my own run or sum, [R] read in committed files. Errors are one standard error, by batches of 8 draws unless said.

**VERDICT: UPHELD WITH LIMITS.** The printed numbers are right, and a constant brake can't make the .58 in any made-up flow I could build. What doesn't follow: "not scatter" as a statement about the nudges, the "square root" as a measured law, and a constant brake "running wild" as a general truth.

| Claim | Ruling |
|---|---|
| A. 2.14 +- .25; line missed; "no extra brake" ruled out; control 1.02 | **stands with limits**: numbers and missed line yes; "no extra brake is ruled out" no |
| B. slope .58 +- .03, so a brake, not scatter | **first half stands** (this net and box); "not scatter" stands for the energy only, **not for A** |
| C. brake as the square root of E, as speed; kicks as energy | **doesn't stand as worded**: "more slowly than E" does |
| D. settles like chance; constant brake runs wild | **stands with limits**, only as a picture with its inputs named |
| strength_on_paper: "without a growing brake there is no strength at all" | **doesn't hold** |

## Findings, most serious first
1. **DECIDES (A, B). Scatter is visible in A's own file, and B doesn't touch it.** I split the nudges' answers into their mean and their size (root mean square over nudges, along the nudge's own phase) [O], weak over strong:

   | | mean, by streak | size, by streak | mean, by E | size, by E |
   |---|---|---|---|---|
   | lag 2 | 1.17 +- .02 | 1.15 +- .02 | 1.43 +- .02 | 1.39 +- .02 |
   | lag 3 | 1.47 +- .07 | 1.32 +- .05 | 1.81 +- .08 | 1.56 +- .04 |
   | **lag 4** | **2.14 +- .26** | **1.32 +- .06** | **2.26 +- .19** | **1.39 +- .06** |

   At lag 4 single answers differ by .33 from nudge to nudge in the strong quarter, where the mean is only .23 (weak: .23 and .48). So at lag 4, the lag of the claim, a good part of the contrast is answers that differ and cancel. At lag 2 there is hardly any of that, and the contrast by E is real loss of size. Size isn't a clean measure of a brake either: chaos also feeds it.
2. **DECIDES (A). "'No extra brake' is ruled out" contradicts the page's next paragraph.** The page says nudges can't tell a brake from scatter. Then a ratio above 1.2 rules out *one mean answer for all states*, and nothing more. The line of lines.md gave that word too much.
3. **DECIDES (C). The step from .58 to a power hangs on the kicks.** Same brake, E^.58, other kicks, 6 sets each [O]:

   | kicks' force goes as | E (author's) | E^.5 | not at all |
   |---|---|---|---|
   | slope read | .56 | .80 | 1.01 |

   So .58 means "square root" only if the kicks go as E. A brake with a fixed part and a part in step with E (growing share .5 or .6) reads .53 or .65: **not distinguishable from a power** [O]. Nothing measured a size of swirl or a speed, so "Prandtl: speed times size, found here" isn't shown.
4. **LIMITS (D). The wildness is put in by the kicks, and the 8 by a cap.** The program holds E/1.6 between .2 and 4 (`toyB.py.txt`, `np.clip`); the page doesn't say so. Without the cap a constant brake runs off to infinity; with it the fourth moment stops near 8. Constant brake, kicks' force as E^q [O]: q = 0: **2.00**, .25: 2.18, .5: 2.66, .75: 4.5, .9: 6.9, 1: about 9. So a growing brake isn't the only way to a quiet streak: kicks that don't grow do it too. What closes that way is a measurement (kicks do grow), not the made-up flow.
5. **DECIDES (strength). The firm sentence fails on its own formula.** With a constant brake F goes as (E0 + b s^2)^2. F = s^2 then has *two* roots when the kicks are weak enough, and the lower one is stable (appendix). In the made-up flow without cap, constant brake, kicks at .7 of the page's force: it settles over the 111 units run (fourth moment 2.75); at .8 it runs away [O]. True instead: "with these kicks at their measured strength, this made-up flow has no strength without a growing brake".
6. **LIMITS (B). The form alone can't say who brakes.** In a made-up flow where the brake follows the *pair's own recent past* and E is a bystander, the slope reads .4 to 1.2, above the line [O]. So the line .35 doesn't separate "strong swirls brake" from "a pair that was strong brakes itself". A reading of mine, after the fact, does; see question 3.
7. **LIMITS. Git hardly supports the order for B.** Lines 07:36:04, reading 07:36:51. The reader that was run (`readT111.py.txt`) first appears with the result. The series had been on disk since before 07:07 and the reading takes one second [O]. So "pushed before the reading" is possible but rests on the author's word.
8. LIMITS. One net, one viscosity, one box with one longest streak; rule 7 (two nets) isn't met for any number here.
9. MINOR. lines_balance.md lists four free choices. Not listed: the cap .2 to 4; E's own wandering of .2; the brake acting only on the diagonal of the mean answer; memories 1.37 and 3; the mean answer cut at 4 units; fits at the mean pair; 128 draws of one seed.
10. MINOR. The shuffled control is one file's 40 shuffles; its +- .01 isn't a sampling error. With 200 shuffles of my own: 1.000, one shuffle .07. Met.
11. MINOR. The programs read `../breath`, `../spells/s111.bin`, which aren't in the repository under those names; with the files renamed by hand everything replays.

## The questions
**1. Order and honesty.** For A git supports the order well: lines 07:07:02, control 07:11:38, corrected base 07:23:50, reading 07:31:45. The reader changed afterwards only by the "roll" quarters, announced at 07:23:50. The rules were followed to the letter, and against the author's interest: 2.14 - .498 = 1.64 gives no word; 2 x .249 = .498 triggers no extra draws. That's right as written, but thin: by single draws I get an error of .29, and that would have triggered them [O]. Two honest admissions deserve credit: the knowledge beforehand from Coraline's ruling, and the wrong size (1.2). For B, finding 7.

**2. Recomputed** with my own programs: ratio 2.140, error .249 (batches), .288 (draws); range from resampling 64 draws 1.69 to 2.71 (95%). By E 2.26, by roll 2.28. Slope .577, error .028 (batches), .032 (draws). T .135; E earlier by 1, 2, 4: .58, .49, .32. The author's readers give their files again to the last digit, toyB its table.

**3. Can the fit tell?** I built 23 further settings with a *constant* brake [O]: kicks growing or not, a hidden burst that kicks first and raises E later, E wandering more, E faster, slower, or fed at half rate, kicks set by the pair's past.
- **Highest slope .21, usually 0 to .15.** I couldn't make a constant brake reach .35. The author's own constant cases (-.16 to .12) were too narrow in kicks and not like the flow (E's spread .84 for a true .37), but the line survives the wider ones.
- *E's lag and the pair's past:* a constant linear answer to the true pair's past gives .15 of the .58 by itself. With the pair's memory built into the fit (T from the measured mean answer, times 1 + B e): B = **.52 +- .03**.
- *The bystander (finding 6):* add the constant mean answer's T as a free term; what is left of the slope is:

  | true flow | constant brake | brake E^.58 | brake E | brake by the pair's past |
  |---|---|---|---|---|
  | **.23 +- .01** | -.03 to 0 | .21 +- .02 | .54 | .06 to .08 |

  So both the constant brake and my bystander flow fail, and E^.58 fits. This is the best support for B, but it was found after the fact, on the same series, without a line.
- *Overlapping memory:* harmless. Whole draws are left out. In made-up flows the error so found (.07) is no smaller than the spread between fresh sets (.05 to .10).

**4. Does B exclude scatter as a share of A?** No. Made-up flows with a brake E^.58 and no chaos give a nudge ratio of 1.98 by streak and 1.79 by E at lag 4 (true 2.14, 2.26). So a brake of B's size is *enough* for most of A, within its error. But if the brake grows for the whole answer and not only its diagonal, E^.5 gives just 1.4. And finding 1 shows scatter at work. The share is **not determined**. What would fix it is a measure of the nudge's own energy account: how much of its size goes to other waves, apart from how much its phase and sign wander from draw to draw. Neither stored file holds that.

**5. C.** Other readings of the true series [O]: best single power .71 +- .04 (an E^.58 flow reads .64); five classes of E: .75 to .80 (an E^.58 flow reads .81); E earlier: .49, .32; brake over classes 1.58/.58 apart in E rises 2.1 times. They agree on "rises, clearly slower than E" (a brake as E reads 1.3 to 1.4 on the first two). With kicks as E they agree on a power near .5 to .6. "Kicks go as their energy" is itself about E^.9, or .83 by a straight fit [R, Coraline], and was read by taking off a *constant* mean answer, which a growing brake makes wrong. The two aren't independent.

**6. D.** *Put in:* mean answer, kicks' strength, two memories, E's level 1.06 and fade 3.9, E's wandering, cap, both powers. *Comes out:* fourth moment, E's spread, lag, correlation. Brakes E^.5, E and E^1.5 all give 1.9 to 2.1 [R]: the picture doesn't choose the power. It also misses the strength: streak .107 for a true .130, E's spread .26 for .37. It may be told as a picture, if the inputs and the cap are named.

**7. Words.** Too strong: "a brake, not scatter" in a heading over both tests; "ruled out"; "that is as their speed"; "Prandtl ... found here"; "only the sum is sharp" is right and should stay. "That is why the braking test comes first" rests on finding 5's sentence. One net and one streak can carry a sign and a rough size in this cut flow; nothing on how a brake depends on the wave's size, on many streaks or walls.

## WHAT THE RESULT MAY CLAIM
All with: "in one cut flow (box 3:2:1, shear alone, viscosity .04, net 20, one longest wave), not converged in the net".
- **A.** "A nudge given to weak streaks leaves, in the mean, 2.14 +- .25 times as much after four units as one given to strong streaks. Our line for 'braked harder' was missed. One mean answer for all states is ruled out. Part of the contrast at that lag is answers that differ from nudge to nudge; how much isn't known."
- **B.** "At given streak and roll, more energy goes to the other swirls when these are strong: by .58 +- .03 of the mean when their energy rises by its mean. Made-up flows with a constant brake give at most .2."
- **C.** "The brake rises more slowly than the swirls' energy. With kicks that go as the energy, a power near one half fits; so does a fixed part plus a part in step with the energy."
- **D.** "In made-up flows fed with the kicks, memory and mean answer measured here, a brake that grows with E lets the streak settle with swings near chance. With the same kicks and a constant brake it runs away (fourth moment about 8 only because E is capped). A picture, not a derivation."

## WHAT IT MAY NOT CLAIM
That the nudges showed a brake; that scatter is excluded, or what share it has; that "no extra brake" was ruled out by A; a measured square root, a drag by speed, Prandtl's law; that quiet swings prove a growing brake; that no strength exists without one; a number for the streak's strength; anything for another net, box, many streaks or walls.

## Standing
A test of an assumption about the brake, no law and no evidence for one. Nothing fitted to experiment. No baseline: no standard model has this quantity.

## NOT CHECKED
The held test (section 3, running); the flow runs themselves (not replayed); net 40; which waves brake; whether the nudge file was unread before 07:31; the mean answer's own error in my tests; the rest of strength_on_paper.md; the literature; requirements.md (not read). Made-up flows aren't the real flow: "I couldn't build one" is no proof. No refusal, no closed file, no commit.

## Appendix
*Two roots.* Let x = s^2 and F = C (E0 + b x)^2 with a constant brake. F = x gives C b^2 x^2 + (2 C E0 b - 1) x + C E0^2 = 0, with two positive roots if 4 C E0 b < 1. At the lower root dF/dx = 1 - sqrt(1 - 4 C E0 b) < 1, so the streak comes back to it. F ~ s^4 at large s only says that a second, unstable root lies above. Chance may carry a streak over it in the end; then it is a strength that lasts long, not for ever. The sentence "F must rise more slowly than s^2 *there*" is right; the jump from "at large s" to "none at all" isn't.
*Energy.* d|a|^2/dt contains 2 Re(a* F_a), so T is the energy lost by the wave to all others, also to (0,0,2) and higher, which aren't in E.
*Size.* For nudges on one part, size^2 = mean^2 + variance, averaged over the two parts. If the part across the phase scatters as much (it isn't stored), the sizes differ by only 1.11 and 1.14 at lag 4.
*Both at once.* T at lag 4 in halves: weak streak .53 (weak E), .37 (strong E); strong streak .45, .23. E matters at like streak, and streak at like E.
*The slope in parts.* E's part foretold by ten units of the pair's past .61 +- .04; the rest of E .21 +- .06. E^.58 flows: .56 and .11 +- .07; bystander: .37 to 1.13 and .02. Agrees with B, weak by itself.
*Terms squared in the pair's energies added to the fit:* .69 +- .03 (E^.58 flow: .76; constant brake .03 to .27).
*Fits that are useless:* past values of the pair, finely sampled, as free terms (slope .19 and .04). They hold the pair's rate of change, which contains T.
*Constant brake without cap, kicks' force x .3, .5, .7, .8, .9:* settled, settled, settled, away, away (3 sets of 128 draws, 111 units).
*Scripts* in /tmp/claude-0/s/755704392552/scratchpad/judge_brake/ : lib.py; a1.py, a2.py (A); b1.py, b2.py (B, C); toy.py, t2.py to t5.py, t7.py, t8.py (made-up flows; toy.py is the author's model written anew, with more switches).

Ledger: change **Vivienne-0101-14**.
- "judged": "with limits"; add the stored copy of this report to "sources"; keep "held in part".
- "why": "shown: at given streak and roll more energy goes to the other swirls when these are strong, slope .58 +- .03, line .35; a judge's made-up flows with a constant brake reach at most .21. Nudges: 2.14 +- .25 times more left on weak streaks, the line missed; part of that is answers cancelling (the nudges' size differs by 1.3 only), share unknown. Predicted size (1.2) wrong. The power isn't measured: near one half if kicks go as E; a fixed part plus a part in E fits as well. One net."
- "happened": replace "with a constant brake they run wild" by "with the same kicks and a constant brake they run away; with kicks that don't grow a constant brake is quiet too (2.0)".
- "taught": add "The mean answer to a nudge can fade because answers cancel; read their size beside the mean. Name every cap in a made-up flow: the 8 came from one."
- "open": add "what share of the nudges' contrast is scatter; whether E or the pair's own past sets the brake (a reading after the fact favours E); power or fixed part plus E; 'no strength without a growing brake' is wrong as worded: weak kicks settle with a constant brake."
