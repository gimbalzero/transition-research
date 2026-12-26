INVENTOR REPORT  blocker=rings computed  commit=4a42809  (Cordula, 2026-12-26; paper and small nets, unjudged, all numbers screen-grade)

**Answer in five lines**
1. **On a net it closes.** F1 (below) carries the ring sign, keeps energy trio by trio, has a proof that every energy stays positive, lets slow carrying fade as (size ratio)², and holds no number beyond the given n and F. It is exact as far as rings first enter (c³ in the trio averages, c⁴ in the energies).
2. **In a fluid it does not close, and here is the step.** Swirl-on-swirl looks the same with u -> -u, t -> -t. A finite set of same-time averages, closed without breaking that, has no lifetime of its own. F1's lifetimes are the outside losses n. With viscosity alone they vanish as nu -> 0, and so does the hand-down.
3. A clock made from the form itself (F3) mends that but needs one pure number: how fast four swirls forget compared with three. The hand-down goes as its **square root** (exponent 0.500 measured). So of the four demands, "no outside number" is the one that fails in a cascade.
4. The smallest form, F2 (energies and trio averages only), is also provably possible, but its memory ends only through fresh feeding. It gets the *order* of the twins wrong on 2 of 6 nets at weak pushing.
5. Between walls all three carry an average per trio: 1e12 to 1e13 stored bytes, about 1e4 core hours for *one* application, against 30 for a solve.

**SUMMARY**
- C1 (F1, F3): *a trio forgets by meeting others, and all ways to the same four swirls are added before squaring.* Reaches nets with given losses; a round box with one assumed ratio.
- C2 (F2): *four swirls carry no news beyond what energies and trios already say.* Reaches a floor for what any form needs, and an exclusion.
- C3 (no form): *an exact model of many coupled copies that keeps rings at full weight.* An exclusion, with one loophole.

## Common to all forms
Unknowns: E_a = <x_a²> and T_t = <x_a x_b x_c>. Pair averages of different swirls are taken as zero (true on the tetrahedron and in uniform fields).

    n_a (E_a - F_a) = c sum_t A^t_a T_t                                                  exact
    P_t = product of the three E;  r_t = T_t/sqrt(P_t);  alpha^t_i = A^t_i sqrt(P_t)/E_i;  beta_t = sum_i alpha^t_i

**Lemma (the proof used below).** Suppose r = c L(E) beta with x.Lx >= 0 for every x. Divide the balance by E_a and sum:

    sum_a n_a (1 - F_a/E_a) = c beta.r = c² beta.L beta >= 0    =>    E_a >= n_a F_a / sum n ,    sum n_a E_a = sum n_a F_a

- Every solution lies in a closed box with positive energies, whatever c is. Followed from c = 0 (one solution, none can leave the box), a steady solution **exists** for every c (Brouwer degree; L must be continuous in E).
- In time, sum ln E can't fall faster than 2 sum n, so no energy reaches zero.
- For any positive energies and any T there is a true probability with those averages (add rare strong events).
- *Not covered:* an unfed swirl (F_a = 0) gets only E_a >= 0. Uniqueness is open.

## CANDIDATE 1: the loss of a trio is a square
**Core.** Trios lose memory by turning into groups of four swirls. Those groups come back to the same trio (loss), to a neighbour (shared pushes), or round a ring.

