# Few payers as the normal case: five ways (Gisla, 1 January 2027; paper only, no run, unjudged)
**Plain words.** Few payers are harmless as long as the payers are drawn: then each kick is paid, however few (K, P). What broke is the
next step, averaging how payers trade with *each other* (R). Mending that is way 1. Ways 2 to 5 ask what a few payers with the streak are,
and how endless turbulence could be made of such units. Every "exact" below is algebra by one hand, unchecked.
Notation: U streak, v payers, N the true trio coupling, K/P/R as in stock.md. Searches: tools/tried.py (words under each way).

## 1. Strangers only after the ride is taken off
**Claim.** Payers on different streaks are comparable only as seen riding with their own streak; there they meet as strangers.
What a streak does to them that cannot change their energy is carried exactly; only the rest is averaged.
**Form A (copies).** Split each copy's streak-to-payer operator into its antisymmetric part A (no energy) and symmetric part (trade, kept as is).
dQ/dt = A(U) Q,  v = Q w. Join copies in w, by one random sign per *block of trios that Q mixes*, with coupling N.
**Form B (averages).** C(t,s) = <w w*>, G the answer in w, eta = -NNGC. In each copy
  dv/dt = L(U) v + [trios holding U] - Q(t) int_0^t eta(t,s) Q(s)^T v(s) ds + Q(t) f(t).
