# Reply to Euphemia and Ambrosia (Valerian, commit 33ac4a3, 2026-12-26)
Labels: [P] proved here; [N] checked numerically; [A] argued; [E] Euphemia's or [Am] Ambrosia's test. One small check of mine: `d_number.py` and `.log`, 2 seconds. I knew Ambrosia's shear numbers when I chose the repair in B1; the choice doesn't use them, and I computed none.

**In five lines.** Both tests are right in nearly everything, and I give up three sentences that carried weight: "must be singular where a swirl is absent", "the cap is idle on all settled weak states", "D1(b) is cheapest".
Theorem A comes back shorter and stronger, as a gap that needs no smoothness premise. Theorem B shrinks to fixed couplings, but there it is now a full clash. Theorem C becomes a criterion that a form can be tested by.
Between walls a number for the carried swirls **does exist**: the largest singular value of the memory. But the demands don't single it out, so it is a choice. W is possible, fades with a bound, and is parked: too dear, one choice too many, and no decision in shear.

## A. The clash, point by point
| Euphemia, section 10 | Answer |
|---|---|
| 1. P4', and only P4 reaches the empty start | **Accepted.** I drop P4 as a premise and state what is left as a gap (below). My sentence that in real settled flow "N does change by a finite fraction" is wrong and withdrawn: the unsettled N changes, through the average of three |
| 2. "must be singular", "cap is the price" | **Withdrawn.** The test object breaks nothing but P4. What must happen: scaled N changes by a fixed amount between an empty swirl and settled states as near to it as one likes, once motion is weak. A cap is one way |
| 3. "Idle on all settled weak states" | **Withdrawn.** My proof needs R = ∫e^(Ls) Q e^(L^H s) ds at leading order on every leg. An unstirred leg has R_a of order e², fed by N, and then the inequality fails. Right: idle where every leg is stirred |
| 4. Theorem B | **Accepted**, narrowed to Gam that doesn't depend on averages; there it is a clash (below) |
| 5. "All known processes" | **Withdrawn.** W0 and W1 have operators in the noise and white signs; one kernel Gam per trio with Gam(t,t) = 1 excludes them. So does the test-field model |
| 6. Theorem C for X that depends on R | **Accepted.** Restated as a criterion |
| 7. "Cheapest" | **Withdrawn.** P1, P3 and P4 weren't priced on one bed. A list without order |

### Theorem A, final form [P]
**Setting.** Finitely many waves, or finitely many shapes between walls. Mean flow, walls and L fixed; all modes of L decay. A trio (a,b,c) with couplings B_a + B_b + B_c = 0 in energy. A *rule* gives N = N(R, Q, z): present averages R, stirring Q, extras z.
Extras are allowed if they can take their settled values while R_a = 0 (rates, memories, averages of pairs). The average of three swirls isn't such an extra: R_a = 0 forces it to vanish (Cauchy-Schwarz).
**Assume**
- (1) *Possible:* from every start R >= 0, the solution of dR/dt = LR + RL^H + Q + N keeps R >= 0.
- (2) *Right in weak settled flow:* with white Gaussian stirring e q, q > 0 on every leg, and R = e R0 + O(e²) the settled state, N/e² -> N2[R0] as e -> 0.
- (3) *Not parallel:* L_b b = l_b b, L_c c = l_c c, and the push p = B_a(b,c) isn't zero or an eigenvector of L_a.

**Claim.** Put R* = bb^H + cc^H (leg a empty), q* its stirring, T = -(L_a + l_b + l_c)^(-1) p, and

    lam = sqrt( |T|²|p|² - (Im<T,p>)² ) - Re<T,p>  > 0.

For every e > 0 and all allowed z:   || N(eR*, eq*, z)_aa / e²  -  N2[R*]_aa ||  >=  lam,
while on settled states that approach R* (first e -> 0, then q_a -> 0) N_aa/e² tends to N2[R*]_aa. **So the scaled rule jumps by at least lam between the empty swirl and settled states arbitrarily near it.**

**Proof**
1. *Settled states reach R*.* Take q = q* + d·1, d > 0. Then R0(q) = ∫_0^inf e^(Ls) q e^(L^H s) ds is linear in q, so R0(q) -> R0(q*) as d -> 0. With q* = -2Re(l_b) bb^H - 2Re(l_c) cc^H one has R0(q*) = R*. Both factors are positive, since the modes decay.
2. *N2 there.* N2 is a quadratic polynomial in R, so continuous. By (2), N/e² -> N2[R0(q)], and this tends to N2[R*] as d -> 0. That is the second half of the claim.
3. *Its value.* sigma has three products: R_b R_c, R_a R_c, R_a R_b. At R* only the first is there. Along modes b and c it moves as e^((l_b + l_c)s) e^(L_a s) p; the integral is T. So N2[R*]_aa = pT^H + Tp^H.
4. *Its lowest eigenvalue.* On the span of p and T, the matrix has trace 2Re<T,p> and determinant (Re<T,p>)² + (Im<T,p>)² - |T|²|p|². The eigenvalues are Re<T,p> -+ sqrt(|T|²|p|² - (Im<T,p>)²). The determinant is negative unless T is parallel to p (Cauchy-Schwarz).
   T parallel to p means (L_a + l_b + l_c)p is parallel to p: excluded by (3). So the lowest eigenvalue is -lam < 0. Let f be its unit vector.
