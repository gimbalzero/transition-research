JUDGE REPORT  mode=DERIVATION  item=`push/between-nets/`  commit=43ba4628  (Walburg, 28 December 2026)

# VERDICT: SOUND WITH LIMITS in the main result, after one exclusion the statement doesn't print. UNSOUND: "every term" with means included, and "slaving carries nothing from low order to high"
For connected joinings without means, "every order" is right; the step the page leaves open closes by hand. It is uniqueness of a series, on made-up nets, for rules told whole histories. It gives no closure.
[H] by hand, [K] own program, [R] replayed.

## (a) The survivor (2): SOUND WITH LIMITS
- **A rule, locally:** on one trio dR'/dQ has singular values .68 to 1.37; the pair balance holds to 3e-16 [K].
- **The three arguments against the earlier counterexample don't touch it** [K]. Turned copies: T' turns back to 1e-16. Unstirred swirl: T' over the weak form .994662 at c = .05, as exact. Fast swirl, own energy varied 350 times: T' equals the exact T to all printed digits.
- *Each row of its table* is kept [H], possible R only near the exact rule.
- **[limits] Missing from the table,** though the earlier ruling lists them: second order in time after a start (kept [H]); the sign of sum b^H T (not settled).
- **[decides "finitely many conditions"] Repeated slaving breaks the six-value member.** Let m1 follow pq, m2 follow m1 r, and so on, each fast and too weak to act back. The n-th energy is then a known Gaussian average and goes as s^2n [H; K for n = 2]. So sum w s^2n = 1 is needed for *every* n; the six-value w gives 1.000123 at n = 4 and 3.7 at n = 20. The flat member passes, so line 1 stands through it alone.

## (b) Weights: SOUND. "Slaving and copies carry nothing": UNSOUND
- Non-negative w with moments 0, 2, 4 equal to 1 forces s² = 1; s = -1 gives the same answer [H].
- Copies: right. **Slaving: wrong when repeated;** it fixes some terms at every order.

## (c) Equation (3): SOUND WITH LIMITS
- Exact [H] if U starts Gaussian, moves by its own linear law and is independent of the rest at the start (not stated). The limit is legitimate at finite time: U pays the energy, so M may be anything. Settled states also need that a frozen U makes nothing grow without end.
- **[limits] It binds rules told L(t) history by history,** given a start or a stirring. A settled rule T(R, L, A) can only be asked about a frozen U.
- **[limits] In a fluid M isn't free:** only very large swirls come near being passive, and geometry fixes their M. (3) is a demand on a rule *for all nets*.
- (2) breaks it beyond rounding: 8.31e-8 at V = 1 in 40 digits [K], as printed.
- **[minor] Two flat-weight rows are wrong** (120 points don't resolve the average over x): V = 1 gives +3.9e-7, not -1.5e-6; V = 3 gives +1.7e-9, not +2.6e-6. The largest break is 3.5e-6; the conclusion stands.

## (d) The statement: UNSOUND as worded, SOUND WITH LIMITS for connected joinings without means
1. **[decides] A joining escapes.** "Its A slots become M's" fails for a line joining two slots of the *same* A: a passive U never pushes in pairs. At three couplings one of 60 joinings stays free, even with a group of two; all three of its R lines are of that kind [K]. It is a product of three means; such products escape at every order [H]. `nets.log` shows this "1". By the page's own test line 3 falls for nets with means. In a channel the mean fed by the stress is such a term: its equation must be given separately.
2. **Independence holds at every order,** for cut joinings and energy-keeping couplings too [H]. Give every line its own swirl, and each trio three coefficients with zero sum. Without means a trio needs at most two of them, since the lines without R form trees or single loops. So the product of coefficients and R's belongs to one joining alone. Take one R line, with its L's, as U: that joining's error must vanish. Multiplicities are positive, so nothing cancels. *Check* [K]: own counts 11, 76 and, at **five couplings, 220**; one frozen U fixes all 220, on nets of 4 + U and 5 + U.
3. *Lines ending on one open leg* leave n-1 couplings, a pair average; it follows through the pair balance, which must be said. Varying L(t): same argument [H]; the programs use constant L. Stirring and settled forms aren't in the class.
4. *Conditions.* (i) excludes settled rules. (ii) means every linear change: a rule told the energy form separately isn't covered. (iii) strikes joinings with R^-1, and everything without a power series. (iv) is strong: it hands over the whole random linear problem. **[limits] One is missing:** an uncoupled swirl changes nothing. Without it weights may depend on the net's size, and the smallest nets have no room for U.
5. **`nets.py` and `nets2.py` do check** the cut step, at one and three couplings, constant L, no means. Part (b) takes lower-order averages computed directly, pair averages at second order included, not "the first order as only input".
6. **More than a tautology, modestly.** That the exact flow obeys (3) is trivial; that no other *series* does isn't. It says nothing on the sum.

## (e) What follows for closures: SOUND WITH LIMITS
- Inside the class "breaks (3) first at order n" and "first wrong at order n" are one statement. It names no cause and ranks nothing: (2) breaks it by 1e-7.
- (iii): finite when a swirl is empty is natural. A power series in the exchange is a restriction, not physics.
- Self-consistent sums (pairs, three-swirl answer) don't escape: their series is in the class. Settled rules, square roots of the coupling (F), rules without a series and rules for one fluid do. The page doesn't sort B, F or glue by this.

## (f) Hidden fast swirls: SOUND
Own solver, fast loss D finite, k = 1 [K]:

| D | 25 | 50 | 100 | 200 | page, limit |
|---|---|---|---|---|---|
| pairs, set 2 | .615 | .603 | .596 | .593 | .590 |
| pairs, set 4 | .569 | .557 | .550 | .547 | .544 |

True flow, sets 2 and 4: .609 and .610 at D = 25, .592 and .588 at D = 100 (error about .001 to .002); limit .5835. Both sets give one slow law [H]. The pairs' gap is real.

## (g) Table: mostly earned
Series sizes replay; first wrong terms are right for one frozen swirl; B's x with losses rests on `push_where_miss_audit.md`. Covariance is by reading; O4 and glue, slaved, are unjudged. **[minor]** "None passes (3)" isn't earned for glue ("not worked out").

## (h) Page and programs
All five logs replay [R], but for times and a warning. *Not owned:* means missing from the statement; constant L; independence of U at the start; energy as given form against "every change of basis".

## May be said
- "The demands listed before don't fix the exchange: averages of exact answers over the coupling's strength, with a weight invisible at every order, keep them (by hand; partly tested on small nets)."
- "On made-up nets, a rule for all nets that has a power series, is right for every linear motion and lets a passive swirl be counted as mean flow has the exact series at every order, for connected terms without means. This gives no sum and no closure."
- "Pairs with their own memory give two answers for one slow motion, depending on unseen fast swirls."

## May not be said
- "Every term" or "the whole series" without "connected, no means".
- "Slaving doesn't link orders"; "finitely many conditions on w".
- That (3) binds a closure made for the fluid, or a settled rule beyond frozen swirls.
- That a closure is bad, or how bad, because it breaks (3).

## Not checked
Papers, novelty; "provable" for lossless nets; glue; waves, walls; whether (iii) is needed against R^-1; theory book read in part. `verify_logs.py` can't take .txt programs: I ran copies. Nothing refused, no closed file opened, repository unchanged. Programs here: `fam.py`, `break.py`, `flat.py`, `means.py` (needs the page's `nets.py`, `nets2.py`), `indep.py`, `indep5.py`, `pairs.py`, `true.py`.
