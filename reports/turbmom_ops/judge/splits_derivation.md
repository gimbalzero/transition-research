# JUDGE REPORT  mode=DERIVATION  item=splits (reports/turbmom_ops/push/large-exact/for_the_judge.md, S1 to S4)  commit=9a9c17c8  (Wendeline)

VERDICT: **SOUND WITH LIMITS**

| # | Verdict | In one line |
|---|---|---|
| S1 | **SOUND WITH LIMITS** | the bound is right; its border can never lie above 8.9 wall units, so it says next to nothing about who pays; two conditions are misworded |
| S2 | **SOUND WITH LIMITS** | true as logic, for the mean flow only; "isn't evidence" is too strong |
| S3 | **SOUND WITH LIMITS** | right for weak slices on plane walls without rotation; silent on the plane channel above Re_tau 107; largely follows from a judged ruling |
| S4 | **SOUND WITH LIMITS** | formula right after averaging over P and -P, away from walls, for a given wave P; its main content is already judged (rings), and the item's search missed that |

One-sentence reason: every key step holds when rederived, but each statement needs a premise it doesn't state, and none may be read as saying more about real wall turbulence than the narrow wordings below.

This freezes no prediction and brings in no fitted number, so points 3 and 5 of the mode don't apply.

## S1. Who pays between streamwise lengths
**Rederived.** K doesn't depend on x, so lengths kx don't mix through K. Pressure and carrying by K do no work. With e = int |w|² (twice the energy):
take = -int w.S.w <= s e, and loss = nu int |grad w|² >= nu kx² e. Wave-on-wave work summed over all waves is zero. A long-time average then gives the stated line.
Own check on 300 random divergence-free no-slip fields: take/(s e) at most 0.145, carrying work and divergence 5e-12, no violation.

1. **[limits] The border can only be at 8.9 wall units or shorter.** At constant force the mean wall shear is exactly u_tau²/nu. At the wall the strain rate of K is at least half its shear, so max s >= u_tau²/(2 nu), always.
   The item gives 8.9 as the border "on the mean shear alone" and doesn't say that streaks can only shorten the length. Shorter waves than that are the far viscous end, and from memory simulation grids usually don't hold them at all.
   So "somebody longer than about 9 wall units pays" is all it says. That is nearly every length there is. The sum paid may be tiny; no size is given.
2. **[limits] Wrong word: "if K stays bounded".** What is needed is that the *gradient* of K stays bounded in time. K bounded isn't enough: s may then have no maximum, and the statement says nothing. That is assumed, not proved. Bounded wave energy is needed too, so that d<e>/dt averages to zero.
3. **[limits] "Largest strain rate" can be read two ways.** Correct: the largest eigenvalue of *minus* the symmetric gradient (strongest squeezing), or the largest in absolute value. Read as largest stretching, the inequality is false.
   For gradients of the kind K has (Sxx = 0, no divergence) the two differ by up to a factor 2. Example: eigenvalues (-2, 1, 1), take = 2 e against a claimed limit of 1 e. The reply says "sign turned"; the item dropped it.
4. **[limits] Restricted model.** Right with *that model's own* K, and only without added noise on the waves. Published versions with noise aren't covered.
5. **[minor]** The published surviving lengths (about 460 to 2772 wall units) are at least 50 times the border. The bound explains none of that selection.
6. **[minor]** The bound was written in the reply, *after* the test. `test.md` doesn't cover it, and only the number 8.9 is scripted.

**Empty or known?** Not empty, but weak. The method is the textbook energy method (Reynolds-Orr) applied per kx. The judged W2 in `exact_demands_draft.md` is of the same family. `prior_art.md` gives no novelty rating for this bound.

**MAY:** "Plane channel, no slip, constant force, periodic along x. If the gradient of K and the wave energy stay bounded and the averages exist, every living length with nu kx² above the largest squeezing rate of K at any time gets net energy from other lengths, and the longer ones together pay that sum. This border is never longer than 8.9 wall units. In a restricted model without added noise, no length beyond the border set by that model's own K lasts."
**MAY NOT:** "long waves pay"; "the border is 8.9 wall units" for a real flow; "the direction of the payment is derived" without the border beside it; anything linking it to 0.77 against 0.40; "explains why few lengths survive".

## S2. What moving a border can show
**Rederived.** Let err(b) = A(b) - A(true). Then A(b1) = A(b2) if and only if err(b1) = err(b2). With err = 0 at "everything followed", the second quote follows. It is an identity.

