JUDGE REPORT  mode=DERIVATION  item=v8 hand results on likeliest states  commit=a3c379b  (Osthryth)
VERDICT: UNSOUND as a set. The thermal half of 4.2, the first sentence of 4.4 and "nothing chosen" in 4.6 must be rewritten. The planes argument holds, with conditions.

No script checks any of these hand statements. I rederived them and ran a small program of my own (summary below).

FINDINGS, by item (decides / limits / minor)

1. page 4.1: SOUND WITH LIMITS.
- Inequality right: C_n is convex, holds p*, shrinks with n (Csiszar).
- [limits] "p_n goes to p*" does not follow from the inequality plus "all laws admit only p*": nothing shows the right side goes to 0. One also needs the limit of p_n to still obey the laws (no average leaking out in rare far events). That condition is not named. My argument: on a finite net with every swirl damped and energy-keeping exchange (Lorenz shifted included), the laws for E^k bound the moments, so it holds there.
- [limits] "says how far it has come": no. The bound contains D(p*|r), which is unknown.
- Also needs a finite net, D(p*|r) finite (a plain-volume box must hold p*). Existence of p_n is named.

2. page 4.2: plain disorder SOUND; thermal case UNSOUND.
- nu_i R_i = P/N is right (1/2R_i = lambda nu_i).
- [decides] Thermal: R_i = theta/(1 - 2 lambda theta nu_i). With supply P fixed, quiet flow is NOT allowed. The loss goes into the fastest-damped (smallest) swirl: share .9997 to 1.0000 for N = 5, 50, 500 (nu=k^2, theta=1e-12). Energy is P/nu_max and goes to 0 as more swirls are counted. So thermal rest also depends on how many swirls we count. "Quiet where allowed" holds only where the supply can switch off (e.g. it depends on the stress).

3. page 4.3: SOUND WITH LIMITS.
- <u(t') B(u,u)(t)> = 0 for a zero-mean Gaussian; the linear noisy process meets the pair laws (at t'=t in the forward, Ito sense). The mean law closes near laminar for small agitation. The bound on history cost then keeps the least history at thermal fluctuation level.
- [limits] Needs: finite net; laminar linearly stable AND agitation small against its transient amplification; cost = relative entropy of fluctuation histories against the linear part, mean not charged as a departure from rest. The heading "Pair laws ... don't help" has none of these; nothing is shown where laminar is unstable.
- [minor] "living turbulence costs about E/theta" is the one-time cost; for histories it is a rate of another size (still of order 1/theta).

4. page 4.4: UNSOUND as worded; second half SOUND WITH LIMITS.
- [decides] "Any least-misfit principle whose family holds laminar flow picks it": zero misfit makes laminar A minimiser, not THE one. A family holding any other exact steady state, the true turbulent one included, ties at zero. With agitation on, a sharp laminar state is not an exact solution at all (only nearly).
- Gaussian trials: cross terms do vanish (third moments), leaving |(A-L)u|^2 + |B|^2 (fluctuation part), weighted.
- [limits] "B isn't expressed at all": not among fluctuations; it still acts through the mean balance (<uv>). "Activity is punished" is shown for this family; laminar wins only with no imposed flux or load. Table T2 "no" is a property of the Gaussian family, itself a choice.

5. page 4.5: SOUND WITH LIMITS.
- One resolved swirl, unresolved one at equilibrium: misfit (ldot^2 + W^2 c^2 l^2)/2 gives v = Wc. Confirmed.
- [limits] "c^2/n ... exactly": leading order in c/n. For a linear pair with noise, (c,n)=(1,10) gives .1010; (3,4) gives 2.0 against 2.25. The model is not written on the page. So W = c/n holds for n >> c, scalar weight, this toy.
- [minor] "gap one rung up": only if the disturber's forgetting itself comes from swirls not followed. If it is plain agitation, following both is exact.

6. page 4.6: inequality and variational statement right where the theorems hold; "nothing chosen" UNSOUND.
- [decides] Choices present: the agitation that P1, P2, T2 carry is dropped; "typical starts" means typical in plain volume (the reference S1 counts as a choice); among several attractors, or a tie, which one counts is set by the start or left open. Rule 11 counts "which solution counts" as a choice. Table P3 "nothing" and section 1 line 4 repeat it.
- [limits] "Stable laminar ... ties" holds only if turbulence is a true attractor. If it is transient (a leaky saddle, as believed for pipe flow in short domains; textbook, not checked against a source here), h - sum of positive rates = -escape rate < 0: laminar wins outright, not a tie. "Unstable laminar loses" is right.

