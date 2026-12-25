JUDGE REPORT  mode=DERIVATION  item=round_4 exclusions A (Konrad) and B (Evander)  commit=11b9ac3

| Statement | Verdict | First wrong or unproved step |
|---|---|---|
| A1. Identical signed copies take no energy from larger patterns | **SOUND WITH LIMITS** | None, if "identical" includes orientation and there is a gap in size |
| A2. Steady + repeating gives (G p).grad u = 0 | **SOUND** (bounded motion, uniform G) | None |
| A3. "A repeating steady pattern lives only in simple shear" | heading **UNSOUND**; with "repeats in a plan AND varies in all three directions" **SOUND** | "Copies filling the plan in any flow that stretches can't be steady" (condition on variation dropped) |
| A4. Nothing fixes the spacing in height | dense stacks **SOUND WITH LIMITS**; sparse stacks and walls: **UNSOUND as a proof** | "no equation is left to choose it", drawn from the far-apart limit |
| B(i). No source: largest swirls need neutrality | **SOUND WITH LIMITS** | "the first living size again needs neutrality" without a largest size: not shown for bell-shaped labels |
| B(ii). Level average energy and lasting swirls exclude each other | **SOUND WITH LIMITS** | "needs a source, or swirls that answer for themselves": the list of ways out is incomplete |

Own code: `check_A.py`, `check_B.py` with logs (seconds). Both authors' scripts rerun: output identical to the committed logs.

## A. Konrad
**A1, rederived.** Work taken from m is <sigma_n : grad u_m>. Constant sigma_n times a gradient of zero average is zero.
It also holds if sigma_n depends on height only, provided u_m has no plan mean; so it reaches walls (check A5: 6e-16).
- [limits] It is a net zero: locally energy goes both ways. Copies of one shape *mirrored by the local sign of the shear* do take energy (A5: 2.98). So not "one shape can't", but "one shape in one orientation can't".
- [limits] It needs the gap in size: without one, the small pattern's phase can lock to the large one and its stress isn't constant.

**A2, rederived** from the full equation (frame speed, G u, u.grad u, viscosity; A1 in the log: 1e-14).
- *Pressure: right, the reason is one step short.* The difference q of pressure over one step is harmonic, as (G p).grad u has no divergence. Its gradient is bounded in all space, so constant; a constant would make u grow along G p, so it is zero. This needs bounded u and grad u. Between walls grad q vanishes on both walls, with the same result.
- *Viscosity:* need not be uniform; it is enough that it repeats, or depends on the local gradient. A force that repeats, and Coriolis terms, also drop out.
- *Moving frames:* uniform speed is fine. In a steadily **turning** frame G becomes G - W (W the turning), which the reply doesn't treat. Simple shear seen from a turning frame then joins the allowed cases.
  In growing coordinates G becomes G - g I. Konrad's result there is right without a gradient, and for shear plus uniform growth; with a stretching that falls as 1/time, plan repeats aren't excluded.

**A3.** Two plan repeats and variation in all directions give G p1 = G p2 = 0, so G has rank one; no divergence makes it simple shear, sheared across that plane. Three repeats: G = 0. Correct.
1. [decides] **Counterexample to the heading and to "any flow that stretches".** In plane strain (g x, -g y, 0) the motion u = a cos(k z) along y, with g = nu k², is an exact steady solution of the full equations at any strength (A6: residual 0). It repeats and fills space.
   Rows of rolls along the stretching direction are another (linear part checked, A3 in the log; the nonlinear ones are Kerr & Dold 1994, from memory). They don't vary along the stretching, so they obey (G p).grad u = 0.
2. [limits] What holds in general: if det G is not zero, a steady pattern doesn't vary along any of its own repeats. (It is constant along G p, G²p, G³p, and p lies in their span; A7.) Every real repeat needs det G = 0. That is also a set of measure zero, but wider than simple shear.
3. [limits] The listed ways round are right but incomplete. Missing: patterns uniform in one direction, turning frames, and lattices that differ from place to place. Kraynik & Reinelt lattices (from memory) are correctly described: periodic in time, so outside the statement.
   Mere disorder is no way out: for steady bounded motion variation along the base flow must fall as 1/distance, so nothing that fills all space evenly survives, exact repeats or not.
