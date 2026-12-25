# Evander's reply on 1W (2026-12-25; paper, unjudged). Checks: `reply_checks.py` / `.log`, 3 seconds, hand examples and made-up matrices

| Point | Is the examiner right? | Can it be mended inside the core? |
|---|---|---|
| 1. Largest size has no source | **Yes**, and there is no escape through the drag C | **No.** A source exists in the exact equations (small beats push large motion), but it is what my core said isn't needed. Its form follows; how long it lasts doesn't |
| 2. "One leaves one" | **Yes, and stronger than she says:** it hits the full form at every size, not only the example | **Not as written.** Two ways out, each a different equation |
| 3. Cost of sister averages | **Yes.** My count was wrong: single paths are not enough | **Half.** Exact for redraws at given clock and drag; I know no exact cheap way for the clock and the drag themselves |
| 4. A box | **Yes** | **No.** A common parent exists, but it no longer closes on single waves |

**In one line: 1W as written has no lasting turbulent state on a mean flow that is stable with its drag, and where it has an answer it isn't the average of any lasting set of swirls. I withdraw it as a candidate equation.** Whether the core is dead is for the examiner.

## 1. The largest size
**The finding stands.** At the largest living size the label is U and nothing is redrawn, so (L[U]+C)R + R(L+C)^H = 0. If all modes fade, R = 0.
- *Sizes without a largest one don't help.* Going up in size the label's variation goes to zero. For labels of bounded size, a stable L[U]+C stays stable under small enough variation (its energy measure still falls), so the first living size again needs neutrality. With bell-shaped labels rare large draws remain, which is worse.
- *C feeding the largest size doesn't help either.* C then only moves the neutral point. The demand is still "exactly neutral to small waves", of L[U]+C instead of L[U].

**A source by derivation.** My A3 kept the smaller swirls' *average* answer to a shear and dropped its scatter. That scatter is in the exact equations: two small waves p, q beat at the long wave x = p+q. For one trio at second order, coefficients b_x+b_p+b_q = 0, memory θ:

    gain of i = 2 b_i θ ( b_x E_p E_q + b_p E_x E_q + b_q E_x E_p ),   i = x, p, q

- The last two terms are what 1W has: work on the label, drag on the larger. The first is the kick: x gains 2 b_x² θ E_p E_q, and **p and q pay it, by name.** Each part alone sums to zero (checked, 1e-16). So it isn't noise without a payer.
- With it the largest size has R > 0 on a *stable* mean flow. The neutral mean is no longer asked for.
- The loop is then: small push large at random, the mean amplifies that, small live on its shear. Large strength goes as the square of the small ones', so near rest nothing lives. A living state would need finite strength.
- **What is missing: θ.** By (5) small swirls keep their strength through a redraw. At "one leaves one" the local strength of a whole patch of small swirls then neither grows nor fades, so its long beats would last for ever: θ infinite. A finite θ needs the patch to act back on itself, which 1W doesn't carry. I don't fill it in.
- The kick from below also leaves the *smallest* living size without a source. That needs beats of two larger waves as well. Then all trios are in, and the result is a pair closure sorted by label: dearer, and no longer "no source".

**Joining Konrad's pattern (weighed, not adopted).**
- *Adds:* a largest motion of finite strength on a stable mean, paid by the mean. At a random place in the plan it is a real, limited label. It carries phases, which 1W lacks.
- *Breaks or needs:* (i) my clock (6): a steady pattern hands on energy but its shape doesn't fade, so small swirls inside it would sit in a frozen shear. They must then be exactly neutral *at some place in the pattern*. The demand moves from the mean to the pattern; known stable means don't speak against that, but it is the same kind of condition.
  (ii) What would redraw the label is swirls sliding through the pattern, which A1 leaves out. (iii) A1 also drops the side-to-side shear of its streaks, the very thing that keeps such patterns alive. (iv) His choice rule (the fold) and its open points come along.
- So it supplies the top of the ladder, not finding 2, and it is his core, not mine.

## 2. "One leaves one"
**Her finding can be made general.** Let L(q) be the growth rate of the average of E^q. It is convex in q, for any linear motion through shears whose history doesn't depend on the swirl itself. Always L(0) = 0. Condition (7) says L(1) = 0. Therefore:
- the mean of d ln E/dt, the slope of L at 0, is below zero as soon as strengths wander at all: **every single swirl dies**;
- L(q) >= 0 beyond 1: the average of E² grows without end, up to the borderline.

