# Piece 6, other shapes: first page (Henrike, 2026-12-25)

Paper, unjudged. **The predictions in part 6 were pushed before their program was written.** Nothing is fitted; no flow is solved.
**What I have seen:** SPEC section 9 prints old errors of standard models and of version 1 on the free-shear rows, and I read it. Nothing below uses them. Target values: not opened.

> **Judge on 1269d039** (`judge/version2_shapes_first_page_derivation.md`, coordinator's branch): **part 2, E1 to E4, the theorem of part 10, V and the seventh form in part 12: SOUND WITH LIMITS. The "Answer" on S in part 5, the use of the theorem against A with A^H, and S in part 12: UNSOUND.** Corrected below.
> Parts 13 and later aren't judged. **May be said:**
> - "At constant density and without viscosity, two swirls make no vorticity where neither has any. The seventh form does, as a rate; its effect on any flow is unknown."
> - "A bounded memory, acting with its adjoint, that keeps every region vorticity-free regardless of the state is one number. A memory that depends on the stirrers escapes; V does, and fails two other demands."
> - "Any exchange built from these operators can be written for every listed shape without a shape-specific term. Whether it is right is open."
> - "If an isolated, attracting self-similar state exists, a random start fades from S at the tabulated powers, under the stated scaling."
>
> **Limits:** E3 binds the *rate*, not a memory over a finite lag. With turning or mean flow the *absolute* mean vorticity must be zero there. E2 needs averages that don't vary along the stream; distance^-4 is for a plane layer. The seventh form's outside vorticity is large against the local
> motion but only 0.4 to 0.8% of the inside value at y = 2. Jets and layers rest on stretching, which is not a rigid motion.

## 1. The problem in one sentence
Find one equation for the mean flow U and the two-point average R, written without coordinates, whose solutions with the symmetry of a pipe, ring, bend, open surface, jet, wake or mixing layer are those flows, with no term added for any of them.

## 2. The equation without coordinates
Space is flat; D is the fluid's region. All that is used: the ordinary derivative ∇, the wall, and the average over random fields a, b drawn independently with covariance R.
- **Exact motion:** L u = P[ -∇_U u - ∇_u U - 2 Omega x u ] + nu P ∇² u. P removes the gradient part and the flow through walls. ∇² acts on the vector, not on its components along curved axes.
- **Exact pair motion:** 2B(a,b) = -P div(a b + b a).
- **Mean flow:** ∂U/∂t + ∇_U U = -∇p + nu ∇² U - div <u u> + force.
- **Exchange of the [seventh form](../../ideas/v2_equation_7.md):** gain = 2 ∫ds A_s^H E[ B(A_s a, A_s b) (x) B(A_s a, A_s b) ] A_s, up to its fixed prefactor; loss = its partner that conserves energy. Memory: dA_s/ds = -(1/2) P(h_s + V)P A_s, h_s = (1/2) ∫_0^s dr E[ C[A_r a]^H C[A_r a] ], C[a]v = ∇Q(2 tr(∇a ∇v)).

**Waves and triads do no work.** "One random number per triad" is scaffolding. The averaged equation asks only for independent draws from R. A wave is a label of the flow's symmetry; the same equation holds where there is none.

**Why no extra term can be needed.** Every operator above commutes with each rigid motion that maps D onto itself. So a state with the symmetry keeps it, and the equation reduces by itself. This holds for *any* exchange built from ∇, P, R and U. It says the forms exist. It doesn't say that they are right.

## 3. What each shape becomes
| Flow | Symmetry | Labels of a swirl | What the curved axes bring, all of it from ∇ |
|---|---|---|---|
| channel, Couette | shifts x, z | kx, kz | nothing |
| pipe, ring | shift x, turn | kx, whole number m | 1/r terms in ∇², ∇, P. Nothing in U |
| curved channel | turn, shift z | m, kz | (2U/r) u_θ outwards, -(U' + U/r) u_r along: centrifugal force and mean vorticity |
| open surface, flat | shifts | kx, kz | none; slip at the top. It is the **mirror-symmetric half of the channel equation** |
| plane wake, small deficit | shifts x, z; stretching with time | kx, kz | none; wake in time and in space are the same problem |
| round wake, small deficit | shift x, turn; stretching with time | kx, m | as pipe, no wall |
| round jet | turn; stretching about the origin | m, and a wave in ln x (Ewing et al. 2007; disputed in part, arXiv:2006.00325) | as pipe |
| **plane jet, spatial mixing layer** | shift z; stretching | **none in common** | shift and stretching don't commute: kz becomes kz x as one goes along. No independent waves exist |

Two consequences I didn't expect:
- **Open channel is not half a channel here.** For a one-point law without a surface term it is. Here a channel also has swirls that cross its centre (odd part of R), an open channel has none. Leaving them out is exact, no added term. So the two flows must differ in the core.
- **The round jet is an easier two-point problem than the plane jet.** The five free rows are not one kind of job: wake exact in time, round jet one label pair, plane jet and mixing layers two streamwise places that don't separate.

## 4. Where the present forms secretly use a flat wall, a plane wave or one direction
| Place | Hidden assumption | Cure |
|---|---|---|
| Q with zero normal gradient (seventh form, item 4) | flat wall, **or** no slip. For a motion that slides along a curved wall the normal gradient is 2 x (wall curvature) x (product of the sliding speeds) | with C[a]v = ∇φ the exact condition is n·∇φ = 2 n·(∇_a v), same everywhere; for flat or no-slip walls it is zero |
| "One component at a time" (fifth form) | Cartesian components | ∇² on the vector; in r, θ the components mix |
| "Streaks fade nothing" | streaks along a straight line. True in channel, pipe, ring | in a bend tr(∇a ∇v) = -(1/r) ∂(f v_θ)/∂r for streaks f along θ: not zero. This is centrifugal pressure; the exact zero doesn't exist there |
| "Uniform carrying fades nothing" | carrying along the wall is uniform. True along x and z | along θ it is a rigid turning, gradient not zero; the memory loses by it, as U/r |
| One number per triad of waves | a symmetry with commuting waves | draws from R, part 2 |
| Steady state | R fixed in time | wakes: fixed after stretching |

## 5. What is demanded beyond "it can be written down"
**The edge.** Outside a free layer the fluid is still or uniform and has no vorticity. Exact, without viscosity:
- E1. Vorticity is only carried and stretched. Where a and b have none in a region, neither has B(a,b): curl 2B(a,b) = curl(a x curl b + b x curl a).
- E2. There the shear stress is zero, though fluctuations are not: they fall as distance^-4 in <vv> (Phillips 1955).
- E3. So **the memory must keep a vorticity-free region vorticity-free.** In forms that conserve energy by using A and its partner A^H (fifth to seventh), both must do it. A keeps the set W of fields without vorticity in the region, and A^H keeps W, only if A commutes with the projection on W.
- E4. R doesn't say in how much of the time the fluid is turbulent. Patches filling a share g of the space with the same R have a true loss g^(-1/2) times that of an even fill. No equation in R alone can know this. Its size in the bulk of a layer is unknown; at the edge it is not small.

**The spreading rate: fixed or remembered?** Two exact facts and one argument.
- The impulse of the large, slow variations of the layer is conserved (all exchange is a divergence). It is conserved in the seventh form too, since its memory leaves uniform motion alone up to order k (see check 4).
- Let u_s ~ δ^-p (δ width, u_s speed). A random start leaves impulse J² per area (plane) or length (round), or spanwise-coherent rolls J² per length. Its share compared with the layer's own swirls falls as

| | p | random start, amplitude | effect on S (square) | spanwise rolls: effect on S |
|---|---|---|---|---|
| mixing layer in time | 0 | δ^-2 | δ^-4 | δ^-3 |
| plane wake | 1 | δ^-1 | **1/x** | **x^(-1/2)** |
| round wake | 2 | δ^(-1/2) | **x^(-1/3)** | - |

- Disturbances from outside whose speed at size l falls as l^-q: forgotten if q > p, **kept for ever at q = p**, growing if q < p. A background with q = 3/2 (Saffman) dies out in the plane wake and wins in the round one.

**Answer (reworded after the ruling).** *Whether the equation fixes S is open.* If an isolated, attracting self-similar state exists, a random start uncorrelated with the layer fades from S at the powers above. At q = p the start stays; at q < p the background wins and the flow has no lasting S of its own. Withdrawn: "fixed up to a
separate set of values". It is a scaling argument, known in kind for decaying turbulence (Saffman) and mixing fronts. **If such a state exists,** scatter between experiments that comes from long-lived rolls can't be predicted without their start.

## 6. Checks, fixed now (program afterwards; `validation/turbmom_v2_shapes.py`)
1. Exchange from draws = exchange from triad labels, on a small made-up system with a symmetry: within 1e-12. Energy zero within 1e-12.
2. Bend: the four 1/r terms, the wall condition and the streak formula of parts 3 and 4, by algebra: exactly.
3. **Edge, the one that can hurt.** a and v without vorticity for |y| > 1. I predict that the seventh form's loss h v **has** vorticity there, more than 1% of |k| |h v|. If it is below 1e-6, E3 is no objection to it. Control: B(a,v) has none, below 1e-6.
4. Uniform motion: |h v|/|v| falls as k² when k goes to 0 (slope 1.9 to 2.1).
5. The exponents of part 5, by algebra.

## 7. Earlier tries and what broke
No two-point form was ever written for these shapes; "by argument only". One-point laws failed on free layers because one length had to be named by a wall or fitted (D44, Results 54 to 68). (papers.md listed Ewing et al. 2007 as a wake paper; corrected.)

## 8. Solved, or proved impossible
- **Solved:** the joined equation obeys E1 to E3, conserves energy, keeps averages possible, reduces to each row of part 3, and a self-similar state exists with one S per flow, found with nothing chosen.
- **Impossible:** a proof that E3, energy and possible averages exclude each other for equations in R alone.
- **Refuted:** S that converges to a value outside its limit, in a judged, frozen solve. Not my call.

---
## 9. Results of the checks

Unjudged, screen-grade. Script and log: `validation/turbmom_v2_shapes.py`.

| Check | Result |
|---|---|
| 1. Draws from R = triad labels; energy | holds, below 1e-12, with a non-symmetric memory operator |
| 2. Bend: 1/r terms, streaks, wall condition; pipe streaks | hold exactly |
| 3. **Edge** | **the objection stands, far beyond the 1% line:** in a region without vorticity the seventh form's loss has vorticity of 0.57 to 0.91 times (wave number x its own size) at y = 2, three waves, 24 and 36 points alike. Control: B(a,v) below 1e-6 at 36 points; at 24 it was not |
| 4. Uniform motion | **FAILED** (frozen: k² without condition): abs(h v) falls as k² only for mirror-symmetric stirring, as **k** for lopsided stirring (a sheared layer is lopsided). The work <v, h v> falls as k² in both |
| 5. Exponents | as in part 5 (width growing as x, x^(1/2), x^(1/3)) |

Check 3 uses made-up swirls: it shows that the effect is there and not small as a ratio. Its effect on S is unknown. Check 4 doesn't change part 5: the exchange is a divergence, so memory = 1 + O(k) on uniform motion still leaves the impulse at k = 0 alone.

## 10. What check 3 leads to: a "can't be", by hand (unjudged, my own, so somebody else has to attack it)
**Claim.** Suppose the exchange is A^H B(Au, Au), with one bounded memory operator A per lag, and A^H is to keep *every* region without vorticity free of it. Then A is one number, the same for swirls of all sizes and places.
1. Fields without vorticity in a region are exactly those orthogonal to all solenoidal fields that live only inside it.
2. So "A^H keeps the first set" is the same as "A sends fields that live inside the region to fields that live inside it".
3. If that holds for every region, A acts point by point: (Av)(x) = M(x) v(x).
4. Av must be solenoidal for every solenoidal v. So M is a multiple of the identity, and the multiple is the same everywhere.

One number for all sizes can't be right: small swirls must forget faster than large ones.
**Loopholes.**
- Ask it only for the region that is still in the flow at hand. (The first version called this "close to a switch". Wrong: a fading that is proportional
  to the stirrers' vorticity vanishes there smoothly, see part 12.)
- **Get energy conservation another way.** In the eighth form it comes from b_k + b_p + b_q = 0 and no A^H stands outside. Then only the memory itself must keep still fluid free of vorticity. Exact linear motion does, wherever the mean flow has no
  vorticity. Its fading h = C^H C does not, so the fading has to be built differently.
- Accept vorticity made from nothing at the edge, and show that it is small in a solved layer. Not shown.

**Withdrawn after the ruling:** that the guarantee of possible averages and a still edge exclude each other. V in part 12 has both. The theorem binds only a memory that ignores the stirrers.
For piece 1: a demand on any memory principle: *still fluid stays still; what has no vorticity gets none by forgetting.*

## 11. Next, three routes that differ in their claim
- **a. Forgetting acts on vorticity.** Vorticity is carried and stretched by the others; the velocity follows from it. E3 holds by itself. To be shown: energy, and no fading by uniform carrying.
- **b. The triple correlation is the thing that fades** (eighth-form family), with a fading that keeps still fluid still.
- **c. Two populations:** the fluid that has vorticity and the fluid that hasn't, with the share g as an extra unknown (E4). All pieces would have to carry it, so only if a and b fail.

## 12. Route a, first try by hand (unjudged; written after check 3; zeros checked by algebra in the same program)
Two fadings that see the stirrer a only through vorticity (w_a = curl a):
- **V: C[a]v = P(w_a x v).** Following the fluid and deforming with it, this is all that changes a velocity: an exact statement (Weber, Kuz'min).
- **S: w_a·∇v + w_v·∇a, turned back into a velocity.** What stretching and tilting do to the vorticity, being carried left out. Also exact as a rate.

| Demand (no fading where the exact motion has none) | seventh form | V | S |
|---|---|---|---|
| Still fluid stays free of vorticity, for A **and** its partner | **no** | **yes:** w_a x v is zero where w_a is, and C is antisymmetric, so h = C^H C keeps both sets | **no**, not even before the square (judge; part 13) |
| Streaks don't fade streaks | yes | **no** | yes |
| Uniform motion isn't faded by eddies | yes | **no**: it counts small eddies being carried as forgetting | yes |
| Uniform motion fades no eddy | yes | yes | yes |
| Turning a plane eddy in its own plane | **no** | yes | yes |

- V shows that the claim of part 10 has a real way out: energy, possible averages and a still edge can go together. But V as written fails two exact demands. Its loss also grows without end with the smallest swirls: about p^(2/3) at wave p in an endless range, by estimate.
- S is dropped as a form: it makes vorticity in still fluid. Withdrawn: "has the right zeros" and "fails only through the square".

## 13. Without a partner: what is left (2026-12-25; tests fixed and pushed before their program)
**Correction to part 12.** S doesn't keep still fluid still, partner or not. Its rate of change of vorticity is zero there, but it isn't divergence-free by itself: only together with being carried is it. Making it so adds a gradient that reaches everywhere.

**One swirl at a time can't work (by hand, for one class).** Take any fading C[a]v = P(a combination of a·∇v, v·∇a and a_j∇v_j), x, y, z their weights (v_j∇a_j is minus the third, up to a gradient).
- Still fluid stays still: for a and v without vorticity the third equals the first, so x + z = y. What is left is x (curl v) x a + y (curl a) x v.
- Uniform a fades nothing: x = 0. Uniform v isn't faded: y = 0. **Nothing is left.**

The seventh form's pressure fading lies outside this class (it isn't local before P); it passes both uniform demands and fails the still one. Whether something else outside passes all three is open. **What broke:** *each swirl has a loss of its own, and three are added.* Astrid suspects the same from her side.

**Celeste's cap passes.** Her rule replaces G by R^1/2 (...) R^-1/2 G. Its result lies in the range of R, and every motion there has no vorticity in still fluid. So the cap may be used in a free layer.

**Form J: the three are stirred together.** T(s) = E_a[ e^(sK_a) (x) e^(sK_a) (x) e^(sK_a) ] σ, K_a v = 2B(a,v) + L v, the exact motion of a weak swirl in a frozen field a drawn from R, **the same a for all three.** In words: *three swirls forget each other only by what the rest of the flow does differently to each.*
- Uniform a: a shift of all three, T unchanged. Still fluid: exact, since K_a keeps it. Streaks: exact. Energy: b_k + b_p + b_q = 0. No number.
- Choices: a frozen, Gaussian, independent of the three; its own ageing left out.
- **The danger:** a weak swirl in a frozen field can grow. An average of growing things may never settle, and then there is no steady exchange.
- Relatives, from memory: Kraichnan's white-in-time carrying model, where the same cancellation holds for scalars. Prior art not searched.

**Tests** (`validation/turbmom_v2_joint_fading.py`). Small box, all waves with |k|² <= 3 and <= 5, r ~ k^(-11/3), exact coefficients, no L. Time in units of 1/(rms gradient). c(s) = overlap of T(s) with T(0).
- J1. Adding a uniform a of 5 times the rms speed changes c by less than 1e-10; the product of three separately averaged memories falls.
- J2. **Can kill: c falls below 0.1 and |c| stays below 0.1 up to s = 12, and ∫c ds to 12 is within 10% of that to 6.** I expect a failure through growth.
- J3. The same with only the energy-conserving half of K_a (K - K^H)/2, which can't grow but breaks the still-fluid demand: does it settle? Reported.
- J4. For S without partner in the layer of check 3: vorticity left outside after making it divergence-free, against the largest inside. I expect more than 1%.
No Kolmogorov constant is computed: that is Astrid's.

### Result of part 13
Unjudged, screen-grade. Script and log: `validation/turbmom_v2_joint_fading.py`.

| Test | Result |
|---|---|
| J1. Uniform motion changes nothing | **FAILS:** the overlap at s = 3 changes by up to 0.72. Cause shown: uniform motion carries the three swirls through a stirrer that stays in place. Carry the stirrer along too and the value is back (0.1326). My "a shift of all three" was wrong as soon as anything else stirs |
| J2. Settles | **FAILS,** as expected: small up to s = 6 (0.02, -0.01), then growing: 1.56 and 0.35 at s = 12 in the two boxes. Area to 12 is 37% and 15% above that to 6, where 10% was allowed |
| J3. Energy-conserving half | settles: gone by s = 6, area the same within 1%. It breaks the still-fluid demand, and has J1's fault too |
| J4. S made divergence-free | makes vorticity outside: 0.5 to 12% of that inside, six pairs. **More than 1% was predicted for all; the smallest is below** |

*Changed after a first run was cut off by its own time limit, before anything of the larger box was seen:* that box has 80 draws, not 240, and single precision. The cause line under J1 was added after J1 failed.

**What broke:** *the stirrer stands still while the swirls it stirs are carried.* Sharing the stirrer among the three isn't enough: stirrer and stirred have to be carried together. The stirrer's own large swirls do this to its small ones, so it isn't only a matter of a uniform wind.
**What stays,** as claims, not ruled on: the loss belongs to the three together; and for about three gradient times the exact weak motion does make T fade without any added loss.

**A pattern, over all forms tried here.** Not a theorem.
| Form | Still fluid stays still | Blind to carrying | Settles |
|---|---|---|---|
| pressure fading (seventh form) | no | yes | yes |
| V = vorticity x swirl | yes | no | yes |
| exact weak motion, shared stirrer (J) | yes | no | no |
| its energy-conserving half | no | no | yes |

"Settles" for the first two follows from h = C^H C >= 0.

**What this piece asks of pieces 1 and 2 now:** a fading that has all three. For the shapes themselves nothing more is needed: with such a fading, part 3 stands as it is. **Next here:** the part that doesn't wait for them: the self-similar equations of the wake in
time and the round jet for any T, written out, with the exact balances a solution has to meet.

## 14. The self-similar equations, for any three-swirl correlation T (by hand, unjudged)
X = the exchange made from T, L^ = exact linear motion in the layer's units (width δ, speed u_s). m = 0 plane, 1 round. No viscosity, except where said.

**Small-deficit wakes.** U = U_inf - u_s f(η), u_s δ^(m+1) constant, dδ/dt = S u_s. Swirl labels in units of 1/δ: κ (plane: κx, κz; round: κx and the whole number n).
- Mean flow, exact: **<uv>-stress = S η f.**
- Plane, R = u_s² δ² Φ: **S (κ·∂_κ - η ∂_η - η' ∂_η') Φ = L^ Φ + Φ L^^H + X.** Viscosity may be kept: the Reynolds number doesn't change with time.
- Round, R = u_s² δ Φ: **S (-3 + κ ∂_κ - η ∂_η - η' ∂_η') Φ = L^ Φ + Φ L^^H + X.** Viscosity can't be kept: the Reynolds number falls.

Two exact demands on every solution. They need only that the exchange makes no energy and is a divergence:
- **W-1. Energy.** Production = (m+1) S F, loss = (m+1) S (F + K), F = ½∫f² η^m dη, K = ∫(turbulent energy) η^m dη. So **K/F = loss/production - 1**, whatever S and the exchange are.
- **W-2. Impulse.** Let I(κ) be the spectrum of the impulse summed across the layer. In the plane wake S (κ ∂_κ + 2) I = O(κ²), in the round one S (κ ∂_κ + 1) I = O(κ²). The free solutions κ^-2 and κ^-1 are the remembered starts of part 5. A state that has forgotten has none: **I ~ κ², fed only by the
  exchange.** In the plane case its size is the feeding divided by 4S, in the round one by 3S. A program that finds anything else has kept its start.

**Round jet, steady.** U along x = (1/x) f(η), V = (1/x) h(η), η = r/x, l = ln x. Write u = û/x. Then
- R = Φ_n(l - l', η, η')/(x x'); carrying by the mean flow is x^-3 [ f (∂_l - 1 - η ∂_η) + h ∂_η ] û plus the turning of vectors; products of swirls also go as x^-3. So the equation has no x in it: waves in l are allowed.
- **But energy isn't conserved triad by triad for these waves.** u·B dV goes as x^-1 dl, not as dl: three waves in l whose numbers add to zero exchange energy with the flux along the jet. This fits the published objection to plain Fourier waves there. The form with draws from R (part 2) is right; the
  triad form b_k + b_p + b_q = 0 may not be copied to jets.
- The memory's lag is counted in units of x² here: a swirl at 2x remembers four times as long. A memory curve "per wave" doesn't exist in a jet; it is per place, G(s/x²).
- Energy, thin layer: production = ½∫f³ η dη, loss = production + ∫f (turbulent energy) η dη.

**What this means for joining.** Only the wakes fit the form "one memory curve and conserving triads per wave". Jets and spatial mixing layers (4 of the 5 rows) need the exchange written with draws or in space. Pieces 1 and 2 should state their result as operators on fields, not as a table of waves.

## 15. A memory that depends on the stirrers: which one has all the zeros? (tests fixed and pushed before their program)

> **Judge on d23838f8, parts 15 and 16: SOUND WITH LIMITS once corrected** (`judge/version2_form_w_derivation.md`, coordinator's branch). UNSOUND: that even stirring is exactly free for the three together. Corrected in place. **May be said:**
> - "Without viscosity, a fading X^H N^H N X, with X local and proportional to the stirrer's curl or its derivatives, makes no vorticity where the stirrers have none, whatever N is."
> - "Among forms local before N, (∇²a·∇)v is the lowest that vanishes at a still edge and for streaks acting on any motion that doesn't vary along them. Its strength, its pressure part and the square are chosen."
> - "It is one of six terms in the product-rule expansion of ∇²(a·∇v + v·∇a), and with constant weights the only one with these zeros. That it measures loss of grip is assumed."
> - "With nothing adjusted, W gives a box constant of 1.56, inside the mark, and misses skewness and, with the memory held, both weak-shear marks (screen-grade)."
>
> **Not shown or not true:**
> - *W has a zero the exact motion lacks.* Only uniform carrying is free. A steady even gradient already weakens what three swirls hand down; under steady turning their phases run apart.
> - The clean edge isn't shown with viscosity or at a wall without slip, and it needs every stirrer free of vorticity there, not a wandering edge.
> - W1 to W3 are no evidence, and 1.56 is no support for W: I pushed no prediction, the frame was chosen with box data in view, and other rules land in the mark too. The misses count against this form in this frame; they don't refute its claim.
>
> **Choices, the full count:** strength α = 1 (Ko goes as α^(2/3), so the mark allows 0.90 to 1.23); no pressure part, β = 0 (P after N would lower the loss by about 40% for stirrers of equal and smaller size); a mirror-odd part left out; the square; the 1/2 in h; Gaussian stirrers; main flow left out; "streaks cost cross-flow no
> grip", though they do make new streaks from it. Without that last one and the turning demand a lower form, (curl a)_j ∇v_j, passes the rest.
**The question** (from the ruling): keep V's clean edge without fading streaks or uniform motion, or show that nothing can.

**Step 1: where the clean edge comes from.** Let C[a]v = N X_a v, where X_a is a local expression with a factor curl a (or its derivatives), and N any operator, local or not. Then h v = P X_a^H N^H N X_a v. The last thing that acts before P is X_a^H, and it is zero wherever curl a is. So **h v has no
vorticity there, whatever N and v are.** N is free. Neither V nor part 13 used that freedom.

**Step 2: what the zeros demand of X.** One wave p of the stirrer, one wave k of the swirl.
- *Streaks fade no motion that doesn't vary along them:* a parallel to the streaks, p and k across. So X must vanish whenever a·k = 0.
- *Built from curl a = i p x a:* a·k alone isn't. But curl curl a = p² a is. **The lowest term with both is p² (a·k), that is (∇²a·∇) v.**
- *Uniform a:* zero, p² = 0. *Uniform v:* zero, k = 0. *Rigid turning and any uniform gradient of a:* zero, since ∇²a = 0.
- *Units:* a rate needs two inverse lengths. Taken from k they spoil uniform v; taken from p they spoil the edge. **Only the result, q = k + p, is left: N = (-∇²)^-1.**

**Form W:** C[a]v = ∇^-2 [ (∇²a·∇) v ], h_s = (1/2) ∫_0^s dr E[ C[A_r a]^H C[A_r a] ], put where the seventh form has its pressure fading. In words: *a swirl loses its grip through what a stirrer does unevenly across it. What the stirrer does evenly, carrying, turning or stretching all alike, costs nothing.* (Reading withdrawn in part 16; and in the exact motion only carrying is free.)
- Kept from the seventh form: energy, possible averages, closure in R, no number.
- Orders of size: stirrers much larger than the swirl count as (their gradient) x (size ratio); much smaller ones as a·k. Both sums converge in an endless range.
- **Choices:** the lowest order (factors of p²/q² could follow); N on each Cartesian component, not after P; its wall condition is open. The form follows from the zeros, not from a derivation of what memory is. That is its weak side.
- "What is shared costs nothing" was Astrid's and Celeste's claim for a uniform gradient. Here it comes out of the edge and the streaks. It has since been ruled wrong for a gradient: only uniform carrying is free.
- Relative: the fifth form's size change is the commutator of size with a·∇; (∇²a·∇) v is one of the two parts of the commutator with ∇². Prior art not searched.

**Memory on the other leg** (Ada's question). Terms like <N(t) N(s)^H> G(t,s)^H, as in Kraichnan's and Kaneda's theories: one leg is the product itself, the other is moved by G. No adjoint of G falls on the product. So only G itself must keep still fluid still. In Kraichnan's theory it does: its loss is made of B, G and R only. With the
seventh form's h inside G it doesn't. With W it does.

**Tests** (`validation/turbmom_v2_even_stirring.py`; the layer of check 3, same swirls, 36 and 48 points):
- W1. Edge: vorticity of h v outside over |k| |h v| there **below 1e-6**, against 0.57 to 0.91 for the seventh form. Also for the whole exchange to first order in the fading, against its size outside.
- W2. By algebra: zero for streak on streak, streak on cross-flow, uniform a, uniform v, turning, uniform strain. Not zero for a general pair.
- W3. Uniform motion with lopsided stirrers: |h v| falls at least as k (slope above 0.95).
- W4. In an endless range (E ~ p^(-5/3), stirrers frozen): the sum over p converges at both ends, two cut-offs within 1%.
If W1 or W2 fails, the form is dropped. **No Kolmogorov constant is computed here;** that is for Astrid's program and somebody other than me.

### Result of part 15
Unjudged, screen-grade. Script and log: `validation/turbmom_v2_even_stirring.py`.

| Test | Result |
|---|---|
| W1. Clean edge | holds: vorticity outside below 1e-6, in the loss and in the whole exchange (first order in the fading), 36 and 48 points alike. Control in the same program, seventh form: 0.88 to 1.25 and 0.31 to 0.46 of the local size; 4 to 16% of the inside value, largest anywhere outside |
| W2. Zeros | hold exactly for streak on streak, streak on cross-flow, uniform motion both ways, turning, even stretching. Not zero for an eddy or cross-flow acting on a streak |
| W3. Uniform motion, lopsided stirrers | holds: slope 1.04, 1.01 |
| W4. Endless range | converges: the two cut-offs differ by 0.1% |

So the question of part 15 has an answer: **such a memory exists.** The zeros and the still edge don't exclude each other, and the partner can stay, with its guarantee of possible averages.

**What this doesn't show, and where it can fail:**
1. **W1 to W3 were built in.** The form was made from these demands, so passing them tests the algebra and nothing else. The first real test is a number it wasn't built for: the constant of box turbulence and the answer to weak shear, in Astrid's program, run by somebody else. I haven't computed or estimated either.
2. **It may remember too long.** Large stirrers count only by what they do unevenly, so their share falls as p⁴ E(p). If shared stretching does end the grip, W is wrong.
3. **Main flow and rotation still aren't in the exchange.** W replaces the seventh form's fading and nothing else, so its old gap (exact linear motion together with guaranteed averages, piece 2) stays.
4. "The form" means the lowest order. **Corrected after the examiner's report:** I wrote that terms with more factors p²/q² are equally
   possible. One more factor has the same zeros, but its loss is infinite for stirrers of the swirl's own size. So that choice is not free.
5. Walls: the condition for the inverse Laplacian on each component isn't settled. A memory with partner acts on the force itself, which breaks the wall behaviour piece 3 found exact (y² becomes y). The variant with G on the other leg avoids that, but has no guarantee of possible averages yet.

## 16. Is there a physical derivation of W? (by hand and algebra; ruling at the top of part 15)
**Known when this was written:** the examiner's results for W (`judge/memory_form_w_examine.md`, coordinator's branch): Ko 1.56, inside the mark; skewness 0.668, a miss; weak shear with the memory held 0.23 and 0.09, both misses. So part 16 can't be called blind. Script and log: `validation/turbmom_v2_even_stirring_origin.py`.

**Answer.** *Partly. W's term is one of the terms of an exact identity. That this term, and only this one, ends the grip is assumed, and so is its strength.*

**What is exact.** A solenoidal velocity is made by its sources, j = ∇²u = -curl(vorticity), through u = ∇^-2 j. Take ∇² of the momentum equation for stirrer a and swirl v together. Apart from pressure and viscosity the change of the sources is minus the sum of six cross terms (checked for general fields):

| Term | Meaning | Even a: zero | Uniform v: zero | Streaks: zero | Still edge, any v |
|---|---|---|---|---|---|
| a·∇ ∇²v | a carries the swirl's source | no | yes | yes | no |
| v·∇ ∇²a | the swirl carries a's source | yes | **no** | **no** | yes |
| ∇²v·∇ a | a deforms the swirl's source | no | yes | no | no |
| **∇²a·∇ v** | **the swirl deforms a's source** | **yes** | **yes** | **yes** | **yes** |
| 2 ∂_j a·∇ ∂_j v | both gradients | no | yes | yes | no |
| 2 ∂_j v·∇ ∂_j a | both gradients | yes | yes | no | no |

∇^-2 of the fourth term is C[a]v of form W. The coefficient is one *in this way of splitting*. The split is a convention: with 2p·k written as q² - p² - k² the same term gets coefficient zero (judge). So the equations don't fix the strength.
**In words:** *a swirl turns and stretches the sources of the others, and so makes new motion that isn't its own. The more of it, the sooner it loses its grip.* (This describes the term's shape only: it comes from a·∇v, the stirrer carrying the swirl, and has the sign opposite to stretching.) Uniform motion deforms nothing. An even stirrer has no source to deform.

**No mixture of the six does it either** (one wave p of a, one wave k of v, weights 1 to 6 in the order of the table). Along v stand (a·k)[w1 k² + w4 p² + 2 w5 k·p], along a stand (v·p)[w2 p² + w3 k² + 2 w6 k·p]. A stirrer without vorticity has p² = 0 (complex p). The still edge for every k then asks w1 = w5 = 0 and w3 = w6 = 0; uniform v asks w2 = 0. **Only w4 is left,** for constant weights. With weights that depend on sizes it isn't: the first term times p²/q² has all the zeros too, and only its infinite loss at equal sizes removes it. A pure pressure form, ∇∇^-4 tr(∇∇²a ∇v), has them as well.

**Why sources and not vorticity, or something still higher?**
- One curl lower, the same term is (curl a)·∇ v. Streaks then fade streaks: excluded.
- Two more derivatives give one more factor p²/q²: infinite loss at equal sizes (examiner): excluded.
- One curl higher has the first fault again, since a curl of a streak's source lies across the streak. **So within this ladder the level is fixed, but by the demands.**

**What is still assumed, to be counted:**
1. The other five terms are real changes of the swirl, and W ignores them. That *uniform carrying* costs the three together no grip is exact. That even stirring costs none was claimed here and is wrong; that the rest of the five costs nothing is not shown. The demands select, they don't derive.
2. Grip is measured by the mean square of the motion made, C^H C, and its pressure is left out. Both come from the seventh form.
3. The still edge is an exact demand on what the exchange makes; its use on the memory is sufficient, not necessary (judge).

**A second route, tried, gives something else.** Say outright that only unevenness counts: carry each source with a's velocity and gradient *at that source*, and take the rest of a·∇v. With r = p²/q² and c = p·q/q² the rest is (a·k)(4c² - r - 2cr); W has (a·k) r. Both start with the second derivative of a, but they are different forms.
So **"only what a stirrer does unevenly" doesn't lead to W by itself.** My wording in part 15 said more than the algebra holds; the sentence about sources above is the one that fits. I didn't look at what numbers the other form gives, and it has no clean edge.

**What a judge should attack first:** assumption 1. The missed skewness may be its trace: something that ends the grip is left out, or something is in that shouldn't be. I don't change the form because of it.

**State, 2026-12-25:** corrected after the ruling. No new form is being built here until the pieces are joined next; then this piece asks its demands of what is joined: the still edge (as a rate, without viscosity), uniform carrying, streaks, the shapes of part 3, and the balances W-1 and W-2 of part 14.
