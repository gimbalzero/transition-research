JUDGE REPORT  mode=DERIVATION  item=push three-demands, closing on pairs, riding unharmed, right at weak exchange (`push/three-demands/page.md`)  commit=dc4b2edfbf00c8d51a621bb750a511dcaa753a6b  (Eormenhild, 2 January 2027)

# VERDICT: UNSOUND as a no-go. Sections 2 and 3 are SOUND WITH LIMITS. Section 4 (the join with T2, hence the bold sentence) is UNSOUND
One copy process with frozen couplings meets all three demands exactly as the page writes them. Two more real processes meet them outside the class.
[H] by hand, [K] own program (`chk.py`, `chk2.py`, logs beside this).

## Verdict per claim
| Claim | Ruling |
|---|---|
| S2: demand gives g = 1 | SOUND WITH LIMITS |
| S3: couplings constant in time | SOUND WITH LIMITS; not new here |
| S4: "kappa = 1", T2 "at full strength" | **UNSOUND** |
| S4: "any two, not three" | **UNSOUND** as written; holds with an added condition (finding 1) |
| S4: sorting of known forms | two right, two wrong or too wide, one incomplete |
| S5: exclusions | INCOMPLETE |
| "At every age": fair? | FAIR, owned; but its reading decides (finding 3) |

## FINDINGS
**1. [decides] An escape inside the class: copies that are not alike.** T2 needs *equal loss in all copies* (sum M^d M^d = kappa times the unit matrix; `followed-swirls/page.md` T2, and its judge). The page's demand, <phi,phi> = (1/n) sum_abc E[..], fixes only the *average* over copies. "kappa = 1, since the large swirl's own trios obey the demand too" confuses the two.
- *The process.* Put trio t only in its own kind of copies, a fraction w_t, with frozen random couplings of mean square 1/w_t there and none elsewhere (sum of w = 1, a finite net; trios that do no harm to each other may share a kind).
- *Meets the demands [H].* g(t,s) = w (1/w) = 1 for every trio, start and age, in two-time averages too. One phi for the three legs, so energy holds trio by trio. Frozen, real, no-slip and linear motion untouched. A like-sized trio sits in copies where no large swirl turns its legs, so M phi = 0: U = X = 0, and the ride does no harm at any age. The large swirl's own trio has its full drain. T1 is obeyed.
- *Check [K],* two kinds, strength averages 1.000 and kappa 1.000 on every leg. Share of a like trio's exchange rate kept under the ride:

| age kvt | 0 | .5 | 1 | 2 |
|---|---|---|---|---|
| copies alike, n = 24 | 1 | .85 | .52 | .07 |
| two kinds, n = 24 | 1 | 1 | 1 | 1 |

- *Does it close on pairs?* By the page's only definition ("its crossed terms X = 0"), yes. Endless copies close on the pair averages *of each kind*, not on the one average over all copies. If the page means one list of pairs, it must say so; it doesn't.
- *Asking it copy by copy isn't enough.* Let one draw decide, for the whole system, which kind it is. Then every copy is right on average over the draws (the page's g has an E in it), and the escape stands. T2 needs the demand in every copy and every draw.
- *No usable equation:* the fractions are free, and the exchange goes wrong at the next order. But it contradicts the sentence.
- *Near on the record:* `judge/push_five_groups_and_rivals_derivation.md` finding 1 has crowds "with a chance strength per trio", and Ermenburga's page has kinds of copies. Neither is cited.

