# Can the scale-free wall problem be proved impossible? (Auberon, 2026-12-26)
Unjudged. No closure solved, no slope constant computed or used. `start.md` and `derivation.md` not opened. Novelty not checked.
**Corrected after the check** ([check.md](check.md)): in section 6, "cross-flow parts can't grow (EXACT)" is wrong, since the fading joins streaks to rolls; whether ages converge is open. F isn't guaranteed for 1c. The 1/ln term of the slope is possible, not shown. Test (9) reports a mismatch and is no demand on a closure.

## Answer
1. **The impossibility proof does not go through.** No sign, budget or symmetry argument I found forbids a scale-free solution, for form 1c or for the class below.
2. **What is shown (with F and P below):** no scale-free solution has finite energy of u and w at a height. Only what depends on *differences* of the large motions' velocity can be the same at every height.
3. **The scale-free problem needs a condition at the wall:** the waves put no stress on it. Without that it isn't well posed. The condition costs no number: the partner sum diverges otherwise.
4. **The premise that fails is "the wall is forgotten as a power of y".** A real no-slip wall is forgotten only as 1/ln(y/y0). So the slope drifts as 1/ln, and the drift is the closure's own output, not a new input.
5. **Left true:** if the solution exists and is isolated, one kappa for infinite speed. At finite speed kappa alone isn't the answer; its 1/ln term is needed too. Existence and isolation stay open.

