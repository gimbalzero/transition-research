JUDGE REPORT  mode=DERIVATION  item=`push/memory-that-ends/page.md`  commit=ac7ac1e2  (Rosvita, 27 December 2026)

# VERDICT: UNSOUND as worded in three conclusions; the core survives
**Stands:** the shear wave at fixed places, the steady-state lemma, the pressure identity, the two halves for round partners.
**Falls:** (a) "ends for any partners" and "exact at second order at all ages" exclude each other; (b) candidate 2b as printed; (c) candidate 3's reason why a swirl stops, and its bound as a useful one.

## Rulings
**1. Section 1 A: example SOUND at places, conclusion UNSOUND [decides].** Own program (`one.py`).
- Growth over nu k² at Re 1.3, sqrt 2, 1.5, 2 (k/q = .01): -.155, .000, .125, .999. Growth above sqrt 2 is right, and so is second order as k -> 0 at fixed Re.
- *The exclusion doesn't follow.* The rate -nu k²/(1 + Re²/2) is exact at second order at every fixed age and always fades. Only the bare second-order *rate* must grow. The page's (2') knows this; line 1 and the book entry don't.
- *It doesn't carry to paths, which our forms use.* There the exact answer is, in its leading part, J0(kUt) exp(growth t), and second order holds -(kUt)²/4, which wins (k/q = .05, Re 2):

| age x nu k² | .025 | .25 | 2.5 | 7.5 |
|---|---|---|---|---|
| exact, places | 1.02 | 1.27 | 11.5 | 1551 |
| exact, paths | .74 | -.32 | .32 | -47 |
| second-order rate, paths | .76 | 1e-11 | 0 | 0 |

  So on paths the exact answer isn't bounded either, but the second-order rate *ends* and isn't exact late. No clash is shown there. The full next form wasn't run on it.
- *Stand-in:* fair as a counterexample to "any partners", not for "given pair averages" in general. With a Gaussian strength some draws always exceed sqrt 2, so the average grows at any Re, and second order isn't exact late.
- *"Round partners don't do this":* right at second order (mine +.50 in 2-D, +.27 in 3-D, in U²/(nu q²)). In general doubtful: from memory, Gama, Vergassola & Frisch 1994 report isotropic negative viscosity.

**2. B and C: SOUND WITH LIMITS.** B replays: energy-keeping partners alone don't bound the average when L itself feeds (.16 to .34 in the toys). It is no fluid. C is counted right: 0 of 30 feed at S t = 1 and 2, 2 at 4. But that is five waves, three sizes, two viscosities, linear partners, second order: settings, not independent cases, and nothing after S t = 4. "Exact on paths without main flow" needs **"and without viscosity"**.

**3. Lemma: SOUND, textbook, narrower than its use [limits].** By hand d/da(G R G^H) = -G F G^H; the rate lam is right. It needs R > 0 given and steady, finitely many motions, F > 0 (or no direction strangers never reach), and **one rate for all ages, the same in both equations**.
- *Covers none of our forms:* their loss starts at zero at each nudge and grows with age, or is a memory integral. In uniform shear R must follow the drifting waves.
- *More than "a noisy steady state needs a stable operator"?* No: that, plus a rate and the remark that K needs no sign. Not circular as logic; as a cure it assumes the settled state that is in question.
- *"Two bills":* describes path forms rightly. That it is *why* memory didn't end is not shown: those runs used averages that solve no energy equation. The 2000 cases are built from the formula and test nothing; the log counts L-K feeding, not K.

**4. Candidate 1: identity SOUND, forms SOUND WITH LIMITS, S t³ missed.**
- *Identity:* Pi dW/dt = 0, so dW/dt = Pi' W = [Pi', Pi] W; skew over labels since volume is kept; walls without viscosity included. W is the **total** velocity, or a vector merely carried. **Not the nudged answer:** in my run (2-D, no viscosity) |w|² keeps to 1e-11 for a carried vector and reaches 1.63 for a nudge.
- *Halves:* h/2 each without main flow and viscosity, by hand. The first has all the turning, for round partners (replayed).
- *Miss understated:* "5 to 23%" is for round partners. The page's own `rest.log` has 7 to 26% for lopsided ones, 11 to 62% one power later.
- *|G| <= 1 in 1b:* right without main flow. *Carrying:* harmless, since the coupling vanishes; the judged clash concerned copies that carry each other. Shown for given partners only.
- *Hidden choices:* two crowds, and the main flow moved for crowd 1 only, chosen to get C = 1, without physics. 1b as printed lacks this step: "bounded" and "right in turning" belong to two forms.
- *Stands on:* "Partners turn a swirl through pressure; a second, unrelated crowd stands for the swirl's push on them."

