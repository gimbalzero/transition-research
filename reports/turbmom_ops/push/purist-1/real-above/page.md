# Real above, average below: each swirl feels the bigger ones as motions, the smaller ones as an average (Vivienne, 1 January 2027)
Asked for by the owner through Ada. **Paper only, unjudged, one hand. Nothing run on a flow.** Labels: *exact*, *claimed*, *guess*.

## The answer in five lines
1. Written down literally, the idea is one equation with no number in it, it keeps energy exactly, and **it needs no gap between big and small**: size order is enough.
2. **It fails an exact demand.** A swirl that feels only the *average* of smaller ones is never kicked by them. Equal sharing of energy is lost, already at second order in time. Smallest flow: one trio. Number: the middle swirl falls from 1 to **.575**, where the truth stays at 1.
3. Put the kicks back and it is the pair closure below and real motion above. Then the border matters again, and **nothing I found forces it** for swirls of like size.
4. What can be had is weaker: move the border and see whether the answer moves. That measures the error; it doesn't remove it.
5. Near relatives are in print. I would not build on it as an equation. I would keep the border test as a gauge.

## 1. The equation
Order all waves by size, k_1 < k_2 < ... (no two alike, so every trio has a big, a middle and a small leg). For wave n:

    du_n/dt = L_n u_n + sum over trios [ both others bigger:  V u_p u_q as they are
                                         one or both smaller: V < u_p u_q >_n ]

`< >_n`: average over everything smaller than n, **with n and all bigger motions imposed**. The smaller ones obey the same equation, one step down. So it is a family tree: every state of the big swirls has many copies of the next size under it, each with many copies of the next. With one copy each it is the flow itself.

**Kept, exact:** linear motion with the full mean flow; all action of big on small, to any strength, with turning, stretching and carrying; the energy balance (each trio's three legs add to zero under the nested averages); possible averages, since everything is an average over real motions.
**Dropped:** the part of the small swirls' push that differs from copy to copy, that is the kicks; and the answer of a bigger swirl to one copy.

### "Given the bigger ones" has three meanings
| Given | What follows |
|---|---|
| their whole *true* history | the small ones are then fixed, no spread, nothing to average (T0760) |
| their *present* state | exact, but it needs the chances of all small swirls for every state of the big ones: nothing is closed |
| imposed on them (**used here**) | closed and clean; kicks are lost |

*Claimed:* this is the choice the idea really makes. The equations don't force it.

## 2. The smallest flow where it fails
One trio, a (big), b (middle), c (small): a' = A b c, b' = B c a, c' = C a b, A + B + C = 0. Gaussian start, all energies 1.
- **Truth, exact:** the start is the state of equal sharing, so the energies stay 1, 1, 1 for ever.
- **Real above, average below:** a' = A`<b<c>>`, b' = B a`<c>`, c' = C a b. What c had at the start averages out; only what a and b made in it counts.

*Short times, exact:* energies 1 + AC t^2, **1 + BC t^2**, 1 + C^2 t^2. They add to 3, as they should, but each should be 1. Missing for b: + B^2 t^2, the kicks of c, and + AB t^2, a's answer to them. So **the form isn't even exact at second order in time, which the pair closure is.** The smallest swirl always gains.

*Long times,* (A, B, C) = (1, -2, 1), solved by hand: b = b0 cos(phi), phi' = sqrt(2) a, a^2 = a0^2 + sin^2(phi)/2: a pendulum that always goes over the top. So

| Energy, late average | a | b | c |
|---|---|---|---|
| truth | 1 | 1 | 1 |
| **real above, average below** | **1.212** | **.575** | **1.212** |

([number.py.txt](number.py.txt), [number.txt](number.txt); stepping the same equations gives .5752 +- .002.)

*Many trios, finite number M of copies under each state, exact but for the usual assumption that all states are visited:* the tree keeps H = E_1 + E_2/M + E_3/M^2 + ... over all its copies and squeezes no volume, so at rest without viscosity **each size has M times the energy of the size above it.** The truth is equal shares. For a true average, M without end, the big swirls end with nothing. The fewer kicks, the less the big swirls live.

*Against the record.* T1000 (one swirl held, rest averaged) was right for two swirls of the trio and wrong for the third at second order; this page has the same kind of fault, but I haven't shown that it is the same one. It also bears on T0834: real streaks over an otherwise scrambled flow left four fifths of the stress gap. That can't be explained from here, since those copies keep their kicks.

## 3. Mending it, and what forces the border
**The kicks can't be added for free.** Let copy j push the big swirl with weight w_j instead of its plain share. Energy, copy by copy, then makes that copy feel the big swirl w_j times as strongly. For kicks of the true size w_j must grow as sqrt(M). So with many copies these three can't hold together: *the big one is felt as it is; kicks of the true size; energy exact in every copy.* (*Exact for weights of this kind; other constructions not excluded.*) One must give. Giving up the third leaves energy right on average only: kicks upward, paid for by a friction on the small ones, both from two-time averages. **That is the pair closure for the part below, under real motion above.** Second order in time is then exact again.

**But then the border does work, and is it forced?**
| Candidate | Verdict |
|---|---|
| size order, no gap | writes down without a choice, but two swirls of nearly the same size get opposite roles, and swap them when one grows by a hair. In shear every slanted wave changes size all the time. Not physics |
| big ones are slow, so small ones settle under them | true only for a wide gap. Like-sized partners do about half of a size's payment (T0614's figure, not rechecked): there is no gap where it matters |
| many small ones, so their sum has no spread | twice as small is only eight times as many per volume; the spread falls as one over the root of the number, so it isn't small near the border |
| take the small ones out in thin slices, one after the other | no border: it moves through all sizes. Each slice is linear under what is left, so it can be done exactly. But each slice leaves new terms: memory, kicks that depend on the big motion, products of three. They must be cut somewhere, and **the cut is the choice** |
| the answer must not depend on the border | the only demand with teeth. The full flow meets it. With pairs below it is met at second order and, I expect (*guess*), broken at fourth |

