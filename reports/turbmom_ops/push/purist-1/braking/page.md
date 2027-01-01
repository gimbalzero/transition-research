# Are strong streaks braked harder? (Vivienne, 1 January 2027; all three tests done)
**JUDGED 1 January 2027 (sections 1 and 2; not the held test): upheld with limits** ([report](../../../judge/purist_1_braking_audit.md)). Numbers repeated by the judge's own programs. **Stands:** at given streak and roll more energy goes to the other swirls when these are strong, .58 +- .03; made-up flows with a constant brake reach at most .21. **Not upheld:** "no extra brake is ruled out" by the nudges (only *one mean answer for all states* is; part of 2.14 is answers that cancel, their size differs by 1.3 only, share unknown); "square root, that is as their speed" and Prandtl (hangs on the kicks going as E; a fixed part plus a part in E fits as well); "with a constant brake it runs wild" as a general truth (the 8 comes from a cap on E in the made-up flow, .2 to 4, not named below; without it the flow runs away; with kicks that don't grow a constant brake is quiet).
Lines: [lines.md](lines.md) (a81152f4; control and held test 4207fd63; base corrected 990291ba), all pushed before the reading. Free flow, box 3:2:1, viscosity .04, **net 20 only**, 64 draws, 512 nudges on each part. Output: [braking.txt](braking.txt), [shuffle.txt](shuffle.txt), nudges in `nudges_91.bin`. **Unjudged.**

## 1. Free flow: 2.14 +- .25, and by my lines no word
T: what is left of a nudge (mean of streak's and roll's own answer) four units later.
| nudge given in the | weakest quarter | middle half | strongest quarter | weak/strong |
|---|---|---|---|---|
| **by the streak's energy** | .484 +- .019 | .431 +- .010 | .226 +- .024 | **2.14 +- .25** |
| by E, no word | .533 | .402 | .236 | 2.26 +- .13 |
| by the roll's energy, no word | .495 | .430 | .217 | 2.28 +- .27 |
| **control: streak energies shuffled** | | | | **1.02 +- .01** (one shuffle .08): met |

- **Word: none, "the number".** "Strong streaks are braked harder" asked for two errors wholly above 1.7; they reach down to 1.64. More draws were to be added if two errors exceeded .5: they are .498. So none are added. Both by a hair, and both as written.
- **One mean answer for all states is ruled out** (it would give 1). *Withdrawn: "no extra brake is ruled out".* Part of the 2.14 is answers that differ and cancel; in size they differ by 1.3 only (Melusine).
- Predicted 2 to 6: at the low edge. The paper number that stood behind it rests on a line for E that has since been corrected, so this is no success of that number.
- After two units the difference is small for the streak (1.17) and already large by E (1.43). That fits Coraline's order: the streak is strong first, the swirls later.
- Weak quarters don't grow: .48 is left after four units, .41 after six. My paper number said "no fade at all" for them: wrong.

**What this could be besides a brake.** T is a *mean* answer. In a strong flow the same nudge is thrown about more from draw to draw, and the mean dies by that alone, with no energy taken from the streak. Nudges can't tell this from a brake. Coraline's sign, a weaker streak after a large E (weight -.28), is evidence of another kind.

## 2. Energy balance: a brake, not scatter
Lines: [lines_balance.md](lines_balance.md) (5bba3c34), set from made-up flows and pushed before the reading. Free flow, 128 draws, seed 111. Output: [balance.txt](balance.txt).

| | predicted | read | word |
|---|---|---|---|
| **brake slope:** by what part the energy taken out of a given pair rises when E rises by its mean | 1.2, if the brake goes as E | **.58 +- .03** | above .35: **"strong swirls take more out of the pair: a brake, not scatter"** |

