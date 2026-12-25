# Piece 3: next to a smooth wall (Emeka, first page, 2026-12-25)

> **Judge (sections 2, 3, 5, 7, 14): bounds SOUND; W2's last clause, G4, G5, section 5 and section 7 not as first worded** ([report](../../judge/version2_wall_first_page_derivation.md)). Corrected in place below, marked *(corrected)*. Everything here holds between plane
> parallel walls, at constant density, with averages that don't change along the wall. Sections 11 to 15 are otherwise as written then.

**Paper. Nothing solved, no scored value used, no number fitted.** The checks in section 6 were written and pushed before their program ran.

## 1. The problem in one sentence
*Given an exchange that keeps energy, keeps averages possible and moves swirls by the exact linear motion, find what no slip and viscosity make of it, so that U and R between smooth walls (a) have a lasting state with R not zero,
(b) lose it at a low enough speed, and (c) have a higher shear near the wall when the total stress falls away from the wall, with no number put in.*

(a), (b) and (c) are treated as one question here, because the same balance decides them: what the wall layer's swirls take from the main flow against what they lose. That they are one question is a guess (route B).

## 2. What is exactly known

**At the wall** (y from the wall; a, c = wall values of du/dy, dw/dy; p = pressure at the wall)

| # | Statement | From |
|---|---|---|
| W1 | u = a y + (p_x/2ν) y² + ..., w = c y + (p_z/2ν) y² + ..., v = −(a_x + c_z) y²/2 − (p_xx + p_zz) y³/6ν + ... | no slip, continuity, momentum at the wall |
| W2 | Main flow and swirl-swirl terms enter the momentum equation along the wall first at order y², so u and w first at order y⁴. **Up to y³ a swirl at the wall obeys linear viscous motion** *(corrected: I added that it hears of the others only through the wall pressure. Wrong: a and c are set from above by diffusion too)* | W1 |
| W3 | −<uv> = ½ <a c_z> y³ + ... The term <a a_x> is zero, since averages don't change along the wall. **So the first stress is made only by wall streaks sitting on converging or diverging cross-flow** | W1 |
| W4 | For the two-point average: ν ∂²R_uu/∂y² at y = 0 equals <p_x(wall) u(y')>, for every y' | W1 |
| W5 | Each leg of the three-swirl correlation T(y₁,y₂,y₃) goes as y for u and w and as y² for v, in each height by itself, the legs being solenoidal and without slip | W1 |
| W6 | The swirl-swirl source of wall-normal vorticity goes as y² | W2 |

**For the whole layer, for every equation that obeys our common rules** (exact mean flow, exact linear motion, exchange that makes no energy, R a possible average). G1 to G3 don't need to know the exchange; G4 does.

| # | Statement | Why |
|---|---|---|
| G1 | **No lasting turbulence below the energy limit:** Re_τ = 9.96 in a plane channel, 4.55 in plane Couette flow (half gap) | Let û = U − laminar flow. Then d/dt(½∫û² + ½ tr R) = −∫<uv>U_lam' − ν(∫û'² + loss). The exchange has dropped out. Below the classical energy limit the right side is negative for every possible R |
| G2 | **Friction has a ceiling:** U_b⁺ ≥ 1.54 − 2/Re_τ in a plane channel, at every Re_τ | Section 3 |
| G3 | **Energy can't grow without limit**, from any start | the same estimate with a rest of the loss kept |
| G4 | **Laminar flow is stable to weak disturbances where the exact equations say so** (channel below 5772, pipe and Couette always) | *(corrected)* holds only **if the exchange vanishes faster than R**; the common rules alone don't give that. Then turbulence, if there, is a separate state that starts at a finite strength. That R = 0 always solves the equation is right, not a fault |
| G5 | *(corrected)* **Without rotation or streamwise curvature only:** swirls that don't vary along the stream (k_x = 0) can't live alone: their v and w feel neither main flow nor streaks and only lose energy | exact equations. With spanwise rotation or curved walls they can grow alone, which matters for the rotating and curved rows. That an exchange **must feed their v and w from swirls with k_x ≠ 0** is a property of the exact triads, not of energy |
| G6 | 1/Re_τ enters only through the mean momentum balance, S = 1 − y/Re_τ + <uv>, and through the far wall. **Swirls never feel the driving pressure gradient, only the shear it leaves** | exact equations |

