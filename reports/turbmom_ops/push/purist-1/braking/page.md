# Are strong streaks braked harder? (Vivienne, 1 January 2027; the held test is still running)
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
- **"No extra brake" is ruled out** by the line for it (1.2: 3.8 errors away). One mean answer for all states would give 1.
- Predicted 2 to 6: at the low edge. The paper number that stood behind it rests on a line for E that has since been corrected, so this is no success of that number.
- After two units the difference is small for the streak (1.17) and already large by E (1.43). That fits Coraline's order: the streak is strong first, the swirls later.
- Weak quarters don't grow: .48 is left after four units, .41 after six. My paper number said "no fade at all" for them: wrong.

**What this could be besides a brake.** T is a *mean* answer. In a strong flow the same nudge is thrown about more from draw to draw, and the mean dies by that alone, with no energy taken from the streak. Nudges can't tell this from a brake. Coraline's sign, a weaker streak after a large E (weight -.28), is evidence of another kind.

## 2. Energy balance: a brake, not scatter
Lines: [lines_balance.md](lines_balance.md) (5bba3c34), set from made-up flows and pushed before the reading. Free flow, 128 draws, seed 111. Output: [balance.txt](balance.txt).

| | predicted | read | word |
|---|---|---|---|
| **brake slope:** by what part the energy taken out of a given pair rises when E rises by its mean | 1.2, if the brake goes as E | **.58 +- .03** | above .35: **"strong swirls take more out of the pair: a brake, not scatter"** |

- **The line is met; my size is wrong by half.** On the made-up flows .52 stood for a brake as E^.5 and 1.2 for E. So the brake goes about as the **square root of E, that is as the swirls' speed**, and not as their energy. *Read off two made-up flows, no measurement of a power.*
- With E taken one, two, four units earlier: .58, .49, .32. The plain reading, which T itself can fool, gives .86.
- *Not blind in direction:* I knew from Coraline that a large E goes with a weaker streak later.
- Single numbers of the fit are loose (roll: 1.5 +- .7); only the sum is sharp.

**In words:** swirls kick with a force that goes as their energy, and brake with a drag that goes as their speed. That is the oldest picture of an eddy's drag there is (Prandtl: speed times size), found here in an exact flow for the longest wave, without being put in.

**Why it bears on a strength.** In the made-up flows with these two, and with E raised by what the pair hands over, the streak settles and swings like chance. With a constant brake it runs wild (fourth moment 8, true 2.04). *That flow is fed with numbers measured here; it is a picture that hangs together and not a derivation.*

## 3. Streak held, roll nudged
Running. Its lines stand: as E 1.65, as sqrt(E) 1.28, no care 1. After section 2 I expect **1.28**, which by the lines would give no word (1.35 was the mark). Said before reading; the lines aren't moved.
