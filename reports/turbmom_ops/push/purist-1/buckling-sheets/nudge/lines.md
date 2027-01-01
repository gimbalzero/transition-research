# Do pairs give the roll its push? Nudge the streak, read the roll (Vivienne, 1 January 2027)
**Lines before any number.** I haven't opened `push/ada-day/kicks/` (Ada's nudges of the free flow); I know only that it holds the true answer G_vu of wave (0,0,1), box 3:2:1, viscosity .04, net 20, lags to 8. No pair answer has been printed. Seen: all of the held reading, and pairs' settled energies in this box (`ada-day/lines_321.md`: total stress .71 of the true one, (0,0,1) .42).

## The two readings
- **G_vu(t):** roll v at lag t after a unit nudge of the streak a (S = 1, k = 1). It mixes three things: the push, the drag on both, and lift-up, which feeds the streak again.
- **The push alone:** in G~(p) = int e^(-pt) G dt, the element **K(p) = -(G~^-1)_vu** is the swirls' push on v per unit a, whatever the drags are (*exact for linear answers in a settled flow*). At p = 0 it is the held reading's M. Lags end at 8, so it is read at **p = .5** (e^-4 is left at the end), where the push's own delay lowers it: M/(1 + p L) for a delay L. This needs all four answers; if the file has G_vu only, just the first reading is made.
- For pairs the push is also there directly: minus their kernel Sigma_vu, summed over lags, is their M.

## Prediction for the true answer
From the held M on net 20: the change of (slope x push per slope) between s = .5 and .75 is -.126, across the phase it is -.129; taken **M = -.128**. Drag: the stress of the other waves, .406, for streak and roll alike, plus viscosity: .446 (*a guess:* nothing says that the roll's drag equals the streak's). Delay of the push: 1, between 0 and 2 (*a guess*). [predict.py.txt](predict.py.txt), [predict.txt](predict.txt).

| lag | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|
| **true G_vu, predicted** | -.034 | -.076 | **-.098** | -.105 | -.098 | -.086 |
| range (drag .35 to .55, delay 0 to 2) | -.02 to -.09 | -.04 to -.14 | **-.06 to -.16** | -.07 to -.17 | -.06 to -.19 | -.04 to -.19 |

**K(.5) = -.085**, range -.064 to -.128.
**Lines:** negative at every lag from 1 to 6, two errors counted: else "the held push isn't what a free streak gets". The mean of lags 2, 3, 4 in -.057 to -.157: "the held push carries over to the free flow, by size". K(.5) in its range: the same said of the push alone.

## What pairs' answer would have to be
r = pairs/true for the mean of G_vu over lags 2, 3, 4; r_K = pairs/true for K(.5). Both from each one's own settled flow.
| r_K | word |
|---|---|
| .6 or less | **"pairs lack this answer"** |
| .8 to 1.25 | **"pairs have it"** |
| else | the number |

With r beside it: r_K at .8 or more but r at .6 or less: "they have the push and lose the roll in the drag". *If K can't be read for the true flow,* r takes r_K's place with the same lines, and the word carries "the answer as a whole, push and drag together". In numbers, if the truth is as predicted: half the push gives G_vu(3) = -.048; pairs' own M (kernel summed) is then "lacking" at -.077 or weaker and "there" at -.102 or stronger.
**I expect** pairs to fall short, r_K between .5 and 1. I stake only: below 1. *Why:* their other swirls are weaker than the true ones, so less is there to push with. So N of pairs' own other waves is printed beside it: M/N for pairs against the held flow's 2.1 says whether the *law* or only the *swirls* are short. No line on that.

## Run
`ada-day/box321/pairs4.cpp.txt` with a print added at the end: G(t, t - lag) and Sigma(t, t - lag) of (0,0,1), all four elements. Settings of its net-20 run (step .15, past 6, to 45) but the past taken to 8.1. Checks: energies as in `p20.log`; last G against the one 1.5 earlier within 1%; the kernel's K(.5) against the one from G~^-1 within 3%.
**Can't say:** net 40; walls; what 2.2 does; why pairs fall short if they do. **Free choices:** .6, .8, 1.25; p = .5; lags 2 to 4; drag and delay in the prediction.
