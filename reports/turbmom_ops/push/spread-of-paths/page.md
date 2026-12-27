# Wander between walls: what is real, what is the label, and how to keep it bounded (Hedwiga, 27 December 2026)
**JUDGED (Walpurga, `judge/push_spread_of_paths_derivation.md`, 27 December 2026): SOUND WITH LIMITS as a hint; neither way 1 nor way 2 is ready to freeze or build.** These words replace the text below where they differ:
- Line 1: "D and the carried part of S together hold the difference of wander **along the stream** between two heights that pressure links, and any wander **across** it where U' varies or a wall is near."
- Line 2: "In the average of the link it stands in an exponent; the average answer also holds the rest of S, which grows faster. None of the four labels tried removes it without counting carrying."
- Line 3, add: "At strong wander way 1 ends because M switches S and Z off; it is then L - h."
- Line 4, first sentence: "Un-nudged at weak wander the bounded ways beat 'nothing added', and the judged rate from age 4; nudged, no form is shown better than 'nothing added' from age 4 (weak) or 3 (strong)."
- dW/dt: "(v.grad)u with the pressure of (u.grad)v + (v.grad)u".
- For "So at fixed places the memory ends by itself": ".509 holds for K uniform up to the wall. K vanishes at a wall, and motion next to it is ended by viscosity only."
- "On paths wander alone never ends **ink's** memory; a swirl's can also end by the linear motion and the rest of S."
- Constants: "0 fitted; chosen: what is blurred (h isn't), where M stands, the order of pairing."
- "Slow carrying costs nothing", ways 1 and 2: "alone, yes; but it switches off S and Z of all other partners, so carrying isn't free."
- Box row, 1 and 2: "S t³ is kept only while k x carrying speed x age is below 1."
- The particle table's viscosity (.01, inferred by the judge) and its run commands weren't recorded.

**HINT: one hand, unjudged, candidates and no evidence.** Read at a3d9575a. Made-up flows, screen-grade. Signs as in `push/candidate/page.md`: g the average answer, u partners, eta / eta' the path shift by partners / by the nudge, v1 the bent swirl, D, S, Z, h its (6) and (7), Λ shear + pressure + viscosity.

**In five lines**
1. D alone is mostly label. D and the carried part of S together are real, and hold only the **difference** of wander between two heights that pressure links.
2. That difference also grows as age⁴ in a series. In truth it stands in an exponent: it can weaken the pressure link, never strengthen it. No label removes it without counting carrying as forgetting.
3. **Bounding D alone doesn't end the memory. S and Z grow as fast**, so all must be treated alike. In my program this ends it for waves that vary along the stream.
4. Against real particles the two bounded ways beat the judged rate and "nothing added" at weak wander in the un-nudged reading; in the nudged one only the judged rate, and "nothing added" not at ages 4 and 5. At strong wander they stay finite but aren't accurate: from about age 4 an answer of zero is as good or better, and way 2 isn't converged there.
5. Not settled: waves with k_x = 0, and the exact nudged reading itself, which stops falling at strong wander when partners are given.

## 1. What is real and what is label
**Ink.** Ink keeps its value on a particle. So its path reading equals the linear answer in every draw, for any wander. Wander on paths does nothing by itself; D is cancelled by the carried pieces inside the bent swirl.

**A swirl.** Let Φ f(x) = f(x + eta) and W = Φ v, one draw. Φ keeps volume, so it changes no energy. Exactly,

    dW/dt = Φ Λ Φ^-1 W  -  Φ [ (v.grad)u with its pressure ]            (transport by U sits in the label)

Wander enters the first term only as a change of place of Λ. With X = eta.grad and v1 = -X g + w1 the second order is

    <Φ Λ Φ^-1> - Λ = (1/2)<[X,[X,Λ]]> + [c.grad, Λ]  =  B[D] + the -X g part of B[S],     c = d - (1/2)<(eta.grad)eta>

