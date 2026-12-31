# JUDGE REPORT (Ermelind, 27 December 2026): `push/pushed-leg/plan.md` at 6023c331

**VERDICT**
- **DERIVATION, section 1: SOUND WITH LIMITS.** The cancelling is exact, and "the leg isn't an observable" is right. "By hand A is the nearest" isn't earned.
- **DERIVATION, section 2: J is well defined, but it isn't the exchange's memory.**
- **GATE: NOT TESTABLE for its question. NO GO; not worth keeping.** With a real kick and the energy transfer, the same exact motion gives other numbers and another winner.

**The most useful answer: this is a question of convention.** Nudged or un-nudged moves one piece between "product of three legs" and "rest". The exact average doesn't contain the piece. Neither page has shown the other's legs wrong.

Unit c = |e|²K/15, as in the plan. W is the loss: 1 - W t²/2.

## Rulings
**1. The t³ term.** With sigma_a the Gaussian source of trio a, and no viscosity or main flow, by hand:

    T'''_a = sigma_a''(R) + sum over trios b of M_ab sigma_b

- *b = a:* own forgetting of three legs **at places**, carrying included.
- *b shares one swirl with a, partner energy from the sea:* crossed pairings. The other two legs are bent by e and -e, so strength passes from trio to trio.
- *b shares one swirl with a, energy of a's own members:* trios that hang together.
- *sigma'':* energies changing by themselves.

At places this sorting is unique, as long as sea and trio members can be told apart. Reading on paths moves carrying, and with it the pull, from "crossed" into "legs". That split is **not** unique. The closure is exact at order t only; at t³ every choice of legs leaves a rest.

**2. The older legs [decides].** Integrating by parts over the Gaussian start, the trio's product is the derivative by all three nudges of u1 u2 u3 at one place. All three obey the same linear law. Read on paths, the old swirl's shift xi gives a pull (xi.grad)u on its own leg, and shifts the other two legs as well. Together that is div(xi u g2 g3), which sums to zero over space. My `pull.py`, slow partners, W in c:

| Trio | own pull (kept by a nudged leg) | same, a neighbour bent | pull on the other two | same, one bent | sum |
|---|---|---|---|---|---|
| equilateral | 6.000 | -.750 | -6.000 | .750 | 1e-11 |
| right-angled | 6.000 | 0 | -6.000 | 0 | 1e-12 |
| flat | 6.000 | 4.359 | -6.000 | -4.359 | 3e-12 |

(Summed over the three legs. The 6 is the whole of N - A.)

- **Gerlinde is right** that the pull cancels, and that C = G R for a two-time average doesn't make a trio's leg C.
- **Adelgund is right** that C = G R needs the nudged answer. Her sorting (one leg pushed, two pair averages) is allowed, but it leaves the pull on the other two legs in the rest. "Wrong" and "only the pushed leg may be" are too strong.
- U has one real defect. The exact later motion acts linearly on the *trio as it is* and doesn't ask which leg was pushed. U does.

**3. Consequences.**
- *Kaneda:* nudged legs in all three places are consistent at the order he keeps. Nothing here corrects 1.72.
- *"Exact at second order"* is about the answer, (3) to (8), and stands untouched. It was never true of the exchange at t³.
- *Energy per trio:* zero sum for N, U and A.
- *Equal sharing:* there the three kicks add to zero. One common memory keeps that (N, A). U gives each kick its own memory, so it breaks sharing in general (plan's log, 1:1:1.41: 21.63, 21.63, 21.55). "Isn't guaranteed" becomes "is lost, except where the three memories agree".
- *Exchange with C = G R:* may stay as it is, as a closure. A would need a second, un-nudged answer beside the nudged one, which C still needs.

**4. "The whole average can't tell N from U": right**, for the reason of point 1, not because of scatter. The average can score a whole closure for accuracy; it can't say which leg is to blame. "The leg isn't an observable": right for a leg inside a trio. Each single-swirl answer is itself observable.

**5. J [decides].** It is the exact decay of a marked trio, summed over **all** trios it is scattered into, each weighted by the start's averaged polarisation. The exchange weighs with gradients, and the kick fixes the polarisation. Same exact motion, slow partners (q/k = 1/160), my `w.py`:

| W in c | N | U | A | J | loss of the energy given to a leg, real kicks |
|---|---|---|---|---|---|
| equilateral | 24 | 22 | 18 | 18.37 | **44.0** |
| 1:1:1.41 | 24 | 22 | 18 | 18.00 | **28.0 to 34.0** |
| 3:4:5 | 24 | 22 | 18 | 18.00 | **20.0 to 58.9** |
| flat | 24 | 22 | 18 | 15.82 | **-16.6 to 17.9** |

- By J, A wins. By energy, N is nearest in the first two trios and no product fits; in 3:4:5 it depends on kick and leg. The spread is many times the 2c at issue. **So averaging polarisations and leaving out the gradient do decide the answer.**
- *Second road* (`march.py`: exact motion in a uniform gradient, marched in time) gives 43.9, 27.9 to 34.0, 20.0 to 58.8 and -16.6 to 17.9 at the smaller time, closing in as the time falls.
- *Fast partners (q/k = 160):* all legs vanish, while J keeps .375 / 0 / 0 / -2.18 and the energy reading -8.0 everywhere. That is strength scattered into tiny trios, not the first trio's memory.
- "In a right-angled trio the crossed part is zero" holds for J on paths only.

**6. The plan as a test.** Honest about its weak points: the lines came after the controls, and the slow row is "nearly known". Its word A was added because it was the expected outcome. It would confirm the arithmetic of J and could mislead about the exchange. **No reading, no word.** The controls stand: I met all eight with my own program (18.3741 / 17.9994 / 17.9996 / 15.8206; .3754 / .0006 / .0009 / -2.1780).

## Corrections in exact words
**Plan**
- Section 1, replace "So A isn't 'expected wrong' here; by hand it is the nearest" by: "N, U and A are three ways of sorting one exact term. Which is nearest depends on what is weighed: A for J with slow partners, N for the energy given to a leg in the equilateral and 1:1:1.41 trios."
- Table: "Crossed pairings, slow: -.4 to 3c for J; with real kicks and the energy transfer from about -26c to +35c in the four trios tried."
- Section 2, add: "J sums over all trios the marked one is scattered into, with averaged polarisation and no gradient. It isn't the memory in the exchange."
- Section 6, A: "J falls as three un-nudged legs would; nothing about how fast N forgets in the exchange."
- Sections 5 and 7: "Not run; withdrawn by ruling."

**Ruling on reading-memory** (and the lines copied to its page)
- Replace "In (3) only the pushed leg may be un-nudged; the other two are C" by: "In (3) the choice of legs is a convention at the order kept. C = G R with the nudged answer holds for two-time averages; it doesn't settle a trio's legs."
- Replace "un-nudged answers in all three legs and in C is wrong" by: "un-nudged answers in C are wrong; in the three legs they are another closure."
- "Un-nudged for the pushed leg only is right at that order": "is allowed at that order; it loses equal sharing unless the three memories agree."
- "The one test that separates way 1 from way 2": "withdrawn: that average can't name the leg."
- "It fits the pushed leg of a trio, not the two-time average": "it isn't the two-time average; in a trio it is one allowed choice."

## May be said (widest)
"At the first order where it matters, nudged and un-nudged legs differ by a piece that cancels exactly in the trio's product. Choosing between them is a closure choice, not a fact about the flow. C = G R needs the nudged answer. One common memory per trio keeps equal sharing; a memory that depends on which leg was pushed doesn't in general. For slow partners, three separate memories of any of these kinds miss the first loss of the energy transfer by 4c or more (N and U differ by 2c), in the equilateral and 1:1:1.41 trios."

## May not be said
That the pushed leg *is* un-nudged, or that all three are; that N forgets too fast by a third; that A is nearer the truth; that Kaneda's legs are wrong or 1.72 moves; that 44 or -8 is a correction factor; anything on later ages, walls or shear.

## Not checked
- **q/k = 1/4 and 4 weren't run.** After ruling the test not worth keeping I started my own program there, for the record. A safety control refused the command; I stopped that step. No ruling uses those values, and my table covers very slow and very fast partners only.
- The sorting in point 1 is by hand; hanging trios weren't computed. The -8.0 has one program only.
- 3/4 and 5/4 at other q/k; partners of like size; an un-nudged closure's constant, cap or possible averages; the 1981 paper. `legs.py` was read, not replayed.
- No closed file opened, repository unchanged. Programs and logs beside this report: `w.py`, `march.py`, `pull.py`, `ctrl.log`, `march.log`, `pull.log`.
