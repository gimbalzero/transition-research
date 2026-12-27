# Reading the answer between walls (Ragnhild, 27 December 2026)
**Changed by a later ruling (Ermelind, `judge/push_pushed_leg_ruling.md`, 27 December 2026):**
- In place of "In (3) only the pushed leg may be un-nudged; the other two are C": "In (3) the choice of legs is a convention at the order kept. C = G R with the nudged answer holds for two-time averages; it doesn't settle a trio's legs."
- In place of "un-nudged answers in all three legs and in C is wrong": "un-nudged answers in C are wrong; in the three legs they are another closure."
- "Un-nudged for the pushed leg only is allowed at that order; it loses equal sharing unless the three memories agree."
- "The one test that separates way 1 from way 2": withdrawn, that average can't name the leg.
- In place of "It fits the pushed leg of a trio, not the two-time average": "it isn't the two-time average; in a trio it is one allowed choice."

**JUDGED (Adelgund, `judge/push_reading_memory_derivation.md`, 27 December 2026): SOUND WITH LIMITS as a hint; not ready to freeze or to program.** These words replace the text below where they differ:
- Section 1, add: "C = G R holds for the nudged answer only. On un-nudged paths C = G R + P Z R. In (3) only the pushed leg may be un-nudged; the other two are C."
- Way 2, first lines: "when v is gone in every draw, so is the reading".
- Way 2, (d): "Kaneda's answer is the nudged one, so way 2 isn't his theory. Losses at birth, round flow: 3/4 of his for slow partners, 5/4 for fast ones."
- Way 3: "M can't enlarge energy, at any age, with no number. The reading M[g + g2 + S] has no such bound, and with Q in place of P the bound is lost."
- Way 3's table: "At eps .5 the runs keep too few waves and one fixed strength; an answer of zero misses less (1.79)."
- Q: "a term (Q-P)<(u.grad)v1> stays, and for the judged reading and way 1 also (Q-P)<(v1.grad)u>."

**HINT: one hand, unjudged, candidates and no evidence.** Read at 2e1f1472. Made-up flows, screen-grade. Signs as in `push/candidate/page.md`: g the average answer, u the partners, eta / eta' the path shift by partners / by the nudge, v1 the bent swirl, B[.], S, Z, D its (7) and (8).

**In five lines**
1. The leftover does reach the exchange. It cancels only in the sum over a trio's three legs, as everything does. One case is exactly harmless: drift along the stream in waves that don't vary along the stream.
2. It comes from the *nudge's* own path shift. The three legs have three different nudges, so nudged paths can't be shared by a trio. **The paths as they are without the nudge can.** Reading on them, the leftover is gone by construction (way 2).
3. Comparing with the neighbours at the new height (way 1) also removes it, and leaves the judged box form untouched. Way 2 changes that form.
4. Both fade in the program, and carrying costs nothing. But when shear is strong, D still swamps both: 12 to 20 at ages 16 to 20, where the linear answer is .003 to .012. A bounded average over the wander (way 3) stops that; it isn't accurate there.
5. No slip has a cure for every reading: the no-slip field nearest in *velocity gradients* (Q) instead of nearest in velocity (P).

## 1. Where the leftover comes from and what it touches
When g has died the path still ends eta'_y higher, among particles with another mean drift V(y) = <(eta.grad)u>, so the reading keeps P(eta' .grad)V. In a box V is the same everywhere.

**In the exchange (3).** One faded leg is enough to end the time integral. The trouble is a trio with all three legs at their late value (`plateau.py`, unit nudges, energy given to one leg per unit time):

| Waves | drift along the stream only | with the wall-normal drift | sum of three legs |
|---|---|---|---|
| none varies along the stream | **exactly 0** | .21 | 1e-8 or less |
| all vary | 2.3 | 2.3 | 1e-8 |

- *Exactly 0:* three streaks u(y,z) e_x give (u.grad)u = 0. But V_y = half the growth rate of d<eta_y²>/dy isn't zero, and makes lasting rolls.
- So the total energy is safe and each wave's share isn't: it grows with the last age kept. **The problem doesn't dissolve.** It is also wider than the ruling's case: where all waves vary along the stream the mean flow's tilting doesn't end it either (2.7, 2.8, 2.1 at ages 2, 4, 8).

**What a trio shares.** Moving all three legs by one and the same volume-keeping shift leaves their product, summed over space, unchanged. The un-nudged paths are such a shift. (This is why (3) may be read on paths at all.)