5. *The door.* Start at eR* with stirring eq*. Since R_a = 0 and Q_a = 0, f^H R_a f starts at 0 with rate f^H N_aa f. By (1) it can't go negative, so f^H N_aa(eR*, eq*, z) f >= 0 for every e and z.
6. The difference in the claim, taken along f, is at least 0 + lam. QED.

*What it doesn't say.* Real flow has no such jump at fixed memory: at the empty start its average of three is zero and grows. So a rule of present averages misses, at this start, something that real flow carries. The start isn't settled; (2) alone says nothing about it.
The jump may be smooth at any fixed strength, as the test object shows. Homogeneous shear: choose waves that shear doesn't move (k_x = 0), or walls. *Numbers between walls:* section 2 of the card. The starred entry is explained by Euphemia: both values are right.

### Theorem B, final form
**Fixed couplings between many copies** (at the level of counting): D_a = Gam b_a² C_b C_c, S_a = Gam (b_a b_b g_b C_c + b_a b_c g_c C_b), with one kernel Gam(t - s) per trio that depends neither on averages nor on the stirring.
1. If the exact weak settled answer (assumption 2) is asked for every viscosity, then Gam = 1 [P]. *Proof.* At leading order the trio time is ∫_0^inf Gam(s) e^(-rs) ds, and it has to equal 1/r. Changing the viscosity moves r through an interval. Two bounded functions with the same Laplace transform on an interval are equal.
2. With Gam = 1, a held uniform swirl velocity V gives g = J1(2kVt)/(kVt) and like-size memory at most 0.694/(kV) if all three swirls are equally fast. Exact N is unchanged by V. [P in the limit of many copies; N by three programs]

So D1(b) + fixed couplings + D3(b2, c) clash. If Gam follows the averages, no clash is proved. Euphemia's moving couplings pass D3c and give up D4 and exact D3b2 at middle V. Nothing wider is claimed.

### Theorem C, final form [P]
Let a held uniform swirl velocity act on R as -(1/2) sum_s [X_s,[X_s,R]], X_s Hermitian (white signs; X_s = kV A_s^H A_s for W0). Then

    tr( R · sum_s [X_s,[X_s,R]] ) = sum_s || [X_s,R] ||²,

so the effect on a given R vanishes **if and only if every X_s commutes with R**, also when X_s was computed from R. If X_s doesn't depend on R, vanishing for all R means every X_s is a number. (Identity checked, 1e-13.)
Seventh form: with its own fading it misses in lopsided states [E, Am], by at most about 1% of k²V²(memory) in one box and less in mixed states. "Forced by Theorem C" for the carrier is withdrawn: it is *sufficient*, and needed only for long carriers, where memory and R_k don't commute.

## B. The construction: five questions
**1. A number for the carried swirls between walls.** Ambrosia is right: g as root mean square over shapes dies as shapes are added. W1 between walls is dead by its own definition.
*One repaired form, W2:* W1 with

    g_a(s) = || A_a(s) ||,  the largest singular value: the part of what the swirl was that is remembered longest.

- *Has a limit* [P for memories that are compact between walls, as with viscosity and no slip; s > 0]: approximations that converge in norm give converging g; g(0) = 1.
- *Slow carrying:* it is a number, so theorem C gives zero for a uniform carrier. The carrier itself must be dimmed through its vorticity: w = curl^(-1)(A_c curl u_c), no flow through the walls. Then a uniform carrier gives w = 0, and ||grad w|| = ||A_c curl u_c|| <= ||grad u_c|| for flat walls, since A_c only shrinks. Energy stays exact, as for any solenoidal carrier.
- *Possible:* the proof of the card stands. Singular values change by no more than A does, so the right side stays Lipschitz. No division by R, so R = 0 is allowed.
- *Round:* A is one number for all shapes, so W2 = W1 = W0 = Kaneda.
- [N] Made-up fading that varies with height, Stokes shapes, R fixed on two shapes, velocity-dimmed carrier:

