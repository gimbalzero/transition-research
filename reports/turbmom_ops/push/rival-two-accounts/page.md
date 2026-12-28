# Gain kept apart from loss (Mildred, rival 10, 28 December 2026)
**JUDGED (Berthild, [report](../../judge/push_rival_two_accounts_derivation.md), whose wordings bind): SOUND WITH LIMITS; the set is out at possible averages, also in some settled states with unstirred swirls. UNSOUND as worded: both accounts forced (only their sum is), blind accounts "don't exist", a foursome's missing loss as *the* cause.**
**HINT, one hand, unjudged, screen-grade, made-up nets.** Derivation and [lines](lines.md) were pushed before any program ran (8dbdbc3); sections 1 and 2 are unchanged since, but for the table of choices. No flow was solved.

**In five lines**
1. The two accounts can be written from the equations, and at weak exchange both are forced. The neighbours' push is in.
2. **Each alone feels a common ride. Only their sum doesn't,** and only if loss and gain share one foursome memory. The brief asks for two blind accounts; with this sorting they don't exist.
3. The closed set without a number (averages of two, three, four; fives left out) passes checks 1, 2, 3 and equal energies.
4. **It fails check 4, possible averages:** 14 of 24 strong starts on nets of six give a negative energy where the exact flow has none. My line, written first, had passed; a harder search afterwards broke it.
5. Following fives too is worse (20 of 24). What is missing is what makes a foursome forget, and there gain and loss meet again. I stopped here: no kill test, no cost count.

## Before starting: what broke, and what is different here
- *Rival 7:* one rate per wave, from the total balance of <u xi>. Gain sat inside the loss, so a fed swirl seemed to remember. Weak exchange failed at leading order.
- *Rival 8:* one positive number times the trio's own push. The neighbours' push was missing, and how long the foursomes last was a free number r.
- *Here:* what a trio loses and what it is handed are two terms, each written out from the equations for averages of four at one time. Nothing is a rate per swirl.

## 1. Exact
du/dt = L u + A(u,u) + white stirring 2S. Indices hold wave and motion; A_ajk = A_akj; u.A(u,u) = 0. R = <uu>, T = <uuu>, Q = connected average of four, P5 of five, all at one time, means zero.

    dR_ab/dt   = [L R]_ab + A_ajk T_jkb + (a<->b) + 2S_ab                                                    (1)
    dT_abc/dt  = sum over legs a of { L_aj T_jbc + 2 A_ajk R_jb R_kc + A_ajk Q_jkbc }                         (2)
    dQ_abcd/dt = sum over legs a of { L_aj Q_jbcd + 2 A_ajk [R_jb T_kcd + R_jc T_kbd + R_jd T_kbc] + A_ajk P5_jkbcd }   (3)

**The two accounts of a trio.** The push of fours, A_ajk Q_jkbc, is sorted by how the four was born:

- **loss:** born when j or k itself split and one part paired off with the other, k or j. Leg a went out and came back; b and c only looked on. Rate matrix on leg a.
- **handed over:** all other births. A bystander took part, so another trio, or the same trio through two legs, pays in.

This sorting doesn't depend on the basis: it names lines, not entries.

**A. At weak exchange both are forced.** In a settled state P5 enters (3) two orders later, so Q is its births over the foursome's own four losses, the judged term. The neighbours' push stands beside the loss with the *same* foursome memory.

**B. Neither account alone is blind to a common ride; only their sum is.** Give all swirls a uniform V. The fours (V,a,b,c) last Th:

    loss = -Th sum_a (k_a.V)² T,     handed = -2 Th sum_{a<b} (k_a.V)(k_b.V) T,     sum = -Th ((k_a+k_b+k_c).V)² T = 0     (4)

So the brief's wish, two accounts *each* read from averages that don't feel a ride, can't be had with the sorting that weak exchange forces. One may instead call "loss" only the net return to the same trio. That is blind to a uniform ride, but not to a slow wave d: its handing over goes to the trio shifted by d, so the net return jumps from 0 to Th k²V² as soon as d isn't zero. The sum has no jump.
**C. The sum is blind only if all births of one foursome share one memory** (known for a slow wave: `../foursomes/page.md`).

## 2. A closed set
Leave P5 out of (3). *In words, and it could be wrong:* **what five swirls share never acts back on four.** (1) to (3) are then closed, hold no number, and both accounts come from averages at one time.
*Not new as a set:* on nets it is O4 (`../foursomes/`) and the ladder cut after rung four (`../rungs/`). Sorting it into accounts, waves with a ride, and starts were not tried there.

| Choice | Forced by |
|---|---|
| Sorting into loss and handed over | names lines, not entries; the sum doesn't depend on it |
| One memory per foursome, its own four losses | weak exchange; the ride |
| Leaving out P5 | **nothing: open gap,** and the one that breaks |
| Averages at one time | a uniform ride drops out before anything is assumed |
| Which settled answer | followed up from weak exchange: **open gap** |

No number is left over in the set. *Memory kept:* linear motion whole, on two, three and four swirls. *Given up:* all forgetting of foursomes beyond linear motion.

## 3. Checks, in the brief's order

