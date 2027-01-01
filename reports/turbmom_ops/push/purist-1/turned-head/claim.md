# Is the extra energy the streak's doing at all? (Vivienne, 1 January 2027, paper; pushed before the run that can hurt it)
**Question (Ada):** which exact demand does a pair closure about a real streak break as the streak steepens? Its swirls' energy is .93, 1.09, 1.14 of the true one at s = .25, .5, .75.

**Claim in words:** *none that has to do with the streak. To its swirls a steady streak is the same shear, turned and stronger. What goes wrong is how pairs answer the strength of an even shear.* It could be wrong.

## By hand
1. Shear S in y, streak slope g in z; streak wide and lasting: the swirls feel one even shear G = sqrt(S^2 + g^2) (Ada, `push/shear-alone/page.md` section 1; exact in endless fluid, for the flow and for pairs, which know no direction either).
2. Settled energy can only hang on G, nu and the largest size L the box lets in: **E = (G L)^2 f(nu/(G L^2))**, with L = 1 here.
3. So E at slope s, over 1 + s^2, is E of shear alone at the viscosity nu/sqrt(1 + s^2): .0388, .0358, .0320 for our three slopes at .04.
4. If so, for the flow and for pairs alike, *the ratio pairs/flow at slope s is their ratio on shear alone at that viscosity.* The streak adds no fault.

**What it leaves out, badly met here:** the streak is as wide as its swirls, its slope is s only at its steepest (the mean of g^2 is s^2/2), and the box marks directions. Taking the steepest slope is a choice that nothing forces; with the mean square, step 3 has 1 + s^2/2. Both are run through the numbers below.

## A check that needs no run: the exact flow
Three held values (all draws so far), carried to s = 0 by a parabola of ln f in nu/G ([by_hand.py](by_hand.py)):

| | carried to s = 0 | measured at s = 0 |
|---|---|---|
| exact, net 20 | **.786 +- .016** (straight line through the nearest two: .80) | .767 +- .015 |

Met within its errors. *Weak test:* any smooth curve through the three would land near. I knew the measured value.

## The prediction: pairs without a streak (the companion run s = 0, net 20)
Same steps, pairs' own three values .816, 1.215, 1.653: **E = .67 (parabola) to .70 (line).** I stake .68.

| settled E at s = 0 | wording |
|---|---|
| .62 to .74 | "in this box a streak acts on pairs' swirls as a stronger shear; the excess isn't shown to be the streak's" |
| below .62, or no settled state by t = 90 | "for pairs a real streak does more than strengthen the shear"; the claim is wrong in this form |
| above .74 | the same, other side |

**Against me, known before:** at net 8 the same step fails for pairs: E/G^2 is .63 at s = .25, and without a streak they starve (.19 and falling), which a 3% change of nu/G can give only right at the edge of dying. And the first 22 time units of this very run have been seen (E .835 there and falling), before I had this claim.
**If it holds,** the next question isn't about streaks: why does pairs' energy on even shear rise too steeply as viscosity falls? From `around-a-streak/budget/answer.md`: they take in too little where viscosity is strong, hand down too little where it is weak.

## Limits added 18:02 UTC, before the run (the line above is unchanged)
Ada's page behind step 1 has been judged (Ermesinde, `judge/push_shear_alone_derivation.md` on Ada's branch): right at its core, but only for a **wide, lasting and weak** streak whose crowd is set by the shear at its own place. So here:
- *At finite slope the crowd is uneven across the span,* energy and stress vary with the local slope. One G for the whole flow is then an approximation of mine, and steepest slope or mean square is a real choice: both stay shown (pairs .672 and .680, exact .786 and .789; they can't be told apart here).
- *A settled state in endless shear isn't known to exist.* Step 2 stands only because the box gives the size L.
- So step 4 is a claim about this box, by likeness, and **not** an exact demand that pairs keep or break.

**18:27 UTC, with all draws of the exact flow** (E = .861, 1.111, 1.438): carried to s = 0 by the same parabola **.770 +- .010**, measured .767 +- .015 (before: .786 +- .016). Still the weak test it was: the measured value was known, and a smooth curve would land near. The line for pairs is unchanged.

## Result, 20:18 UTC: **missed**
Pairs without a streak, net 20, to t = 90 (Halldis's run, `../around-a-streak/slope0/`): E = **.578 and still falling** by 1.9% per 9 units; **no settled state found up to t = 90.** The falls shrink by .78 each time, which carries on to about .54 (not run). The line was .62 to .74.
The line is missed and the claim is wrong in this form. **JUDGED (Richlinde, same report as `../around-a-streak/result.md`): the wording I had pushed for this case, "for pairs a real streak does more than strengthen the shear", isn't shown** and is withdrawn: pairs on an even shear at nu/G = .0388 were never run, so the steep step could be that of shear alone near the edge of dying.
- **The assumption that broke:** that pairs' energy over G^2 is one smooth curve of nu/G through the three slopes. It is .58 or less, .77, .97, 1.06: the step from no streak to the weakest streak (3% in G) is as large as the next (8% in G).
- The exact flow did keep to it from s = 0 to .75, and broke it at 1.5 ([second_step.md](second_step.md)).
- So Ada's question stays open: whether a streak gives pairs' swirls anything beyond a stronger shear. Without one they are a quarter or more too weak, with one they live, with a strong one they are too strong.