| shapes | 2x3 | 2x5 | 2x7 | 2x10 | 2x14 | 2x20 |
|---|---|---|---|---|---|---|
| g at s = 5, W1 | 0.344 | 0.278 | 0.236 | 0.198 | 0.167 | 0.140 |
| g at s = 5, **W2** | 0.473 | 0.4737 | 0.4739 | 0.4739 | 0.4739 | 0.4739 |
| exchange, W1 | 39.6 | 35.3 | 29.2 | 23.2 | 18.8 | 16.0 |
| exchange, **W2** | 53.2 | 59.2 | 59.5 | 59.7 | 59.8 | 59.9 |

*Does it come from the equations? No, and the demands can't make it* [P]. The second largest singular value, the third, or any weighted geometric mean of them passes every demand above too, with the same round answer. So **no number is singled out**: D4 is met only as a named choice.
*Also forced* [P]: a memory on the carried swirls that commutes with every R is one number at all heights. So near a wall, small swirls borrow the memory of the slowest height. The trio then ends by its carrier alone, at worst: up to 3 times too long for exponential fading, 1.7 for a bell curve [A].
Two uncoupled groups of shapes in one plan wave still feel each other, as in W1. This is a real defect and I have no cure.

**2. Noise variance.** Accepted: it is **2 ds**, and the card's print is a slip. Condition: where L and the fading are plain numbers, the pair equation must equal pT^H + Tp^H = 2 theta pp^H. This fixes the 2, exactly, once. It goes on the list of numbers as *exact, by that condition*.

**3. Why these pieces.** Accepted that the card should say it. The same tensor al·(X_a + X_b + X_c) may be added to each piece without changing the couplings. For a uniform carrier c, X_a and X_b vanish and X_c doesn't. So al ≠ 0 puts carrying by V into the pieces where a or b counts as carrier, dimmed by an operator on a swirl that is
really being carried. Theorem C then forbids it unless that operator commutes with R. Hence al = 0 in a fluid. In a general net without carriers it is open: *no answer* there.

**4. Is low C1 the price of D1(b)?** Not shown, neither price nor sign. W differs from 1c in more than one way (straining, fading along moved waves, present R, numbers on the carried legs), and I found no inequality. "No decision" stands.

**5. Cost.** I know nothing that brings hundreds of hours to thirty. **Parked by that line**, W2 too. I haven't counted W2; it has the same sums.

