# Forms of "only news destroys memory", and predictions pushed before any number

2026-12-25, paper, unjudged. Follows [core.md](core.md). Results go to `card.md`; this page isn't changed afterwards except for marked corrections.

## Is it already there?
- **In our pages: no.** Searched `ideas/`, `judge/`, `prior_art.md`, `novelty.md` for predictability, mutual information, innovation, Lorenz, Leith. The pages fade a swirl by change of size, by pressure, or by energy handed down; none by unpredictability.
- **Published, partly.** The equation for how two copies of a flow part (below, item 2) is Leith & Kraichnan's of 1972, used there with a memory from elsewhere. Lorenz 1969 has the climb. One-time theories with a memory of their own and no constant exist
  (Bos & Bertoglio, arXiv 0712.2496: particle displacement; Kaneda; Kraichnan's Lagrangian theories). **Not found in two searches:** the parting of copies used as the memory that sets the exchange itself. Two searches prove little.
- **My core 1 met something known too:** in steady round turbulence "loss = push received over motion held" is close to Edwards' and Herring's self-consistent theories. What differs is that only the *unpredicted* part of the push counts.

## Notation
`C_k` covariance of swirl k. `W_k(a)` covariance of the best prediction made a time `a` ago; the same as the covariance between two copies that shared their past up to then. `L` exact linear motion (mean flow, rotation, viscosity, wall pressure).
`X_k[A,B]` push received by k from partners with covariances A, B; `D_k[C]` the drain, both with the exact coefficients; `th` the time a trio's joint correlation lasts.

## Form 1: the whole curve ("ignorance climbs")
1. `dC_k/dt = L C + h.c. + sum th ( X_k[C_p, C_q] + D_k[C] C_k + h.c. )`
2. `dW_k/da = L W + h.c. + sum th ( X_k[W_p, W_q] + D_k[C] W_k + h.c. )`, `W = C` at a = 0 but for an infinitely small seed at the smallest sizes.
3. `th = int_0^inf g_k g_p g_q da`, `g` = linear motion times `(tr W/tr C)^(1/2)` for round states.

**Why the square root:** the best prediction is `G u(0)`, so `W = G C G^H`; what a trio keeps is the amplitude G. That is a derivation inside the closure, so **1a (square root) is my form**. 1b (W/C itself) is computed and listed, and can't be promoted by its number.

## Form 2: one rate per swirl ("news over motion held")
Put `W_k = exp(-r_k a) C_k` in item 2, integrate over all a, use item 1 in a steady state. Drain, viscosity, mean-flow stretching and rotation cancel, and
> **`r_k tr C_k = sum th tr X_k[C_p, C_q] (1 - r_k/(r_p + r_q))  +  tr C_k (rate of change of ln r_k as the mean flow moves the wave)`**

*Forgetting rate times motion held = push received times the share of it that is news.* 2a: `th = 2/(r_k + r_p + r_q)`; 2b: `1/(r_k + r_p + r_q)`; viscosity adds `nu (k² + p² + q²)` to 1/th.
- A very large partner p has r_p -> 0 and r_q -> r_k: **news share zero.** Uniform carrying drops out though nothing was said about following the fluid.
- The share can't be negative while r grows no faster than k (then r_k <= r_p + r_q for any trio).
- The last term is "the journey": shear shortens memory only by moving the swirl to where forgetting is faster.

## Exact, assumed, chosen
| | Form 1 | Form 2 |
|---|---|---|
| Exact | L; the coefficients; energy trio by trio; `L` drops out of the information balance for a linear system with kicks | the same |
| Assumed (physics) | a trio's joint correlation lasts as long as its members can be predicted | the same |
| Assumed (closure) | nearly Gaussian pushes; exchange with present states; copies part by the same closure | the same |
| Choices | amplitude (1a) or energy (1b); one scalar g per wave | amplitude or energy; exponential fading; which average fixes r (here the time integral of the trace) |
| Count | 3 assumptions, 2 choices | 3 assumptions, 3 choices |
| Numbers put in | none. 0.5 in the square root and 2 in 2a follow from W = G C G^H | none |

**Demands**
- *Energy:* conserved, one `th` per trio. *Negative averages:* excluded in round states (`th` > 0); with shear or rotation inside `th` this has the eighth form's structure and **its danger; my core doesn't cure that.**
- *Uniform carrying:* nothing. *Turning:* acts in L and in `th`, never as forgetting; first order in round turbulence nothing.
- *Wall:* L holds no-slip and wall pressure, C and W are operators across the layer; no wall distance appears. *Viscosity alone:* X = 0 gives r = 0, W/C constant: fades, forgets nothing; exact.
- *A nuisance:* W = C for ever (no seed) also solves form 1. The other solution must be shown to be reached from any small seed.

## Predictions, fixed now
**P1. Endless range, round turbulence, no mean flow.** `C` as k^(-5/3); Ko is an output. Measured 1.5 to 1.7, known to me. A form outside 1.5 to 1.7 has missed. **My guess:** an observer who knows everything forgets late. I expect memory longer than in Kaneda's theory (his 1.19 in units of e^(-1/3) k^(-2/3), Ko 1.72), so **Ko too low, 0.8 to 1.2 for 1a and 2a**; 1b and 2b higher.
**P2. Form 1, how copies part:** error energy grows as `G e t`; G is an output, to be compared with published simulations *after* it is on file. I remember values of order 0.5 (not looked up). No mark.
**P3. The seed:** two seeds that differ by 100 times in energy give the same Ko within 2%. If not, form 1 has no answer without a chosen number and is parked.
**P4. Checks:** form 2 with fine and coarse grids within 1% in Ko; the largest partners' contribution converges as they are included; energy sum zero.
**P5. Weak uniform shear, form 2, endless range:** A and B of the small-size lopsidedness, compared with Kaneda's theory in the *same* endless range (-0.120, 0.009) only; the judge ruled that measured short ranges can't be compared. Must hold: carried momentum has the right sign. My guess: A between -0.1 and -0.3; since memory is longer, more momentum than Kaneda's. A wrong sign counts against the form.
**If P1 misses low,** the reading fixed now is: the memory a trio needs is shorter than what can be predicted; being predictable isn't the same as staying in step (doubt 4 of core.md). No factor will be put in to mend it.

---
**Correction, marked, after the numbers (2026-12-25).** "Uniform carrying drops out" holds for form 2 only for a truly uniform carrier. Exponential fading lets very large swirls be forgotten a little at once (as k^(2/3)), and that ignorance of the carrier counts as news.
Summed over ever larger swirls it grows without end, as the logarithm of their size. P4 fails for form 2, and P5 as written can't be computed. Text above unchanged.