**Plainly: I can't force the border.** As a limit of calculation (moved down until nothing changes) it is honest, but then the answer is the flow itself: a simulation, not an equation (T0945 came to the same).

## 4. What it might still be good for
**A gauge that needs no truth:** solve with the border at two places; the difference is the closure's own error at that size, without a reference run. For 2.2 or pairs in a flow too fast to compute exactly, that is worth having. Not tried. Cost: a simulation of everything above the border for each place.
**And a lead on the present work:** small swirls' kicks are what keeps big ones alive in this little flow. The held streak now running asks whether the roll lives on an answer or on kicks; here the kicks can't be left out.

## 5. Can it fail, free choices, not checked
**Next number, if somebody wants to run it:** the trio with M copies under each level, M = 1, 4, 16, 64: middle energy from 1 towards .575. A miss at large M kills section 2's table. I don't ask for it: the stepping did the limit.
**Choices, and what forces them:** averages over imposed bigger motions: nothing (table in section 1). Order by |k|: nothing; energy or lifetime would do as well. (1, -2, 1), real numbers in place of complex ones, equal start: nothing, chosen to be solved by hand; the short-time result holds for any A, B, C. The middle one as the giver: nothing; other orders move the .575.
**Published** (two searches, extracts only, no paper read for this page): McComb's iterative averaging takes small scales out band by band with an average given the large ones, and its author and Eyink call that average an approximation (arXiv physics/9806028, cond-mat/0012227); the generalised quasilinear approximation (Marston, Chini and Tobias 2016, arXiv 1601.06720) keeps large scales whole and drops trios of small ones, the border being a parameter; Farrell and Ioannou keep the streamwise mean whole. I saw no tree of copies through all sizes and didn't look far. **Not to be called new.**
**Searched in the ledger:** size after size, bigger, conditional, renormal, cutoff, sub-grid, large-eddy, shell by shell, big swirls, sweep: T0270, T0271, T0335, T0614, T0760, T0834, T0922, T0945, T1000.

## Lab book entry
**Real above, average below (Vivienne, 1 January 2027).** **Question.** Can each swirl feel the bigger ones as real motions and the smaller ones only as an average, size after size, in one equation? **Reasoning.** Order waves by size; average over everything smaller with the bigger imposed; this is a tree of copies, du_n/dt = L u_n + V u_p u_q (both bigger) + V`<u_p u_q>`_n (else). In one trio at equal sharing the middle energy goes as 1 + BC t^2 where the truth is 1. **Outcome.** Unjudged. The literal form keeps energy and possible averages but loses equal sharing at second order in time: .575 for 1 at late times; with M copies each size gets M times the energy of the one above. **What broke.** "Smaller ones act as an average": they also kick. **What it taught.** Putting the kicks back gives the pair closure below a border, and nothing found forces the border for swirls of like size.
