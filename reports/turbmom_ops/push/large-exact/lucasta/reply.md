# Reply to Oriane's test (Lucasta, 2026-12-26; paper, HINT, unjudged)
Rows I withdraw from the card's table: Couette (all of it, 65 included), the 0.41 as a result, "nearly no error at low speed". The core is Farrell 2016's; ours is only the narrower claim and the runs that isolate it. No mark was computed. `reply_checks.py` recounts form 3's operations, which section 4 of the marks has a line for.

## 1. Question 1: agree; one half of the sign can be derived, the selection can't
**Selection: withdrawn.** With one shear only one length can live; five do. Five living lengths are five conditions on a whole profile and its streaks, and they set no order. "One wave needs more shear" is a fact of one pair of runs, not a consequence.
**Sign, derived for a plane channel.** For length kx let e = its energy times 2, K the motion uniform along x, s(t) the largest strain rate of K anywhere (largest eigenvalue of its symmetric gradient, sign turned). At every moment

    take(kx) = -int w.(grad K).w <= s e ,     viscous loss(kx) >= nu kx² e
    long-time average:   bill(kx) = <take - loss> <= <(s - nu kx²) e>  < 0     for every kx² > k1² = max s / nu

Bills add to zero, so: **all lengths beyond k1 receive, and the group of longer ones pays exactly that sum.** Without N, no length beyond k1 can live at all. True for any K that stays bounded.
*How weak it is:* on the mean alone the border length is 8.9 wall units; streaks shift it. So it says that somebody longer than that pays. It doesn't say that the lengths of 500 or 3000 do, nor how much.
**From the sign to the slope: not derived.** At the moment N is removed the paying group starts to grow, at exactly the rate of its bill. What the mean does next isn't fixed by that.
**What is left:** an exact budget; the group sign above; a guess, mostly Farrell's, that unpaid bills lower the shear. By L7 it is no explanation yet. PARKED, waiting for the runs.

## 2. The prediction: agree; one more, ADDED AFTER THE TEST, before I saw any switch-off result (I haven't opened that branch)
The committed prediction and its lines stay. From run 0 take the long-time mean bill of each length |kx|. *Payers* have mean bill above zero, *receivers* below. The two lists are fixed then and never changed.

    B2 "no income":   receivers get N - a w.   Payers keep all of N.       What payers pay is lost as heat.
    B1 "no payment":  payers get N - a w.      Receivers keep all of N.    Income comes from nowhere.

After each step rescale every cancelled length so that its energy changed by take - viscous loss only (this answers the 1/|w| turning). Same start, same force, same D and f as in the card.
- **Long waves pay:** f_B2 at most 1/3 and f_B1 at least 2/3. **Short waves starve:** f_B2 at least 2/3 and f_B1 at most 1/3.
- **I say the first.** Refuted if f_B2 is at least 2/3. B2 decides, since it only loses energy and can't run away. B1 supports: it adds energy, and a run-away there is "no answer".
- **No reading** if f_B is under 2/3 (nothing to separate), if fewer than two payers and two receivers carry waves in run 0, or if D0 - DA is under four times its noise. In B2 the shortest lengths should die, by section 1. That is the test, not a fault: does the mean miss them?
- If both f are between the lines, both halves matter and my account is too simple.

## 3. The limit: agree, point 4 and "only exact or borderless" are wrong
**Right wording.** "Let A(b) be the mean flow with border b. If A doesn't change between two borders, the stand-in did for the mean what the swirls between them did, *or made the same error at both*. That can happen with a busy and inexact stand-in. So mark 3.3 tests whether a split agrees with itself, not whether it is right. Only if A stays the same all the way down to 'everything followed' is it right; and only if also all the way up to 'nothing followed' were the averages alone right."
- By construction 3.3 is met by an exact stand-in, and by any law that goes over into itself when swirls change sides. The Smagorinsky drain in an inertial range is one.
- Withdrawn: "honest only on a plateau", "form 2 meets it by having no border". Points 1 to 3 stay.

