# Six checks for "a swirl carried by a larger one" (Tyra for the desk, 30 December 2026)
**Status: for a judge.** Written before either rival has a result; neither rival's page was opened. The demands are Ada's (`push/carried/brief.md`, commit b6565f8d). Numbers: `examples.py.txt`, `examples.log.txt`. **Nothing here says how a form might be mended.**
Words: k the small swirl, q the larger slower one, p and m like-sized partners. A trio's *exchange* T, its *memory* the time theta in T = theta × (what makes it). A *form* gives T or the memories.
**A result reads** as on the desk's sheets: fails, passes, passes but can't fail, can't be tried, doesn't apply, can't tell. A form says first whether it is for every state, stated starts or settled flow.

## What I change in the demands, and why
| | As put in the brief | What I found | As used here |
|---|---|---|---|
| 1 | q endlessly large: a ride, nothing changes, whatever the law of its speed | exact, if the averages are the same everywhere and the ride doesn't depend on the swirls. **Weak:** any form that follows the fluid, or averages a trio's legs together, can't fail | kept; two laws, one lopsided |
| 2 | q that nothing can change: may be counted as mean flow, k's motion in it kept in full | right in spirit, **not exact as put.** (a) What is exact: solve with q given, *then* average over q and its whole course in time. One mean flow with q's average strength is wrong. (b) Settled averages needn't exist: a straining q with an unbounded law makes some draws grow for ever | average last; finite time, or a q that only turns k and p into each other |
| 3 | Weak exchange, any losses, q unstirred as well: right at first order, all three legs | exact as a limit. **Weak:** it says nothing on carrying, since q's strength goes to zero with the rest | kept, with one unequal trio |
| 4 | Energy, trio by trio | exact, for averages over *all* states of q. **For averages at a given q it isn't:** energy also moves between states of q | kept, summed over q's states |
| 5 | The brake on q and the forgetting of k aren't the same integral | **not a demand** but a finding about known forms. Its exact content: one q can carry a trio without ending its memory *and* be braked | 5a and 5b, asked of the same form at once |
| 6 | Averages stay possible, the whole table | exact. **Nearly empty for exchange:** beside pair averages that are strictly possible any T is possible (rare strong events; judged earlier, `push/other-foundations/`). It bites on R as a whole, on empty swirls, and on fourth averages if a form gives them | kept, said so |

## The checks
### 1. Ride
Trio with waves 1, 1, -2 along the ride, each leg loses at rate 1. Exact memory **1/3** for every law and strength of the speed.
Ask for the memory (i) with a Gaussian speed, (ii) with speed 2 one time in three and -1 otherwise, both scaled to spread V = 1 and 3.
- *Must pass:* the three legs multiplied first, then averaged over the ride: 1/3, since the phases add to zero.
- *Must fail:* legs averaged apart: V = 1: 0.239 (i), 0.235 (ii); V = 3: 0.127, 0.142.
- *Must fail on (ii) only:* a form that removes the ride by its spread alone, as if Gaussian: right on (i), 4.5 on (ii) with ages kept to 10, and no limit as the age grows.
### 2. A swirl nothing can change
dk/dt = -k + c p + stirring that alone gives k energy 1; dp/dt = -p - c k. c is q: spread V, Gaussian, forgets at rate b (0: frozen). Ask for the energy of p.
| V | frozen q, exact | b = 0.1 | b = 1 | b = 10 |
|---|---|---|---|---|
| 0.5 | 0.0786 | 0.0770 | 0.0634 | 0.0199 |
| 1 | 0.1722 | 0.1706 | 0.1563 | 0.0696 |
| 2 | 0.2809 | 0.2800 | 0.2720 | 0.1872 |

