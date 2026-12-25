# The eighth form with form 1c, written out as one equation (Celeste, 2026-12-25)

**By hand, unjudged. Without walls, averages the same everywhere, constant density.** Collected from the [seventh](../../ideas/v2_equation_7.md) and [eighth form](../../ideas/v2_equation_8.md), their rulings, and [this piece's page](page.md). It is what the programs `src/turbmom/v2_alive.py` (class `Kept`) and `v2_joint.py` compute.
Between walls: [walls.md](walls.md).

**In words.** *Three swirls build up a joint correlation. It moves exactly as main flow, turning, pressure and viscosity move the swirls, and fades as pressure changes the velocity of the fluid that carries them. What survives of a swirl's earlier motion is changed as little as possible in energy, so that no more of it is left than there is motion now.*

## 1. Symbols
| Symbol | Meaning |
|---|---|
| k(t) | wave vector; moves with the main flow, dk/dt = -(grad U)^T k. (grad U)_ij = dU_i/dx_j, the same everywhere |
| R_k(t) | <u_k u_k^H>, 3 x 3, k.R_k = 0, R_-k = conj R_k. **The unknown** |
| P_k | 1 - k k^T/k² |
| L_k(t) | exact linear motion: L u = -(grad U) u + 2 k (k.(grad U) u)/k² - 2 P_k (Ω x u) - ν k² u, Ω the turning of the frame. It keeps k.u = 0 while k moves |
| b_k(a, c) | (i/2) P_k [(k.a) c + (k.c) a], for k + p + q = 0: du_k*/dt = sum of b_k(u_p, u_q) over ordered pairs. Exact |
| T_kpq(t) | <u_k u_p u_q>, one tensor per triad, the same for its three members |
| t', τ = t - t' | birth time, age |
| G_k(t, t') | what is left at t of what swirl k was given at t' |
| S_k(t, t') | G_k(t, t') R_k(t') G_k(t, t')^H, the survivors |
| A_p(r), h_k(τ) | the stirrer's own memory over the lag r; the fading |
| m_k(t, t') | the extra loss of form 1c |

## 2. The equation
**(1) Averages.** dR_k/dt = L_k R_k + R_k L_k^H + X_k, X_k = Y_k + Y_k^H, (Y_k)_ad = sum over ordered p, q of (b_k)_dbc (T_kpq)_abc.

**(2) The joint correlation.** T_kpq(t) = ∫ dt' [G_k ⊗ G_p ⊗ G_q](t, t') σ_kpq(t'), from the start, where T = 0, or from minus infinity in a steady state.

**(3) Its source, exact for Gaussian motion.** σ_abc = 2 conj(b_k)_ade (R_p)_bd (R_q)_ce + 2 conj(b_p)_bde (R_q)_cd (R_k)_ae + 2 conj(b_q)_cde (R_k)_ad (R_p)_be, all at t'.

**(4) Memory.** dG_k/dt = [L_k(t) - P_k h_k(τ) P_k - m_k(t, t')] G_k, G_k(t', t') = P_k.

**(5) Fading by pressure.** h_k(τ) = 2 sum over all p of (k . [∫_0^τ A_p(r) R_p(t) A_p(r)^H dr] k) p p^T/|k + p|², dA_p/dr = -(1/2) P_p (h_p(r) + ν p²) P_p A_p, A_p(0) = P_p.

**(6) The cap.** At every t, for every k and t': **S_k(t, t') <= R_k(t)**, held with the least change in energy. With F an orthonormal basis of the motions f for which S f = R f, D = the rate of change of S without m, and Ṙ = dR_k/dt from (1):
 m = F λ F^H, λ >= 0, λ S_F + S_F λ - F^H (D - Ṙ) F >= 0, and λ times that is zero (S_F = F^H S F). One direction: m = (y/2) f f^H, y = max(0, f.(D - Ṙ) f)/(f.S f). No such motion: m = 0.
 At birth S = R, so F is all motions.
 *The same over a finite step:* G -> M G with M the least of tr(S M) + tr(R M^-1) over 0 < M <= 1. This map is known: the projection of Alfonsi & Jourdain 2025 (arXiv 2506.23981), see [walls.md](walls.md), section 2.

In a flow whose shape doesn't change k moves for ever; "steady" then means steady in the frame of the net, or growth with fixed shape.

## 3. Order of operations, one moment
1. R(t) is known, and for each birth time G (or T's part of that age) and S.
2. The cap: M from S and R(t), for each wave and age, one map per pair k, -k; it acts on all three legs of T and on both sides of S, and stays done.
3. X from T with the present b. 4. h over all ages from the present R. 5. R, S and T go on with L, h; a new age is born with σ(R(t)) and S = R(t).
- The cap needs no loop: Ṙ follows from R and T at that moment.
- *It belongs to the definition that the cap acts at every moment.* Acting once at the end gives another result (judge, for form 1b).

## 4. What is exact, whatever R is
Energy: b_k + b_p + b_q = 0 on motions across their wave vectors, and T is one tensor for its three members. Uniform carrying: phases that cancel in T and don't enter S, h or σ. Main flow, turning, viscosity in R; and in T wherever m = 0. S <= R for every pair of times. No amplification by the cap, 0 <= M <= 1.

## 5. Choices, all of them
| # | Choice | What it replaces |
|---|---|---|
| 1 | Fourth-order averages act on T only as a loss on each leg; the source is Gaussian | the exact fourth-order average |
| 2 | The three memories multiply | the joint forgetting of three |
| 3 | **A swirl loses its grip as pressure changes the velocity of a fluid particle** | the main one: that pressure changes it is exact, that this ends the grip is assumed |
| 4 | That loss is shared equally by the two swirls that make the pressure (the 1/2 in the definition of h; written out it gives the 2 in (5)) | |
| 5 | In h the stirrer fades by its own memory A, not that of the pair | |
| 6 | Stirrers Gaussian and independent of the swirl | |
| 7 | h uses the present R for the stirrers' past one | |
| 8 | The stirrers' own shear, turning and moving wave vectors are left out of h | the hardest to defend in strong shear or turning |
| 9 | h and viscosity stand side by side in one rate | |
| 10 | **S <= R is demanded with this G.** Exact for correlations at fixed places; Kaneda's memory follows particles | |
| 11 | **The least change is measured in energy** | any other measure gives another map |
| 12 | The cap is sharp: nothing below one, no more than one | a smooth approach |
| 13 | Only pairs of times are secured | possible averages for all times jointly |
| 14 | The cap doesn't enter h | |
| 15 | *(added after the ruling)* Where the survivors are singular the least change leaves M open; tr(S M) + tr(R M^-1) picks one | |
| 16 | *(added)* Correlation and response get the same M, each age and wave alone | |

**Sixteen choices, no number.** 1 to 9 are Kaneda's theory and the eighth form's; 10 to 16 are this piece's. *Of 11 it was said "one choice instead of two": that is against form 1b, not the whole count.*

## 6. Limits
**Round and steady, no main flow.** R and G are numbers times P, G <= 1, so S = G² R <= R: the cap never acts. It is Kaneda's theory: Ko 1.72 (mark 1.45 to 1.79), -S 0.61 by our program (mark 0.52 to 0.62 in Henrike's test). *Decaying or draining:* where the exchange takes energy from a swirl at the rate a = -X/R, h starts at zero, so right after
birth 2h(τ) < a and the cap holds S = R until 2h(τ) > a. There it isn't Kaneda's theory.

**Weak shear on a round steady state.** The cap can act only while 2h(τ) is below a rate of order S. Since h grows like κτ, that is for τ up to about S/κ, with a loss of order S: it changes G by order S². **So the first-order response to weak shear is the eighth form's, untouched by the cap.** **And that response misses the momentum.** *Corrected: I had read 0.287 / 0.114 off another line of a table as this equation; it wasn't.* Computed since with this page's equation without the cap (Solvei, `judge/shear_and_memory_eighth_examine.md`, coordinator's branch, screen-grade): at S t = 2 **momentum 0.245 (asked 0.44 to 0.76): fails;
direction 0.133 (0.12 to 0.28): holds,** near its edge. In shear 25 times weaker, settled: 0.408 / 0.035, so the values at S t = 2 are far from settled. That the cap doesn't enter at this order is my argument above; it wasn't checked. Which assumption broke, or whether the test is at fault, is with somebody neutral; nothing here is repaired for it.

**Turning alone, round state.** L turns each swirl's motion about its wave vector, R stays round, S = G² R: the cap never acts. In T the three turn at w = w_k + w_p + w_q, so the exchange is weighted with ∫ G G G cos(w τ) dτ, as in the classical closure for turning flow, with Kaneda's memory for the exponential one. It falls for fast turning, and what is left
goes through triads with w near zero. Choice 8 bites here: stirrers that turn fast fade others less than (5) says. A state that isn't round is moved by turning, and the cap may act.

**Weak swirls.** As R -> 0, h -> 0 and T is of order R² times the linear memory. The exchange then vanishes faster than R **if** the linear memory of the three has a finite time integral, that is wherever linear motion with viscosity decays fast enough. So R = 0 is stable to weak disturbances where the linear equation says so.

**No nonlinear part.** S = R for every age, m = 0: exact linear motion of any strength. (S = R is contact everywhere; D = Ṙ, so y = 0.)

**An empty direction, R f = 0.** The exact demand is M f = 0: a motion that isn't there has no correlation with anything. For survivors with motion in all directions the least change gives that. When they lie nearly in one direction it gives |M f| of about 2 sqrt(r) for energy r along f, by numbers, not by proof. T along f then goes like sqrt(r), and so does the
exchange: **the energy along f can reach zero in finite time.** It can't be driven below by correlations from before; what is born after is fed by a source that is >= 0 along f. **That last sentence is not enough: see [zero.md](zero.md), a second inequality can fail there.** With a finite step one hard case in the box dips to -3e-4, -1.3e-4, -1.3e-5 at steps 0.05, 0.025, 0.0125.

## 7. Open, in the order it can kill
1. **The first-order response in weak shear: too little momentum,** 0.245 against at least 0.44 (section 6). The -uv/k of the shear box (0.26 to 0.29) doesn't contradict it: strong shear, few sizes, another quantity.
2. Choice 8, for turning and strong shear.
3. A state that lasts and is steady, on finer nets.
4. Existence and uniqueness where an energy touches zero; all times jointly.
5. The counting demand (large swirls counted as main flow or as turbulence): not checked. Choice 8 makes a failure likely, since main flow is in G and the stirrers' motion isn't in h.