7. page 5 and table: "the pattern" is worded WIDER than shown.
- [decides for that sentence] "In finitely many conditions: the reference fills the gap" rests on the judged pair-law result (up to degree three) and an unjudged three-variable screen to degree six. It is not shown for degree four and up on many swirls. "Must sit in the conditions or in the reference" also passes over trial family, weight and followed set, which the table lists. "Not a proof" is said; good.
- "Left to choice": S1 omits which and how many swirls (4.2); S2 omits the same (item 2), and "prefers quiet" needs quiet to be allowed. S3 and P2 "nothing" hold with agitation on a finite net (one steady state); without it several states obey all laws. P3 "nothing" is wrong (item 6).
- [limits] Section 7, "(3) To lose the reference, conditions must be whole joint laws, not lists", contradicts 4.1 and S3 (the full list also loses it). "Must" is not shown.

8. planes 1: SOUND WITH LIMITS.
- Identity right; ln q/r splits into (1,2) and (2,3) functions; q is the only least one.
- [minor] Only if D(q|r) is finite; otherwise every admissible p is at infinite distance and nothing is singled out. That q is the TRUTH needs part 2.

9. planes 2: SOUND WITH LIMITS.
- Right for a local net with causal time stepping: the action is a sum of local terms, and the Jacobian from matching the two sides is constant. My linear chain (8 planes, 6 steps): given one plane's values only, below-above covariance .060; given two planes, 3e-17.
- [decides for "exactly"] The driving is missing from the list. With a FIXED TOTAL FLUX the pressure gradient couples the two sides, and given the same two planes the covariance is .17. The statement holds for fixed pressure gradient or wall speeds. Fixed flux needs more than the list says.
- [limits] "Exact" is for the net. Fluctuating Navier-Stokes without a cutoff is not defined, and a cut in wave number is not local.
- [limits] The pull must include the agitation's own stress across the plane (or give as many planes as the stencil reaches). The no-net-flux condition is a property of any true S and needs no separate entry at fixed pressure gradient. Starts forgotten: assumes one steady state.
- [minor] "its own equations with S as its edge" is over-determined (velocity AND pull); it is a law conditioned on meeting both, not a forward solve.
- [limits] "That is why a push ... failed" is not shown by this argument.

10. planes 3: SOUND WITH LIMITS.
- P[S] = W_b[S] W_a[S] (up to a constant), and carrying W_b through a layer is linear in W_b: right under item 9's conditions.
- [limits] "K_l should carry W_b into itself" is a conjecture, as "should" half says. It assumes viscosity, small-swirl size, outer size and driving drop out. The plane history holds the mean velocity there, so rescaling needs a shift by the velocity difference, which is the unknown. Existence, uniqueness or stability of a fixed point is not shown. Do not say the slope follows.

SAFE WORDINGS
- 4.1: "On a damped finite net, if all polynomial laws fix one state at finite distance from r, the least states approach it whatever r. How close a given n is, is not known."
- 4.2: "Plain disorder gives every swirl the same loss P/N. Thermal rest, at fixed supply and only the energy law, puts the loss into the smallest swirl. Both depend on the count."
- 4.3: as page, plus "finite net, stable laminar flow, weak agitation; pair laws only".
- 4.4: "Laminar flow is always among the minimisers."
- 4.6: "Given the noiseless motion and volume-typical starts, the principle adds no further choice on one attractor; it does not say which of several states counts."
- Pattern: "In the cases looked at so far, the reference decided."
- Planes: "On a local net, at fixed driving, the two sides are independent given velocity and pull on the plane over all time."

WHAT THE RESULTS MAY CLAIM: hints with the limits above; no equation.
WHAT THEY MAY NOT CLAIM: that thermal rest gives quiet flow in a stirred box; that least misfit must pick laminar flow; that P3 has nothing chosen or that laminar only ties; that finite lists are closed in general; that the plane factorisation holds at fixed flux or in the uncut continuum; that a log slope comes out of the fixed point.
NOT CHECKED: the screen (programs/likeliest not run, its table not audited); the papers and their quotes; page 1 to 2 beyond what bears on these items; the archive search and novelty; the judged push/what-is-possible and edge-of-the-possible pages; item 9 for a nonlinear or incompressible net by program (hand only); the pipe-transience and escape-rate facts against sources. No closed file opened. Ran only /tmp/claude-0/s/842283924149/scratchpad/osthryth_work/c.py (seconds, one thread; removed after).
