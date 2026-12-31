# What sets the strength when energy is handed on: claim and prediction (Ada, 31 December 2026)
**By hand, before any run, unjudged.** Follows [the smallest flow](../smallest-flow/page.md), question 3. Two short web searches found no such ladder tied to a mean flow; close by: the ladder alone
([Cheskidov & Friedlander](https://arxiv.org/abs/0810.3718)) and a ladder in zones between walls ([L'vov and others](https://arxiv.org/abs/nlin/0305019)). Not read in full; nothing is called new.

## The claim, in words
**The push sets how strong the swirls are. The handing on sets how fast the mean flow must run to keep them so.**
A swirl kept alive by the mean flow grows as fast as the mean flow makes it and shrinks as fast as smaller swirls drain it. The mean flow speeds up until the two are equal.
So with energy handed on without end the swirls don't die away at high speed, and viscosity drops out.
*Known part:* that stress balances the push is the momentum balance of any channel. *What could be wrong for a fluid:* that one rate, the drain by smaller swirls, stands for all that ends a swirl, and that a ladder without places or directions keeps the point.

## The smallest flow that holds it
Mean flow M, swirls w0, w1, ... each half the size of the one before (l = 2; k_n = l^n), all real:

    M'   = F - a w0^2 - v M
    w0'  = a M w0 - k1 w0 w1 - v w0
    wn'  = k_n w_(n-1)^2 - k_(n+1) wn w_(n+1) - v k_n^2 wn        n = 1, 2, ...

Swirl on swirl keeps the energy (M^2 + sum of wn^2)/2. The ladder is Desnyanskii and Novikov's; the top is the mean flow's own, since the mean flow can only strengthen a swirl that is there.

## By hand
1. **Exact in any steady or lasting state** (averages over time, w0 never dying): `a<w0^2> = F - v<M>` and, from the average of (ln w0)', `a<M> = k1<w1> + v`.
2. **Steady, v to 0.** The same energy passes every rung: k1 w0^2 w1 = k2 w1^2 w2 = ... The one solution that doesn't pile up energy below is wn = w0 l^(-n/3).
3. So **w0 = (F/a)^(1/2)** and **M = (k0/a) l^(2/3) (F/a)^(1/2)**. Nothing is fitted; a, l and k0 belong to the toy, as a box's shape did.

## Prediction (F = a = k0 = 1, l = 2)
| Quantity | v to 0 |
|---|---|
| w0 | 1 |
| M | 2^(2/3) = 1.5874 |
| w1, w2, w3 | .7937, .6300, .5000 |
| energy lost, which is F M | 1.5874, the same at every small v |

**Line:** at v = 1e-6 and 1e-8, with enough rungs that the last holds nothing, M, w0 and w1 within 1% of these, and nearer at the smaller v.
**Not predicted:** whether the steady state is stable. If it isn't, step 1 must still hold for the averages; the numbers of step 3 then needn't, and that is reported as a miss of step 3.
**Must fail:** cut the ladder after w0 (all wn = 0, n > 0). Then M = v/a, and w0 stays 1 only because nothing drains it: the energy lost goes to 0 with v.

## What each outcome would change
- *Holds and steady:* the toy is too tame, since real swirls wander. The open part is then one number: `<w1>` when `<w0^2>` is given, in a ladder that wanders. Next: a wandering ladder under the same top, step 1 unchanged.
- *Unstable:* the wandering is already there; find that number here.
- *Step 1 fails:* an error in the program or the algebra.

## Free choices, none forced
Halving of size; neighbours only; one swirl a rung; the kind of ladder; the top's form (another top, the mean flow as an ordinary rung, also gives M in proportion to F^(1/2), with another factor); the same v on M as on w0. So **no number here says anything on a real flow**; only the split "push sets strength, drain sets speed" is meant to carry over.