For wander along the stream the whole of it is, with Λ(y,y') the link between two heights,

    Λ(y,y')  ->  Λ(y,y') exp{ -(1/2) k_x² <(eta_x(y) - eta_x(y'))²> }        (viscosity gains -nu k_x² <(d eta_x/dy)²>)

- *Label:* wander common to both heights. It drops out: all of it in a uniform gradient with a uniform partner.
- *Real:* the difference, from U' varying with height and from small partners. Its variance too grows as age⁴, then age³, but in the exponent. It damps the link; cut at first order it "feeds".

**Shear dispersion (Taylor), at fixed places.** Partners that forget spread ink with K = <vv>T:

| | average of a wave at fixed places |
|---|---|
| uniform gradient, no walls | exp(-k_x² U'² K t³/3); lasting uniform partner exp(-k_x² U'² <vv> t⁴/8) |
| between walls, U' not zero | exp(-.509 (k_x² U'² K)^(1/3) t): computed, .5094 at three small K (`pair.py`) |
| at a maximum of U | rate (1/2)(k_x abs(U'') K)^(1/2), by hand |
| k_x = 0 | uneven part dies at K(pi/height)²; its mean over height stays, until viscosity at a no-slip wall |

So **at fixed places the memory ends by itself**, at just the blocker's age. But that is the swept memory: carrying counts as forgetting. **On paths wander alone never ends it.** There only the pressure met on the way (h) and viscosity do.

**Other labels** (by hand):

| Label | age⁴ gone? | Price |
|---|---|---|
| average drift of those at y now | no: takes off c, the mean; the spread stays | none |
| later label (Kraichnan's) | no: phase k_x[eta(y now) - eta(y' at birth)], differences again | another equation |
| present place, only the partners' own wander off, not what shear makes of it | from the label, yes | one uniform slow partner in a uniform gradient fades as exp(-k_x²U'²<vv>t⁴/8). Breaks slow carrying, and the box |
| fixed places | yes | carrying counts |

