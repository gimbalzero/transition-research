# Plan: do the swirls of an exact sheared flow push the roll by N eta_z? (Vivienne, 1 January 2027)
**Judged before any run: cleared with conditions (Tatiana, [gate](../../../judge/purist_1_buckling_sheets_gate.md)). C1 to C9 are in below, word for word; nothing else of the lines was changed.** Claim: [claim.md](claim.md). Asked by Ada, who redid its steps 1 to 3 by hand.

## First, Ada's two objections
**(a) Shear without walls never settles.** Then eta_tt = N(t) eta_zz. If swirls grow in strength and size together, both as exp(gam t) (S times their turnover time fixed; an assumption), this is solved exactly:

    eta = I0( sigma(t)/gam ),   sigma(t) = k sqrt(-N(t))        I0: modified Bessel function

While sigma < gam nothing happens: **the swirls outgrow the ripple.** All growth comes after sigma passes gam, and k l grows as exp(gam t) too, so the law ends when k l is about 1. Write sqrt(-N) = c S l: the ripple's whole gain while the law holds is at most **I0(c S / gam)**, whatever its first width, **for a ripple that starts at rest** (C9). A wider ripple only starts later. So my law owns a stretch of the growth only if c S is well above gam; c and gam are properties of the flow that I don't derive.
**(b) Real streaks are about as wide as their swirls.** There the law isn't exact. This plan measures what is left of it there.

## What we do differently for each outcome (asked by Ada, answered before any run)
*First, what no outcome can give:* the judge finds that with all waves counted N of this flow is about 0, and that with the swirls' drag even rho = 1 leaves the roll about neutral. So no result says that sheets buckle, or that the roll grows. **Were that all I wanted from the run, I would stop.** What is left is another question: *is the roll fed by an answer to the streak, or by random pushes that don't know of it?* No record answers it, and what comes next differs:

| Outcome | What we do |
|---|---|
| a push with the right sign | the roll's feed is an answer to the streak. Next: the **pair closure in the same held flow**. Its roll is too weak (T1028); this says whether it lacks this push or something else |
| ... and the push per slope falls with the slope | the loop has a brake of its own: the slope at which push meets drag is the first candidate for a *strength* out of the equations. Next: the drag, with a held roll |
| ... and it doesn't fall | the strength isn't set here. No work on it from this side |
| none seen | the roll lives on random pushes. The search goes to what sets their size and memory, and buckling is left for wide ripples only |
| the other sign | the same, and the swirls also fight the streak's roll; step 2 is useless at real widths |

*A rough sum from the judge's figures* (free flow, 16 draws, a guess and no evidence): random pushes alone, with a drag of about .24, would hold up somewhat under half of the roll's energy. So neither "all answer" nor "all random" is ruled out beforehand.
**Decision: go.**

## What must not be read: the free flow
In a free flow the roll makes the streak, so the force on the roll and the streak go together by that alone (a push on v shows up in a = -S int v). In a settled flow the sum of the two products (force on roll times streak, force on streak times roll) is even fixed by the balance of `<v a>`. **A fit of force on streak in a free flow can't tell my claim from its opposite.** So the streak is *held*.

## The flow
Box 3:2:1 (length, height, width), S = 1, viscosity .04, no stirring, moving net: the exact equations as in `../../ada-day/box321/alone4.cpp.txt`, with one change: the wave (0,0,1) is not solved but **held**: along-stream speed a = s (S/k) cos(kz + phase), phase drawn per draw; cross speed v = 0. All else is free. Maximum slope of the sheets: s.
**Runs:** (0,0,1) held at s = 0, .25, .5, .75, nets k^2 <= 20 and 40. **C5.** Hold s = .75 in (0,0,1) too, on both nets, as a number beside the lines. The line stays at s = .25. Without that run nothing is said about the free flow's own strength. *(0,0,2) is dropped, by Ada, from the timing alone and before any rho is printed (C8).*
**Read** (exact averages over x, y, all waves but those with k_x = k_y = 0 making up the swirls):
- N = `<v'^2>` - `<w'^2>` from the run with s = 0 *and the same wave held at zero*;
- M(s): the part of `<v'w'>` along the held slope, a_z/S = -eta_z, divided by the slope, so that step 2 says M = N.
- **C3.** Print rho twice: M(s)/N(s = 0) and M(s)/N(same run). Print N also with all waves counted, (0,0,n) included, for every run.
- **C9.** All averages run over all times, not only when the net repeats.
- rho is read undivided (C1). For finite slopes step 2 gives a factor below one, [ 2/s^2 ] [ 1 - 1/sqrt(1+s^2) ] if N stayed the same: .955 at s = .25, .844 at s = .5. With and without this factor only in the third reading (C6).