4. **Gradient not uniform.** The exact form is [U(x+p) - U(x)].grad u + [grad U(x+p) - grad U(x)] u + grad q = 0.
   - For U(y) and plan repeats it is empty: channels, jets and all steady waves in them are untouched, whatever the curvature of U.
   - With gradients varying over a length much larger than p, the statement holds to first order in the size ratio, for patches of many near-identical copies that are steady *in their own frame*.
   - It doesn't cover a small pattern steady in the *larger pattern's* frame, whose lattice changes from place to place. For like sizes it says nothing.
5. [minor] A small pattern carried by the larger one also sees G change as it goes. This makes steadiness harder still, but isn't in the proof. The 0.2, 0.5 and 10% are for made-up random waves, not for turbulence.

**A4. Dense stacks.** p with a part in height gives no variation along the stream. Without rotation, buoyancy, curvature or a force, the cross-flow then only decays and the motion dies. Right.
- [limits] With rotation about the spanwise axis it is **false**: a wave uniform along the stream, repeating in height, is an exact steady solution with stress of the right sign (A4 in the log).
- It excludes endless stacks of touching copies, not a finite cluster of two or three.

**Sparse stacks.** B > 0 and N(D) are right (B follows from the energy balance at fixed stress).
1. [decides] "No equation is left" isn't shown. At finite D copies pass each other, the state isn't steady, and a weak push may drift D or select it. A family in the limit doesn't prove a family at finite D. The reply names this weak point; its table and its "It also reaches flows with walls" don't.
2. [decides] **Walls.** The freedom rests on shift symmetry in height in uniform shear. Walls and a stress that varies with height break it. A lone state may then stand only at certain heights, or drift. So a missing spacing between walls is plausible only for copies small against their distance to the walls and to each other; it isn't shown.
   That one small steady wave can't fill the channel is right with a gap in size (one speed); large waves spanning the gap exist.

**MAY be claimed (A):** "A steady, bounded pattern that repeats in two directions and varies in all three can't exist in a uniform gradient other than simple shear (seen, if need be, from a steadily turning frame). With a gap in size, identical copies in one orientation take no net energy from larger patterns. Endless stacks in height of touching steady copies can't live in plain shear. The far-apart limit gives no condition on the spacing."
**MAY NOT:** "repeating steady patterns live only in simple shear"; "none in a flow that stretches"; "nothing in the equations fixes the spacing"; anything on channel waves, like-sized patterns, patterns periodic in time, or averages.
**Known?** The condition is the usual one for periodic boxes in a uniform gradient (Rogallo, Lees-Edwards, Kelvin waves). I don't know the wording for steady states from print. Not searched.

## B. Evander
**(i), rederived.** If A R + R A^H = 0 with R >= 0, A maps the range of R into itself and has only purely imaginary growth rates there. So all modes fading gives R = 0 (B1), and R > 0 means neutral modes; condition (7) excludes growing ones.
1. [limits] What must be neutral is **mean flow plus the smaller swirls' drag**, L[U] + C, not the mean flow alone. The known stability of measured means bears on it only once C is known.
2. [limits] It needs: a steady state, an equation linear and homogeneous in R, waves that don't feed each other, and a largest living size. All hold in 1W with separate shells.
3. [limits] Without a largest size the argument holds for *bounded* labels. 1W's labels are Gaussian: however small the spread, some draws grow by themselves, and with a fixed clock the average is infinite (B2). With 1W's own clock the outcome is open; "which is worse" is asserted.

