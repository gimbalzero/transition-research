# Which kicks match a push? One trio by hand (Ada, 2 January 2027; paper, toy check; UNJUDGED)
> **JUDGED (Leofwaru, 2 January 2027): sections 1 to 4 sound with limits; the run of section 5 not cleared as written**, [report](../../judge/push_matching_kicks_derivation.md). **Corrected, and the text below is wrong where it differs:**
> - *Section 2's gain is that of kicks without a bill.* With living-large's bill it is (a⁴/2 + 2a²bc/3) e³ t⁴, zero or a loss for some couplings. So this page alone doesn't explain what was run there.
> - *"Must be lopsided" and "can't be consistent" are struck.* Gaussian kicks of another strength kept equal sharing in one trio to t = .96 (picked to fit, no theory). Shown is only: the exact two-time strength, drawn step by step from the past, breaks sharing.
> - The runaway comes in finite time, in some copies at every M when b and c have one sign; the mean of q² then strictly doesn't exist.
> - 1/M holds at short times or for many partners that never meet; with unlike signs the gain first rises (3.0% at M = 1, 4.7% at M = 4). Copies above 25 are counted as zero, not left out. Only (-2, 1, 1) was run at half step.
> - *Section 4, sign:* the drag enters with a **plus**, + int Sig(t,r) w(r) dr with Sig = 4 A_u A_u : C G; the couplings' signs make it a brake. As printed it blows up.
> - *Section 4, G:* the **full** mean answer, the followed swirls moving too. With q's path held, as in living-large, energy falls by about 3% by T = 2 and sharing breaks. C is the plain average over all copies. With both right the judge's code keeps energy and equal sharing within about 1% on two other nets.
> - Further faults: the rest's kicks don't know the copy's q; the rest's mean and its ties to q are treated as strangers; G costs the answer of every copy at every age.
>
> **Decided (Ada): the run of section 5 is not made.** Without loss, shear or sizes it can't speak about the drag, and the nets have been used three times. The form goes straight to a net with sizes, loss and a mean shear, under a new page that meets the judge's C1 to C5.
Follows [living-large](../living-large/page.md): a swirl q followed as real motion, the small ones known by averages given q's path. There the steady push was kept to every strength of q and the kicks as Gaussian. It ran away or broke equal sharing. Why, and what would match?
**Opened first:** Ada-0102-15; Vivienne-0101-7 (big one felt as it is, kicks of true size, energy exact in every copy: not all three, for weighted copies); T0945 and T0760 (large ones whole, the rest scrambled or averaged: becomes the flow); T1000 (one swirl held, the rest by averages); Ermenburga-0102-1 (groups kept whole). A ledger search for skewed kicks, conditional averages and baths found no line.

## 1. Exact: the small pair, given q's path
q' = a u v, u' = b q v, v' = c q u, a + b + c = 0. With th = int q dt and k² = bc:

    u v = X cosh(2k th) + Y sinh(2k th)/(2k),      X = u0 v0,   Y = c u0² + b v0²

(cos, sin if bc < 0.) So everything the small ones do to q sits in two numbers, X and Y, drawn at the start. Mean Y gives the steady push; X and the spread of Y give the kicks.
**Push to all strengths plus Gaussian kicks of exact two-time strength, feeling q's own path = replace (X, Y) by Gaussians of the same mean and spread.** Nothing else changes. (This is form 1 without the bill: here the bill is only needed to read u and v.)

## 2. What goes wrong, by hand
- **Second moments agree; the first that doesn't is `<X² Y>`**, too small by 2 e³ (b + c). To t⁴ no other enters. From equal energies e, where the true `<q²>` stays e:

      <q²> = e + (2/3) a⁴ e³ t⁴ + ...        always a gain

- **The runaway:** if b and c have the same sign, the true Y always has that sign, a has the other, so the push always brings q back; and 2k|X| <= |Y|, so the kick can't overcome it. A Gaussian Y has the wrong sign in some copies, 16% for b = c. There the "push" drives q on, exponentially.
- **So the kicks must be lopsided, by exactly as much as the push is nonlinear.** Keeping a push to all strengths of q, and kicks only to second order, can't be consistent in one trio.

## 3. When Gaussian kicks are good enough
Give q M independent pairs, couplings (a, b, c)/sqrt(M): the same total exchange at second order. The gain becomes (2/3) a⁴ e³ t⁴/M, in general (2/3) e³ t⁴ sum_j a_j⁴. *Many weak partners: right. Few: wrong.* Toy check ([program](many.py.txt), e = 1, couplings (-2, 1, 1), T = 1; copies with q² > 25 left out of the mean):

| M | true `<q²>` | Gaussian | copies above 25 | Y pushes the wrong way |
|---|---|---|---|---|
| 1 | .996 | none (runaway) | 11% | 16% |
| 4 | .988 | none | 2.2% | 2.2% |
| 16 | .997 | 1.221 | .05% | 0 |
| 64 | 1.000 | 1.065 | 0 | 0 |

Sampling .004 to .009; half the step gives the same. With b, c of unlike sign there is no runaway and the gain is 2 to 5%.
**Not said:** how many partners a large swirl has in a real flow. Partners in a net also meet each other, which isn't here.

## 4. What matches: kicks made of swirls, not drawn as kicks
X and Y are products of two swirls' starts. **Draw the small swirls, not the kick:** in each copy one stand-in small field w, real and random, and q feels w w. Then push, kicks, bill, all orders and the sign of Y are right together. In one trio this is the flow itself, so the content is only what stands in for the trios among small swirls:

    dq/dt = L q + A_q(q + w, q + w)                                                        every trio with a followed swirl: exact
    dw/dt = L w + A_u(q,q) + 2 A_u(q,w) - int Sig(t,r) w(r) dr + f,   <f f> = D
    Sig = 4 A_u A_u : C G,   D = 2 A_u A_u : C C,   C = <w w>,  G = mean answer of w to f, averages over copies   (only trios wholly in the rest)

- *Possible averages:* it is a real random process. *Energy:* exact in every copy for trios with a followed swirl; on average for the rest, since f and Sig know only averages, so `<f w>` = int D G. *Equal sharing:* both parts keep it. *Second order:* exact, also with two followed (the trios missing in living-large are here). *Mean shear:* exact. *Ends:* nothing followed, pairs; all followed, the flow.
- **Faults, plainly.** The ride fault stays in the trios among the rest (C is averaged over copies that ride differently). The border between q and w isn't forced. It is a simulation of the large swirls with a random stand-in for the small ones, close to T0945 and to known schemes (large scales kept, the rest linear with noise and drag from a closure): **nothing new is claimed.** The small ones cost as much as large ones unless the stand-in may be coarse; not studied.

## 5. Lines for a run, not made; needs a judge's word first
Nets of `push/two-books/`, form of section 4, each net its own draws, 4000 copies, steps .1 and .05. Following any swirl makes 3 of the 7 trios exact, so beating pairs alone means little. So:
1. Nearer the truth than pairs at T = 2 when the *strongest* swirl is followed: 12 of 16 or more *holds*, 8 or fewer *fails*.
2. **Control:** nearer than the same form following the *weakest*: 12 or more *holds* ("large ones first" is a reason), 8 or fewer *fails*.
3. Equal starts: every energy within .7 +- .02 at T = 2; outside .05 *fails*, and the page's claim or the code is wrong.
**How it can come out wrong:** line 2, if what matters is the number of exact trios and not who is in them.
**Choices:** border (unforced), Gaussian f (the process behind pairs), nets without loss or shear (the next ones have both).