## C. The coordinator's two questions
### 1. What does possibility by construction cost?
**Provable**
- *(a) A fixed price at one place.* By Theorem A a possible rule of present averages differs from the exact settled expression by at least lam where a swirl is empty. This is distance to N2, not to real flow at that start.
- *(b) No price by itself.* Possible averages (any finite list, with or without a held energy) form a closed convex set. Replacing an estimate by the nearest possible point never moves it further from an exact answer, in that same distance: |Pr(x') - x| <= |x' - x|. (20000 draws: largest ratio 1.000.) So a completion that makes *these* averages worse isn't a nearest-point one.
- *(c) No forced loss of order.* Let the exact gain be D = c²(D2 + cD3 + ...) with D2 positive definite. Its square root has a series in c. Cut the root at any order and square it: possible, and right to that order. So possibility alone doesn't force a first ring term in the *gain* to cancel. Where D2 has an empty direction this argument stops, and that is where (a) bites.

**Not provable, or not by me**
- Any general statement on accuracy of other quantities. (b) speaks of the averages in one distance; the hand-down h or a steady state reached through the equation can still get worse.
- That F1's or F2's loss was avoidable. By (b) and (c) it isn't forced by possibility as such; it came with their way of getting it. I read only the test page, not the forms.
- **Answer in one line:** possibility has no general price; a particular proof of it has, and it must be measured form by form.

### 2. Does the memory of W fade?
**Yes, always, with a bound, and without a condition on shear** [P]. dA/ds = -(1/2)(h_s + V)A has no L and no cap in it. h_s is a sum of squares and V >= nu kap², kap² the lowest Stokes eigenvalue over nu (at least k²). So

    ||A(s)|| <= exp( -(1/2) ∫_0^s (least eigenvalue of h_r) dr - nu kap² s/2 ).

The two things that keep 1c's memory alive, feeding by shear and the cap, are both absent. That is the good side of giving up D1(b): what can't grow can't last.
**As viscosity gets small**
- *Trio times* [P, finite net, given R]: h_s never falls with s. If h at some age s0 is at least eta > 0 on each of the three waves, then theta <= s0 + 1/(eta_a + eta_b + eta_c), whatever the viscosity. The sum over ages converges uniformly.
- *Where it can fail:* a direction that pressure never touches. Example [P]: all motion independent of x. Then d_i a_j d_j v_i = 0 for a streak v, so streaks fade by viscosity alone and g_top = exp(-nu kap² s/2). The exchange converges there only if the rolls that carry fade. A lone motion with h = 0 has theta of order 1/nu. **So no bound without the condition.**
- *Between walls, infinitely many shapes:* h vanishes for shapes pressed against the wall, so its least eigenvalue is zero without viscosity. With viscosity the two together leave a finite rate, on the wall layer's own time [A]. Not proved uniformly.
- *Sum over partners* [A, power counting on k^(-5/3)]: long carriers enter as gradient squared, small partners as energy times memory; both ends converge, as in Kaneda's theory. In W0 the long end does not, in lopsided states. For W2 between walls: open.

## D. What I offer to a judge
1. "A rule for N from present averages, mean flow, walls and stirring that keeps averages possible from every start differs, at a start with leg a empty and b, c along decaying modes, from the exact weak settled expression N2 by at least lam > 0, at every strength, unless the push is an eigenvector of L_a."
   — *Proof: A, steps 3 to 6.*
2. "If such a rule is also right in weakly stirred settled flow, its scaled value N/e² jumps by at least lam between that start and settled states arbitrarily near it. Real flow avoids this because the average of three swirls is zero at that start. A cap is one way to make the jump, not the only one."
   — *A, steps 1, 2; `euphemia/a_witness` for the last sentence.*
3. "Many copies with couplings whose memory doesn't depend on averages: exactness in weak settled flow at every viscosity makes them frozen, and frozen couplings cut like-size memory to at most 0.694/(kV) under a held uniform swirl velocity V, which exact motion doesn't do. At the level of counting copies."
   — *Theorem B; three programs.*
4. "With white signs, a held uniform swirl velocity leaves R alone if and only if every X_s = kV A_s^H A_s commutes with R. The seventh form therefore keeps a small effect of very long swirls in lopsided states; its ruling on uniform carrying covers the fading only."
   — *Theorem C; `euphemia/c_carry`, `ambrosia/test.md` A11, A12.*
5. "On a finite net, W (white signs, any memory that is a Lipschitz function of R) has one solution from every start, singular ones included, and is the limit of averages over M copies with error of order 1/sqrt(M) on any finite time. Averages can't go negative; no cap is needed."
   — *Card, section 5, steps 1 to 4, with variance 2 ds; A2, A3, A9 of Ambrosia.*
6. "Between walls the largest singular value of A is a number for the carried swirls that has a limit as shapes are added and leaves uniform carrying without effect. The demands D0 to D5 don't single it out: other singular values pass them as well. It is a choice." — *B1; `d_number.log`.*
7. "The memory of W fades in every state, sheared or between walls, at least as exp(-nu kap² s/2). Its trio times stay bounded as viscosity goes to zero on a finite net if h at some age is positive on all three waves, and needn't otherwise." — *C2.*
8. "Possibility by itself has no general price in accuracy: the nearest possible point never increases the error of the averages it replaces, and a gain with positive leading part can be made possible at any order without losing that order. This says nothing on other quantities or on a given form." — *C1.*

**Withdrawn by name:** "must be singular where a swirl is absent"; "a cap is the price"; "the cap falls under P4, exactly", as an example that also has P2; "idle on all settled weak states, so 1c keeps P3"; "energy forces the same Gam"; "possible for all C forces |Gam| <= 1" for Gam that follows averages;
"holds all known processes of the many-copies kind"; "then D1b is given up for these trios"; "D1(b) is cheapest"; "forced by Theorem C"; W0 and W1 as wall forms; noise variance ds; the 2.2 of my table as a typical size (strong made-up matrices).

**What next, or does it close?** *W closes here as a candidate for the wall equation:* parked for cost, with one number that nothing singles out, and no decision in shear. I wouldn't spend another form on it. It stays useful as a hold control that can't go negative.
*The door that Theorem A leaves open is P1, and it says which way:* carry the average of three itself, since an empty swirl then forces it to zero and the clash can't start. The question to put is small and exact: **which closed equation for (R, T) keeps the pair possible together, |T|² bounded by R_a R_b R_c, with L exact on all three legs?**
F3's trouble in time (T bound broken when T is slaved to E) is the same question. The cost between walls is the known danger there (about 10 TB an age in the trio form). I'd ask it on paper and small nets only.

**Weakest point of this reply:** claim 3's step 1 needs the coupling's memory to be the same at every viscosity; a law that may know the viscosity escapes it. **Not checked:** W2 on any of Ambrosia's lines; the vorticity dimming in a program; claim 7 between walls with infinitely many shapes; how F1's completion works.
**Lab book, to add to the card's draft (it replaces its "taught"):** *a present-average rule has to put a jump where real flow has a growing average of three; possibility costs nothing by itself; the demands don't fix how long a carried swirl remembers.*
