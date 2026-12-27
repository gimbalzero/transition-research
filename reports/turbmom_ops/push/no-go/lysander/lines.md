# Lines for any proof, floor or "no proof exists" about pair equations (Lysander, MODE=LINE, commit 0fe2ce5)
Written before any card was seen. No line may be changed after the card is opened. Items "C1..C9" are the systems in counterexamples.md; V1 to V7 the versions there.
What I already know: V1 is true, V2 and V3 are false, V4 and V5 are false, V6 is open. So a card that claims V2 to V5 will fail, whatever its style.
**Order:** T1, T2, T3 first (likeliest to kill), then the rest. **Core or form:** a failed line kills the *argument* as written. The core ("pair averages lack what sets the mean near a wall") is hit only
if the *conclusion* itself is refuted for V6, or three proofs built differently fail for the same reason.
**Verdict words:** PASS; FAIL (this step doesn't hold); SCOPE (holds, but for a narrower version, which I then name); NO DECISION.

## Lines for every card
**T1. Which version?** The card must state: class of rules, set of flows or states, quantity, and "exact" or "within x".
PASS: all four written. SCOPE: one missing but fixed by the argument itself; I supply the narrowest reading. FAIL: the conclusion names a wider class or set than the argument uses. NO DECISION: two readings with different truth.

**T2. The proof must break where its conclusion is false.** Run each numbered premise on each system below in which the conclusion, as the card words it, is false. PASS: at least one named premise is false there, in every such system, and the
card's argument really uses it. FAIL: all premises hold in one such system. NO DECISION: I can't decide a premise there. Systems, and what they are missing (the place where a correct proof should break):
| System | Conclusion false for | A right proof must break at |
|---|---|---|
| C3 random copies, frozen J | two-time, squares only, walls, shear, lasting | true signs, slow carrying, or the renaming rule |
| C3b white J | one-time, squares only | the same, or "swirls remember for a finite time" |
| C4 weakly stirred real flow | one-time, true signs, walls | "strong", or "unforced" |
| C5 weak waves | one-time, squares only, true signs | "strong", or "no fast phases" |
| C1 selector | any function, steady answer | a restriction on what may stand in the rule |
| C2 history | two-time, any function | the same, or "one instant only" |
| C7 carried heat | a carried quantity, walls | "swirls act on themselves" |

**T3. Does a premise contain the conclusion?** For each premise ask: replace it by "the third averages aren't a function of what the rule sees" (or "the answer can't be found from pairs"). PASS: the premise can be stated, and checked, without
speaking of closures. FAIL: it is equivalent to the conclusion, or true only if the conclusion is. NO DECISION: not shown to be independent; the card must say how one would check it.
Also: "nothing fitted" must not be used as "no function that depends on the flow's parameters".

**T4. States, steady states, unforced wall flow.** Every existence step says where its states live: (a) any start; (b) steady, stirred; (c) steady, unforced, between walls, mean from the momentum equation.
PASS: the conclusion is claimed only for the level shown. SCOPE: shown at (a) or (b), claimed at (c): cut back. FAIL: the argument needs *two* steady unforced states with the same nu, walls, R, U and different N: impossible, by N = -(LR + RL^H).
With stirring: the twins must have the same stirring, and the rule must be told it, or the gap may be the stirring's. A force that knows the swirls' phases can produce any N and proves nothing about unforced flow.

**T5. Is the floor met by an empty case?** Put in: zero stress; zero exchange; N = 0; laminar; weak stirring (C4); equal feeding; mirrored twins; one twin a renaming of the other.
PASS: the floor is a positive number or formula on a stated, non-empty set with -<uv> and exchange not zero, and goes to zero in these cases. FAIL: it claims a positive floor in one of them. SCOPE: "positive" is shown but no size:
it is then "not exact", not a floor. A relative gap where production or exchange is under 1% of the total loss counts as empty.
A numeric floor must exceed 10 times the error of its own calculation and hold at two resolutions within 2%; otherwise NO DECISION. For the *mean flow* the floor must be in U, slope or friction: a gap in N counts only with the step from N to U shown.

**T6. True signs and random signs.** PASS: each statement about twins says "a rule that serves both", and nothing about the true signs follows unless the step uses an exact law of the true signs and I can name it. FAIL: "pair equations can't be
right for the fluid" drawn from a twin with other signs. SCOPE: "can't be derived from squares alone" (the judged wording). Check too that the twin isn't a renaming (product of signs round every closed ring; u -> -u), and whether it breaks slow carrying.

**T7. The mean answers.** Does the argument let U change with the closure? PASS: U fixed by the momentum equation, or the claim is for given U. SCOPE: given U only. FAIL: a floor at given U is carried over to friction or slope without the step.

**T8. Limits taken.** Order of large time, many swirls, small nu, small stirring, high speed: PASS if stated and used in one order. NO DECISION if exchanged without comment. FAIL if I find a case where the order changes the conclusion.

**T9. Algebra.** I rederive each decisive step, and compute the decisive number two ways. Identities: residual under 1e-9 relative on 5 made-up nets. One clear violation (over 1e-6, not rounding) is FAIL. In between: NO DECISION.

## One line for each sort of equation
**E1. Any function of R and U, one-time.** For the steady answer: FAIL for every impossibility proof (C1), unless the class forbids something C1 uses; the card must say what. For all start states: PASS if it is the reversed twin or as strong.
**E2. Squares only.** The proof must treat a rule that also knows walls, nu, U and the size of every true coupling. For the *one* fluid this rule isn't blind, since the fluid's signs are fixed. PASS: it shows a miss for the true signs, and breaks on C3 and C5.
SCOPE: it shows a miss for one of two sign sets only. FAIL: it claims V6 from V7.
**E3. Two-time.** Must say whether the rule knows the full history, or uses it in a named form. Full history: FAIL (C2). Named form, response included: must break on C3. "Two times add nothing to one": FAIL unless proved, since dR(t,t')/dt gives N.
**E4. Knows geometry and forcing.** The proof must survive if the rule is told walls, nu, G, rotation and the average stirring. PASS: yes. FAIL: twins differ in something told. "One rule for every flow" isn't broken by dependence on these. If the
card forbids that dependence it must say so, and why the project would accept it (the exact L already holds walls, nu and rotation).

## Lines for "no such proof exists, because ..."
**X1.** It must name the class and version. PASS: an explicit rule that meets the wording, or a proof that every premise set of a stated kind has a model in which the conclusion fails. FAIL: "nobody has found one", or a counterexample from one version used on another
(C1 on V6; C3 on true signs). **X2.** The example must meet all judged demands the claim lists, not just the convenient ones (energy, possible averages, a steady answer that is turbulent, unique). A demand not met: SCOPE. **X3.** "The claim is
empty for any function" is not "pair equations work": a card that offers it as support for a written-out form FAILS.

## Would these lines kill a proof that is known to be right?
Tried on two:
1. *The reversed twin (V1: no one-time function serves all start states; C9), known right.* T1, T3, T5 (floor |N|, zero when N = 0), T9 pass. T2: it must break on C3b, where a one-time rule is exact. It does: "some allowed start has N not zero" is false
   there, since starts are independent of J. T4: my first wording asked for steady unforced states and **would have wrongly failed it**. Changed, before any card: level (a) is a PASS if only (a) is claimed. T7: at the start U is given; it would fail as a floor on friction and isn't one.
   T5 also first asked for a floor in U; that too would have failed it. Changed: only cards that claim a floor for the mean flow need that.
2. *The judged family with slope kappa/c (round_4_proofs A), known right for its listed laws.* It is no statement on closures. T2 first said "must break on every system in the table"; its conclusion isn't false on them, so that **would have
   wrongly failed it**. Changed: only systems where the card's own conclusion is false count. T3 passes (each law is checkable alone); T8 passes with the judge's conditions (viscous and outer layers). E2 leaves it alone, since a closure that holds the coupling squared gives kappa/c too.
Line by line, risk of a wrong kill: T1 none (it only narrows). T2 low, after the change. T3 medium: a short proof can look circular, so the test is "checkable alone", not "sounds alike". T4, T5 low, after the changes. T6 low: a proof through an exact law of
true signs passes. T7, T8 low (SCOPE or NO DECISION first). T9 none. E1, E3: a right proof can't exist for the forbidden cases, since C1 and C2 are explicit (C2 for truncated flow; C1 if long-time averages exist). If a card attacks that existence, E1 is NO DECISION.
E2 low. E4 medium: a proof about rules that are *not* told nu may be right; then SCOPE. X1 to X3 low; tried X1 on C1 (V3): passes.

## Per idea, at the end
ALIVE: some version with walls and swirls on swirls passes T1 to T9. PARKED: only V1 or V7 passes; missing is the step to unforced wall flow with true signs. CORE DEAD: only as said at the top.
Data and spread: no measurement enters. The only spreads are rounding and resampling on made-up nets, as in T5 and T9. **Not covered:** novelty; whether a sound result is useful to the project.