G1 to G3 use positive averages. A form whose averages can go negative (eighth form) has none of the three.

**What the open data say** (seen before; [page](../../ideas/buffer_layer_uniform_fall.md)): at Re_τ 109 to 181 the mixing length is lower by nearly the same factor from y⁺ 5 to 40, about 28/Re_τ in ln; more in a pipe; not at all in the
boundary layer at 252 and above. *(corrected)* I read this as an answer of the whole layer to the fall of the stress at heights 20 to 50. That doesn't follow from G6: the far wall and the outer swirls remain.

## 3. Proof of G2
Units h = u_τ = 1, ν = 1/Re_τ, one half channel. Take any profile φ(y) with φ(0) = 0. Mean flow times U, and minus twice mean flow times φ, with the swirls' own balance −∫<uv>U' = ν·loss, give in a steady state
 ∫U = 2∫φ − ν∫φ'² + ν∫(U' − φ')² + [ν·loss + 2∫<uv>φ'].
If the bracket is never negative, U_b ≥ 2φ_b − ν∫φ'². Take φ = Φ y/δ up to δ, constant beyond. Since u and v vanish at the wall, |∫₀^δ uv| ≤ (δ²/4)(∫u_y² + ∫v_y²), so Φδ = 2ν is enough. Then U_b ≥ 2Φ − Φ³/2 − 2ν, best at Φ² = 4/3: **1.539 − 2/Re_τ** (1.5396 rounded down; needs Re_τ of at least 1.73).
Far from real (about 15), but it holds for every joined equation. The method is Doering and Constantin's (from memory, to be cited after a search); that it passes over to a closure is what is used here.

## 4. Which assumption broke in each earlier try

| Try | What broke |
|---|---|
| Damping by local eddy Reynolds number; one driving height ([page](../../ideas/v2_low_re_damping.md)) | locality; then: that the stress at *one* height measures what feeds the layer (thin cylinder) |
| Wall-layer shape ([page](../../ideas/v2_wall_layer_shape.md)) | that viscosity only weakens log-layer eddies: the measured length passes κy |
| Blocking of arriving waves | that the energy at a point feeds the waves that carry v there |
| Pressure transfer | that all of k at a point can be shared out by pressure; one rate for three directions (wall limit of w) |
| Supply and carriage | the supply: 3 to 6 times too large at y⁺ 10. The carriage was within 10 to 30% |
| Streak length | that all of k takes part |
| Working energy | Kolmogorov's range at y⁺ 10 |
| LRA-T at a wall | a particle's own frame under strong shear (A1); positivity |
| Fifth and seventh form | receiver keeps the adjoint memory: breaks W6 (source as y). No state known |

**Common to the five of 23 and 24 December:** each wrote a one-point law and read S, ε, k and the stress from the simulation. G6 and the data say the layer answers as a whole, so none of them could hold the effect that was asked for. I take that road no further.

## 5. What I need from pieces 1 and 2, whatever they turn out to be
1. **Close T, not the force.** State the exchange as "exact triad coefficients times T", T's three legs each solenoidal and without slip. Then W5 and W6 hold by themselves. *(corrected)* Only a memory applied **to the force itself** breaks W6, as in the fifth and seventh forms; one on the other leg of the pair, as in Kraichnan's and Kaneda's theories, doesn't.
2. **Energy zero triad by triad, and averages that stay possible.** Without the second, G1 to G3 are gone and a death or a blow-up in a run says nothing.
3. *(corrected)* **Weak swirls follow the exact linear motion**, shear and pressure included. For G4 the exchange has to vanish faster than R.
4. **Streaks alone give nothing to v and w** (G5), without rotation or streamwise curvature.
5. **Operators in y.** A rate per point can't answer as a whole.
6. **A steady form without a time step.** Benchmark rows are steady states.
7. *(corrected)* **Growth in uniform shear** is a measured fact for that flow. For walls it is a cheap warning, neither necessary nor sufficient.