## 2. The ways
All take off the mean of the new height (judged way 1: N = eta'_y dV/dy) where the pushed leg is read, and give P N back for C = G R. M = exp{(1/2)<X²> + c.grad}, judged: it never enlarges.

**Way 1. Blur everything the wander touches, not D alone.** For Gaussian partners <e^X v1> = M <X v1>: whatever is read on a wandering particle carries the same blur. (Exact when the X commute.)

    dg/dt = L g - h g + B[(M-1) g] + B[M S] + B[M (Z - N)]

**Way 2. Pressure links two riders by the wander between them.**

    dg/dt = L g - h g + (A[Λ] - Λ) g + M { B[S] + B[D] + B[Z-N] - 𝒜Λ g }
    𝒜O = (1/2)<[X,[X,O]]> + [c.grad, O],     A = e^𝒜,     X with P on both sides

𝒜 takes wave k through k ± q, so all waves go together. A is an average over changes of place: A[Λ] can't feed more than Λ itself does in some wave, at any age and strength. e^𝒜 pairs the wander in one fixed order. Against drawn e^X, age 3, change of Λ (Λ = 1.86): 1.26 against 1.37 ± .03 at strong wander; second order gives 11.6.

**Way 3. The same for the whole second-order operator** (not programmed). K takes the birth to the rate of S, D and Z-N together:

    dg/dt = L g - h g + φ(𝒜) K,        φ(𝒜) = (e^𝒜 - 1)/𝒜 = average of e^(τ𝒜), τ from 0 to 1

Harmless common wander gives 𝒜K = 0, so φ = 1. This mends the weak point of ways 1 and 2 (below). Only the part 𝒜Λ of K is shown bounded.

**Way 4. What partners have forgotten can only carry** (PARKED). Split eta = eta_c + eta_f, eta_c what today's partners still tell of the path (C(t,r) R^-1 u(t), a Gaussian regression, no number). Expand in eta_c only; let eta_f act as an exact change of place, A_f. The expanded part stops growing once partners forget. *Missing:* what eta_f does to w1.

| | 1 blur all | 2 riders' link | 3 differences only | 4 forgotten part |
|---|---|---|---|---|
| Bounded, any age and strength | D: yes. S, Z: in the runs, not proven | link: **yes, proven**. Rest: no; turns up late at k_x = 0 | part 𝒜Λ yes; rest open | if partners fade |
| Judged rate at second order | yes (`order.log`) | yes (`order.log`) | by algebra | not shown |
| Kaneda (no U, no viscosity) | same: B = 0 | same | same | same |
| Box form with shear or viscosity | changes from 4th order | changes from 4th order | changes from 4th order | changes from 4th order |
| C = G R, G nudged | yes, with N given back | same | same | same |
| Slow carrying costs nothing by itself | yes | yes | yes | yes |
| ... and leaves other partners' work alone | **no** | link yes, rest **no** | yes | yes |
| Energy per trio; linear motion | any T; exact | same | same | same |
| New number | none | none | none (one order of pairing chosen) | none |
| Cost (counted, not timed), 24 ages | one exponent of a matrix per wave and age: about 1% of a round | about 80 sums a age: 2.3 h a round, **over our line** | as 2, or more | as 2 |

*Weakest point of 1 and of 2's rest:* M knows the whole wander, the harmless common part too. A strong slow partner then switches off what others do through S.
*Only D blurred* (B[(M-1)g], the older proposal) keeps the box form exactly, and fails to end: "D only" below.

**2-D, 3-D:** only grad, Λ, P and pairs of points; no distance, no label (R4, R10, R11). Way 2 needs <eta eta> between two points. **Constants:** 0 fitted, 0 chosen; 1/2 and e come from the Gaussian average, which is an assumption about partners.

## 3. Program
Two dimensions (x, y), slip walls, so the no-slip gap isn't tested. U with U'' not zero, U' 1 to 1.5; three partner waves, many Gaussian strengths, kicked every .25 in steady state; k_x = 1. In the closures v1 and eta' are driven by g where it stands and partners move linearly. My own (5) agrees with the reading built from its parts to 1e-5 to 5e-5, for the nudged and the un-nudged reading (`check.log`).

**Real particles** (`real.py`, 275 pairs of draws u, -u). Miss over the linear answer:

| | weak (.1): age 2 | 4 | 5 | 6 | strong (.3): age 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|---|---|
| *un-nudged (the pushed leg)*: sampling | .003 | .02 | .04 | .08 | .014 | .03 | .08 | .15 |
| answer zero | .96 | .96 | 1.00 | .95 | .74 | .57 | .34 | .24 |
| nothing added | .085 | .15 | .27 | .51 | .35 | .49 | .68 | 1.02 |
| loss h only | .039 | .26 | .55 | .73 | .17 | .25 | .27 | .46 |
| judged terms | .007 | .11 | .40 | 1.15 | .17 | .56 | 1.96 | 5e5 |
| D only | .007 | .10 | .31 | .88 | .19 | .66 | 2.4 | 8.9 |
| **way 1** | .007 | .076 | .19 | .30 | .14 | .20 | .31 | .55 |
| **way 2** (strong: not converged) | .008 | .081 | .19 | .23 | .14 | .19 | .21 | .43 |
| *nudged, new height's mean off*: sampling | .008 | .06 | .11 | .22 | .04 | .10 | .25 | .66 |
| nothing / judged | .09 / .02 | .12 / .15 | .30 / .41 | .77 / 1.14 | .38 / .29 | .50 / .86 | .93 / 2.2 | - |
| way 1 / way 2 | .02 / .02 | .13 / .13 | .33 / .34 | .59 / .61 | .29 / .29 | .71 / .68 | 1.19 / 1.11 | - |

At strong wander the nudged reading isn't bettered by any way from age 3 (nothing .50, zero .83). There the true nudged reading stops falling (.17, .16, .15 at ages 4 to 6, linear .16 to .05), as neighbouring paths part; from age 5 sampling drowns it. "The exact average is bounded" is safe for C; for G with given partners I can't confirm it.

**Late age** (`late.log`, viscosity .005, strength .2), size of the answer:

| age | k_x = 1: 4, 8, 12 | k_x = .5: 4, 8, 12 | k_x = 0: 4, 8, 12 |
|---|---|---|---|
| linear | .20 .032 .006 | .37 .14 .046 | .97 .94 .91 |
| judged | grows without end | .29 .5 to .9, grows | .80 .8, 1.4 to 6 |
| D only | .31 1.0 to 1.4, 17 to 42 | .29 .6 to 1.0, 8 to 26 | .80 .8 to 1.4, 6 to 25 |
| **way 1** | .22 .018 .0004 | .26 .069 .015 | .80 .63 .48 |
| **way 2** | .20 .026 .0009 | .25 .047 .008 | .80 .63 to .69, **up again to .72** |

Ranges: 14 against 20 modes. So way 1 ends; way 2 ends unless k_x = 0, where it turns up from .61-.62 at age 10-11 to .65-.72 at 12 on every net and step tried (`late_b0.log`).

**Resolution.** *Particles* (strength .3, same draws): 18 waves at step .05 against 12 at .025 differ by .004 at age 4 and .01 at age 5 (un-nudged), .007 and .02 (nudged); 20 modes for 14, other draws: within sampling. *Closures:* way 1, 14 against 20 modes: within .002 (k_x = 1), .001 (.5), .003 (0) in size; half the step, k_x = 1: the same digits. In the particle table (14 modes), 20 modes move way 1 by at most .01 (weak) and .02 (strong). **Way 2 isn't converged at strong wander:** 18 modes for 14 move it by .015, .06, .13, .15 of the linear answer at ages 2 to 5, 26 modes by .02, .11, .26, .26, always towards zero (its miss at 4 goes .21, .17, .21; at 5 .43, .30, .24). Wrinkled pieces meet far more viscosity, and that needs many modes; at weak wander 20 modes move it by .03 at age 4 and .10 at age 5 (miss .22). So the gap between ways 1 and 2 decides nothing. At k_x = 0, age 12, it isn't converged either; at k_x = 1 and .5 its late age was run on one net only. "D only" at strong and late age isn't converged. The judged rate's huge late values depend on the step (2.8 or 9e4 at age 7): only "grows without end" is meant.

## 4. What would kill each
- **1:** a strong uniform slow partner added to the others changes g though the exact answer doesn't. By hand it must to some degree; its size at walls decides. *Core* (everything on a wandering particle carries one blur): particles at strong wander keep S when D is gone.
- **2:** the k_x = 0 upturn stays with full answers inside. *Core* (only differences count): the exact reading of a pressure link that doesn't follow the pair's exponent. For wander along the stream I see no way.
- **3:** its rest K - 𝒜Λ still grows in the late run. **4:** partners between walls don't fade.
- **All:** if walls have k_x² <(difference)²> above 1 within a swirl's life, accuracy there isn't given by any of these; then second order in the partners is the wrong start, not the label.

## 5. Not checked, earlier work, papers
**Not checked:** a second hand; full answers inside v1, S, Z (a fading v1 no longer cancels D's label part: likely worse); the cap; no slip; three dimensions; streaks and rolls; ways 3, 4; the slow-partner test; strengths at real walls; costs by timing.
**Changes a judged reading?** The earlier page says "nearly all of it is D". In my flow S's rate is as large (6.9, D 3.2, Z 4.8 at age 3). Both can hold: different flows and different splits.
**Searched in our record:** resummation, cumulant, wander, spread of paths, G7, shear dispersion, enhanced dissipation, structure function, pair of paths, random coupling. Hits: M and its rate form (`push/reading-memory`, way 3), van Kampen's cumulant (`DERIV_LRA_T.md` A1), G7 as eddy diffusion there. No hit for the pair form. Ledger: "carried back" divides by a dying answer; no way here divides.
**Papers** (search summary only): decay of a wave in a shear with walls, [Coti Zelati & Gallay 2021](https://arxiv.org/abs/2108.11192). Taylor 1953 and Kraichnan from memory. Whether the pair form is in print for this use I don't know.
**Programs:** `base.py`, `close.py` (closures), `real.py` (particles), `ways.py`, `cmp.py`, `check.py`, `order.py`, `pair.py`, `res.py`, `conv.py`, `late.sh`, logs beside them. Ab = way 1, B = way 2, A = D only, u at the end = un-nudged. Two earlier trials used a wrong pairing in Z and a leftover treated unlike; found by the check, thrown away, all tables made again.

**Status (coordinator, 27 December 2026):** a hint, stored word for word; judge Walpurga rules on it. No way is chosen.