**Why.** For a uniform sweep or rigid turn, Q^T N(Q.,Q.) = N, so the copy's U drops out of the payers' trade, exactly. On Wiborg's ride net the
two crowd trios together are z(x1x2+y1y2), unchanged by a common turn: one sign for the *pair* gives every spread the no-ride answer (the judge's figures at a common U = 2: one table .437, flow .439, a sign per trio .804).
**Choices.** Antisymmetric part: forced (unique). Blocks: forced when Q is a symmetry. Which tensor joins when it is not: **nothing** (N taken).
Strangers, and the kept set: nothing, as before. **K** yes. **P** yes (any orthogonal Q leaves N's sum rule). **R** yes for symmetric rides only.
**Weak:** a streak varying across the span is not a symmetry; the size of the leftover is unknown. **Closest:** Ada-0101-12 (no co-riding);
Ada-0101-1 and T1029 (paths for pair averages); T0936 (right for symmetric rides, false for lopsided). "riding frame" found no such join.
**Kill test.** Wiborg's net with the second pair turned twice as fast as the first (no longer a symmetry), spread 2, against the truth: no better than plain join = dead for real rides.

## 2. The streak rides in a landscape its payers make
**Claim.** All a streak needs from its partners is how much energy they would hold after it has turned them so far.
**Form A (partners without own life; exact, any number).** For U' = sum g x y, x' = -gUy/2, y' = -gUx/2, and z = int U:
  z'' = -V'(z),   V(z) = sum_i [ (x+y)_i(0)^2 e^(-g_i z) + (x-y)_i(0)^2 e^(+g_i z) ] / 4 = the payers' energy.
A particle in a hill: every kick is paid, no average, no Gaussian, and V is a sum of few exponentials when payers are few.
**Form B (living partners).** The two amplitudes p_i, m_i of each payer move by shear, viscosity and (way 1's) strangers' drain and noise, whole memory; V(z,t) breathes.
Many partners may be replaced by n effective ones with the same moments of g (Gauss quadrature); n is refined until nothing moves.
**Choices.** Form A: none; start law is data. Form B: payer-to-payer closure (nothing). **K, P** yes. **R** exact in A (none to lose); B as way 1.
**Weak:** A covers partners that neither act on each other nor are sheared, which no real flow has. The quadrature is exact only there.
**Closest:** Ermintrude's S'' = p cosh S - h sinh S (her page's one-pair case, here for any couplings); Theophanu's form D (identical partners). Not new mathematics.
("Lanczos", "effective partners": no hit on this.)
**Kill test.** Two unequal pairs plus one payer trio by hand to t^6: if V's form cannot be kept and no small n reproduces the exact series, B is empty.

## 3. Each streak has its own purse
**Claim.** Kicks are as strong as what the payers still hold; with nothing else known, streak and payers share evenly what this unit has.
**Form A (forgetful).** Unit of n real variables, energy E:  dU = -g U dt + sqrt(2g (2E - U^2)/(n-1)) dW.
Stationary law (2E-U^2)^((n-3)/2): exactly U's law on the sphere, for every n >= 2. Mixed over a Gaussian start's E it stays Gaussian: **equal sharing holds with one pair**
(the rule given the kick had .568). n large: ordinary drain and noise. Shear and loss move each copy's E by its own S uv and friction.
**Form B (whole memory).** U = sqrt(2E) sin h (negative payer energy impossible);  h' = f(t)/sqrt(2E) - int_0^t eta(t,s) tan h(s) ds,  eta, f from pairs.
**Choices.** Energy only conserved: a physical claim (a second invariant shrinks the shell). g from pairs. n for unequal payers: **nothing**.
tan h in B (any odd function with slope 1 fits the small end): **nothing**, and B's invariant law is not shown. **K, P** yes. **R** not addressed inside the unit.
**Closest:** Bertrada's judge report, section 2, gives Form A at n = 2 as a way round the no-go; T1034 (equal sharing, kicks on total energy; parts did not share).
("purse": no hit.) **Weak:** at n = 3 one trio's truth lies on an ellipse (two invariants), not on this sphere.
**Kill test.** Bertrada's net I from U = 0, exact draws against form A with n = 6, no fit of g (take pairs'): does <U^2>'s late value match the sphere's?

## 4. Payers pass through
**Claim.** Shear carries the partners' wavenumbers off, so a streak meets a given few once. Many-ness is in time, not at one instant.
**Form A.** Partner labels drift: k_y(t) = k_y - S k_x t.  U' = L U + sum over labels N v(t) v(t), each pair exact with the streak from its far past (viscosity ends it; no cutoff),
  dv/dt = L(t) v + [trios with U] - int eta v + f.  The flux of labels is fixed by S k_x and the box: no rate is chosen.
**Form B.** If one visit changes U little: U' = -int H(t,s) U(s) ds + F, with H and <FF> summed over visits from the exact sheared pair (second order in U).
**Choices.** Waves with k_x = 0 never pass: they are kept (forced by the shear, not by us). Drain and noise on visitors: pairs (nothing).
**K, P** yes (form A). **R** within a cohort; across cohorts strangers. **Weak:** in a narrow box few cohorts overlap; Form B loses P in one copy.
**Closest:** Ada-0101-4 (same border as signs: .52 of the energy), Ada-0101-9 (all three legs sheared: trio average grows), T0880. ("pass once", "meet once": T0671 only.)
**Kill test.** By hand, one sheared pair and a held streak, no viscosity: if what the pair has taken from the streak does not settle as t goes to infinity, there is no "visit".

## 5. Every wave is a streak in its turn
**Claim.** No wave is special. Each lives with its handful, and knows its partners' other meetings only as drain and noise.
**Form A (population).** For each size keep many drawn histories. A unit = one centre + n partner pairs drawn whole from those sizes, true trios and signs among them;
their outside trios: eta, f of the population. Centres are returned to the population; iterate to consistency. n refined until nothing moves.
**Form B (averages).** P[v_k path] ~ Gaussian start and noise x int prod over the unit's trios of P_out[partners] delta(unit equations): the cavity equation for trios
(known for spin nets; from memory). Non-Gaussian waves, full two-time memory.
**Choices.** Which trios enter a unit: weighted draw, **nothing** forces it but the limit n -> all. Partners treated as independent outside the unit: the claim.
**K** yes. **P** inside a unit; between units only on average, and that is not shown. **R** inside a unit; way 1's frame outside.
**Closest:** T1001 (groups of 3 overfeed; memory needs rings), T0774, Vivienne-0101-7, T0733 (rings do not cancel). ("tree cavity": T0742 only, other matter.) Cost high.
**Kill test.** A 12-wave net with exact draws: the unit's energy account summed over all centres must close; a drift that n = 2 and 3 do not shrink kills it.

## What would join them
1 is a repair of the record's last form; 2 is the exact core it can be checked on; 3 needs no payers' detail; 4 asks whether the payers are few at all; 5 removes the border.