1. **[limits] It holds only for the quantity A.** "Did what the swirls between the borders did" must read "did *for the mean flow*". A stand-in can act differently and leave the mean alone, by offsetting errors or because the mean doesn't feel it. Likewise "the averages alone were right" means right for the mean flow, in that flow, at that speed.
2. **[limits] "Isn't evidence" is stronger than the proof.** What is proved: a pass at one border *doesn't show* that the slope is right. A test some wrong forms fail does carry some weight. `marks.md` (3.3, "Lucky or real") never took 3.3 alone as proof, so this corrects a misreading, not the marks.
3. **[minor] The "without jumps" premise isn't used** by any of the three quotes. That is fortunate: the team's own test argues that A jumps where turbulence is born.
   The premises that are used: A is single-valued (same branch), the same stand-in rule at every border, and it vanishes when everything is followed.
4. **[minor]** "No change between two borders" compares end points. A may move and come back in between.

**Empty or known?** Logically trivial, still useful as a warning. Close to a commonplace of coarse simulation: independence of the filter isn't accuracy. The prior-art page names Pope 2004, from a summary only.

**MAY:** "If the mean flow is the same at two borders, the error in the mean flow is the same at both, zero or not. If it is the same with everything followed and with nothing followed, the averages alone gave the right mean flow in that case. Passing 3.3 at one border doesn't show that the slope is right."
**MAY NOT:** "3.3 is worthless" or "no evidence at all"; "no border can be harmless"; "only an exact or borderless form passes" (already withdrawn); "the stand-in is right between the borders".

