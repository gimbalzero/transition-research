# JUDGE REPORT, mode DERIVATION: `push/inner-limit/page.md` at 4550e147 (Wiltrud, 27 December 2026)

# VERDICT: SOUND WITH LIMITS for form A1 and its proof. The run counts on random nets must be withdrawn; B2 is wrong as a general statement
**The proof holds, also for the cap as used until now, and the two failing nets are a program fault.** The price is larger than the page says. (a) An inner leg whose outer answer grows stays at the edge for ever. (b) The inner memory can come back after it was lost, and it breaks "sudden addition" in value where the limit acts.

## Rulings
**1. The proof: SOUND on finite nets, for continuous time [decides].** Derived first.
- *One leg:* each term of <nl_k u_k^H> ends on Ĝ_k^H or Ĉ_k^H at (t,s), its hermitian partner likewise. Complex averages, walls (blocks) and viscosity change nothing. L pays nothing out of v, pushes only add.
- *The square root:* near the edge the legs are only of size sqrt(r), so r' >= -c sqrt(r). That lets R *reach* zero in finite time, and "doesn't point outward" alone would give one possible solution, not all. **What closes it is the page's extension:** with X taken at the nearest possible R, v^H X v = 0 exactly for every l <= 0, so l' = 2 l v^H L v there, and no solution of the extended equation crosses. No Lipschitz bound is needed.
- *R(s) > 0:* loss legs don't need it. Gain legs do, and there the condition is milder than stated (by hand): if the strangers push nothing into v now (F_vv(t,t) = 0), the whole gain row v^H F(t,s) vanishes; if they push, r leaves zero as age². So a lasting empty direction needs F_vv = 0. At singular R(s) M still isn't settled, and the bare inner leg depends on a convention.
- *Discrete steps don't keep it.* A step dt dips to about c² dt²/4 below zero, with c up to 1/sqrt(smallest R(s)): stiff, but it goes away with the step.
- *The cap until now:* same proof, for births entered whole, not for the programs' border. Existence of a solution stays assumed.

**2. The two nets: NO HOLE [decides].** Own program (3x3 matrices, own exchange, own limit, double / long double / quadruple, even or adaptive steps). On a net both read alike it agrees with `guard.c` (answer 1e-12 at S t .02, 2e-5 at S t 1).

| Lowest over total, form A1 | steps | page's program | mine |
|---|---|---|---|
| start 5, to S t 4.4 | 88 / 176 / 352 / 704 | -.5 / -9e-4 / -.019 / - | -2e-5 / -3e-6 / -3e-7 / **-2e-8** |
| start 18, to S t 6 (adaptive to 5.6) | 120 / 240 / 480 / adaptive 570 | -.27 / -.73 / -2e-5 / - | -1.5e-3 / -4e-5 / -2e-5 / **-1e-8** |

  At 88 steps my three precisions agree. *Cause:* `guard.c` puts births with slightly negative R(s) into G R(s) G^T; at G = 1e7 a dip of 1e-6 becomes huge. Taking the positive part of R(s) in the page's program lowers -.019 to -3e-5; the rest is lost digits in M G. Start 5 beyond S t 4.4 (answer 1e13 and more) isn't resolved by me either: the lowest value still falls with the step there (-1.1e-3, -1.1e-4 in long double).

**3. New: the random nets aren't the nets described [decides for the table].** `guardnet.py` finds waves by rounding to 9 decimals; for random waves round(a) + round(b) often isn't round(a + b), and the trio is dropped silently. **Of "40 closed trios" 13 have their trio, 27 have no exchange at all. Of the 24 two-pair nets none has all four trios; 4 have none. `second.py` keeps one of four.** Sigrun's net and the round boxes aren't hit. With all trios, mine:

| Below -1e-4 / -1e-6 of the total | averages C only, 120 steps | A1, 60 / 120 / 240 steps | cap on answer, 120 |
|---|---|---|---|
| 40 trios, S 0 | 2 / 2 | 0 / 0 / 0 | 0 / 0 |
| 40 trios, S 2 | **21 / 27** | 2, 6 / 0, 3 / **0, 0** | 0 / 2 |
| 24 pairs, S 0 | 1 / 1 | 1, 1 / 0, 0 / - | - |
| 24 pairs, S 2 | **14 / 19** | 2, 5 / 1, 3 / **1, 2** | 0 / 2 |

  The two left (5 and 18 again): 18 reaches -5e-9 with adaptive steps to S t 6; 5 gives -1.3e-4, -3e-5, -9e-6 at halved steps to S t 4, and -2e-7 adaptive to S t 3.7. The page's conclusion survives; its numbers don't. The outer answer passes 10 in **4** of 24 pairs and 2 of 40 trios.

**4. The unbounded outer answer: a real defect, no better than the cap for the end of memory [decides].**
- *By hand, one number:* once G passes the edge, M G = sqrt(R(t)/R(s)), whatever G is. If G grows for ever, Ĉ = sqrt(R(t)R(s)) for ever: full memory. In a settled state the leg then never fades, and **the steady exchange integral exists only if the other two legs, or sigma, make it so.** With all three legs at the edge and sigma not zero there is no steady exchange.
- *Against the cap on the answer:* there the cut is remembered. With the same rate g(a), the cap gives G/max(1, largest G so far), A1 gives min(1, G). **So A1's inner leg is never shorter.** For g = b - c a the cap lets go at age b/c, A1 at 2b/c, and after that A1 stays larger by exp(b²/2c). For matrices, and with h reacting to longer memory, no order is shown.
- *Memory comes back:* M is taken afresh from R(t). If a swirl is emptied and then refilled by strangers, its inner memory of the first swirl returns. With the cap on the answer it stays lost.
- So "survivors stay at its edge" (`push_memory_end_audit.md`) carries over wherever the outer answer grows. "The averages don't feel that" is right for their sign only.

**5. Exactness: SOUND WITH LIMITS.** By hand: first slope, S t³ from a Gaussian start, viscosity, uniform carrying and trio energy are right (sums 1e-14 or less). M - 1 is of order coupling², inside terms of that order, so answer and exchange stay exact at second order at fixed age and fixed R > 0. On the net with all four trios the departures fall in proportion only once e <= .01 (answer .060, .019, .0066; exchange .33, .11, .039 at e = .01, .003, .001); at e = .1 and .03 they are .056 and .10, exchange .98 and .65.
- *Not uniform:* in a nearly empty direction r, M - 1 is (what the exchange took)/r. The gain's older part isn't proportional to r, so the limit can act at order one there however weak the coupling. A fast R by itself does no harm.
- *First difference in the exchange:* coupling⁴, at t³ from a Gaussian start. The exact exchange has terms there that the form lacks anyway, so no exact order is lost and none is gained; whether the limit moves it towards the truth isn't shown.
- *Given up:* C at second order. On paths Ĉ is cut where the exact one isn't. At places it loses only the *net* taking, where the exact C loses the gross. So Ĉ is neither curve.
- **Missing from the page's table: sudden addition.** Where the limit acts, adding independent swirls raises R(t), so M and the exchange jump at once. The exact exchange doesn't jump; with the cap on the answer only its slope changes.
- *Carrying among unequal waves:* the cost stays, in the exchange and in others' h.

**6. Averages C only isn't enough: SOUND**, and for the reason given. On the edge the loss legs vanish, so only the gain's free leg can take; it does because F(t,s) between different times has no sign. My counts make it a common failure (table in 3).

**7. The no-go B. B1: SOUND WITH LIMITS.** Loss of memory k²V²Theta. Hopping to k ± q at the same rate, but the net change is a spreading by q: q²V²Theta. Both hold the same Theta_j, so lam cancels. It is a *scaling* for q << k, spectra smooth over q, and k not across the partner's velocity. Pressure and stretching by the partner enter at q²V²Theta, so they change the factor, not the power. With neighbours of very different energy the exchange goes as k², and the ratio is about 1. Theta holds the dying memory itself, so say "the two can't both be right". *Print:* the dilemma is Kraichnan's (random coupling models, 1961 to 1964, from memory); a proof for coloured couplings I don't know of. Not searched.
- **B2: UNSOUND as a general statement [decides for B2].** kap > h isn't true for every partner. By hand, checked with my program (.606 against .607; .510 against .512): round partners give kap/h = 125, 2.9, 1.03, .65, .55 at q/k = .1, .6, 1, 1.7, 3. It holds where larger partners dominate.