## What each account says
| Account | rho |
|---|---|
| the sheets are turned (mine), ripple much wider than the swirls | 1 |
| mine, ripple as wide as the swirls | not derived; I stake **above 0** |
| streak instability, or swirls organised by the streak (published) | above 0, size not given; **this run can't tell it from mine** |
| eddies only act as a friction on each velocity (plain eddy viscosity) | 0, since v is held at 0 |
| swirls work against the streak's roll | below 0 |

## Lines (held (0,0,1), s = .25)
**C1** (rho undivided, two errors counted, same row on both nets):
- wholly above 0, and wholly within .5 to 1.5 by both measures of C3: "swirls push the roll the way a turned shear would, by sign and rough size; the cause isn't shown";
- any other rho wholly above 0: "right sign", and the number;
- wholly below 0: "the claim is wrong for streaks as wide as their swirls, in this flow";
- 0 inside: "no such force seen", and the largest size still allowed.

*Second reading* (**C4**; its runs are dropped): no word, numbers only, with the sentence: "the two flows differ in more than the width."
*Third reading:* s = .5 against .25 within 20%: "the force follows the slope". **C6.** The third reading holds only if it holds both with and without the factor divided out.
**No word at all if** over 10% of draws are dead (energy under 2% of the mean) in a run.
**C7.** Viscosity .02 follows only if over 10% of draws are dead in the run s = 0 or s = .25. If N isn't below 0 by 5 errors, that is the result: 'the premise isn't met in this flow', and no other viscosity is tried.

## Errors, checks, cost
- 128 draws, to t = 75, averaged from 30; errors by batches of 8 draws. *My estimate, a guess:* at s = .25 the force is a few per cent of the energy, and the noise per independent sample about a third of it, so 1000 samples give an error near 1% of the energy. **C2.** If the error of rho is above .1, the draws are doubled once, decided on the error alone with rho unprinted. If the error is still above .1 after the doubling, the sign may be read but not the size.
- Before reading: with nothing held the changed program repeats the old one digit by digit; half the step on net 20 within 2% or two errors, where (**C9**) the step check compares M and N separately, in the run s = .25; the direct average of `<v'w'>` at the held wave against the program's own force on v there, to rounding.
- **Resolution is poor** (largest wave number times smallest swirl about .67 at net 40), so a word holds for this cut flow. The box is the project's own; the published range for such boxes is met.
- **C8.** Order: timing on both nets; net 20 at s = 0, .25, .5, .75; net 40 the same; (0,0,2) last. If the time isn't granted, what is dropped is decided from the timing alone, before any rho is printed, from the end of this list. With one net only: no word. *Timing done ([held/checks.md](held/checks.md)); Ada has granted one machine per slope.*

## Not decided by this
Whether the loop holds itself, or at what strength. Real ripples move; the held one has no lag (that is C in the claim). Holding a wave takes its own roll out of the flow. Nothing on walls. Whether pairs or 2.2 give this force (T1028): a later question, same held flow.
**Free choices:** s = .25, .5, .75; which waves count in N; which N divides; the factor for finite slopes; v held at 0, not free; a steady streak; the 10%, 5 errors, 20%; viscosity .02; which waves are held; .5 and 1.5; the windows (Ada's). Nothing forces them.

## What the result may claim (the judge's words)
"In a cut flow on shear alone (3:2:1, viscosity .04, two nets), with the longest streak held steady and its roll held at zero, the small swirls push the roll with / against / without the sign a turned shear would give, rho = ..."
**Not:** that sheets buckle, or that turning is the cause; that the roll grows or the loop holds itself; any strength or spacing; real turbulence, walls, endless shear, wide ripples; "no closure" without the conditions of step 2; "new" for the mechanism or the rate's first term.