## 1. Setting and class
Half space y > 0, nu = 0, u_tau = 1, U' = 1/(kappa y), R_k(y,y') = k^-2 Phi(ky, ky', theta) per unit of plan wave area.
**Class P**, closures on R_k and U that (i) hold no length, time or speed of their own; (ii) ignore a uniform speed; (iii) have swirl-on-swirl in divergence form, so momentum is kept;
(iv) keep energy trio by trio; (v) return R >= 0. Form 1c has (i) to (iv), section 3; (v) is argued by its authors, not proven.
Two further premises, used where named:
- **F (friction):** a slow shear du/dy laid on the small motions is answered by a stress c y du/dy with c > 0.
- **P (plateau):** a(theta) > 0, where a k^-2 is the variance of a wave's u, w for ky -> 0.

## 2. What the problem is (EXACT in class P, nu = 0)
**S1. Momentum gives nothing to solve.** If R has the scale-free form then <uv> doesn't depend on y. The mean equation -<uv> = 1 holds at every height or at none.
**S2. kappa is an output.** (R, U', 1/t) -> (c² R, c U', c /t) maps solutions to solutions. So set U' = 1/y, solve for R alone, and read

    kappa = sqrt(T),   T = -<uv> at U' = 1/y.                                                        (1)

The friction velocity is not a second number. kappa is isolated if R is, up to families that share one T.
**S3. The sign can't go wrong.** The energy flux J through a height has dimension speed³, so it is constant if finite. Then dJ/dy = 0 and T/y = loss at each height. The loss is positive if the energy goes to small motions, so T > 0. *Condition: J finite.*
R = 0 also solves the equation; it has T = 0, so (1) excludes it. This is the laminar answer again: nothing here selects against it, stress does.

**No budget obstacle.** ESTIMATE: weak swirls (T small at fixed shear) should gain more than they hand on, strong swirls the opposite, so a balance lies between. For 1c the first half isn't shown on a logarithmic mean, so this is no existence proof.

## 3. Uniform motion and form 1c (EXACT)
**S4. Fading.** Let V be a random field with covariance int A R A^H dr (solenoidal, V_y = 0 at the wall). (E3) after two partial integrations is

    (h f)_i = 2 < d_j (V_j d_i pi) >,   -lap pi = d_i V_j d_j f_i   (up to the common sign that makes <f, h f> = 2 <s, g s> >= 0,  s = d_i V_j d_j f_i).    (2)

So h >= 0 (g is a positive kernel); h(tau) can only grow with age; h f = 0 for uniform f; h f is a divergence, so h keeps momentum.
Check between walls, made-up V: uniform f gives 1e-27 where single terms are 2; the two ways of writing agree to all digits (`n1_shift.log`).
**S5. Exchange.** For uniform u_k = f, k -> 0, the partners' answer is G_p(-i p.f) R_p G_p^H plus its conjugate: zero for every age and **every** G_p. So the taken part S ignores uniform motion also with the cap. S and F are divergences whatever G is, so the cap doesn't touch momentum either.

## 4. Large motions near the wall: the pair {1, ln y}
**S6 (EXACT at leading order in ky, under F and convergent partner sums).** At heights y << 1/k a wave feels only the stress of much smaller motions. By (i) to (iii) that is

    flux(y) = int E(y'/y) y' (du/dy') dy'/y',       d flux/dy = 0.                                        (3)

u = 1 has no gradient. u = ln y has y du/dy = 1, so its flux is the same at every height. Both solve (3), for u and for w, for any kernel E, local or not:

    u_k(y) = A [1 + beta ln(ky)],     ky << 1.                                                            (4)

These are the two neutral directions, uniform shift and momentum flux, one pair for *every* wave. Carrying by U(y) = ln(y)/kappa adds terms of order ky ln, so the infinite speed at y = 0 does no harm. Averages don't see its common part.
*Limit:* the cap's effect on the ln partner isn't worked out; on the partner 1 it has none (S5).

**S7. Without a wall condition the problem isn't closed.** beta(theta) is a pure number per direction, and (4) has finite energy near the wall for any beta. Nothing local fixes it.
**S8. The partner sum fixes it.** The shear at height y made by all larger waves has variance

    < (du/dy)² >_large = (a beta² / y²) int_0^{1/y} dq/q  = infinite unless beta = 0.                      (5)

Gradients don't cancel as uniform carrying does. ESTIMATE that no hidden cancellation saves (5) in 1c. So the scale-free solution has beta = 0: large motions slide along y = 0 without stress. No number enters.
**S9. With beta = 0 all gradient sums converge at large size.** ESTIMATE, per dq/q, from q^-2 spectra: along the wall (q y)²; across it (q y)² times logs, because (4) is corrected at order qy ln²(qy); pressure as the gradients; v ~ qy.
**S10. The energy doesn't.** Under P, <uu> = int a dq/q diverges at every height (Townsend's logarithm). So **no scale-free solution with finite <uu> or <ww> exists if a > 0.**
a > 0 is EXACT where the wave obeys friction plus a non-degenerate positive noise F: a = int int K F K > 0 with K the positive decaying solution. For 1c it is an ASSUMPTION: F G^H isn't shown to be positive.
By S4 and S5 the infinite part drops out of the equation. This is the loophole.

## 5. The real wall: a 1/ln drift
**S11 (EXACT given S6).** No slip at y0 (the smooth wall's length, a number times nu/u_tau) turns (4) into u_k = A ln(y/y0)/ln(1/(k y0)), that is

    beta(k) = 1/ln(1/(k y0)),      d beta / d ln(1/k) = - beta².                                          (6)

So the wall is **marginal and irrelevant**: it fades, but slower than any power. Its sign is fixed by no slip.
**S12 (sum over all waves, a taken constant).** With L = ln(y/y0), L_h = ln(h/y0), h the largest size:

    <uu> = a L (1 - L/L_h),          y² < (du/dy)² >_large = a (1/L - 1/L_h).                              (7)

Each wave has 1/L² of random shear, and ln-many waves add up to 1/L. For h -> infinity at fixed y, <uu> stays finite, a L. The energy is infinite only when y0 = 0 is put in first.
Check on a made-up wave with friction y du/dy and made-up noise: approach to (6) as 1/ln up to ln = 400 (change x ln tends to a constant, about -1.07); (7) within 2% for the energy, 1% for the gradient (`n1_log_mode.log`).
**S13 (ESTIMATE, the main consequence).** Waves of size y change by 1/L, and small motions feel random shear (7). Both act on the stress at first order:

    kappa_inf y U' = 1 + C/L + D/L_h + O(1/L²),    U = [ (1 + D/L_h) ln y + C ln ln(y/y0) ]/kappa_inf + const.   (8)

C and D are pure numbers. They come from the linearised scale-free problem and the closure itself; y0 only shifts the 1/L² term. Nobody has computed them; zero would need a reason I don't see.
- **Outer flow:** the largest waves differ from flow to flow, but their shear at y << h is of order 1/L_h². So between channel, pipe and layer the slope differs at order 1/ln² plus powers of y/h.
- At y/y0 = 1000 L is 6.9. So C/L isn't small unless C is. A kappa from the scale-free problem alone shouldn't be compared with a finite-speed row before C is known.
- (8) uses only (i) to (iii), F and P. The exact equations have (i) to (iii), so if F and P hold there, the same drift is expected in real walls. Not checked against anything.

**Other perturbations y^lambda.** Viscous stress forces y^-1 and the pressure gradient y^+1 (EXACT). Any other mode with Re lambda not 0 dies away from its side. Only a further mode at Re lambda = 0 would spoil isolation; S6 gives the ones symmetry forces. Accidental ones aren't excluded.

## 6. The other places to press
**Streaks (kx = 0).** Cross-flow parts can't grow: d|f|²/dtau = -2<f,hf> <= 0 (EXACT, S4; the cap apart, which can raise single directions). u is then driven by U'v, and near the wall v ~ ky, so U'v stays finite.
h_k holds no length but 1/k, so it ends streaks of height 1/k at a rate k times one function: the same at every height up to scale. Lift-up is bounded by h, unless h is degenerate. ESTIMATE for the bound; no obstacle found. The exact fact that streaks can't live alone isn't violated, since waves with kx not 0 feed them.
**Small motions (ky -> infinity).** The round part has the closure's own box constant and the flux T/y, so no free amplitude (S3).
The unforced lopsided part falls as (ky)^(-2/3+0.118) = (ky)^-0.549 against the round part (judged, 1c without cap). It dies towards small sizes, so it is *allowed*, and its amplitude is handed down from ky ~ 1. It isn't put in from outside **if** the number of allowed modes matches the number of conditions. That count (the index of the linearised problem) is not done.
ESTIMATE: stress per wave number then falls as k^-2.215, so the sum converges with tail (ky)^-1.215. A solve cut at ky = K errs so, slower than the usual K^-4/3. The viscous end changes the slope by (y+)^-0.91, below any 1/ln.
**The cap.**
- *Energy of one wave over all heights is infinite* (ESTIMATE, Kolmogorov far above: density y^(-2/3), sum y^(1/3)).
- *"Least change" still makes sense.* Fading starts from zero, h ~ w² tau, while shear acts at once, so the cap acts at early ages with relative size (S/w)² ~ (ky)^(-4/3). Its cost density is y^(-2/3) (ky)^(-8/3) ~ y^(-10/3): finite (ESTIMATE).
- *Unique.* Given one allowed change of finite cost, the least one exists and is unique: a closed convex set, a strictly convex norm (EXACT, for one step). So the right wording is "least energy of the change", never "least change of the energy": the latter is infinity minus infinity.
- *Scale-free.* Dilation multiplies all costs by one factor, so the minimiser moves with it (EXACT). The limit of vanishing steps in endless height is open.

## 7. A test that falls out (EXACT demand on the equations of motion, for ky -> 0)
A wave with ky -> 0 is, for the small motions, a slow change of the mean. If they settle in a time of order y, its friction must be the derivative of the closure's own stress law T = (kappa y U')²:

    c = 2 kappa for streamwise u_k (doubling law),      c = kappa for spanwise w_k (the stress turns with the mean).      (9)

1c computes the wave's friction from S with the partners' averages held, and the mean's stress from the full solution. Nothing I see makes them agree. If they don't, 1c treats a very long wave and the mean by two laws. It changes D and the 1/ln term, not S1 to S8. Not computed.

## 8. Verdict by claim
| Claim | Status |
|---|---|
| No solution at all | **not proved**, no obstacle found |
| None with finite <uu>, <ww> at a height | shown under F and P, class P with convergent sums |
| None without a second number from outside | **false as far as seen**: u_tau scales out (S2), the wall condition is forced (S8) |
| No isolated one (continuous family) | the one family symmetry offers, beta, is cut by (5); accidental families open |
| "The same kappa whatever the speed" | true as a limit only; approach 1/ln, expected not zero (S13) |

**Premise in which the loophole sits:** "a solution must have finite energy at each height". Drop it, ask for finite gradients, and the no-go is gone. The price is (6): the wall leaves by logarithms.
**What would decide next:** (a) the sign and size of c in 1c, which tests F; (b) a(theta) > 0; (c) C and D from the linearised problem with (4) and (6) as its wall condition; (d) the index and any further mode at lambda = 0.
**For whoever solves it:** start waves on beta = 0 (y du/dy -> 0), not on u = 0; a wall at y0 on the net gives errors of 1/ln(y/y0), which no finer net removes.

## Not checked
F, P and (5) on 1c itself; convergence with 1c's own memories (S9 uses sizes only); second order in beta; cap on the ln partner; order of limits kx/k -> 0 with ky -> 0; J finite; whether (7), (8) or (9) are published; any measured data; a second hand on the two scripts.