**2. [decides for the title and the ledger] An escape outside copies: noise and damping of their own.** du_k/dt = L u_k - eta_k(t) u_k + white noise of strength F_k(t). Set eta and F from the present pair averages, the trio's linear motion and the age, so that each part of the second-order rate is the exact one.
- For waves with scalar losses F is a sum of positive terms, so the process is real. It closes on pair averages at one time and keeps energy per trio on average. It doesn't see a uniform ride.
- Its energies are right at second order at every age and start: ratio to exact 1.0000 for three sets of losses, ages .1 to 3 [K].
- It is the old quasi-normal Markovian kind (from memory). Its memory grows with age when exchange is strong: a fault, but none of the three named.
- *Limits:* energies only; two-time averages are wrong at second order [H]. With shear, or many motions per wave between walls, F may lose its sign (T0775's page, (6) and (7)); not shown for flows.
- So the *title*, and the ledger's "Either something large is followed, or the closure has no process behind it", are false as general statements. Section 5 does exclude processes that aren't copies. The title and the ledger line don't.

**3. [decides for "don't vary in time"] An escape through couplings that know the strength of the motion.** Let a large swirl's trio have tie life tau = eps u'/(k v²).
- As strength goes to zero at fixed age, tau goes to infinity and g to 1. So it is right at second order at every fixed age, and yet varies in time.
- The harm by the ride is then small for any v: a leg's memory at age 1/(ku') is .905 for eps = .1 at v/u' = 4 and 16; frozen ties give .059 and -.002 [K].
- *Price:* a strong large swirl's drain goes wrong, which the demand doesn't see.
- Section 5 excludes couplings that depend on "the flow itself". It doesn't say that this covers *averages* of the flow, or a dependence on exchange strength or age. Mildburg's report names "ties whose strength depends on g".

**4. Section 2. SOUND WITH LIMITS [H].**
- *[minor] The formula* gives the *rate* of the pair average, not its change (that is a double integral).
- *[limits] The step to g = 1 is missing.* Equality of integrals isn't equality of integrands. It follows if all starts t0 along one linear motion are compared and phi's law doesn't know t0: then K(t,t0) [g(t,t0) - 1] = 0. Section 1 says only "independent of the starts". If the law may know the age, the step fails; finding 2 uses that.
- *Sum over trios:* hides nothing if every start energy is allowed. In the rate of k the product U_p U_q belongs to one trio. With fixed energies, or only isotropic starts, the sum could hide it. In finding 1 the average over *copies* hides it.
- *Kernel zero or changing sign:* harmless when zeros are isolated. K is analytic in s, so g = 1 almost everywhere. Trios with zero kernel throughout (no exchange on any leg) stay free, harmlessly.
- *Couplings that differ by leg, carrier or component: no escape from sections 2 and 3, which are stronger than the page says.* Push and drain carry different products of energies, so E[Phi_i(t) Phi_j(s)] = 1 for all legs i, j, and all legs' total couplings are equal (judged before: Mildburg, finding 3). With polarised starts the same holds across components. A split by carrier shows only through the total, so form B fails here, as it should. *Scope:* isotropic starts alone leave components free.

**5. Section 3. SOUND WITH LIMITS [H].**
- From g = 1 almost everywhere, g(t,t) = 1 doesn't follow on the diagonal. It isn't needed: for a smooth test function f, E|phi(f)|² = (int f)², so phi(f) = 0 whenever int f = 0. This also shuts out fixed white noise.
- *Finite n:* each term of the sum is >= 0, so every phi_abc is constant. Right with the page's normalization, for given n.
- *Endless n:* only if the demand holds at each n. If it holds only in the limit, (1/n) sum E|phi(t) - phi(s)|² tends to zero. Single couplings may still vary, and T2 would need a bound for that, not given.
- *[limits] Already judged.* `push/five/ermenburga/page.md` step 1 (acf2798d, 01:12 the same day) has the same three lines; judged "right if two-time averages, or energies for every loss, are asked". Not cited. Nor is `push/both-ends/changing_ties.md` (30 December, judged), on this very question. So "Open there: couplings that vary in time in any other way" misstates the record.

**6. Section 4, the join with T2.**
- *[limits] Scope not carried into the bold sentence:* equal loss in all copies, independent large swirls of equal strength, uniform-speed limit, fixed places. Scalar couplings needn't be assumed (finding 4). Section 5 lists only part.
- *[limits] Is a loss at early age "not unharmed"?* Yes as a strict statement: the fluid's loss is exactly zero, and in the uniform limit v is free, so the time 1/(kv) can be made shorter than any life in the trio. No as a statement of size: T2 bounds the first bend only. A small share losing fast gives the same bend and little loss later. "Keeps at most" holds at early age, and says nothing of the exchange over a trio's life or beside a wall.
- *No clash with weak exchange:* the harm is of fourth order, so it doesn't conflict with the second-order demand.