**F1, in full.** State K = the four swirls left when trio s takes over member i of trio t (members may repeat, s = t allowed). f_K = sqrt(product of factorials of the multiplicities): 1 for four different swirls, sqrt2 for x_j² x_k x_m, 2 for x_j² x_k².

    W_Kt = sum over (s,i) leading from t to K of  f_K (alpha^s_i - beta_s/2) ,     b_Kt = same sum of  f_K beta_s
    N3_t = sum of n over the trio,   N4_K = sum of n over K (with repeats),   th_K = 1/N4_K
    Gam0 = N3 + c² [ W'th W + (b'th W - W'th b)/2 ] ,    G = b'th b/4 ,    L0 = Gam0^-1        (' = transpose)    [CORRECTED 2026-12-26, sign found by Gwendolyn: the report as handed in had (W'th b - b'th W)/2; the code in forms.py had the sign now printed]
    r = c ( L0 + c² L0' G L0 ) beta ,     T_t = sqrt(P_t) r_t

- **Steady state:** put T(E) into the exact balance; Newton in ln E, c raised from 0. On six swirls: 6 unknowns, one 4 x 4 solve, 15 states K (3 of four different swirls, which hold the ring; 12 of the kind x_j² x_k²).
- **Mechanism.** The plain equations give Gamma = N3 - c² D'th U with D = W + b/2 (four swirls push a trio) and U = -W + b/2 (a trio and the energies build four). D'U isn't a square, and that is where negative energies can enter. In terms of the square root of the probability the pushing is exactly antisymmetric: that is W. What is left over is the gain G, due to unequal energies. F1 lets the gain act once, not over and over.
- **Where the ring sits:** in the off-diagonal entries of W'th W. The whole matrix is a square, so as a matrix rings can never beat the losses, though a single trio may see them do so.
- **Dropped, one assumption:** *what six or more swirls share beyond energies and trios never comes back to the trio* (fifth-order part).

**F3 = F1 with its own clock,** N4_K -> N4_K + lam_K:

    lam_K = c² sum_{t in K} sum_{K' holding t} th_K' (W r)²_K' / |K'|  /  sum_{t in K} r_t²         (|K| = number of trios tied to K)

*Assumption: four swirls forget as fast as the trios around them.* Positive, local. Hidden choices: the ratio 1, the even sharing 1/|K|, and the average over trios.

| Demand | F1 | F3 |
|---|---|---|
| Energy | proved (balance exact) | proved |
| Possible | energies **proved**: the symmetric part of Gam0 is at least N3 > 0, and L0'GL0 >= 0. The stated four-swirl averages are *not* proved | any solution is possible, same lemma; that lam exists is **not** proved |
| Slow carrying | each K adds its ways first: (k1+k2+k3).U = 0. Left-over falls as q² for smooth spectra. Computed on real 3-D waves with one long wave | W r falls as q, so lam should too: argued, not computed |
| No outside number | yes **if n is given**; in a fluid only viscosity is left, and that fails | **no**: one pure number, plus two sharing choices |

**Checks**

| What | Result |
|---|---|
| D and U against Gaussian integrals, tetrahedron and two trios sharing two swirls | miss 7e-15 |
| Seeds 1001 to 1006, c = 0.04 and 0.08 of the strength scale: order of the error in E | F1 5.6 to 5.9; F3 5.4 to 5.9; exact at c⁴ means 6 |
| Same nets at 0.04: twin gap over the exact one | F1 0.999 to 1.017; F3 0.997 to 1.016 |
| 30 nets, both twins, c = 0.3, 1, 3, 10 of the scale | 240 of 240 solved for each form, all inside the energy bound |
| Ten swirls, ten trios, five rings: 6 nets, 3 strengths | 18 of 18 solved for each form |
| Slow carrying, F1: left-over over own loss, size ratio 0.4, 0.2, 0.1, 0.05, 0.025 | 0.41, 0.137, 0.037, 0.0094, 0.0024 (power tends to 2) |
| F1: T² above E_i <x_j² x_k²>, or a negative <x_j² x_k²> | 0 of 2160 |

*Against my own form:* the plain version without the completion also solved all 240. So the completion is needed for the proof; I haven't found a net that needs it. Other completions are exact to the same order. Which one is used is a choice, though no number.

**Closing step, F1.** Each trio has its own states x_j² x_k², so W has full rank unless an accident occurs. As N4 -> 0, c² L0 -> N4 times a fixed matrix, so the hand-down is at most of the order of the loss rate: no cascade. Stop one level earlier and the time is infinite instead. This is the "zero or infinity" of the summed ladder, and it **does** apply.
**Closing step, F3.** Outside loss set to zero: hand-down proportional to g^0.500 for ratio g (2 nets, 3 strengths). Counting members separately gives g = 4/3 instead of 1, which moves the hand-down by 15%. I know no derivation of g.
**A second limit of the proof.** It needs N3 > 0. In shear flow the feeding comes from the mean, not from noise. The rate of a fed swirl then becomes minus what it hands on, N3 loses its sign, and **the proof stops**.

**Predictions that could fail.** F1: at half the weak memory and stronger, h is below the exact h on both twins, and further below the stronger the pushing. F3: h lies above F1 and is nearer the exact h at one third of the weak memory.
**Kills.** F1: a net with a wrong twin order at half memory, or a miss above that of the squares-only estimate. F3: a miss larger than F1's at strong pushing. Core: exact averages where trios fade although W r is near zero.

## CANDIDATE 2: least told
**Core.** Given energies and trio averages, four swirls are as random as they can be. The entropy of that state is S = (1/2) sum ln E - (1/2) sum r² + rings.

**F2, in full** (unknowns E and r, 10 on six swirls; Newton from c = 0). A ring is four trios {t,s,u,v}, each two sharing one swirl; i is shared by t and s.

    0 = n_a (F_a/E_a - 1) + c sum_t alpha^t_a r_t
    r_t sum_{i in t} n_i F_i/E_i = c [ beta_t + sum_rings sum_{s != t} ( alpha^s_i - beta_s/3 ) r_u r_v ]

- **Mechanism.** The leading least-told four-swirl average is <x_j x_k x_l x_m> = T_t T_s/E_i + T_u T_v/E_i' (i' is the swirl opposite i). The first part turns the trio's loss into "fresh feeding of its members"; the second is the ring.
- **Two versions tried.** With the ring as it comes out (no beta_s/3) the entropy needs its ring term, which has no upper bound, and the proof is lost. Taking out beta_s/3 makes the ring terms cancel in sum r_t(...), so S without rings is protected. The even split in three is a choice made for the proof.

| Demand | F2 |
|---|---|
| Energy | proved |
| Possible | **proved**: sum_t r_t² sum_i n_i F_i/E_i = sum_a n_a (1 - F_a/E_a) >= 0 gives the same energy bound, bounds r, and gives existence |
| Slow carrying | met only because given stirrers never act on a trio at all. That is a fault: strangers don't make it fade |
| No outside number | no number in it, and **no lifetime** either |

**Why it can't serve a fluid.** By the identity above, the r² of trios with fed swirls must pay for the loss rates of *all* unfed swirls. That bill grows with the number of viscous waves. The exact motion pays it with ever higher averages. *General form:* any closure on same-time averages completed by least assumption keeps its entropy under swirl-on-swirl, so it forgets nothing by itself.

**Checks.** Exact only to c² (error order 3.8 to 4.0). Twin gap over exact at weak pushing: -2.4, 0.49, 0.48, -0.68, 0.35, 0.24. It carries sigma, but with the wrong weight. Solved 240 of 240 and 18 of 18.
**Prediction that could fail:** h above the exact h at half memory on nearly all nets.
**Kills.** Form: the wrong twin order at weak pushing, already seen, counts against it as a ring form. Core: four-swirl averages of an exact net far from T T/E.

## CANDIDATE 3: a model behind the cut (exclusion; PARKED)
Kraichnan's safety comes from many coupled copies. Give each swirl M copies and each trio a real symmetric tensor C, normalised on every leg.
- Compare the two ways of joining four copies, Y = CC in one pairing and Y~ in another. Both have |Y|² = M, and the ring weight is tau = Y.Y~/M. So tau <= 1, and tau = 1 only if Y = Y~.
- Then C is the product of a commutative, associative algebra, hence diagonal in some basis: **the copies separate and each is the original net.** With symmetric copies, a model that keeps the full ring keeps everything.
- *Loophole:* couplings with a cyclic order, such as the trace of three n x n matrices, also give tau = 1 on a tetrahedron. That model is exact and energy-keeping and drops only non-planar webs of rings, but its equations don't close.
- By hand only, for one tensor shared by all trios. *Missing:* tensors that differ from trio to trio; any planar sum that closes.

## Do the relatives' failures apply?
| Failure | F1 | F2 | F3 |
|---|---|---|---|
| Negative energies | no (proof) | no (proof) | no, if solved |
| No model behind the cut | true; a positive square replaces it, protecting energies only | true; an entropy replaces it | as F1 |
| Spoilt by slow carrying | no | no, but blind to strangers | argued no |
| An irreducible piece must be given | yes: the loss of four-swirl states | yes: hidden as "no loss" | yes: the ratio g |

## Over to a fluid
- **Signs become phases by themselves.** Use the cosine and sine parts of each wave and spin as real strengths; each wave trio becomes real trios of the same form. Programmed that way for the slow-carrying check.
- **Averages between heights:** E becomes the matrix R and entropy becomes (1/2) ln det R. Not written out. No flow label is needed; several walls enter through R (R4, R10, R11 not at risk by construction).
- **"Exact on six" caution.** F1 solves for 10 numbers and eliminates 15. The exact answer is an infinite set (17,017 at degree 18). F1 is not the net in disguise, but it is the full fourth-order equation.

| Cost, my count | Stored | Operations | Core hours |
|---|---|---|---|
| Round box, three decades, 8 sizes per decade | 1e4 trio averages | 3e9 per application, about 2500 applications | about 2 |
| Wall, Re_tau 180 (2e5 plan-wave trios x 96³) | 2e11 numbers, 1 to 3 TB (archive: 10 TB) | 3e16 per application | about 1e4 for **one**; the line is 30 for all |

F2 stores the same. **All fail the wall line by 300 or more for a single application.** Growth with speed not worked out.

**Constants.** F1: none, but n is an input. F2: none; the even split 1/3 is *chosen*. F3: ratio g = 1 and the even sharing, *chosen*.

**Order of work.** All three forms were fixed before any exact number was computed. The only comparison with exact answers is the weak-pushing check; nothing was changed after it. No exact answer at half memory was computed. Seeds used: 1001 to 1030 and 1050 to 1056. While listing my processes I saw Drusilla's command line (seed range 2001 to 2060 and a five-corner ring check, no result). My forms were finished by then and didn't change.

**Disagreement with the brief.** (1) "Nothing protects the averages" of a sign-carrying form is too strong: F1 is protected without a model behind it. (2) Sign, energy, possible averages and slow carrying don't exclude each other. What excludes is *same-time averages only* together with *a lifetime from inside*.

**Earlier work of ours.** Searched: Onsager, Ogura, Tatsumi, Bowman, maximum entropy, random coupling, fourth cumulant, four-swirl, vertex, parquet. Hits: `summed_ladder.md` (same zero-or-infinity); `ladder_candidates.md` (four swirls 0.85 as long as three, a value for g its author withdrew for mutual action); the trio form (F1 without the W split and the completion, as I read it); `rings.md` section 5 (F1's plain equations).

PAPERS (search summaries and abstracts only; no full text read)
- [Ogura 1963](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/consequence-of-the-zerofourthcumulant-approximation-in-the-decay-of-isotropic-turbulence/6C57B58EEEA3420DDB9C1B056417255B): negative spectra when the *fourth*-order part is dropped. The brief says fifth; please correct.
- [Kraichnan 1961](https://www.osti.gov/biblio/4098774): models of coupled copies, a sequence of them.
- [Tatsumi, Kida & Mizushima 1978](https://resolve.cambridge.org/core/journals/journal-of-fluid-mechanics/article/multiplescale-cumulant-expansion-for-isotropic-turbulence/780BF16E79C9F1DC6DC6B623472371D3): positive spectra from a cumulant expansion; a near relative of F1.
- [Bowman, Krommes & Ottaviani 1993](https://www.osti.gov/biblio/6190821) and [part II](https://www.math.ualberta.ca/~bowman/publications/rmc2.pdf): possible averages and slow carrying together, on squares only.
- [Levermore 1996](https://link.springer.com/doi/10.1007/BF02179552): least-told closures; parent of F2.
- [Benedetti & Delporte](https://arxiv.org/abs/2012.12238): the Amit-Roginsky cubic model with many components, relative of C3.
I found no source for F1's split and completion, F2's ring term or the C3 argument in six searches. That is not a novelty claim.

**Script:** `/tmp/claude-0/s/565742362834/scratchpad/cordula.yY2gsS/forms.py`, `solve(A, trios, n, F, c, form='F1'|'F2'|'F3') -> E, T` (numpy arrays; raises an error if the branch is lost). sha256 starts d26d0dbc. Beside it: `check1` to `check4` (.py, .log); `ex/net.py` is Isidora's. About 0.05 s per solve for F1 and F2, 0.4 s for F3. Directory left in place, repository untouched.

**Not checked.** Exact answers beyond weak pushing. Unfed swirls. Several solutions at one c. Slow carrying in F3, and in F1 beyond one application of the loss matrix. Any fluid spectrum. Shear. The matrix loophole by program. Cost beyond a count.

**Weakest point.** F1 takes its lifetimes from n. The made-up nets supply n; a cascade doesn't. A good score on six swirls would therefore say little about a fluid. There only F3 speaks, and its ratio g is unexplained: moving g from 1 to 4/3 moves the hand-down by 15%.
