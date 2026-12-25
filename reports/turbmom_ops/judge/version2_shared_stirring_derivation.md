JUDGE REPORT  mode=DERIVATION  item=memory/route_1.md  commits 77647241, 3b5bdc64 (operators page), 69eed84f (gap)

VERDICTS
- Second-order operator, shared terms: SOUND WITH LIMITS
- Statement 1 (carrying): SOUND WITH LIMITS
- Statements 2, 3 and the withdrawal of 2: SOUND
- Statement 4: zero source SOUND; "form (b) is out", "fed by their neighbours": UNSOUND
- Average acts through <Λ²>, scalar example: SOUND
- "Spreading, not ending" and "one flow against average": UNSOUND
- ρ = 1.05 and 2.39: SOUND WITH LIMITS
- "Twice as fast as Kaneda": SOUND WITH LIMITS
- Main-flow turning = turning of large swirls: SOUND WITH LIMITS
- Gap note (69eed84f): SOUND WITH LIMITS (real for straining, nil for turning)
- Operators page, sections 1 and 2: inequality SOUND WITH LIMITS; conclusions from it UNSOUND

Overall: UNSOUND as written. The two numbers survive; two inferences do not.
Both logs reproduce exactly. My programs: own.py, own2.py, own3.py here.

FINDINGS
1. (decides) Equal triads are not "fed by their neighbours". Turn an equal triad half a turn about one member: the other two change places. For any round T symmetric in its members, every component is then minus itself. So T, not just the source, is exactly zero there, always. My check: the averaged action on the source at the equal triad is zero to numerical error (7e-6 straining, 2e-11 turning; 0.76 and 0.68 with one side 10% longer).
2. (decides) So form (b) is 0/0 at that point, not something/0. By symmetry numerator and denominator vanish in the same pattern, so the ratio has one limit from all directions. For large swirls I get about 2.6 (straining) and 2.67 (turning), smooth nearby (2.4 to 2.9 at 10%). Statement 4 does not rule out (b). It also does not show (b) is good. "Only form (a) is left" and "no triad has a time of its own", as a consequence of losing (b), fall.
3. (decides) The weakening does not come from averaging over flows. The hand-down is already summed over directions. For ONE fixed gradient, no average over flows, I get 7.241; the page's formula 1.064 S:S + 2.391 W:W gives 7.241. One flow weakens its hand-down just as much.
4. (decides) For turning, "spreading, not ending" is wrong. On a round T the averaged action stays at each triad: each helical component (signs s) fades at second order with (2/3)|s1 k̂ + s2 p̂ + s3 q̂|² <W:W>. This agrees with the exact motion to 2e-6. It is loss of step, never negative, with nothing moved to other sizes or shapes. For straining, spreading is right.
5. (limits) ρ by my own route (own tensors, closed domain, no upper edge): straining 1.063, turning 2.390. So the failed 2% check does not harm them; blaming the cut edge is consistent with this. The mark stays failed.
6. (limits) Weight: five smooth choices of θ give straining 1.060 to 1.067 and turning 2.31 to 2.45. A sixth, 1/(smallest)^(2/3), gives 2.78 for turning; its straining value was numerically unusable. All use T = θ times the round source with k^(-5/3); no other shape of T was tested.
7. (limits) Kaneda: 3 x 8/15 is right (rederived). Same units, same t²/2 coefficient, same start. Not the same object: his is a memory factor equal for all triads, ours a flux-weighted change of T. "Twice as fast" is a ratio of 2.2 in curvature, about 1.5 in time. His 1.6 is itself 0.6 straining + 1.0 turning, so turning is the larger part there too; the page's contrast misleads.
8. (limits) Operator: right for a stirrer that is Gaussian, independent of T and given in advance. Reaction on the stirrer, and pairings in which the stirrer is one of the three, are absent; both matter at like sizes. Cancelling needs the same w_m in all nine terms.
9. (limits) Turning, main flow and large swirl: same exact operator per flow, and the same second-order fall of the direction-summed hand-down. Not the same afterwards: a main flow has one lasting axis, a first-order effect, and fixed strain-turning products. The sameness was the route's starting premise, not a finding.
10. (limits) Gap. I had noted, before reading the message, that the strained R and the still-acting source were left out. I had not computed it or judged its weight, and nothing committed shows this. The gap is real for straining: T moved alone 1.06; R strained for the same time as well, 2.29 (an illustration, not the full effect). Sign there: more weakening. For turning it is exactly zero, since a round R stays round: the note is too broad. For T given at the start and the gradient switched on then, the source enters only at t³, so ρ stands as defined.
11. (minor) Statement 2's "a fifth" compares parts of a random gradient not normalised alike. R is unmoved by turning at all orders, not just first.

OPERATORS PAGE
- Section 1: "if and only if" is right where the other linear terms do not change under the shift (no walls across it, no sheared main flow). A frozen stirrer also works if it does not vary along c. "It doesn't if w_m belongs to m alone" is too strong: a time taken along the fluid's path is also blind to carrying.
- Section 2: Schur, the mean inequality and the ±a average are right for a frozen stirrer on N fields; via the determinant also for a varying one. They need a finite truncated space, equal energies, no viscosity.
- It does not support "a proof that its members don't" or "only because different stirrers send it different ways". It bounds a sum over all starts, not one σ: a traceless example shrinks one start to 6e-6. With unequal energies the floor is N times the geometric mean, which can be far below the start. T can also leave the size being read while its total is kept. With viscosity, <k²> is over all kept modes, so the floor vanishes as the cut is raised.
- "I can't show that it settles" is right. "Growth is the rule", used against the cap, is not shown.

WITHDRAWALS
"Turning costs nothing": right. "Longer memory, lower Ko" has lost its ground for large swirls: right; the opposite is not shown. "Can't end their grip": too weak, since it is kept for single flows, where the hand-down also falls. Form (b): too strong.

WHAT IT MAY CLAIM
"To second order in a uniform, constant gradient acting on T = θσ(R) with round R and a k^(-5/3) range, the direction-summed hand-down falls by (t²/2)(1.06 S:S + 2.39 W:W), in each single flow and on average, R being held round. The corresponding coefficient in Kaneda's theory is 1.6 against 3.4 for S:S = W:W = 1. Plain carrying cancels at this order when all nine terms share one w_m."

WHAT IT MAY NOT CLAIM
Anything about real turbulence: this is second order in a chosen start. No Ko, C1 or C2; no loss rate; no later times; nothing on swirls of like size; not that (b) is excluded; not that averaging causes the loss; not that turning only moves T.

NOT CHECKED
large_as_main_flow.md beyond its gap section; section 3 and 4 of the operators page; prior art; the bench's Ko values; Henrike's program (page read only); verify_logs.py (I ran copies of the scripts and compared logs); form (b) with finite stirring waves.