| Check | Result | Control |
|---|---|---|
| 1. Weak exchange, settled | **passes:** T at c³ and R at c⁴ equal the exact series to 5e-12 or better on six nets, lopsided non-symmetric L included. Trio with zero push of its own: .01662898, -.01998481, .05068142, as exact | source trio's losses: off by 9 to 52% |
| 2. Uniform ride | **passes:** 1.5e-15 at most; V²/energy 1 and 16, whole, 2 parts, 3 parts, finite tempo | loss account alone: moves by 41% |
| 3a. Fed swirl | **passes:** energy within 2.4e-5, T within 1.9e-5 | |
| 3b. Slaved swirl | **passes:** 1.4% at most at loss 25, .4% at 100 (draws' error .2 to .7%); at loss 5 up to 6% low | |
| 3c. Lasting pushers | **passes:** 1e-16 | |
| 4a. Equal energies; energy | **passes:** 1e-15 | |
| 4b. Possible averages, by the line | no counterexample in 48 single trios and 12 nets: "open" | |
| **4b, searched harder after that** | **fails:** 14 of 24 nets of six, same time within 1% at two steps | draws: least ratio .0005 to .19, never negative |

- *The harder search* (`c4x`, written after the line had passed): starting energies spread wider (ln spread 1.5, not 1), t to 12. 120 single trios with ln spread 2 gave none, so it takes several trios.
- *Carried on past zero* (`c4y`, to t = 6): the least energy reaches -.005 to -1.27 of the largest; 5 of the 14 run off.
- *Outside loss on every swirl* (`c4z`): .03 and .1 leave 14 of 24, .3 leaves 6.
- *Repair by the equations alone, the next rung* (P5 followed, sixes left out; its weak series is right one order further): 20 of 24 go negative, 16 run off. One step size only.
- I expected 4 to fail, and it did, though not where I had put the line.

**Slip.** For 3b my first solver, simple repetition, found no answer in all nine cases. T solved whole and Newton for R (`c3b2`) finds one; at loss 5 marching in time from two starts ends on it. Both logs are kept. The line didn't change.

## 4. Why, and what it says about two accounts
**What broke:** "what five swirls share never acts back on four". Fours then lose only by linear motion. At strong exchange they pile up, push their trios past the point where the exact flow would have forgotten, and an energy is drawn below zero.
**The same assumption stops the exchange as viscosity falls** (by hand; known for a near form, `../rings/inventor/card.md`). Settled, with K the push of fours times their births, T = (N3 + K/n4)^-1 S. Make all losses e times smaller at given R: T goes as e, if K can be inverted on S.

**So foursomes need a loss of their own.** The same bookkeeping, one rung up (an argument, not a theorem):
- *Loss only* (what goes out through fives): counts a slow ride as forgetting, by (4) for four legs.
- *Loss less what is handed over:* blind to the ride, but what is handed over belongs to *other* foursomes. As one number per foursome it needs either Q itself in the denominator, and then a fed foursome seems to remember, rival 7's fault; or a ruler between foursomes, rival 8's.
- *Both kept as they are:* that is the fives' own equation, and the question moves up again.
- *Fives last as long as fours,* or any other ratio: a number (`../disturbers/`). I don't fill it in.

**For the judge to try:** does this list leave something out? A loss that fades with the partner's size, as pressure mixing would give, is blind to a slow ride too. I know only versions with a free number.

**My disagreement with the brief.** Splitting gain from loss isn't the missing step. At the trio both are settled by the equations at weak exchange, and they work only joined. The open question is one rung higher and has the same shape.

## 5. Not done, not checked
Kill test and cost: not run, since check 4 failed. A slow finite ride by program. Whether *settled* states of the set are possible: every one found in check 3 was, and all of those had weak or moderate exchange or nearly equal energies. Real 3-D waves, a mean gradient in a flow, walls. The fives' runs at a second step. A second hand. Novelty: not searched; the set itself is old (O4, F1's plain equations, the ladder cut after four).

**Programs reused:** the coupling table of the nets (`trio-memory`, `where-miss`), the starts of `disturbers/programs/marchB.py`. **Files** (`.py.txt`, `.log.txt`): `acc` (the set), `exact` (moment series, draws), `nets`, `c1` to `c4` (checks; `c3.log` holds the first solver's run and `c3b2`'s), `c4x`, `c4y`, `c4z` (after the line). Strip `.txt` and run beside each other. Nothing was refused; no closed file, exam page or rival 9 page was opened.

---
## Lab book entry
### Gain kept apart from loss (Mildred, 28 December 2026)
**Question.** Can what a trio forgets and what other trios hand it be two separate accounts, both blind to a common ride, closed without a number?
**Reasoning.** dT = L T + 2ARR + A Q. Sort the fours by birth: leg a out and back is loss, the rest is handed over. For a uniform V the loss is -Th sum (k_a.V)² T and the handed part cancels it, so only the sum is blind, with one memory Th per foursome. Closed by leaving out averages of five.
**Outcome.** Weak exchange right to rounding, zero-push trio included; ride, split ride, fed, slaved and lastingly pushed swirls right. Averages aren't possible: 14 of 24 strong starts on six swirls give a negative energy, 20 of 24 with fives followed.
**Label.** HINT, one hand, unjudged.
**What broke.** "What five swirls share never acts back on four." Also "each account can be blind by itself".
**What it taught.** (1) Gain and loss are forced at weak exchange and can't be separated without losing the ride. (2) Everything open sits in how a foursome forgets, and there the same two accounts come back. (3) A check that passes on mild starts says little: widen the starts before believing it.