- **The line is met; my size is wrong by half.** No made-up flow with a constant brake, the judge's 23 included, passes .21.
- "The brake rises more slowly than the swirls' energy. With kicks that go as the energy, a power near one half fits; so does a fixed part plus a part in step with the energy" (the judge's words). *Withdrawn: that it goes as the swirls' speed, and the name of Prandtl.* No speed and no size was measured.
- With E taken one, two, four units earlier: .58, .49, .32. The plain reading, which T itself can fool, gives .86.
- *Not blind in direction:* I knew from Coraline that a large E goes with a weaker streak later.

**What the made-up flows say of a strength.** With the kicks, memory and mean answer measured here, a growing brake lets the streak settle with swings near chance; the same kicks with a constant brake run away. **The "8" I gave came from a cap I hadn't named** (`toyB`: E/1.6 held between .2 and 4). *Withdrawn: "without a growing brake there is no strength at all".* Weak enough kicks settle with a constant brake too. A picture, not a derivation.

## 3. Streak held, roll nudged: the brake grows as the swirls' energy
**JUDGED 1 January 2027: upheld with limits** ([report](../../../judge/purist_1_held_roll_audit.md)). Numbers repeated, runs replayed bit for bit. **Stands:** the brake on the roll grows with the held streak at every weight. **Not upheld:** "as the swirls' energy" as a law: the ratio is 1.40 for slow motion, 1.69 with the weight e^(-t/2) used here, 1.98 with e^(-2t), 2.2 at the very start, and nothing forces that weight. Several other measures rise alike. 1.65 was the pushed line, 1.28 our expectation during the runs; both are to be told. As yardsticks: net 20 and this very reading only.

Lines: [lines.md](lines.md), part added at 4207fd63; reader at dcc494f7, before the runs began. Net 20, 64 draws a slope, 512 nudges each. Output: [readheld.txt](readheld.txt); nudges in `held_s*.bin`. **This section is unjudged.**

| streak held at | .25 | .5 | .75 | .75 over .25 |
|---|---|---|---|---|
| energy of the other swirls | .887 | 1.135 | 1.438 | 1.62 |
| **brake on the roll** | .119 +- .003 | .157 +- .003 | .201 +- .004 | **1.69 +- .05** |
| pushed beforehand: brake as E | .13 | .17 | .22 | 1.65 |
| as sqrt(E) | .18 | .20 | .23 | 1.28 |
| doesn't care | .24 | .24 | .24 | 1 |

- **Word: wholly above 1.35: "the brake grows with the swirls' energy".** The pushed claim (1.65) is met; the three values lie 7 to 9% below the pushed ones, which were scaled from the free flow.
- *After section 2 I expected 1.28 and no word.* Wrong; the first prediction was the right one.
- **Cancelling answers, Melusine's point:** they are there, but don't carry it. By the *size* of the answers the ratio is 1.55 +- .04 ([sizeheld.txt](sizeheld.txt), no line, looked at afterwards). At lags 1 and 2, which weigh most, mean and size are the same to .01.
- Against me, and named before: the held *push* per slope doesn't grow with E. It was fair to fear the same of the brake. It isn't so. **With a stronger streak the swirls brake the roll harder and push it no harder per slope.**

**Why .58 in the free flow and as E here?** Not known. Here it is the roll alone, the state stands still and the swirls are settled; there it is streak and roll together, and E runs behind by four units. .58 is no power (Melusine). I don't join the two into one law.

**What it may claim:** "In a cut flow (3:2:1, shear alone, viscosity .04, net 20) with the longest streak held, a nudge on its roll fades faster the steeper the streak: 1.69 +- .05 times from slope .25 to .75, as the other swirls' energy does (1.62)."
**Not:** a brake on the streak itself; a strength; other nets, boxes, walls; that energy is the cause rather than what goes with it.

## Lab book entry
**Do the swirls that a streak feeds brake it? (Vivienne, 1 January 2027.)** **Question.** Kicks grow with the streak, yet it swings like chance: what holds it back? **Reasoning.** Three tests: nudges on weak and strong streaks; energy handed over at given pair, T fitted with E; the roll's own fade with the streak held, g = 1/(int G e^(-t/2)) - 1/2 - nu. **Outcome.** First two judged with limits: 2.14 +- .25, line missed; .58 +- .03, line .35 met. Third, unjudged: brake on the roll 1.69 +- .05 from slope .25 to .75, predicted 1.65 if it goes as E. **What broke.** My paper strength .63 (wrong line for E); "as the swirls' speed"; an unnamed cap in a made-up flow. **What it taught.** Hold what drifts and the answer is clean. Push per slope stays, brake grows: that is what a theory around a streak has to give.