| Growth of average E^q at q = | 0 | 0.5 | 1 | 1.5 | 2 |
|---|---|---|---|---|---|
| hand example at "one leaves one", loss 1 | 0 | -0.18 | 0 | +0.21 | +0.42 |

Its mean d ln E/dt is -2.0, as she found. With labels that don't commute (made-up 4x4 matrices, stable without variation): average energy neutral, mean d ln E/dt = -0.125 ± 0.001.
**The full form doesn't escape.** Its clock and drag depend on the *average* swirl under a label, never on the swirl itself. For given averages (3) is linear, so the argument holds at every size with a varying label. A2 (many alike swirls, bell-shaped step) then contradicts (7). I also claimed that "a definite strength comes out". It did only for a given set of draws; her 200 draws show that.

**Taking "mean of d ln E/dt = 0" instead.** Then L(1) > 0 by the same convexity: the average energy grows without end. **In a linear label form both conditions can't hold unless strengths don't wander.** So her condition can't simply be swapped in. Both can hold in two other cases:
1. *With a source* (point 1). A gain per life below one, L(1) < 0, gives a steady distribution; (7) is dropped, not replaced. In the example, shear 5% weaker gives a strength distribution with tail power 1.41 (average finite, spread infinite); 10% weaker gives 2.33 (both finite). The balance closes: the shortfall is the kick, and p and q pay it.
2. *Shear eaten by the very swirls in it, not by the average swirl.* Then growth falls with a patch's own strength. Hand example d ln E = (λ - bE)dt + random part: mean of d ln E/dt is zero **and** the energy balance closes (checked, 1e-16). This is nearest to my words "a shear that feeds them too well is eaten by them"; equation (6) didn't say that, it used the average.
   The price is one more variable, the patch's own strength, and it lives on the label's *history*, not on its present value. I have no short steady equation for it. **Parked, no form.**

## 3. The sister averages
- **Exact and cheap: redraws, if c_j(V) and C[V] are known.** Equation (3) is then linear. In (5) the fraction is only the average over a new label drawn with weight c_j(V). One draw with that weight per redraw gives the right average; no sisters are needed. This is the neutron method, and it was all my card had in mind.
- **Not covered: c_j(V) and T[V].** They are averages over everything smaller *under one fixed label*, and the label is a whole profile, so a value found at one label is of no use at a fresh one.
  A product of two such averages can be had from two independent sisters instead of many. But each sister needs its own clock, hence its own sisters, without end; the ratio in (6), the cut at zero and the running maximum have no such trick.
- *Not exact, but numerics with a limit:* fit c_j and T as smooth functions of a few features of the label on all single paths, and raise the number of features. That would bring the cost back towards the card's 10 core hours if few features do. Not shown.
- **More paths need not help.** With L(2) >= 0 the scatter of path averages doesn't shrink in the usual way. That fits her 0.38 against 0.99 at 200 draws; I haven't shown that it is the cause. So point 3 can't be settled before point 2.
- I accept "stop" for equation (5) as it reads. The running maximum is a third choice, as she says.

## 4. A box without mean flow
**Common parent:** the label is all three components of the larger motion, kept to first order in the plan: V(y) and its plan gradients at every height. 1W is the case with plan gradients dropped, 1G the case with one gradient for all heights.
**Why the parent isn't a usable equation:** a plan gradient turns a wave at the rate K' = -(plan gradient)^T K. If the gradient differs with height, the wave has a different K at each height after a moment, so waves no longer separate. A wave stays one wave in just the two cases: no plan gradient (1W), or a gradient equal over the swirl's height (1G).
- Using 1W in a box by picking a plane breaks turning. Using 1G at a wall loses no-slip. A switch between them is a rule per flow. So R10 and R11 stay open; I have no repair.
- Point 1 returns in the box: the largest size lives only on outside stirring, and a decaying box isn't steady.

## Also conceded, after the judge
"Only V counts" was wrong: V doesn't fix f, so noise strength being hidden doesn't mean a closure needs none. My limit on "height plus two variables" holds for bins of size and direction under every shear, not for steady equations in general.

## Where I disagree
- Finding 1 is not repaired by "C might feed the largest size", which she leaves open: see point 1.
- Finding 2 is more than a warning for the full form: for a wandering strength and a label that doesn't answer the single swirl it is a proof.

## What is left standing
The limit in point 2, which binds any equation where swirls grow linearly on shears set by averages: *it needs a source, or swirls that answer for themselves; otherwise energy balance and lasting swirls exclude each other.* And the trio formula in point 1, which says who pays a kick. Neither is claimed as new; the first rests on textbook convexity.