## 4. Form 1: agree that it is dead as an equation; the laminar start is repaired, and not by a choice
As written it follows the laminar state, which is an exact solution, so it isn't wrong but useless.
**Start repaired:** stir every wave with a weak noise of strength sigma. Take the plan endless and the time long *first*, let sigma go to zero *last*.
- Where a turbulent patch spreads faster than it dies, any noise, however weak, lights one somewhere in an endless plan, and it fills a finite share of it. Where patches die, the limit is laminar. So sigma and its colour drop out, and the start also says *which state lasts*, one of the demands of the theory book.
- Assumed, not proved: that the limit doesn't depend on the noise. Known for models of spreading patches (from memory). At a speed where spreading just balances dying it may fail.
**The price:** birth then sits in very rare strong events, and Phi at weak noise is all but zero. No finite set of averages holds that. So Oriane is right that the chain stops earlier than I said: **first at birth, then at like sizes.** L5 stands. What remains is an exact identity.

## 5. Form 2: agree. It isn't Runa's rule, its number is 1.85, and the ratio can't be derived
Withdrawn: "not new in physics", "misses 1.41 / 1.19".
**Corrected text:**

    Sigma_j(s;l) = -4 sum over p+q=j with m = min(|j|,|p|,|q|) >= l  of  B_jpq [ G_p(s;m) B_pj(-q) , R_q(s;m) ]

With ">" the wave that has just joined, |j| = l, never forgets. Form 1 has it right: a_P is damped by Gamma, that is by all pairs at or above l.
**Where the 1 comes from.** In form 1 exchange and memory at the joining of slice l both belong to the same old motion, the one down to l. A ratio of 1.5 would use a motion with trios missing, or with trios not yet joined. So *at the moment of joining* 1 is exact.
**Why that is no derivation of the form.** Slices that join later also change the trios already there. For T = <u_k u_p u_q> and a later slice P with velocity v (v.P = 0), to second order:

    legs:   -(1/2) [ (k.v)² + (p.v)² + (q.v)² ] T
    cross:  -[ (k.v)(p.v) T(k-P,p+P,q) + two alike ]        plus stretching terms with grad v
    P much longer than the trio:   T smooth, so sum = -(1/2) [(k+p+q).v]² T = 0          (3e-16)

This is of the *same* order in the slice as what form 2 keeps. Form 2 sets it to zero ("frozen at entry"). That is right for pure carrying only. Straining is left: in an inertial range it is about (|P|/l)^(4/3) of the trio's own rate (a size estimate), so small for far larger swirls and of order one at |P| near l.
**So the true weight isn't a step at any ratio.** It fades from one side to the other over like sizes, and legs and cross terms must be taken together. Ratio 1 is a closure choice. L1 is not passed, L2 stands, and the box number played no part in this.
**Status:** no decision by the lines; PARKED on this term, not on the box.

## 6. Form 3: agree on r; lam repaired in part
**r = 4** holds. Count redone: 22 core hours at 180, 44 at 700, 73 at 5000 (growth 0.3 to 0.5). The card's 44 at 180 was r = 2.
**lam(y) need not exist.** C is least squares on the parent's own record, so <(C A):A> = Q(y), what the child takes at that height, and

    lam(y) = 1 + W(y)/Q(y) ,      W = energy the kick e gives the parent

Q(y) can pass through zero, since swirls carry energy across heights. **Repaired: one lam for the whole depth, 1 + int W / int Q.** For a steady living child int Q equals its viscous loss plus what it hands on. The first is always positive; the second is too if its own bill is.
**Sign.** If the kick gives energy, lam > 1. In a linear parent with its own supply f there is exactly one root and it is above 1 (2000 of 2000 settings; by hand: c(lam-1) f = W(lam)(a+c), left side rising, right side falling). As f goes to 0, lam grows without end: a parent can't live on its child's noise.
**Not shown:** the same for the full parent, where C has no fixed sign and W could be negative. The balance is now right for the depth only, not at each height.

## Where the idea stands
1. No form works. Form 1 is an identity, dead as an equation. Forms 2 and 3 are parked, undecided. The slope account is a guess with two runs that can refute it.
2. All three stop at one place: what a swirl does to a trio of *its own size*.
3. **The one step:** a closed formula for the change of <u_k u_p u_q> by a slice P of like size, legs *and* cross terms *and* stretching, that goes to zero for pure carrying and holds no free ratio. It gives form 2 its weight, and form 3 its border.
4. It isn't enough for form 1 or for low speeds: birth stays outside every finite set of averages. An equation for the state that already lives doesn't need it.
5. What closes, by my reading: "the memory of a trio is ended by swirls beyond a sharp size ratio" can't be derived at any ratio. For others to test; the idea itself is parked.