## 2. The ways
| | 1: new neighbours | 2: un-nudged paths | 3: bounded wander | 4: the trio as one |
|---|---|---|---|---|
| (a) carrying free | yes | yes: loss falls as (q/k)² | reading: from 4th order it costs; rate: yes, by hand | yes |
| (b) fades | at 2nd order; with full answers **not sure** | leftover: yes, whatever is put in. D: only as fast as age^3-4 times g | reading: yes | yes if the trio does |
| (c) no slip, no divergence | with Q | with Q | with Q | yes, no paths |
| (d) judged box form | **yes, the same** | **no** (below) | as way 2 (or 1) | no |
| (e) no new number | yes | yes | yes | yes |
| Energy per trio | any T | any T | any T | any T |
| Linear motion | exact | exact | exact | exact |
| S t³ in the answer | kept (same in a box) | its own exact value, *not worked out* | as 2 | exact in the trio at 2nd order; not worked out |
| Ten rounds, J = 24 / 60, core hours (counted; candidate 11-15 / 56-78) | the same | about 8 / 33 | about the same as 2 | out of reach |

**Way 1. A nudged swirl is compared with the average particle of the height it has moved to.** With N = eta'_y dV/dy the reading loses P N. Exact rate at second order, E = <(eta.grad)Λu>:

    dg/dt = L g - h g + B[S] + B[Z] + B[D] - P[ g_y V' + eta'_y E' - i k_x U N ] + L P N          (the F term cancels)

*Weakest point:* the cancelling is between two terms, Z and N. With full answers in one and not alike in the other, a leftover returns.

**Way 2. Ask what the nudge changes in the velocity met by particles that weren't nudged.** The reading is <v(X)>, X the un-nudged path, v the change at a place. Every term carries v last, so when v is gone, so is the reading. eta', Z and F are no longer needed:

    dg/dt = L g - h g + B[S] + B[D] - P <(eta.grad)(g.grad)u> - P <(v1.grad)u>

In words: pressure met on the way, displaced pieces, and *the partners' gradients stretching the change itself*. *Weakest point:* (d). It is as exact as the judged form, but another reading, so another closure. In a box (`box.py`, random directions, age .5) the second-order answers differ by 0 to 28% of the judged one at S = 0, 4 to 29% at S = 2. Kaneda's constant would have to be solved again.

**Way 3. A wandering swirl is blurred; it can't be blurred by more than all of it.** D is the first term of an average over displaced positions, and that average never enlarges anything:

    M = exp{ (1/2)<(eta.grad)²> + c.grad },   c = d - (1/2)<(eta.grad)eta>,      reading: P M [g + g2 + S]

g2 is the second-order answer at fixed places. eta has no divergence and doesn't cross a wall, so the first part is minus a square, and c has no wall-normal part (seen: 1e-12): **M can't enlarge, at any age, with no number.** Equal to way 2 at second order. *As a rate:* put B[(M-1)g] for B[D]; not programmed. *Weakest point:* in the reading form a uniform sweep costs at fourth order: what is left is e^(-z/2)(1 + z/2), z = <(k.wander)²>, so .91 at z = 1 and .41 at z = 4. The rate form is free of that, but nothing shows that it fades.

**Way 4. The three swirls share their partners, so only what moves them apart counts.** The trio's memory Θ replaces G x G x G, at fixed places; A_i is the partners' action on leg i:

    dΘ/dt = (L_1 + L_2 + L_3) Θ + int dr < [A_1+A_2+A_3](t) Θ0(t,r) [A_1+A_2+A_3](r) > Θ(r,s)

For a uniform speed A_1 + A_2 + A_3 = -i(k_1+k_2+k_3).V = 0, to all orders. Three single readings keep the three squares and drop the cross terms; paths are the cheap way to get part of them back. *Weakest point:* three heights at once (64³ per trio, about 25,000 trios), and each trio is fed by its neighbours. A *single* leg can't have this: a frame moving with one marker makes the answer depend on the marker, and averaging over markers brings the sweeping back.

**No slip (for 1 to 3).** S, Z, D and N vanish on the walls; P of them doesn't. Let Q X be the no-slip field without divergence that minimises the summed |grad(X - w)|² (a Stokes problem, one small solve per wave). In a box Q = P. Then g has no slip, eta = 0 on walls also with full answers, and L Q X is defined. In the rates Q replaces P in S, Z, D, N and their changes, and a term (Q-P)<(u.grad)v1> stays; *that form of the rates wasn't checked.*

**Asked, and not a way:** a quantity unmoved by relabelling. The momentum carried as a label form (Weber) or vorticity along paths (Cauchy) is constant without viscosity. It fails (b) altogether: only viscosity makes it forget.

## 3. Programs
**The rates** of ways 1 and 2, as printed (with P), against differences of the reading: miss 9e-5 and 2e-5 at two steps, falling as the step squared (`rates.py`, on the judge's `paths.py`).

**Real particles** (`late3.py`, the judge's late case, a partner that lasts). Particles moved without the nudge, read by way 2. Miss over the linear answer:

| | eps .05, age 6 | eps .2, age 2 | eps .2, age 6 | eps .5, age 6 |
|---|---|---|---|---|
| nothing added | .077 | .117 | .80 | 2.02 |
| way 2 at face value | .008 | .017 | .79 | 7.68 |
| way 3 | .021 | .049 | .47 | 2.09 |

So way 2 is right at second order; way 3 is worse early, better late, and at eps .5 no better than leaving the partners out.

**Steadily kicked partners** (`walls.py`; the "paths" column repeats `steady.log`). A partner and its mirror image, 9 modes; size of the second-order part:

| Age | linear, k_x = 0 / 1 | judged | way 1 | way 2 |
|---|---|---|---|---|
| 2 | .26 / .19 | .29 / .32 | .28 / .30 | .25 / .27 |
| 4 | .074 / .037 | .37 / .28 | .23 / .20 | .19 / .18 |
| 8 | .0069 / .0012 | **.46 / .31** | **.045 / .033** | **.040 / .030** |

Half the step: the same digits. 12 modes: way 1 .043 / .034, way 2 .038 / .030; the judged leftover itself isn't converged (.52 / .35).

**The same at nu = 1/40** (`slow.log`, 9 modes, to age 20). Swirls grow first, and partners last longer.

| k_x = 1, age | linear | judged | way 1 | way 2 | way 2 / way 3 whole, eps = .2 |
|---|---|---|---|---|---|
| 10 | .094 | 47 | 36 | 37 | 1.4 / .025 |
| 20 | .003 | 12.8 | 12.2 | 11.9 | .48 / .0005 |

Nearly all of it is D. **Taking the leftover away doesn't cure the late age by itself.** For k_x = 0 all three readings peak near 100 at age 12 (linear answer .5).

**Carrying in a box** (`box.py`): second-order answer over (k a t)², S = 0:

| q/k | .0125 | .05 | .2 | 1 | 4 | 16 |
|---|---|---|---|---|---|---|
| fixed places | .37 | .36 | .32 | .18 | .12 | .13 |
| way 1 = judged | 5e-5 | 7e-4 | .010 | .16 | .27 | .22 |
| way 2 | 4e-5 | 6e-4 | .008 | .16 | .32 | .28 |

## 4. What would kill each
- **1:** with full answers in Z and N alike, the reading of trios still doesn't fade between walls. *Core:* a real nudged particle doesn't take on the mean of its new height.
- **2:** in round steady flow its solved constant is off, or its S t³ term disagrees with the exact one for the same reading. *Core:* the exchange can't be written with un-nudged paths beyond second order.
- **3:** at partner strengths met at walls it misses real particles by more than leaving partners out (eps .5 is already on the edge), or the rate form doesn't fade. *Core:* none I can see; the bound is exact for the true average.
- **4:** no cheap split of Θ into single legs exists. PARKED on cost.

## 5. Not checked
A second hand. Full answers or the cap inside any way. The rate form of 3 and the rates with Q. Way 2's S t³. Possible averages. The hours for way 2 (S taken as one sum per pair of ages, v1's term as one per age). Whether real wall flow has z above 1. One made-up mean flow, one partner wave. Two or three dimensions and several walls (R10, R11): grad, L and P only, no distance to a wall; way 1 then subtracts (eta'.grad)V. Not tried.
**Constants:** none new. **Closest negatives:** "carried back" blew up because it divides by a dying answer; no way divides. "Fixed places counts carrying": way 4 escapes by the cross terms. **Searched in our record:** labelling, later label, common carrying, trio frame, un-nudged, Weber, impulse, Lagrangian mean, volume preserving, test field. Hits: the later label is listed and never derived; Weber stands in `push/shear-exact`, form 4a; a random volume-keeping displacement in `first_principles/NOTES.md`. No hit for un-nudged paths or Q.
**Papers** (search summaries only): volume-keeping averages over paths are known, [Gilbert & Vanneste](https://arxiv.org/abs/1612.07111), with the exponential of a divergence-free shift in [Xie & Vanneste](https://arxiv.org/abs/1411.3748). Whether Kaneda's own answer follows nudged or un-nudged paths I didn't look up; it decides how new way 2 is.
**Programs:** `walls.py`, `slow.log` (same program, nu 1/40), `box.py`, `rates.py`, `late3.py`, `plateau.py`, logs beside them; `paths.py` is the judge's, `paths_un.py` the same with particles moved without the nudge. An early run had a wrong mirror image; it was thrown away and all tables made again.

**Status (coordinator, 27 December 2026):** a hint, stored word for word; a judge rules on it. No way is chosen.
