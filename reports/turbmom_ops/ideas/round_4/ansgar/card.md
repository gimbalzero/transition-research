# The one next paper question (Ansgar, 2026-12-25; paper only, unjudged)

**Answer in five lines**
1. **Question:** if two motions agree in everything a pair closure can see, do they *settle* to the same exchange of energy and momentum?
2. If no, form 1c and all its relatives can't be derived for real turbulence, however good the memory: that line closes for good. If yes, rings are harmless and the memory is the one thing left to repair.
3. The cheapest check is one made-up net of six swirls (section 4). It takes no time stepping and about a minute. I wrote the line and did not run it.
4. **Neither answer hands you the equation.** An affordable wall form is missing in both cases. This question tells you which work to stop.
5. A short equation, nothing fitted, right to a few per cent on every row: **unlikely, not excluded** (section 7).

## 1. The assumption, in words
*A swirl's partners are strangers: how three-swirl exchanges close into rings doesn't matter for settled averages.* Forms 5 to 8 and 1c rest on it (Mathilde's reading: couplings enter them only as squares. I didn't check each form line by line).
The question is not new here. Mathilde proposed the sign test; the judge ruled "different settled answers are not shown". That open half is what I pick. New from me: the settled algebra, the smallest net, the half-spread rule and the lines.

## 2. Why it isn't a closed road

| Closed or limited | Condition this breaks |
|---|---|
| Conservation and symmetry can't fix the slope | I derive no slope. I ask whether a class of closures can |
| Renaming rule gives the ring sum | rings are *computed* here, not deduced |
| Sign test: fourth derivative at a Gaussian start, eight unknowns | settled state, any strength |
| "Same averages, 5.19 against 2.26" | there the stirrers were given; here all swirls act both ways |

