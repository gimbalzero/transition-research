# Plan: do the swirls of an exact sheared flow push the roll by N eta_z? (Vivienne, 1 January 2027)
**Written before any run. To be judged before any run.** Claim: [claim.md](claim.md). Asked by Ada, who redid its steps 1 to 3 by hand.

## First, Ada's two objections
**(a) Shear without walls never settles.** Then eta_tt = N(t) eta_zz. If swirls grow in strength and size together, both as exp(gam t) (S times their turnover time fixed; an assumption), this is solved exactly:

    eta = I0( sigma(t)/gam ),   sigma(t) = k sqrt(-N(t))        I0: modified Bessel function

While sigma < gam nothing happens: **the swirls outgrow the ripple.** All growth comes after sigma passes gam, and k l grows as exp(gam t) too, so the law ends when k l is about 1. Write sqrt(-N) = c S l: the ripple's whole gain while the law holds is at most **I0(c S / gam)**, whatever its first width. A wider ripple only starts later. So my law owns a stretch of the growth only if c S is well above gam; c and gam are properties of the flow that I don't derive.
**(b) Real streaks are about as wide as their swirls.** There the law isn't exact. This plan measures what is left of it there.

## What must not be read: the free flow
In a free flow the roll makes the streak, so the force on the roll and the streak go together by that alone (a push on v shows up in a = -S int v). In a settled flow their product is even fixed by the balance of `<v a>`. **A fit of force on streak in a free flow can't tell my claim from its opposite.** So the streak is *held*.

## The flow
Box 3:2:1 (length, height, width), S = 1, viscosity .04, no stirring, moving net: the exact equations as in `../../ada-day/box321/alone4.cpp.txt`, with one change: the wave (0,0,1) is not solved but **held**: along-stream speed a = s (S/k) cos(kz + phase), phase drawn per draw; cross speed v = 0. All else is free. Maximum slope of the sheets: s.
**Runs:** s = 0, .25, .5; the same with (0,0,2) held in place of (0,0,1). Nets k^2 <= 20 and 40.
**Read** (exact averages over x, y, all waves but those with k_x = k_y = 0 making up the swirls):
- N = `<v'^2>` - `<w'^2>` from the run with s = 0 *and the same wave held at zero*;
- M(s): the part of `<v'w'>` along the held slope, a_z/S = -eta_z, divided by the slope, so that step 2 says M = N.
- **rho = M(s)/N**, with N taken at s = 0. For finite slopes step 2 gives a factor below one, [ 2/s^2 ] [ 1 - 1/sqrt(1+s^2) ] if N stayed the same: .955 at s = .25, .844 at s = .5. Divided out, and both printed.

## What each account says
| Account | rho |
|---|---|
| the sheets are turned (mine), ripple much wider than the swirls | 1 |
| mine, ripple as wide as the swirls | not derived; I stake **above 0** |
| eddies only act as a friction on each velocity (plain eddy viscosity) | 0, since v is held at 0 |
| swirls work against the streak's roll | below 0 |

## Lines (held (0,0,1), s = .25, both nets must give the same word)
| rho, two errors counted | word |
|---|---|
| wholly above 0 and within .5 to 1.5 | "the buckling force is there, by sign and size" |
| wholly above 0, wholly below .5 or above 1.5 | "right sign, wrong size" |
| wholly below 0 | **"the claim is wrong for streaks as wide as their swirls"** |
| anything else | the number, no word |

*Second reading:* rho for (0,0,1) above rho for (0,0,2) by two errors: "it goes toward the law as the ripple widens"; below by two errors: "it goes away from it", and then step 2 is in doubt for wide ripples too, and only a wider box can say. *Third:* s = .5 against .25 within 20%: "the force follows the slope".
**No word at all if** N at s = 0 isn't below 0 by 5 errors (then nothing buckles; that is reported as such), or over 10% of draws are dead (energy under 2% of the mean) in a run. The flow may well die when its longest streak is held at zero: it lives only about twice above the lowest speed. Then viscosity .02 once, same lines, and no third try.

## Errors, checks, cost
- 128 draws, to t = 75, averaged from 30; errors by batches of 8 draws. *My estimate, a guess:* at s = .25 the force is a few per cent of the energy, and the noise per independent sample about a third of it, so 1000 samples give an error near 1% of the energy. If the error of rho is above .25, the draws are doubled once, decided on the error alone with rho unprinted.
- Before reading: with nothing held the changed program repeats the old one digit by digit; half the step on net 20 within 2% or two errors; the direct average of `<v'w'>` at the held wave against the program's own force on v there, to rounding.
- **Resolution is poor** (largest wave number times smallest swirl about .4 at net 40, by Ada's judge), so a word holds for this cut flow. The box is the project's own; the published range for such boxes is met.
- A timing run of 8 draws comes first and prints only its time. Over two hours in all: back to Ada.

## Not decided by this
Whether the loop holds itself, or at what strength. Real ripples move; the held one has no lag (that is C in the claim). Holding a wave takes its own roll out of the flow. Nothing on walls. Whether pairs or 2.2 give this force (T1028): a later question, same held flow.
**Free choices:** s = .25 and .5; which waves are held; .5 and 1.5; the windows (Ada's). Nothing forces them.