**8. C, D, (e), as hints.**
- *C1: SOUND WITH LIMITS.* A sum of squares, energy per draw, misses stretching at first order in S: right. But the answer comes from outside, so it is no system behind both. *C2:* possible and energy-keeping by hand.
- *D: UNSOUND as printed.* For two points the average is Q - (k.Y)(k.Y')^H with Y' = <shift W'>, which is **minus** Y in a mirror-symmetric field. So the sign of the square is wrong unless Y' is meant (drawn: .293; with Y' .292; as printed .219).
- *(e): SOUND WITH LIMITS.* Both conditions are right and sufficient. "Round flow has both" needs memories that don't go below zero; the viscous term makes the smallest ones do so slightly (`push_next_form_derivation.md`, 4).

**9. Hidden choices.** M afresh from R(t) (memory can return); each birth alone, not three times together; energy as the measure; the convention at singular R; h, S, Z limited too (A1), which nothing asks for; the positive part of R, now part of the equation. *Sentence it stands on:* "What a trio still knows of a swirl can't exceed what the swirl has now; the answer to a nudge isn't bound by that." An assumption: exact at places, not on paths. *Kill for the proof:* a dip that stays as steps go to zero, with R(s) > 0. *Kill for the form:* a settled sheared state whose exchange still changes when the kept age is doubled.

## Earlier judged words that change
- `push_remembering_loss_derivation.md`, "It still is the only thing we have that kept averages possible on the starts tried" -> **"On finite nets, with births whole and R(s) > 0 but for single moments, the cap keeps averages possible by proof, on the answer or on the inner legs alone."**
- `push_paths_to_places_derivation.md`: "averages possible, none broken in our runs" (next form with cap) -> "kept by proof, same conditions"; under the cap, "No proof" -> "Proved later on finite nets".
- `push_no_border_derivation.md`: "That the equation keeps R from emptying isn't shown" **stands** (it can touch zero). In "may not be said", "that form 1c itself prevents negative averages" is lifted for finite nets under these conditions.

## Corrections in exact words
- Table, rows "40 closed trios" and "24 nets": "**Withdrawn: the program dropped most trios of random nets (27 of 40 nets had no exchange).** A judge's counts with all trios replace them." The same at `second.py`.
- Line 4 and below the table: "The two nets are a fault of the program: births with slightly negative averages, multiplied by a runaway answer, and lost digits. With both mended the dips go to zero with the step."
- "Price": add "An inner leg whose outer answer grows stays at the edge for ever; lost memory returns when a swirl is refilled; where the limit acts the exchange jumps when strangers are added."
- B2: add "where kap > h: larger partners; not for partners of like size or smaller."
- D1: "- (k.Y)(k.Y')^H, Y' = <shift W'>."

## May be said (widest)
"On finite nets, limiting only the legs inside a trio keeps averages possible by proof, for births whole and R(s) > 0 but for single moments; so does the cap as used. The answer then keeps its first slope and its second order. Neither ends memory."

## May not be said
That A1 is better than the cap overall, ends memory or has a settled state; that a time-stepping program keeps averages possible; that exactness is uniform in weak directions; that the page's counts on random nets are evidence; that A1 was tested on a flow.

## Not checked
Walls by program; settled states; start 5 beyond S t 4.4; the page's rows on Sigrun's and the round starts (not replayed); A2, A3 and C by program; prior art (memory only). Theory book read in part. For moments three small processes ran instead of two; one early check printed exchange components of a made-up net. Nothing refused, no closed file opened, repository unchanged. Programs here: `w.c`, `lost.py`, `run5.py`, `patchp.py`, `sec.py`, `b2.py`, `b2b.py`, `all.sh`.
