# Counterexamples to "no equation on pair averages can give the mean flow near a wall" (Lysander, commit 0fe2ce5)
Written before any card was seen. Labels: [P] proved here, on paper; [N] checked numerically on made-up nets; [M] from memory, not looked up.
R pair average, U mean, N swirls on swirls, L[U] linear part (shear, viscosity, pressure, no slip). "Truncated" = finitely many motions.

## The claim falls apart into seven claims
| | Version | State after this hunt |
|---|---|---|
| V1 | One-time rule, any function, right for **every start state** | **true** [P], item 9 |
| V2 | Rule that knows the two-time history, any function, unforced | **false** [P, truncated], item 2 |
| V3 | Any function N[R,U], asked only for the **steady answer** of unforced wall flows | **false** [P, given that long-time averages exist], item 1 |
| V4 | Written-out equation; any system with walls, shear, no slip, and swirls on swirls that keep energy | **false** (item 3) |
| V5 | Written-out equation; true signs, stirred or weakly coupled flow | **false** (items 4 to 6) |
| V6 | Written-out equation (a named class); true equations, **unforced, lasting, strong** wall turbulence | **open**: I have no counterexample and know no proof |
| V7 | One squares-only rule for *all signs* of the couplings | true where twins differ (known nets); says nothing about V6 |

**Plainly:** items 1, 2, 3 and 4 have both walls and swirls acting on swirls. None is a written-out equation that is exact for unforced wall turbulence with the true signs.
Items 1 and 2 can't be used as equations, 3 has random couplings, 4 needs stirring and is exact only in the limit of weak motion.

## Ranking, by how much of the claim is hit
### 1. The abstract rule: V3 is false for the true equations, walls included [P]
*On steady states N is already a function of R and U.* From dR/dt = 0: **N = -(L[U]R + R L[U]^H)**. (White stirring Q, if told: subtract Q.) So two steady unforced
flows with the same nu, walls, R and U have the same N. **No pair of steady unforced twins can exist against "any function".**
That identity alone selects nothing, since as a rule it calls every R steady. A rule that does select:
let p = (walls, nu, G, rotation), R_p the true long-time average, l > 0 any rate (a fixed unit such as nu/h² will do), tr the energy trace, and

    N0 = -(L R + R L^H) + l (R_p - R),        N[R,U] = N0 - R tr(N0)/tr(R)

- Creates no energy for any R, U: tr N = 0.
- Keeps averages possible: dR/dt = l R_p + (a number) R, so R >= 0 stays so.
- Steady with R not zero: R = a R_p. The momentum equation gives nu U_a' = tau + a <uv>_p (tau = total stress), and the energy balance, divided by a,
  is integral of (-<uv>_p) U_a' dy = a fixed loss. The left side falls strictly with a unless <uv>_p = 0, so **a = 1 is the only one**. Laminar flow (R = 0) isn't reached by the formula.
