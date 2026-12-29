JUDGE REPORT  mode=DERIVATION  item=v5 statement 3  commit=6b066e4cee3a20dba032c9c08da2263b65594a64
VERDICT: UNSOUND
The trio table is right and a mean-stress-only back-action does break equal sharing, but claim 1 is false as worded, claim 4 does not hold for the cut with the joint U that claim 6 wants to keep, and claim 6 is asserted, not shown.

Paths are in reports/turbmom_ops/push/v5-size-by-size/page.md. My program: /tmp/claude-0/s/486310496883/scratchpad/alfrun/chk.py. Section 7 has no committed script.

FINDINGS (most serious first)

1. [decides] Claim 1, formula (5), is incomplete twice over.
(a) The page's own second table row contradicts it. b and c change by -A_a^2 E_b E_c: what they lose to the newcomer's response to them. This needs no newcomer energy E_a and is as much first order in the number of newcomers as (5). It is quadratic in C. (5) is second order in the newcomer's gradient, linear in C given U, and cannot hold it.
(b) Even for the part driven by the newcomer: if the small law is nonlinear in C (small swirls act on each other), C = C0+C1+C2 gives <C2> = int U [ <M C1> + 1/2 N''<C1 C1> ]. (5) keeps only the first term. N'' is the second variation of the small law; <C1 C1> is not zero although <G> is.
Toy check (dC/dt = 1 - C^2 + gC, g = +-0.1): exact mean change 0.001249; (5) alone 0.002500; with the N'' term 0.001250.
"A thin slice counts to second order in its amplitude" is what drops (a). With (a) goes "the two-times worry goes away": the missing row needs the newcomer's response and two-time statistics of the small pairs, which a state of pairs C alone does not give. The N'' term can still be built from one-gradient responses, so "not a table for every pair of histories" may survive for the E_a part only.

2. [decides] Claims 4 and 6 do not stand together as written.
U is "the law's own evolution of a small change" of C: the linearised small law, including how a change of C_bc feeds back through the law's own damping and noise. The pair closure uses two separate lines G_b G_c and has no such feedback. So "mended, it is the pair closure" holds only if U is replaced by separate lines, and then no joint evolution is left to keep. If U is kept, the mended cut is not shown to be the pair closure (and by 1(b) it has a further term). Nothing on the page derives either identification.
Also in 4: no calculation shows that putting long-wave-edge couplings into the pair closure keeps equal sharing at like sizes. In a uniform gradient a wave drifts (p and -p), so the three-distinct-leg trio with sum A = 0 is not that object. "Nothing is gained" compares nothing, and section 7's "worse" / "poorer coupling" is not shown by any test.

3. [decides claim 6] "A uniform ride then does nothing, without a frame or a chosen clock" has no equation behind it beyond the trivial case. For equal-time pairs <u(k)u(-k)>, a uniform ride by the newcomer cancels identically in any one-time law; that comes from the equal-time state, not from a joint U. With true couplings (newcomer of finite wave) b and c alone pick up the phase exp(-i(k_b+k_c).V t), which cancels only if a is ridden too. That is not addressed. The gradient's two-time correlation <G(t)G(t')> must also be read somewhere (fixed place or with the fluid) when still larger swirls ride over, and U inherits whatever memory the small law has. Those are a frame and a clock. Committed work where legs meet others jointly still failed slow carrying (push/three-swirl-answer/page.md section 6: 20% lost against 46%). It is a different object, but section 7 does not face it. "It doesn't need the uniform gradient" is untested.

4. [limits] Claim 3: whose cut failed.
Section 4 ("act on smaller swirls as a ride plus a gradient", fe0f91e) says nothing about how the small act back. "Mean stress" first appears in 6b066e4, the commit that kills the cut (git log -S'mean stress'). The second row is not in "a pair law that holds in any gradient" (that law is small-small). It is in the exact step, where the newcomer has noise as well as damping, and nothing in section 4 removes it. So the failure belongs to "back-action by mean stress alone", not to "pair law in gradients, newcomers as gradients".
The table also uses true couplings A_a, A_b, A_c, not gradient couplings, so it does not test the gradient form. My check supports the conclusion there for a held gradient: inviscid linear distortion of a flat (equipartition) spectrum under strain gains energy, +0.024 per wave at t = 0.2 and +0.089 at t = 0.4 (1500 random waves). So the small gain, and by energy the newcomer loses. A newcomer of finite memory I did not compute.

