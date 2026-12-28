# A memory of whole trios that doesn't notice the ride (Walthild, 28 December 2026)
Read at 3cef2c01, with the two rulings of 1c1162d3. **JUDGED (Ermenhild, [report](../../judge/push_trio_memory_derivation.md), whose wordings bind): (1) to (4) sound with limits; F, B, J are hints, not ready to freeze. Unsound as worded: the proof for a fed flow, F "where L3 only damps", J's second order, the comparison with pairs (their own two-time average misses by 6 to 16%, not 15 to 22%).**
**Corrections (Hadeline, [audit](../../judge/push_where_miss_audit.md)):** the truth used for the ruling's net 12 at c = 1 was 4 to 4.5% too low: there B is about 3% under, pairs about 11% over, and the top of the pairs' range is about 15%. B's "second order" is in time after a start, not in the exchange of a settled state.
**Before the ruling: one hand, screen-grade, made-up nets.** No scored flow, no measured number, nothing fitted.

## In five lines
1. In an exact law the exchange comes from the two-time memory of whole trios. Single swirls' memories don't enter, so a uniform ride drops out before anything is assumed.
2. **If a trio memory is of positive type, R stays possible, by proof, at any age, with viscosity and shear.** No limiter. Energy is kept trio by trio for any memory.
3. So pair averages alone, harmless uniform carrying and the exact first slope *can* be had together. Given up: single swirls' memories as ingredients, and a random system behind the form.
4. **Not had together here:** "forgetting is a force's average with itself" (gives the proof) and "slow pushers feed a strongly damped swirl rightly" (needs a term without a sign).
5. One gap stays in every form: how long the four swirls that disturb a trio remember. I found nothing that forces it.

## 1. Exact
Finite net of no-slip motions; u swirls; du/dt = L u + n, L the exact linear motion on U, n swirl on swirl. t is a trio (k,p,q), k = p + q, X_t = u_k^* u_p u_q, T_t = <X_t>. V_k, V_p, V_q are its exact couplings; their energy sum is zero. Start as strangers: Gaussian with pair averages R. Robertson's projected law, pairs followed, gives

    T_t(t) = int_0^t ds sum_t' K_tt'(t,s) b_t'(s)                                        (1)
    b_t = V_k^H R_k^-1 + V_p^H R_p^-1 + V_q^H R_q^-1   (each on its own leg)             (2)
    K = R3 = R_k x R_p x R_q at t = s;   first slope L3 R3, L3 = L on each leg
    second slope, from swirl on swirl:  -Phi,   Phi = < Y [ Y - X (b.X) ]^H >            (3)

- W, the exchange in dR/dt = L R + R L^H + W + W^H, is the sum of V T over trios. S = R3 b is the usual gain less loss.
- Y: dX/dt by swirls on swirls, less its part along pairs. < >: Gaussian with the present R. b.X: summed over all trios.
- *Check* (`fresh.py`, three nets of six, exact quadrature): (1) to (3) give T's third derivative to all printed digits, ring signs included. Pairs with the usual loss miss the large entries by 40 to 55%.

**Proof for R.** For K of positive type

    d/dt (1/2) sum ln det R = Re sum tr L + Re sum b^H T,      int_0^t b^H T >= 0        (4)

ln det R can't fall faster than L takes it, and energy is bounded, so no eigenvalue reaches zero in finite time (finite nets only). *The exact flow obeys the same inequality:* a Gaussian is the most disordered state with given pairs, and swirl on swirl keeps true disorder. *Check* (`possible.py`, matrices with shear, four starts, to t = 4): possible for a Gaussian, a swinging and an endless memory. A memory cut at age 1, not of positive type, empties R in all four.

**Riding.** Uniform V gives X_t the factor i(k-p-q).V = 0. Under a slow large swirl *single* trios do forget, since waves k and k-l are different motions; only neighbouring trios together stay blind. Check (`slow.py`, 2-D, one long wave, speed V, weight smooth over trios), rate/V:

| large size over small | 4 | 8 | 16 | 32 |
|---|---|---|---|---|
| all trios together | 1.7 | 1.4 | 1.7 | 1.6 |
| three legs as strangers | 15 | 26 | 58 | 91 |

What is left is the large swirl's gradient, as it should be.