- The rate l doesn't affect the answer. Nothing is fitted: R_p is defined by the equations.
*What it needs:* long-time averages exist and are one per p. If not, p must name which state is meant. (3-D regularity isn't known; truncated flow avoids that.)
*Is it cheating?* Yes, it holds the answer. But it is even a **finite, computable recipe** ("run the exact equations and return the average").
So neither "any function", "nothing fitted", "energy kept", "averages possible" nor "can be written in finitely many words" gives the claim content.
**What gives it content:** a named list of what may stand in the rule (which powers of the couplings, which memories, no hidden field or third averages, no flow's own answer), or a cost.
An "it can't be written down" without such a list isn't a theorem; the recipe above refutes it.
*Hits* V3 fully. *Leaves alone* V1, V6, V7.

### 2. The two-time history fixes everything: V2 is false [P for truncated flow]
- For any unforced state, steady or not, d/dt R(t,t') - L[U(t)] R(t,t') **is** N(t,t'). So a full history of R and U gives N at once; twins with the same history can't differ in N. As an equation it is empty.
- It isn't empty for the future. Truncated flow is a quadratic system of finite size, so every motion is analytic in time, on a strip whose width depends only on the
  energy bound. Hence R(t,t') of bounded states is analytic: **its values on any past interval fix it for as long as it exists.** The future mean is a function of past pair averages.
- Extension to the full equations: analyticity in time while the flow is regular (Foias & Temam) [M].
*Limits:* hopelessly unstable against small errors; nothing for one instant or for a start with no history. *Hits* "two-time, any function". *Leaves alone* every written-out class.

### 3. Many copies with random couplings, between walls: the strongest written-out case (V4)
*System.* M copies u^1..u^M of the swirls in one channel, all with no slip, pressure, viscosity and the same U(y):

    du^a/dt = L[U]u^a + (1/M) sum_bc J_abc B(u^b,u^c),    0 = G + nu U'' - d/dy (1/M) sum_a <u^a v^a>   (or its time-dependent form)

J: random numbers, average 0, square 1, unchanged when copies and swirls of a trio are swapped together. Each trio then keeps its energy (and helicity) exactly. M = 1, J = 1 is the real flow.
*Pair equation (M -> infinity)*, two-time, with response g(t,t') that starts at 1:

    dC/dt = L C + S*C + D*g^H,     dg/dt = L g + S*g,      D = (coupling)² C C,    S = (coupling)(coupling) g C

*Why exact.* The copies' interaction holds each J once; as M grows only terms in which each J meets itself survive, and pushes on different copies become independent Gaussians (Kraichnan 1961 for round flow [M];
same scheme as in spin glasses, where it is a theorem [M]). L[U] only enters linearly and is the same for all copies, so walls, shear and a mean that answers change nothing in this counting [P at physicists' level, not a rigorous limit].
*Knows only pairs?* Yes: given C and U, the equation for g is linear and causal, so it has one solution. g isn't extra information.
*Check* [N], `rcm.py`: one trio, two legs tied by a shear that answers back, laminar state unstable, **no stirring**. Late averages (t = 15 to 30):

| | shear | R11 | R12 (stress) | R22 | R33 |
|---|---|---|---|---|---|
| laminar | 2.5 | 0 | 0 | 0 | 0 |
| two-time pair equation, steps 0.15 / 0.10 | 1.539 / 1.541 | 1.397 / 1.397 | -0.385 / -0.384 | 0.382 / 0.381 | 0.2316 / 0.2313 |
| 16 copies | 1.555(12) | 1.310(8) | -0.370(5) | 0.368(8) | 0.230(2) |
| 48 copies | 1.544(12) | 1.367(7) | -0.378(7) | 0.372(10) | 0.233(2) |
| 110 copies | 1.546(17) | 1.383(4) | -0.381(5) | 0.377(11) | 0.230(3) |

R11 closes in as about 1/M (gaps 0.087, 0.030, 0.014). The last gap is 3.8 standard errors, as a 1/M remainder would give.
**3b, one-time and squares only.** Let J change like white noise in time, strength s. Then the memory is gone and, for legs a,b,c of a trio (no fit, s belongs to the model):
N_aa = s A_a (A_a E_b E_c + A_b E_a E_c + A_c E_a E_b), with matching losses in cross averages. 24 copies [N], pair equation in brackets: at step 0.0025 shear 1.250(14) [1.262], R11 1.252(12) [1.277],
R12 -0.499(7) [-0.495], R33 0.255(3) [0.252], R22 0.620(9) [0.597]. R22 is 2.6 standard errors high; its excess was 0.080 at step 0.02, so mostly step, the rest perhaps 1/M: not separated.
*Has:* walls (in the equation; the check is a net without heights), shear, a mean that answers, swirls on swirls, energy kept trio by trio, no slip, linear response, uniform speed.
*Lasts unforced* wherever the laminar state is unstable to a wave that fits (rotating channel; plane channel above about 5772 [M]): R = 0 repels and energy is bounded. Not rigorous: M and time are large together. At speeds
where laminar flow is stable I don't know whether it lasts.
*Lacks:* true signs, exact carrying by large slow swirls, the renaming rule (Kelvin).
*Hits:* every argument from walls, shear, no slip, energy, nonlinearity, "three-swirl averages are unknown", or number of unknowns. **A proof must use something this system lacks.** *Leaves alone* V6.

### 4. The true equations between walls, weakly stirred (V5) [P to leading order; N on a net]
*System.* Real flow between walls, real signs, laminar mean linearly stable, white Gaussian stirring of strength e, mean answers back, steady for ever. Truncated.
*Why the pair equation is exact in the limit.* Swirls have size e^(1/2) and are Gaussian to leading order. The averages of three obey a linear equation fed by products of R:

    (L acting on each of three legs) T + [B R R, three ways] = 0,     N2[R;U] = B T + mirror,      N = N2 (1 + O(e))

No stirring, no constant and no fit stands in N2: only R, L[U] and the true couplings. Higher orders follow in the same way, each a function of R and U, and Q -> R is one to one for small e, so the function exists.
*Check* [N], `weak.py`, five swirls, three-way couplings with fixed true signs: |N2 - N|/|N| = 0.0005, 0.0017, 0.0051, 0.0166, 0.0319 at e = 0.0003, 0.001, 0.003, 0.01, 0.02: proportional to e.
Q -> R stays one to one there (singular values against the uncoupled map 0.91 to 1.03). My first net had trios that push the mean of a swirl; N2 without those means missed by 18% (`weak_first.log`), so means must be told apart.
*Hits* "never, with true signs and walls". N is small here (at most 1.6% of the stirring on the net), and if N is dropped the mean flow is already right to leading order. *Leaves alone* unforced or strong turbulence. A floor that doesn't vanish in this limit is wrong.

### 5. Many weak waves [M]
Rapidly rotating flow with weak waves (Galtier 2003), or weakly nonlinear dispersive waves (kinetic equation proved for a Schroedinger equation by Deng & Hani). One-time, squares only, true couplings, nothing fitted, swirls on swirls to
leading order for long times. No walls, no shear. *Hits* "squares lose the signs, so squares can't be right": here squares are right for the true signs, because phases have time to scramble.

### 6. Strong mean flows that carry the energy away [M]
Two-dimensional stirred flow with a strong vortex or jets: dropping N gives the mean profile with no fitted number (U = (3 eps)^(1/2) around a vortex, Laurie et al. 2014; weak-stirring theory of jets, Bouchet, Nardini & Tangarife 2013).
True equations, shear, a mean that answers, lasting. N does not matter to leading order. No walls. The restricted models (mean along the stream plus linear waves; Farrell & Ioannou, Thomas et al.) have walls and last unforced, and close exactly on pairs,
but only if the "mean" keeps streaks and rolls, U(y,z,t). They are a changed system, and not equations on the brief's R and U(y).

### 7. Carried heat between walls, in a wind that is white in time (Kraichnan 1968) [P, short]
theta carried by a given Gaussian wind v without memory, <v_i v_j> = 2 D_ij(x,x') delta(t-t'), no slip, walls at two temperatures. The average over the next instant of wind uses only the present theta:
0 = d/dy[(kappa + D_yy(y,y)) dTheta/dy], and the pair average of theta obeys a closed linear equation. Exact, walls, a mean gradient that answers, lasting. **No swirl acts on itself**, and the wind isn't made by the flow.
*Hits* only the version for carried things. Useful as a trap for proofs that never use the feedback.

### 8. Empty cases to keep away from proofs
- Laminar flow: R = 0, N = 0 is an exact pair equation between walls below the critical speed.
- Truncated flow with thermal stirring, at rest between walls: the bell curve with equal energy per motion is steady [P if the motions are chosen symmetric under x -> -x], swirls act on swirls, N = 0 exactly. Mean flow and stress are zero.

## 9. The one version I can prove: V1 [P]
Take any state of swirls with N not zero; reverse every swirl, u -> -u, and keep U. R and U are the same, N changes sign ([N]: R equal to rounding, N(x) + N(-x) = 0). Both are allowed starts of the true equations.
So no one-time function N[R,U] is right for all starts; at the start it misses one of the two by at least |N|. The mean flows part at order t², unless d N_uv/dy = 0 at once.
This doesn't reach steady flow (item 1), nor a rule with history (item 2). At a start whose skewness is zero the floor is zero.

## Not checked
Item 3 with real heights and walls, or below the linear threshold. Rigorous M -> infinity. All [M] sources. Whether averages in item 1 are unique at any given speed. Whether a universal series for N (the "two-particle-irreducible" series, which holds
all rings and has the same form for every flow [M]) converges at turbulent strength, or has one branch: if it did, V6 would be false for infinite written-out series too.
Whether any true wall flow visits a state and its reverse. No flow was simulated; no wall closure solved; nothing compared with a benchmark.