**5. Candidate 2.**
- *2a: SOUND WITH LIMITS as algebra, no path form.* End proved under the lemma's conditions. Viscosity and stretching do cancel from the feeding part; what stays in the turning part hangs on the open choice. It has a rate at age zero, where the exact slope is L alone.
- *2b: UNSOUND as printed [decides].*
  - *Exact at places* only if B is what the past doesn't explain. With counted births it is an assumption; on paths R by place isn't energy by label and C isn't G R, so everything is assumed.
  - *"Net births" hides choices:* whose gain against whose loss, per partner, trio or pair, arriving at once or with a memory. Slow partners at q/k = .2, .1, .05, .025: counted singly .73, .37, .18, .09; with q and -q added first .19, .052, .013, .0033. **The page's q/k comes from the choice.**
  - *Settled, unsheared, by hand:* if births arrive as a rate, an unstirred wave has F' >= 2 nu k² R, more once any partner drains it. The ceiling falls as 1 - F'a/R, true path memory as 1 - 2 nu k² a - O(a²). **It bites from age zero**; in weakly stirred flow the cut is as large as h, so second order is lost.
  - *Before S t³:* from an independent round start both room and births begin as t² (`two.py`; above 1 bites at once):

| per trio / per neighbour | k = .5 | 1 | 2 | 4 | 8 |
|---|---|---|---|---|---|
| made-up spectrum | .49 / 2.24 | .56 / 1.29 | .60 / .86 | .68 / .81 | .90 / 1.11 |
| k² exp(-k²/2) | .09 / .40 | .29 / .19 | .66 / .58 | 2.1 / 2.3 | 8.7 / 4e4 |

- *Stands on:* "What strangers brought can't be memory", assumed on paths.

**6. Candidate 3: SOUND WITH LIMITS.**
- *Carries over:* second order, S t³, turning, carrying, from a Gaussian start, while the solution exists. **Not judged:** the many-copy equations ("expected, not proved") and walls.
- *Not Gaussian at s:* the answer stays exact at second order, trios enter later. The two-time average doesn't: what trios at s hand on is lost, with shear at the same low order as the viscous gap, and the exchange inherits it.
- *Bound [limits]:* G R_k G^H stays below the crowd's **total** energy, not e^(S t) R_k. One closed trio, no shear, R_k over partner's 1, .01, .001, .0001: largest answer 1.0, 2.5, 5.9, 14.7 (`three.py`).
- *Mechanism wrong as worded [decides]:* an infinitesimal nudge never makes a partner pay; only the swirl's own finite energy does. Weak swirls aren't stopped.
- *Stands on:* "Only pair averages pass from before a birth." R(t) comes from outside the run.

**7. Each as a hint; no fitted number in any**

| | ruling | hidden choices | could kill it | page's test would? |
|---|---|---|---|---|
| 1 | SOUND WITH LIMITS | crowds, moved main flow | S t³ with lopsided partners: already missed | no; no line, 1a only |
| 2a | SOUND WITH LIMITS | turning part | slope at age zero: already missed | no |
| 2b | **UNSOUND as printed** | count of births | settled round flow at small age | the round start, once the count is fixed |
| 3 | SOUND WITH LIMITS | restart law, quadratic part | restarted against running exact flow | the form's accuracy only; it starts Gaussian |

## Corrections in exact words
- Line 1: "At fixed places the exact answer to given lasting partners can grow, and for long waves the second-order rate follows it. So an end for any given partners is no fact of the fluid. Exactness at second order at each fixed age doesn't exclude an end; on paths the second-order rate ends in this example."
- Line 2: "In a given steady state with one rate for all ages, the same in energy and memory, and births in all directions, memory ends whatever the sign of the loss. Our forms aren't of this kind."
- 3.1: "The total velocity, or a vector only carried, keeps its size; the nudged answer doesn't." "Misses 5 to 23% for round partners, 7 to 26% for the lopsided set tried."
- 2b: "Exact at fixed places if B is what the past doesn't explain; with counted births an assumption."
- 3.3: "Bounded by the crowd's total energy, so weakly for weak swirls. A swirl with energy of its own makes partners pay; a nudge doesn't."

## May be said (widest)
"A held shear wave can feed a long weak swirl for ever in the exact equations, so no closure owes an end for any given partners. In a steady state where memory loses at the same single rate as energy and strangers bring something in every direction, memory ends (textbook). Without viscosity pressure only turns the total velocity of marked fluid; at second order, for round partners, the half of the loss that comes from this holds the whole turning part."

## May not be said
That an end and second-order exactness exclude each other; that the shear wave settles anything for second order on paths; that two bills are shown to be the cause; that the lemma covers our forms; that 1 meets S t³, or one form of it is both bounded and right in turning; that 2b is exact, idle without shear or free of choice; that 3 ends or usefully bounds small swirls; that 28 of 30 is a law; that any candidate was tested.

## Not checked
2b with births that have a memory; runs of 1a, 1b, 3a; the S t³ halves by an own program; costs; walls beyond the identity; print. `verify_logs.py` can't take .txt: `rides`, `rest`, `crowd2`, `nogo` replayed identical, `strong` logs only read (steps 48 and 96 within about 5%). No closed file opened, nothing refused, repository unchanged. Programs and logs beside this.