**No product of single memories, at any rung.** A frozen Gaussian ride multiplies C_k(a) by exp(-k²V²a²/2) but leaves a closed polygon's memory alone. A product of C's changes, since the sum of k² isn't zero. Going from trio to quad only moves the fault up a rung: there V hides forgetting instead of making it.

## 2. Forms
Steady: Theta = int K R3^-1 da, **T = Theta S**. Assumed in all: *a flow that began with strangers forgets that it did.* Closure of F, B, J: *the four swirls that disturb a trio stay together as long as the trio itself.* So the disturbance is remembered like K, and K feeds on itself.

**F, force with itself.** Drop X(b.X) in (3). M = <Y Y^H>, m = R3^-1/2 M R3^-1/2; in units of R3^1/2

    Theta = ( -L3 + m^1/2 Theta m^1/2 )^-1                                               (5)

Positive type where L3 only damps, so (4) holds. Where the mean flow feeds, L3 needs W R^-1 added on the legs; (4) holds again, but the start is then wrong at the third derivative.

**B, balanced start.** Keep (3) whole, f = R3^-1/2 Phi R3^-1/2:

    Theta = ( -L3 + f Theta )^-1                                                         (6)

T is exact through its third derivative. f has no sign: **R possible isn't proved.**

**J, the exchange itself followed.** J_k = n_k u_k^H replaces the trios; b becomes R^-1:

    W = Theta_J K0 R^-1,   K0 = <J J^H>,   Theta_J from (5) or (6) with J for X

Linear motion leaves J's space; that part joins Y. J equals F or B wherever trios can be read back from J, as on nets of six. Far fewer unknowns.

**S (PARKED).** The disturbance gets four separate memories C C C C. It notices the ride one rung up.

## 3. Do lasting pushers still feed a strongly damped swirl?
Damping d, many lasting pushers of strength F: exactly R = F/d².
- **F: a third of it, for every d** (by hand, `oneleg.py`). It doesn't starve like P, but it is wrong.
- **B: yes, exactly.** The dropped part cancels: 2F/R - 2F/R = 0.
- **J:** as the kernel it uses. **S:** not worked out.

Solved nets, damping 1, 5, 25 against the pushers' .1 (`damped.py`), energy over exact: B .99 to 1.04 in all nine; F .25 to .32 in four, and in five my solver found no answer. No forgetting at all gives .99 to 1.07 too: these nets test only this point.

*The fact given up in F:* a slaved swirl **is** its pushers' product. What disturbs the trio is then the trio itself, not a stranger.

## 4. Settled nets of six, energy handed over against exact draws

| memory left | F | B | pairs, whole memories | no forgetting |
|---|---|---|---|---|
| .4 to .65 (three nets) | -3, -6, -6% | -2, +2, +3% | +19 to +22% | +35 to +37% |
| .16 to .31 (three nets) | 0, +5, +5% | 0, +7, +6% | +15% (one net) | +21 to +49% |

Draws' error about .4 to 4%. **Weak evidence:** few trios, no ride, no main flow. The gap's size: with "as long as two trios that are strangers" F, trio by trio, moves by 3 to 6%.

## 5. The demands not yet covered

| | F | B | J |
|---|---|---|---|
| Energy | per trio | per trio | in total |
| R possible | proof (with feeding: changed L3) | **open** | as its kernel |
| Slow large ride | only if trios are kept together | same | with weights smooth over waves |
| End of memory | one damped trio: yes, at worst as a^-3/2 | not shown | not shown |

For all: uniform ride, first slope, and second order with L (in time after a start, not of the settled forms) are exact; motions and Y stay in no-slip fields; C isn't used, and any possible force put in the exact law gives a possible one.

**End.** With feeding, (5) and (6) can have a solution while the memory it stands for grows. Such a solution means nothing and must be refused.

## 6. Choices, and what forces them

| choice | forced by |
|---|---|
| pairs followed, Gaussian start | R and U are the unknowns; Gaussian assumes least. That the start is forgotten is an assumption |
| the trio's own memory, not three legs' | the ride |
| "as long as the trio" | **gap** |
| symmetric root in (5), f on the left in (6) | **gap** (positive type favours the first) |
| dropping X(b.X) in F | **gap:** only the wish for a proof |
| W R^-1 in L3 | **gap** |
| J instead of trios | cost only: **gap** |
| which solution | the one followed up from weak coupling: **gap** |

By rule 11 none is ready as a final equation.