*Of these only 1 and, for the bounds, a total energy of zero and possible averages are demands; 5 and 6 are practical.*

## 6. Checks, fixed now, before the program is written
`validation/turbmom_v2_wall_exact.py`, about a minute, no turbulent flow solved.
- C1. Series of W1 to W3 and W6 by computer algebra from the full equations, main flow included: every stated coefficient exact.
- C2. Energy limits by an own eigenvalue solve, two resolutions: 49.60 (channel, half gap and centre velocity) and 20.66 (Couette, half gap and half the velocity difference) within 0.5%; from these Re_τ 9.96 and 4.55.
- C3. A product of two random no-slip solenoidal swirls: its vorticity source goes as y^2.00 ± 0.05; after the viscous memory acts on the receiving side as y^1.00 ± 0.05.
- C4. The bracket in section 3 is not negative for Re_τ 50, 100, 1000 over a net of waves, with Φδ = 2ν; and the best Φ and 1.54 are reproduced.

If one fails, the statement it belongs to is withdrawn here, not repaired in silence.

## 7. Does a lasting state exist? The argument so far
*(Corrected: the judge finds neither direction of this argument valid. Growth early on doesn't exclude decay later, and death in uniform shear doesn't exclude a cycle bound to the wall. Kept as a heuristic.)*
- Not decided by any theorem known to me. G1 to G3 fence it in: never below Re_τ about 10, never without limit.
- **At high speed the wall is not what decides.** A patch of swirls much smaller than y and much larger than ν/u_τ sees uniform shear. If the exchange lets such a patch grow, its energy and size rise until it feels the wall or lowers the shear, so the flow can't
  fall back to laminar from such a start. If the exchange lets every patch in uniform shear die, there is nothing to feed a wall layer at high speed. *This is an argument, not a proof:* the patch is not uniform and may be carried away.
- So the first half of (a) is a test of about a minute without walls, for pieces 1 and 2 (R4 of the [requirements](../../ideas/v2_requirements.md): growth, -uv/k near 0.3). The wall piece keeps the second half: **how slow may the flow get.**

## 8. Three routes, different in their physical claim
- **A. The driving swirl** (built here). *Near the wall there is one kind of swirl of fixed shape; only its strength answers.* Its strength follows from its whole energy balance with the exact feedback of G6. To derive: the shape and size, from the exact
  linear motion and not from data. First sum rule, by hand: with -<uv> = A φ and loss ~ A^n, d ln A = -(1/Re_τ) ∫φ y / [∫φ² + (n - 1)∫φS] (φ at A = 1), over the swirl's own height. **Weak point:** the result scales with that height, which isn't derived.
- **B. Near its end** (built here). *Slow channels have higher shear because the turbulent state is close to the speed at which it ceases.* By G4 the state ends at a fold, so near it the answer is large, has one shape at all heights, and rises faster than 1/Re_τ,
  with a square-root edge. The equal factor from y⁺ 5 to 40 is what a single soft direction gives. **Weak point:** the boundary layer at 252; and real turbulence ends in patches, which a plane average doesn't hold.
- **C. Carried pressure** (from W2 to W4). *Below y⁺ 5 to 10 the layer is driven by the pressure of swirls further out.* Linear viscous motion under a given wall pressure is exact up to y³. Then the wall stress coefficient is a property of the pressure's waves alone. **Weak point:** needs
  the exchange to give the pressure.

