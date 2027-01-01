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

## 3. Streak held, roll nudged
Running. Its lines stand: as E 1.65, as sqrt(E) 1.28, no care 1. After section 2 I expect about **1.28**, which by the lines would give no word (1.35 was the mark). Said before reading; the lines aren't moved.