By hand for frozen q: average of c²/(2(1+c²)).
- *Must pass:* solve for each course of c, then average (that is how the table was made).
- *Must fail:* one value c² = V² in place of the average: 0.1000, 0.2500, 0.4000 for frozen q. Plain pairs at places with whole memory: 0.0844, 0.1898, 0.3047 at b = 0.1.
- *A pass at b = 0 alone* is what "q slow" gives by itself. All of b = 0, 0.1, 1, 10 are asked, since the brief wants no border.
- *Don't use* a c with equal signs (dp/dt = -p + c k): with a Gaussian c some draws grow for ever, and no settled average exists.
### 3. Weak exchange, q unstirred
Couplings -1, 0.4, 0.6 times e for k, p, q; losses 5, 1, 0.5; k and p stirred to energy 1, q not. As e goes to 0, energy of q over e² is **0.36/(0.5 × 6.5) = 0.1108**.
- *Must pass:* memory one over the sum of all three losses.
- *Must fail:* q's own loss left out of the memory: 0.1200. q slaved to its pushers: 1.44.
- *Draws of the exact equations* (e = 0.2, 0.4, 0.8): 0.1100, 0.1068, 0.0966, on a line in e² to 0.111; two steps agree within 0.4%. (A first run of mine gave 0.095 at e = 0.4: noise put in at one end of the step.)
- All three legs: the same T must stand in the budgets of k, p and q, with -1, 0.4, 0.6.
### 4. Energy, trio by trio
Print the three gains 2 A T of a trio that holds q, for couplings -1, 0.4, 0.6. Their sum must vanish as an identity.
- *Must pass:* one T for the three. - *Must fail:* k's gain with k's memory and q's with another: with memories 1/6.5 and 1/6 the sum is off by 0.6 × (1/6 - 1/6.5) = 0.0077 of what makes T.
- *If the form holds averages at a given q:* sum over q's states first. A sum that doesn't vanish at one q is no fault.
### 5. One swirl, two effects
Asked of **one** form with the **same** q.
- **5a. Carrying.** q is a wave of any length d, speed V cos(d y + phase) along x, taken as carrying only (its strain on k left out). The trio's x-waves are 1, 1, -2, loss 1 a leg. The trio's product, averaged over place, has memory **1/3** at every V and every d: at each place the phases add to zero. *In waves:* this is the sum over the trio and all its neighbours, k + nd and so on. One trio alone does lose, to its neighbours, so don't ask it of one.
- **5b. Brake.** The same form must give q the energy change of check 3: 0.1108 e² there, not zero.
- *Must pass:* solve the exact equations with q kept in both roles.
- *Must fail 5a:* legs averaged apart over q's phase: 0.266 at V = 1, 0.150 at V = 3.
- *Must fail 5b:* a form that takes q out as a ride altogether: 5a right, q's gain zero.
- *Not asked:* how fast the harm of q's *strain* must fall with d/k. The record has (d/k)² for one form on smooth averages; I can't show that it is exact for every law of q.
### 6. Possible averages
- **6a.** The *matrix* of pair averages, off-diagonal ones too, has no negative eigenvalue at any time asked. *Must fail:* energies 1 and 1 with a tie of 1.1 (least eigenvalue -0.1), though both energies are positive.
- **6b. An empty swirl** can only gain: E = 0 at t = 0 gives dE/dt = 0 and d²E/dt² = 2 A² <u_k² u_p²> >= 0 without linear pushes. *Must fail:* a form with any loss of q in proportion to something other than q's own energy. Two empty swirls at once are asked too.
- **6c.** At a given q: the law of q is nowhere negative, and 6a holds for each q.
- **6d.** Fourth averages only if the form gives them: the table of averages up to four, as one matrix, has no negative eigenvalue. Else "can't be tried".
- *Not a check:* T against pair averages. Unit pairs and a third average of 5: put (200, 200, 200) in with chance 6e-7; the pairs move by 0.025, and by less for larger values.

## What the six together don't see
A form may pass all six and be wrong about the very question: q of *like size and speed*. Checks 1, 2 and 5 are limits (endless, unchangeable, carrying only), 3 is weak exchange, 4 and 6 are accounts. **The middle is seen by the exam alone** ([compare.md](compare.md)). *To print, no check:* the form's memory for q's wave over k's at 1, 1/2, 1/4, 1/8, 1/16, and any step or border in it.