Not claimed as new: search still to do for all three (A: Townsend's attached eddies, Landahl, Malkus; B: Waleffe, Kawahara, minimal flow units; C: Chapman & Kuhn 1986).

## 9. What counts
- **Solved:** with the exchange of pieces 1 and 2, (a) by a proof or by one converged solve from several starts; (b) an end between Re_τ 10 and 100 as output; (c) the fall in slow channels, more in a pipe, none in the boundary layer, as output, on flows not used to
  build it, and no number put in.
- **Can't be done:** a proof that no exchange that keeps energy and possible averages, and carries exact linear motion, has a state with R not zero; or that every such state answers point by point; or that the plane average alone can't tell (c), because patches decide it.

## 10. How it could be solved cheaply later (paper only, nothing planned)
The old plan costs about an hour per time unit at Re_τ 150 (24 x 24 waves, 28 modes, 16 values of s). Three savings that change no equation: waves spaced by ratio and not evenly, since averages are smooth in k (cost then grows with the logarithm of Re_τ);
R per wave held by its few strongest swirls; the steady state sought directly instead of marched. Sizes not computed.

---
## 11. Result of the checks (after the push of sections 1 to 10)
Script and log `validation/turbmom_v2_wall_exact.py`. Unjudged.

| Check | Result |
|---|---|
| C1 wall series | holds, all of W1, W2, W3, W6. W4 and W5 follow by averaging and weren't run |
| C2 energy limits | holds: 49.604 and 20.663, Re_τ 9.960 and 4.546, two resolutions equal to 1e-4 |
| C3 vorticity source | **missed as fixed:** before the memory the powers are 1.93 to 2.00 (asked 1.95 to 2.05), after it 1.000. The heights I fitted over, 1e-4 to 1e-3, were too far out for these swirls: at 1e-5 to 1e-4 it is 1.993 to 2.000. That second range was added after the miss |
| C4 friction ceiling | holds: 1.5396 - 2/Re_τ. The bracket never falls below 0.86 of the loss, so the true ceiling of this method is lower than mine |

C1 gives the order y² exactly, so W6 stands on algebra; C3 only illustrates it. Section 6 had promised to withdraw a statement whose check fails; keeping W6 on C1 departs from that.
**What these checks don't cover:** G1 to G3 as statements about closures rest on the argument in section 2, not on a program. The program confirms only the numbers. G4, G5 and section 7 were argued, not checked.

## 12. Route B in its plainest form fails on data already seen
Script and log `validation/turbmom_v2_wall_fold.py`; made after seeing the data, so it can refute and not support. If the fall of the length were one square-root fold, each pair of speeds would name the same end of turbulence.
- Pipe pairs name Re_τ 160, 146 and 263: not one number, and above speeds at which pipes are turbulent (from memory, down to about Re_τ 85). The channel pair names 99.
- The fall does steepen towards low speed (power 1.1 at 361 to 1000, 1.4 to 1.6 below), the direction B asks for. The small falls at 550 and 1000 carry the largest relative error; it wasn't estimated.

**The plain fold is dropped as a form.** The claim that the layer weakens because its turbulence is near its end is not settled by this; as its author I don't rule on it.

## 13. What the literature search changes ([report](../../prior_art_reports/wall_piece_before.md), shallow: two sources read in full)
- **G1, G2 (N1):** known bounds, restated for a closure. Sharper published constants should carry over too; 1.54 is a weak member. G5 is known.
- **Section 7 gains its key point.** A reduced model that keeps only the streamwise average as its mean flow sustains Couette turbulence at Re_τ 65; there *the unsteady streak acting on the swirls that vary along the stream* decides it (Thomas et al. 2014).
  Our mean flow is a plane average, so streaks are part of R and nothing but the exchange can carry that action. Without exchange a steady R could only sit on neutral waves of the mean flow. **New need, number 8 for pieces 1 and 2: triads of one streak and two waves (k_x, -k_x) must be able to feed the waves,
  not only scatter them.** No published solve of such a closure in a channel was found, alive or dead.
- **Route A (N2, low confidence):** the fixed shape is Stuart's idea of 1958. **Route B (N2, low):** published evidence, quoted from memory, says that turbulence in these flows ends in patches, not at a fold of a plane average. That counts against B.
- **"The stress gradient sets the wall layer" (N1)** is Cebeci's and Kays's damping with the pressure gradient. The report advises testing that as published. Kays's form was read here on 22 December: too strong everywhere, most in the pipe ([section 13](../../ideas/v2_low_re_damping.md)). Cebeci's wasn't.
- A published review says the opposite of our data: one inner profile at all speeds. It rests on older measurements.

## 14. Route A by hand: energy alone doesn't fix the swirl's height
Take constant stress, one wall, wall units: only one swirl, -<uv> = A φ, S = 1 - A φ, and the swirl neutral in energy, ∫(-<uv>)S = loss.
- The equations hold no length but the viscous one. *(Corrected by the judge: not one shape. Each assumed shape has its own strength, so even more is open than I wrote.)* For each spanwise wave number below a largest one there is one strength A and one shape. **So a whole family of states exists, one for each size, and the energy balance chooses none.**
- By the sum rule of section 8 the answer to a falling stress grows in proportion to the height. So without a choice of size route A predicts nothing; taking the size from data would be a fit.
- The usual choice, greatest transport, is the published bound problem. It is an extra principle, not a consequence, and it was judged negative here in a related form (D78).

**Unproven:** existence of one state per size was argued from the energy limit, not computed. **What broke:** that the energy balance of one swirl is enough. What is missing is what the other swirls do to it: energy passed on to them sets how large a swirl can be before it breaks. That is the exchange again, so
**route A waits for pieces 1 and 2**. As its author I don't call it dead.

**Where this leaves (c):** no mechanism stands. Route C is not worked out.

## 15. Route C by hand: as I stated it in section 8, it is wrong (unjudged, nothing computed)
**Claim made there:** the first stress at the wall is a property of the wall pressure's waves alone. **It isn't.** Write d = d²v/dy² and w = d(vorticity)/dy at the wall, vorticity taken along y, for one wave k = (k_x, k_z).
- From W1, a = i(k_x d - k_z w)/k² and c = i(k_z d + k_x w)/k². The pressure is a third, separate quantity at the wall and appears in neither.
- In W3 the part with |d|² averages out. What stays is the sum over waves of (k_z/k²) times the out-of-phase average of w and d. **So the first stress is the link between upwelling and wall-normal vorticity; pressure enters only at the next order.**

**What replaces it, exact in one limit.** For swirls that don't vary along the stream, held steady, with no exchange acting on u: ν(d²/dy² - k²)u = S v. Solved for one wall,

 -<uv>(y) = (1/ν) ∫ g(y,s) S(s) <v(y) v(s)> ds,  g = e^(-k s) sinh(k y)/k for y < s, and with y and s exchanged for y > s.

- The stress at y answers to the shear at all heights up to about the swirl's width: an operator in y, as need 5 asks. It vanishes as y³, as W3 demands.
- It is known lift-up, not a new law. Unsteadiness, variation along the stream and the exchange all shorten its reach; how much isn't known.
- It doesn't give the low-speed effect. It moves the question to <v(y) v(s)>, which only pressure and exchange feed (G5). This agrees with the reading that ν_t follows v' ([page](../../ideas/v2_takeover_budget.md)).

**All three routes now stop at the same place: what feeds v near the wall.** That is triads of a streak and two waves, need 8. The wall piece can't settle (c) alone; what it can give is this list of needs and the exact limits.

**On the size of the driving swirl (route A), asked for before any comparison:** none is derived. An estimate such as "breaks after one turnover" holds a factor of order one that isn't known, and the effect is proportional to it. So no prediction is written down.