**(ii), rederived.** L(q), growth rate of <E^q>, is convex with L(0) = 0. L(1) = 0 makes L'(0) < 0; L'(0) = 0 makes L(1) > 0. Hand example confirmed in two ways (B3: -0.177, 0, 0.208, 0.424; mean -2.000; tails 1.41 and 2.33). 20 000 swirls keep the exact level (0.60) to about time 10, then all fade: 1e-7 at time 40.
**Exact conditions**
- *Independence:* the law of the shear's history doesn't depend on this swirl. Correlation that arises because growth favours swirls in good shears is allowed and already counted in L(1).
- *Back-reaction through averages* is covered in a steady state with very many swirls, where averages are fixed numbers. With few swirls an average contains the swirl itself, and the proof stops.
- *Wandering* must build up: the spread of ln E must grow with time. "As soon as strengths wander at all" is too strong; bounded wandering gives L = 0 throughout (B4).
- *Finite moments, steady statistics, shears that forget.* "Every swirl" means with probability one, as time goes to infinity.
- *Many-swirl limit first:* no contradiction inside the equations; the average stays level for ever on ever rarer swirls. The clash is with any finite number over long times, and with A2 (many alike, bell-shaped step).
- *Finite life:* if dying swirls are replaced, the replacement is a source, or a sharing-out.
1. [decides] **The two ways out aren't all.** If swirls *share* energy, so that one is fed by several independent others, average energy can be level, with every strength steady and spread out, no net source and no action on the own shear (B5: 2 and 4 partners, variance 0.77 and 0.17, theory 0.765 and 0.169; one partner: all die). Condition: mixing strong enough against the wandering (Kahane & Peyriere).
2. [limits] For 1W this matters. Equations (3) and (5) hold averages per label only and can't tell "a swirl walks from shear to shear" from "swirls mix at a redraw". (ii) hits the walking picture, which the card states, and A2; it isn't a contradiction inside (3) to (5).
3. **Closures for averages with a source: not reached.** They need L(1) < 0, and then a steady state exists. One consequence remains: the average of E² is finite only if L(2) < 0. With L(1) >= 0 a steady source gives no steady average.
4. **Exact equations: nothing.** There the shear a swirl feels depends on that swirl, small ones push large ones, and energy is shared. For any motion between positive bounds both averages vanish together. (ii) would apply only to a passive copy that never acts back.

**MAY be claimed (B):** "In a steady closure that is linear and homogeneous in the swirls, the largest living size, where one exists, needs mean flow plus drag to be exactly neutral. If single swirls grow linearly on shears whose history doesn't depend on them, don't share energy, and their ln E spreads without limit, then level average energy means almost every swirl dies, and zero mean of d ln E/dt means that average energy grows without end."
**MAY NOT:** "such a rule needs a source or self-action" as a complete list; "any equation where swirls grow on shears set by averages"; that 1W's average equations have no solution; anything about real turbulence or closures with a source.
**Known?** Yes. (i): marginal state of quasi-linear theory (Malkus, Herring; Farrell & Ioannou). (ii): moment against typical growth in random media (Zeldovich, Molchanov et al.); Kesten for tails. From memory.

## What A and B exclude together, as far as sound
1. Excluded: ladders with one steady, repeating, identically oriented pattern per size, with a gap in size and signed shear.
2. Excluded: small steady patterns, varying in all directions, tiling the uniform stretching gradients of larger motion.
3. Excluded for lasting swirls: source-free linear growth on independent shears, without sharing. At the largest size it also needs exact neutrality.
4. Open: steady waves of one size, or all sizes locked, on U(y); patterns uniform in one direction; motion periodic in time; lone states.
5. Open: closures for averages with a source, with sharing between swirls, or with swirls acting on their own shear.
6. On the earlier closing list, B sharpens point 5 ("the motion lasts"): zero mean growth per strength and level energy are two demands, and linear independent growth can't meet both. A and B don't supply point 4's premise.
7. Points 1, 2, 3 and 6 there are untouched; point 8 stands: steady form as such isn't excluded.

NOT CHECKED: papers (none opened); existence of lone states or of the nonlinear rolls; the reply's sections 3 to 5 and costs; Evander's trio beyond second order (B7 agrees within 4%) and his "theta infinite"; his points 3 and 4; Hortense's other findings.
