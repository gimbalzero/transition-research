# A strain that changes in time: what reading along paths still misses (Vivienne, 1 January 2027)
**By hand (algebra by [rates.py.txt](rates.py.txt), output [rates.txt](rates.txt)), pushed before any draw. Unjudged.** Follows [ride or strain](../ride-or-strain/page.md) and Ada's [answer on 2.2](../ride-or-strain/paths_answer.md). Map boxes 8, 11, 28, 12.

## The claim, in words
**A large swirl goes on straining a small one the same way for a while; the path theory treats each push as new. So the small swirl's answer to a nudge lasts longer than that theory says, by an amount set by one number, K: how much strain it takes before the strain changes.**

## The smallest case
One small swirl at a moving fluid particle, dp/dt = -G^T p, da/dt = -G a + 2 p (p.G a)/p^2. G(t) Gaussian, isotropic, divergence-free, `<G(t)G(s)>` ~ exp(-|t-s|/tau). In units where the memory starts as 1 - c2 t^2/2 with c2 = 6, K = sqrt(6) tau. K large is the steady strain of the page before; K to 0 is a strain always new.

## By hand
1. **Exact to order tau^3** (time-ordered averages; each connected pairing gives tau^3/2): late fading rate of `<a.a0>` is 6 tau - 159 tau^3. Of the 159, the crossed pairing A B A B gives 65, A B B A 130, and the squares take off 36.
2. **2.2 in the same case** (dC/dt = -h C, h the integral of the strain's memory): 6 tau, nothing more. So

       fading rate / that of 2.2 = 1 - 4.417 K^2

3. **Growth,** `<a^2>`: rate 8 tau - 132 tau^3, that is 8 tau (1 - 2.75 K^2).
4. So a strain that is always new leaves **no** gap. The gap needs a strain that lasts.

## Ada's two hurdles
- *Growth.* It is a separate number (step 3), not mixed into step 2: `<a.a0>` is the average answer to a nudge, which is what h fades in 2.2.
- *The sign in the stirred box:* there the answer to a nudge had about the theory's length, and a swirl's own average was shorter. **Here too the two differ, in that direction:** divided by its size, `<a.a0>`/sqrt`<a^2>` fades at 10 tau - 225 tau^3, faster than the answer's 6 tau. Against 2.2's 6 tau it is shorter for small K and turns longer near K = .33, by these two terms alone, which are not to be trusted that far.
  **This is no explanation yet.** In a settled flow something takes the growth away again; I haven't put that in. And the answer itself is predicted *longer* than the theory's, which the box did not show beyond its 15%.

## Prediction
Measured: q = (1 - fading rate/(6 tau))/K^2 and r = (1 - growth rate/(8 tau))/K^2, late rates, taken to K = 0 from several small K.
| | predicted | if the crossed pairing were missing | 2.2 |
|---|---|---|---|
| **q** | **4.42** | 2.61 | 0 |
| **r** | **2.75** | | |

**Lines:** both within 10% agrees; either off by more than 20% beyond its error fails; between, undecided.
*Agrees:* the algebra holds, and the path theory's first miss under strain is known in size for this case. *Fails:* the algebra is wrong. **Either way nothing about a fluid is shown**; that needs K, and K must come from the equations. In a fluid I expect it to be of order 1, where this expansion is useless (HINT).

**Free choices:** the exponential memory of G (nothing; another shape changes the 4.42); the large swirl isn't acted on; lines.