**Searched** in ideas/, judge/, assumptions.md, prior_art_reports/: sign flip, sign test, sign-blind, same squares, squares only, frustrated, holonomy, tetrahedron, random coupling, ring, vertex, renormalisation, Canet, 1/N, small parameter, infinite dimension, Fokker, entropy production, patch, minimal box, Mizuno, nested, wall model, quasi-steady.
*Hits:* Mathilde's card and rings.md, the round-4 judge (A7), summed_ladder.md, pair_memory_before.md, like_size_group_card.md, outside_wind_card.md. None has the settled answer.
One web search found nobody comparing settled sign twins; that is no novelty claim. Nearest: the [random-coupling model](https://arxiv.org/html/2303.03421v2) (search summary only) and Sahoo, Alexakis & Biferale (from our archive).

## 3. Derivation
**Net.** Real strengths x_a, trios t = {a,b,c}, loss n_a, random feeding that alone would hold energy F_a:

    dx_a/dt = c sum_t A^t_a x_b x_c - n_a x_a + noise(2 n_a F_a),      A^t_a + A^t_b + A^t_c = 0     (energy, trio by trio)

**Twin:** change the sign of all three A of one trio. Energy, all squares, losses and feeding stay the same, so a squares-only closure is the same equation with the same answer.
**Smallest case.** Six swirls as the edges of a tetrahedron, four trios as its faces. Renaming x_a -> -x_a flips the two faces on that edge. So only sigma = product of the four signs has meaning: **exactly two classes.** In a fluid sigma becomes a phase fixed by wave directions and spins; again no renaming removes it.

**Settled hand-down.** T_t = <x_a x_b x_c>, E_a = <x_a²>, n_t = n_a + n_b + n_c. Exact:

    n_a (E_a - F_a) = c sum_t A^t_a T_t
    n_t T_t = c sum_{i in t} [ A^t_i <x_j² x_k²>  +  A^s_i Q_i ],     Q_i = <x_j x_k x_l x_m>,  s = {i,l,m} the other trio on edge i

To the order where rings first enter (u, v: the two trios that don't hold edge i; u = {i',j,l}, v = {i',k,m}):

    (n_j+n_k+n_l+n_m) Q_i = c { (A^t_j E_k + A^t_k E_j) T_s + (A^s_l E_m + A^s_m E_l) T_t          own losses, shared pushes: squares
                              + (A^u_j E_l + A^u_l E_j) T_v + (A^v_k E_m + A^v_m E_k) T_u }        the ring: carries sigma

**What sets how long swirls remember each other.** Define the memory theta_t exactly by T_t = c theta_t B_t, with B_t = A^t_a E_b E_c + A^t_b E_a E_c + A^t_c E_a E_b. Then

    theta_t = 1/n_t  +  c² [ squares ]  +  sigma c² [ ring ]  + ...

So three things set it: outside losses, the pushes the trio gets, and whether those pushes come back in step round a ring. The third isn't in the pair averages. **If it is large, "the memory" is not a property of pair averages, and no identity for it in those terms can exist.** That may be why none was found (my guess).
Slow carrying fixes the memory only for one very long stirrer. For like sizes, theta times the turnover rate is a pure number of order one at every size: turbulence offers no small quantity there.

**Checked** (`ring_check.py`, exact fractions, 0.7 s, 5 random nets): the twins agree up to c³ and differ at c⁴; only sigma matters; the line for Q reproduces the exact c³ part of T, and fails without the ring; equal feeding gives no difference. The program doesn't print how large the difference is.

**Where a difference can live.** At weak coupling it starts as c². At very strong coupling the net shares energy equally if its motion mixes fully (guess), and the twins agree again. So it peaks in between, where pushing is about as fast as losing. Every size in a cascade sits there.

**The hand-down has a sign.** With two feeding levels F_1 > F_2: sum over a of n_a (1 - E_a/F_a) <= 0, from the mean square of (d ln P/dx_a + x_a/F_a) being positive. So energy goes from strongly to weakly fed swirls in both twins, and a logarithm of the ratio is allowed.

**Half-spread rule.** A squares-only closure gives one number h for twins with exact h+ and h-. On one of them it misses by at least half of |ln(h+/h-)|. It can be right for the real signs only by luck, and that is not a derivation.

**From memory to friction.** Take a closure N = theta N1(R), N1 of power 3/2 in R, with mean shear left out of the memory. Put R = R_w/theta²: R_w obeys the closure at theta = 1, with friction speed theta u_tau. Hence **kappa = kappa_1/theta, Ko = Ko_1 theta^(-2/3)**. One per cent in the memory is one per cent in the slope, and about one in friction (d ln C_f/d ln kappa is 0.9 to 1.3 in `option_2_paper_test.md`). With shear in the memory the power is smaller (Isolde estimates 1/2).

## 4. The cheapest check, lines fixed now
**Nets:** 40, tetrahedra of three random wave vectors, accepted if all six lengths lie within a factor 2; random spins. A^t_a = |f_abc| (m_c - m_b), n_a = |k_a|^(2/3). F = 1 on the two longest waves, 1/10 on the other four. Seeds 1 to 40.
**Solve** the steady probability of six numbers as linear algebra (polynomials times a bell curve; symmetry keeps 1/8 of them). Degrees 14 and 18 must agree within 0.005 in D, else no decision. No stepping.
**Read** h = sum over the four weakly fed swirls of n_a (E_a - F_a), and D = |ln(h+/h-)|, at the strength c where theta of the busiest trio, averaged over the twins, is half its weak value 1/n_t. Report 2/3 and 1/3 beside it, without a mark.

| D | Then |
|---|---|
| **at most 0.05 in at least 36 of 40** | "strangers" survives. Ring work stops; the memory is again the only unknown |
| **at least 0.20 in at least 20 of 40** | squares-only forms can't be *derived* to benchmark precision on such nets. No new memory, cap or variant until somebody shows rings cancel in a fluid |
| otherwise | no decision, no second net |

*Where the lines come from:* half of 0.05 is 2.5% in the memory, so about 2.5% in the slope; half of 0.20 is 10%, outside any few-per-cent band. The numbers 40, 36, 20, 1/10 and "half" are my choices.
**Controls:** flip two faces, D = 0; equal feeding, h = 0; small c, D follows the c⁴ algebra.
**Changing F to 1/3 or n to k² may not change the word;** if it does, no decision.

**Weakest point.** Six swirls have few rings; a fluid has very many, with both signs, and they may cancel. So a large D closes the claim "it is derived", not "it is right". For a fluid we only have Mathilde's ring over square, +0.07 to +0.66, at a Gaussian start and unjudged.
The full answer is the exact small box with like-sized trios flipped (all sides within a factor 2, so slow carrying stays) beside the committed exact run. Form 1c is identical for both, so half the spread is what no memory could mend. **That is a simulation: the owner's yes, and only after a large or undecided D.**

## 5. Cost if it works, channel at Re_tau 180
| Outcome | Form | At 180 | Growth |
|---|---|---|---|
| small D | 1c with a repaired memory | 5 to 25 days as the program stands (archive); on 4 cores 480 to 2400 core hours | my count: plan waves (log Re)² at best, their pairs (log Re)⁴, heights to the power 3, heights as Re^(1/2) to Re^(3/4): Re^1.5 to Re^2.3 with logs |
| large D | trio averages carried | about 10 TB for each age (archive): can't be run | worse |

The budget allows 30 core hours at 180 with no growth, and 2.4 if cost grows as Re. **Both fail it.** After a small D, cost is the next wall, and I have no idea that removes it.

## 6. Runners-up
1. **Does the force of all smaller swirls, as an answer to any main flow in time, obey a closed equation in size?** (Folke 2, Runa.) Thin slices make each step nearly exact, but like-size dependence has no bound and cutting the functional brings the ladder back. It loses because "no" changes nothing.
2. **Does a band of like-sized swirls that feeds itself its own surroundings have a stable steady answer?** (Noemi, parked.) The only road that never needs the memory. It loses because it is computing, not paper, all loops ran away, and its own estimate says the band may have to be the whole flow.

## 7. Is such an equation likely?
**Unlikely. Not excluded: I know no theorem against it, and "short" has no definition a theorem could use.**
1. Friction inherits the memory's error nearly one for one (section 3). A few per cent in friction needs the memory to a few per cent.
2. For like sizes the memory is a pure number of order one with nothing small to expand in. An approximation can land near it but can't *show* it is near.
3. Laws, symmetry and linear response leave it free (judged). Averages alone don't choose turbulence (judged).
4. A lucky constant serves one flow. The benchmark asks for over a hundred rows with rotation, curvature and moving walls, where errors don't cancel alike.

*My odds, judgement only:* plain channels and pipes within a few per cent, about 1 in 30; every row, below 1 in 200. Drop "short" and the answer exists: the Navier-Stokes equations have nothing fitted. Only cost stands against them.
**What would change my mind:** any one of these, which is also the new knowledge needed.
- A reason why rings cancel at like sizes, with a bound.
- A quantity that is small there.
- One sheared, driven turbulence solved exactly.
- A way to compute settled averages of a like-sized band without following the flow.

If the check gives a large D, tell the owner that paper has done its part on averaged equations. The choice is then to compute numbers from the equations (the 2026-12-16 ruling allows it), or to write up the benchmark and the negatives.

## 8. The theory book
- **Missing, and it matters:** round three. Summed ladder, outside wind, like-size group, given stirrers and the trio form are absent. I nearly proposed the like-size group again. "Same averages, 5.19 against 2.26" is the best evidence for section 5, point 1, and isn't there.
- **Missing:** the cost line (30 core hours at 180). It killed more forms than physics did and belongs among the demands.
- **Too firm:** "the step that fails is 'the memories multiply'" under *Broke on* reads as the cause of 1c's miss. The chain report says it names a step in that setting, not the cause; Isolde disputes it, and the trio report finds momentum can't tell three of the memories apart.
- **Misleading:** the kappa/c demand looks like a filter. Any closure with squared couplings and its own clock passes by rescaling. Say that it catches hand-made sizes and nothing else.
- **Unclear:** the form table gives box constant and skewness without what is asked, so "misses" can't be judged. "Memory", "ring", "trio" and "cap" need one line each.
- **Good:** the closed-roads table with its conditions. Keep that shape.

**Not checked:** the papers named; each form's blindness to signs; whether the steady solve settles by degree 18; anything in a fluid. Files: `ring_check.py`, `ring_check.log`.