## 7. With U, and cost at Re_tau 180
A round: Gaussian averages from R; Theta; W; then 0 = L R + R L^H + W + W^H and nu U' - <uv> = -y. (5) and (6) sum all ages by algebra; no age is stored.
- **F, B with all trios:** about 6e10 numbers for T, Theta its square. Out of reach.
- **J:** W = K0 z, z in a growing set of weights. K0 z is one pair sum; the small matrices are Gaussian averages (say 1e4 draws, 20 weights). **Guess 5 to 30 core hours, untimed;** growth with speed uncounted. The number of weights is a numerical limit, to be refined.

## 8. Cheapest tests, for somebody else
1. **B, an hour:** 10 to 28 swirls with real waves and shear, lines first. *Kills:* R negative, or stress no better than whole-memory pairs.
2. **F, minutes:** it already misses a slaved swirl; repeat with solved pushers.
3. **J, an hour:** same nets. *Kills:* the answer moves with the set of weights.

*The core dies* if a settled flow's trios depend mostly on what a start as strangers leaves out.

**PARKED:** the shared ride as a few followed numbers. The ride cancels anyway; its gradient stays and I have no law for it. **Next, I'd look for a sign in f.**

## 9. In print, and how this differs
- [Bowman & Krommes](https://www.math.ualberta.ca/~bowman/publications/rmc2.pdf), read in part, on Kraichnan's test-field model (1971): one ride-blind time per trio, from a helper field, with an adjustable constant; it can turn negative with linear waves, which they mend. *Here* the time comes from the trio's own disturbance, without a constant, and (4) allows any L.
- By abstract: [Bos & Bertoglio](https://arxiv.org/abs/1301.5519), trio time from velocity against displacement; [Pandya](https://arxiv.org/abs/1307.2324), single swirls' answers under riding rules; [Chekroun & McWilliams](https://arxiv.org/abs/2608.06606), a coupling that excludes riding, 2-D, calibrated. *Here* no displacement, no single answers, the true coupling.
- [Calzetta](https://arxiv.org/abs/2509.03523), abstract: an equation for the three-point average. Nearest to (1); I can't say how near.
- [Carnevale, Frisch & Salmon](https://www-pord.ucsd.edu/rsalmon/salmon.1981.pdf), read in part: disorder grows in closures without memory or viscosity. (4) adds both.
- [Thalabard & Turkington](https://arxiv.org/abs/1610.05085), search summary: Gaussian trial states, probably near J.

So a ride-blind trio time isn't new. Whether (3) with its unbalanced term, or (4) with memory, is new wasn't checked. Robertson 1966 from memory.
**Ours** (*entropy, ln det, H theorem, Robertson, Kawasaki, trio memory, geometric mean*): nearest `push/rings/inventor/card.md`, disorder with four-swirl states.

**Not checked:** walls, 3-D waves, feeding by U, many trios, J as a program, solved forms under a slow ride. My first solver failed at strong exchange and was replaced (`settle.py` keeps the weak runs). No closed file opened, repository untouched.
**Files:** `fresh`, `possible`, `slow`, `settle`, `settle3`, `damped`, `oneleg` (.py, .log; `damped_nets.log`, `damped_fed.log`).

---
## Lab book entry
### A memory of whole trios (Walthild, 28 December 2026)
**Question.** Can the exchange have a memory that ignores being carried, keeps energy and possible averages, and cuts nothing?
**Reasoning.** From a start as strangers T = int K b, b = V^H R^-1 on each leg, K the memory of whole trios. The ride cancels in X = u_k^* u_p u_q. Since d(½ ln det R)/dt = tr L + b.T, K of positive type keeps R possible. Its first forgetting is <Y [Y - X (b.X)]>, Y the push on a trio.
**Outcome.** The exact start is confirmed on nets. Closed with "the disturbers stay as long as the trio", the energy handed over is within 7% on six settled nets; whole-memory pairs miss by 15 to 22% on the four compared.
**Label.** HINT, one hand, unjudged.
**What broke.** "Pairs alone, harmless carrying, exact first slope: two of three" holds for frozen copies, not for averages with a trio memory. "Forgetting is a force's average with itself": a slaved swirl then gets a third.
**What it taught.** (1) Possible R needs a sign on the trio's memory, not a system behind it. (2) Slow riding cancels only among neighbouring trios. (3) The proof and the slaved swirl pull at one term, X(b.X).