**7. Sorting of known forms.**
- Pairs (Kraichnan) give up the ride: right.
- The largest doesn't carry, gives up weak exchange: right (.7 for .4).
- **White in time: too wide.** Right for a strength fixed beforehand. Wrong for strengths set by averages and age (finding 2).
- **[decides for this line] One strength number: wrong under the page's own demand.** With no losses T0775's process has theta = age and is right at second order at every age and start [H, K]. What its judge found missing (the neighbours' push) is *one order later*. Its second-order miss is another: unequal or decaying losses, where one life per trio gives .18 and .41 of exact at age 1 in my unstirred cases [K].
- **Shared large swirls: incomplete.** Form A gives up closing on pairs *and* the exact first slope (its push into the shared swirl is 1/n of exact: its judge, (d)). It keeps one demand, not two.

**8. Is "at every age" fair?** Fair: it is an exact limit of the fluid, and the choice is owned. With losses only ages up to about a trio's viscous life matter, so nearly constant couplings would be nearly right. It isn't shown that the choice was made for its result. But the page doesn't own four readings that decide the outcome: (i) average over copies and draws, or each one; (ii) one-time or two-time averages; (iii) one list of pairs, or one per kind; (iv) whether the law may know age or strength. Under rule 11 these belong in the list of choices.

**9. Form of the page.** [limits] No forecast and no program, as it says. Nothing fitted, no number calibrated; 1/16 is T2's. The kill sentence covers only couplings that vary in time, while the weak point is the frozen case.

## Known already
Random couplings behind Kraichnan's pairs, the ride as their fault, and the quasi-normal Markovian kind are textbook matter *from memory*; I looked up nothing. The page claims no novelty, rightly. "Kraichnan knew both halves" has no source.

## MAY be said
- "If a copy process's couplings don't know the age, the strength or the state of the flow, and it is right at second order for every trio, start and age, then its couplings are constant in time and equal on the three legs." (Judged twice, for given n.)
- "A short life or a changing sign, fixed beforehand, is wrong at weak exchange at some age."
- "If besides every copy loses equally to the ride, in every draw, and the crossed terms vanish, a like-sized trio loses part of its exchange at early age under a uniform ride, by T2. How much over its life isn't known."
- "Unlike copies meet all three demands as first written; they have free fractions and are no equation."

## MAY NOT be said
- "Closing on pair averages, riding unharmed, right at weak exchange: any two, not three", without the conditions above.
- "Now T2 holds with full strength (kappa = 1 ...)."
- "That door is shut by one demand"; "the couplings can't vary in time at all".
- That white or one-number forms fail weak exchange *in the sense of section 2*.
- "Either something large is followed, or the closure has no process behind it."
- That the harm is large, or matters beside a wall.

## NOT CHECKED
Any paper; novelty; shear and walls for finding 2; the escapes as full nonlinear marches (finding 1 is algebra plus the ride on a fixed trio; finding 3 uses the many-strangers memory equation); T2's 1/16 again (taken from its judge); whether T2 survives couplings right only in the limit of many copies; whether one list of pairs plus copies alike leaves another escape. The page has no script, so `verify_logs.py` had nothing to run. No closed file opened, nothing refused, worktree unchanged.

Ledger: change Ada-0102-11. judged: "yes"; outcome: failed, cause: "claim contradicted" (the no-go). tested: "By hand; the judge's two-kind copies, a noise-and-damping process, ties whose life follows strength." happened: "Given ties right at second order at every age are constant in time (known since Ermenburga-0102-1). The step to 'any two, not three' fails: unlike copies meet all three as written." why: "shown by hand and program: the demand fixes the ride's loss on average over copies, T2 needs it equal in every copy; a white process set by averages and age escapes too, for energies." taught: "Say whether a demand holds per copy and draw or on average, and for one-time or two-time averages." Strike "Either something large is followed, or the closure has no process behind it." open: "Copies alike in every draw with ties that know averages or strength; processes that aren't copies, with shear and walls; size of the harm." proof: this report.