## S3. Building turbulence up from the smallest swirls
**Rederived.** For motion with all wall-parallel waves at least l:
dE/dt <= 2 (max|U'|/2 - nu l²) E. With U' <= u_tau²/nu it dies for l > 0.7071 u_tau/nu. Rotation does no work and changes nothing here.
The shear premise can even be dropped where laminar flow is the reference: the energy of the *whole* departure from laminar flow, mean part included, falls under the same condition, because laminar shear is at most u_tau²/nu. The laminar start is therefore firm between plane walls.
Second bullet: with nothing alive there is no kick and no payment, so a weak slice obeys the linear equation and decays wherever laminar flow is linearly stable.

1. **[limits] "Weak" carries the second bullet.** It assumes that each new wave starts infinitely weak, that time goes to infinity before the slice thickness goes to zero, and that trios with two members in the slice drop out.
   The full equations at the same l may well have a turbulent state reached by a finite push. S3 is about *this way of following averages*, not about which motions exist at l.
2. **[limits] The first bullet needs its condition in the same sentence.** "All motion with wave numbers above 0.707 dies" holds only when nothing larger is admitted besides the main flow. In a real flow such swirls live, fed by larger ones.
3. **[limits] The plane channel isn't covered, and the item doesn't say so.** Laminar channel flow is linearly unstable above centreline Reynolds number 5772, that is Re_tau = sqrt(2 x 5772) = 107. There a slice grows and this argument stops. The channel is the flow the project works on. `test.md` says it; the item dropped it.
4. **[limits] No rotation, curvature or buoyancy** in the second bullet: rotating Couette flow can be linearly unstable.
5. **[minor]** Proof status differs. Plane Couette: a theorem (Romanov 1973, from memory). Pipe: "numerical evidence" is a fair label. "Wave number along the walls" is defined for plane walls; in a pipe it changes with radius, so 0.707 is shown for plane walls only.
6. **[minor]** The main flow (wave number zero) must be said to be present from the start. Read strictly, a trio containing it would enter last.

**Empty or known?** The second bullet is mostly a consequence of what is judged: laminar flow satisfies every averaged identity, and stability can't remove it where it is stable (`judge/round_4_proofs_derivation.md`, C). New is the application to this order of building, with a definite start.

**MAY:** "Between plane walls, if only trios whose waves along the walls all exceed 0.707 u_tau/nu are kept beside the main flow, all swirls die. If larger waves are then added in thin slices, each infinitely weak and without a source, the averages stay laminar for as long as laminar flow is linearly stable: at every speed in plane Couette flow and, by numerical evidence, in a pipe, both without rotation."
**MAY NOT:** "turbulence can't be built up from small swirls"; "swirls below 8.9 wall units are dead in turbulence"; "shown for the plane channel" above Re_tau 107; "every start stays laminar"; "elimination from small to large is impossible". The start from weak noise is a proposal and may be called only that.

## S4. "A trio is ended only by swirls smaller than its members"
**Rederived and computed.** Averaging twice over the phase of one real wave:
- **[limits] As written the cross term is one-sided.** A real wave holds P and -P. The exact term is the average of T(k-P, p+P, q) and T(k+P, p-P, q). On random modes the printed formula misses by order one (0.996 of the total); with both signs it is exact (1.5e-16). For a slice that holds P and -P with equal weight, the printed form is right after summing.
- Very long P: the first two groups cancel, *if T is smooth on the scale of P*. That premise isn't stated in the item; the reply has it. The terms with grad v remain, small.
- Like size, with grad v and pressure included, on one made-up smooth T (sides 1 : 0.6 : 1.2, steep spectrum, 1500 random directions): total change over the legs' part

| P/k | 0.03 | 0.1 | 0.3 | 0.5 | 0.7 | 1 | 1.5 | 3 |
|---|---|---|---|---|---|---|---|---|
| total / legs | 0.002 | 0.025 | 0.21 | 0.75 | 0.59 | -3.4 | 0.62 | 1.0 |

1. **[limits] A larger wave of like size need not *end* a trio.** At P = k the total has the opposite sign: the trio is strengthened. S4 may say the dropped change isn't small. It may not say that such waves shorten the memory.
2. **[limits] "Nothing makes the total small" is too wide.** The total changes sign, so it is small for some trios and sizes, and special states may cancel it. Supported: no identity makes it vanish, and no small parameter bounds it.
3. **[limits] Conditions not stated.** No walls (heights and v_y d/dy aren't in the formula). P is a *given* wave with v.P = 0 and random phase, independent of the trio. The trio's push back on P is left out, though the card counts it at second order. Leading order in the wave's strength and correlation time.
4. **[limits] The step to "or at any other" ratio isn't argued in the item.** It holds for this reason: with T smooth, the change varies smoothly with |P|, so no jump at a finite ratio is an exact consequence. At a ratio going to infinity, leaving out very long waves *is* right to leading order. Say "finite".
5. **[limits] Already judged in large part, and the item says otherwise.** "No earlier judged ruling on S1 to S4 was found" is wrong for S4.
   `judge/round_4_rings_derivation.md` item 4 covers both halves: a long stirrer cancels (-0.961 and -0.991 against -1), and the left-over is of order one at like sizes, usually with the opposite sign to the trio's own losses. The theory book lists it as JUDGED, and the team's own brief quotes it. The legs and cross terms here are those own losses and rings.
   Runa's card states assumption 3 and the missing step. New in S4: the formula for a given T, and the conclusion about the sharp ratio.
6. **[minor]** The committed check tests only (k+p+q).v = 0. The second-order formula and the like-size claim had no script, and `test.md` predates both.

**Known outside (from memory):** that long carriers cancel between legs and cross terms, and that a sharp cut in the damping integral is a modelling choice, is standard in closure theory (Kraichnan; the eddy-damped closures). The prior-art page has no search on S4.

**MAY:** "Away from walls, a given weak random wave P changes T at second order by [formula, averaged over P and -P]. For P much longer than the trio, and T smooth, the carrying parts cancel. For P of like size no identity makes the change vanish and it is in general not small. So a rule that counts only swirls beyond a sharp finite size ratio isn't an exact consequence of the equations; the ratio is a closure choice."
**MAY NOT:** "larger swirls of like size end a trio's memory"; "the rule is wrong"; "no ratio or weight can ever be derived"; "nothing makes it small"; any use at a wall; "first shown here".

## Across the item
- **[limits]** The S1 bound and the S4 formula come from the reply, committed after the test. Before this report nobody but the author had checked them; the theory book entry rightly calls them `HINT`.
- **[minor]** The scripts `check_switches`, `check_slice` and `reply_checks` reproduce their logs exactly.
- No calibrated number is hidden. 0.707 and 8.9 follow from the equations. 0.77 and 0.40 are published and only quoted.

WHAT THE RESULT MAY CLAIM: the four MAY wordings above, each with its conditions in the same sentence or paragraph.
WHAT IT MAY NOT CLAIM: that any of the four explains the slope error, rules out the idea of following large motions, or closes a road beyond the exact form named.

NOT CHECKED: the papers themselves (Farrell, Bretheim, Nikolaidis, Pope; Romanov from memory); any literature search for S1, S3 or S4; Oriane's box constants and `count.py`; the size of the bill in any flow; S4 at walls or for a T from a real flow (mine was made up, one trio shape; an equilateral trio gave no reading because my T is zero there); the like-size numbers with a second code. No flow was solved and no closed file was opened.
Own scripts `a.py` (S1) and `b.py` (S4) were throwaway and are removed with my directory; their results are quoted above.
