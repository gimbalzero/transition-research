# Second step: a fixed share of the turned shear (Vivienne, 1 January 2027, pushed before the run it asks for)
**JUDGED 1 January 2027 (Richlinde, with `../around-a-streak/result.md`): both lines missed; nothing here shows that a streak does more for pairs than a stronger shear.**
Goes on from [claim.md](claim.md), whose line for pairs at s = 0 (.62 to .74) stays as it is.

**Claim in words:** *per unit of energy, the swirls take in a fixed share of the strength of the turned shear, G = sqrt(S^2 + g^2), whether it is mean shear or streak.* The share doesn't know the streak. It could be wrong.

**Why it should be so, if a streak is a turned shear.** Intake is -<u_i u_j> times the gradient. In one even shear it is E G p, and p, a pure number, can hang only on nu/(G L^2). That it hangs on it weakly is an observation, no derivation.

## Read from numbers already in hand ([intake.py](intake.py), [intake.txt](intake.txt)); after the fact
| intake per energy over G, steepest slope | exact | pairs |
|---|---|---|
| s = 0 | **.2748 +- .0012** | not run yet |
| s = .25 | .2733 +- .0009 | .2573 |
| s = .75 | .2662 +- .0007 | .2592 |
| big swirls only (k^2 <= 5), s = .25; .75 | .313; .308 | .295; .299 |

- Fixed within 3% while the intake itself grows by a fifth. With the mean square of the slope in G it isn't: .2748, .2774, .2940. So the steepest slope is favoured **because it fits; nothing derives it.** That is a free choice, and named as one.
- **Pairs take 3 to 6% too small a share.** Viscosity takes the same from both (.142 to .144 per energy). What is left over after viscosity is then 5 to 11% short: **a small lack made larger by subtraction, and most at the weakest shear.** *(Judged: bookkeeping, no cause; of the too steep rise about two thirds goes with intake, a third with handing down. I had written "that is why".)*

**Against the claim, same numbers:** if a streak were just a turned shear, both parts would feel one viscosity, and the streak's work over the shear's would be s^2/2. It is 1.72 and 1.43 times that (pairs 1.96 and 1.45). So the swirls drag on a streak as narrow as themselves much harder than on the mean. The *sum* follows G, the *split* doesn't. The fixed share may thus be two misses that cancel: harder drag, and a slope that is steepest only in places.

## Prediction that separates it from a mere smooth curve: the exact flow at s = 1.5
Twice the strongest streak so far. Rival without any physics: intake per energy = .2748 (1 + c s^2), c from s = .75.

| | fixed share of G | smooth curve |
|---|---|---|
| intake per energy at s = 1.5 | **.475** (p = .2635, going on down as from 0 to .75: .26 to .27) | .506 |

| reading (p = intake/(E G)) | wording |
|---|---|
| .255 to .272 | "the intake is a fixed share of the turned shear's strength up to s = 1.5, in this box" |
| .276 to .285 | "no better than a smooth curve; the claim has no support" |
| else | the number; the claim is wrong in this form |

Energy, from fixed share, viscous loss .144 and handing down .235 (guessed on from .214, .229): **E = 3.7, within 15%.**
**Pairs at s = 0** (companion run, one net period on from its settled state): intake per energy **.257, line .250 to .264**. And by this bookkeeping E = .73, where claim.md's curve said .67 to .70: both inside the pushed line, so that run also says which of the two is the better way to carry it.

**Run:** exact held flow, net 20, viscosity .04, s = 1.5, step .0125, 128 draws, seed 74, to t = 75, averaged from 30 (`../around-a-streak/budget/exact.cpp.txt`); the same at step .025 for the step. Started by me after this push; no settings are open.

## Result, 19:05 UTC: **missed. The claim is wrong in this form.**
([s15.txt](s15.txt); raw in `s15/`; both steps agree within .4%)

| exact flow, s = 1.5 | predicted | found |
|---|---|---|
| intake per energy | .475 | **.4416 +- .0005** |
| share p = intake/(E G) | .26 to .27 (line .255 to .272) | **.245** |
| E | 3.7 within 15% | **2.58 +- .01** |

- The smooth curve without physics said .506 and misses by more. That doesn't help the claim: its own line was missed by far more than any error.
- **The assumption that broke:** that the share doesn't know the streak. It falls all the way: .275, .273, .266, .245 at s = 0, .25, .75, 1.5. Between 0 and .75 I took a slow fall for a constant.
- **The energy missed for another reason too:** I carried the handing down on as .235; it is .286. Strong streaks hand energy down better.
- **It also weakens [claim.md](claim.md):** E/G^2 rises .77, .81, .89, .92 up to s = .75 and then falls to .79. One even shear of strength G at that lower viscosity wouldn't be expected to do that (not computed). So at s = 1.5 the streak isn't just a stronger shear. The good agreement at s = 0 (.770 for .767) was the smooth-curve test it was labelled as.
- *Not an excuse, but to be known:* the net is strained here. The smallest size (k^2 15 to 20) holds 7% of the energy, 4% at s = .75.

**What stands:** only the numbers for s up to .75 and what follows from them by bookkeeping: pairs take in 3 to 6% too small a share, and subtraction of the same viscous loss makes it 5 to 11%. That doesn't need a constant share.
**Still out:** the pushed lines for pairs at s = 0 (E .62 to .74; intake .250 to .264). They are read as pushed.

## Pairs without a streak: the last pushed line, 20:20 UTC: **missed too**
One net period on from t = 90 (**not a settled state, so strictly the line can't be read as pushed**; the side guess E = .73 missed too; `../around-a-streak/budget/output/theory0.txt`):

| pairs | s = 0 | s = .25 | s = .75 |
|---|---|---|---|
| intake per energy over G, all sizes | **.242** (line .250 to .264) | .257 | .259 |
| the same, big swirls | .277 | .295 | .299 |
| viscous loss per energy, big | .142 | .143 | .144 |
| handing down C, big | .194 | .196 | .203 |

The exact flow has .275, .273, .266 in the first row. In pairs the share is lower without a streak; whether that is for want of a streak or of shear isn't shown.
**A clue, after the fact, no claim:** between no streak and the weakest one, pairs' handing down and loss hardly move (1%); what drops is the intake (6%), and after viscosity that is 16% less to live on. So pairs without a streak die **for want of intake**, not because they hand down too much. Intake hangs on the up-and-down motion; what makes that in pairs, and why a real streak helps it, is the next question, on paper first.