5. [limits] The demand itself. Equal sharing is exact for the loss-free, unstirred net (sum A = 0; Gaussian with equal variances is invariant). A cut claimed for any net must meet it at the end of the filter, whatever order sizes are let in. "Small swirls first" does not excuse it. It is not a test of a cut claimed only for newcomers holding far more energy than what they act on, where the missing row is small.

6. [limits] "The larger swirl always loses" and status "never gives any back" (also "For Ada 17:15") are false away from equal energies. The first row is A_a E_a (A_b E_c + A_c E_b), of either sign: A = (1, .7, -1.7), E = (1, .05, 3) gives +2.01. "Always" holds at equal energies.

7. [minor] "Small only where b and c hold much less energy than a": it is enough that one of them does (E_b -> 0 sends the ratio row2/row1 to 0). Small relative coupling A_a can also do it.

8. [limits] Claim 5. The arithmetic is right: (1/2)^(3/4) = .595. It is the instantaneous squared gradient at cutoff k, with no weight for how long it lasts. With a newcomer lifetime k^(-2/3) as weight, half comes from above .35k. Half is not "mostly", and a ratio up to 1.7 is not "one size". "Where it is worst" is not shown.

9. [limits] Claim 2. Right to second order from a Gaussian independent start: I recomputed both rows, equal and unequal. Unlisted: one common time theta for all legs and both rows (true at equal energies in a pair closure, an assumption away from them). "Exact is zero" is for equal energies only; at unequal energies the two rows are the quasi-normal / pair-closure value, not the exact one.

10. [limits] Choices section 7 makes and does not list: newcomers Gaussian and independent of the small swirls at the start; the source of <G(t)G(t')> (the newcomer's own law and memory) and the place or frame where it is read; which state U is linearised about; back-action by mean stress only; dropping N''; one theta; one-time pairs as state against the whole-memory pair closure it is then compared with (the state is listed as a closure, the clash with whole memories is not); weight and cutoff in claim 5; "one per lag" assumes a steady mean flow (otherwise U depends on t and t').

WHAT THE RESULT MAY CLAIM (words that stand)
1. "In a pair law for the small swirls, the part of their change driven by the newcomers' gradient can be built from the law's linearised evolution; (5) is one term of it. It lacks the law's second variation, and lacks what the small swirls lose to the newcomers' response to them."
2. "For one trio from an independent Gaussian start, to second order, one common trio time: the two rows as printed; at equal energies they cancel, as the exact answer does."
3. "A cut in which newcomers act on small swirls linearly and get back only the mean stress of the response keeps the trio's energy but does not leave equal sharing settled." Failure on paper, unjudged before this report, of that form only.
4. "With separate lines and both rows the trio bookkeeping is the pair closure's. Whether putting long-wave-edge couplings into it gains or loses anything has not been worked out."
5. "For an illustrative k^(-5/3), half of the squared gradient from swirls larger than 1/k comes from waves between .59k and k."
6. "A joint evolution of two small swirls under one newcomer is a candidate to examine. That it handles a ride without a frame or clock is a conjecture."

WHAT IT MAY NOT CLAIM
That (5) is the whole first-order change. That the two-times worry is settled. That "pairs in every gradient plus newcomers as gradients" is dead, or that the claim "like sizes act as a uniform gradient does" was tested: neither the table nor the failure turns on it, in either direction. That the cut fails in a steady main flow, where the gradient picture is exact and newcomers there are not the object of the test. That every pair cut for shear fails. That the mended form is worse than, or equal to, the pair closure. That newcomers never give energy back. Anything about a number for any flow.

NOT CHECKED
Canet, Tomassini and the other papers; prior art for joint two-swirl evolution (claim 6's novelty); sections 3, 5, 6 and their judged reports; a Monte Carlo of the trio (the table is second-order algebra); the gradient form with finite newcomer memory; whether the linearised U keeps energy as a cut with memory; push/system-behind and endless-partners beyond keyword hits; roswitha/marks_card.md (no such path; the file is memory-derived/marks_card.md, seen only as keyword hits). No closed file opened, no benchmark flow solved, repository untouched.
