# Can pairs ride along? (Walrada, 28 December 2026)
**JUDGED (Hadburg, [report](../../judge/push_riding_pairs_derivation.md), whose wordings bind): N1 to N4 are sound with limits as algebra, and so is "a slow swirl's direct harm falls as (d/k)²". Unsound as worded: headline 1 ("pairs can't ride"), "four exits", equation (4) as an average trios feel (it is chosen, and counts linear motion twice), "strong exchange: no gain" (true for V, wrong for W2 without a streak). The count of cost is 6e4 times the line for one round. V and W may not be frozen.**
Read at 699daa90. **HINT: one hand, screen-grade, small nets, unjudged.** Nothing fitted or measured. Files beside this page; every form tried is listed.

## In six lines
1. **Not with copies under random couplings that close on wave-by-wave pairs and remember** (by hand, limits in section 1). The number that lets a large swirl be drained is the number by which its ride counts as forgetting.
2. It has four exits. Each gives up one demand.
3. The lead needs a correction: *a start as strangers doesn't hurt a uniform ride.* The harm comes later, when three legs are averaged apart. For a finite swirl the start matters, through its strain.
4. **No dividing size is needed.** If a trio is averaged as a whole, a slow swirl's harm falls as (its wave d over theirs)²: .44, .11, .029, .007 of the pairs' harm at d = 1/2 to 1/16.
5. Form V does this with one curve per swirl. It has no proof of possible averages, and is at least 1e5 times too dear between walls.
6. On real waves V and the whole-trio form mend the ride where exchange is weak. At strong exchange they are no better than pairs, often worse.

## 1. What can't be had
k, p, q: a like-sized trio of strength u'. d: a large slow swirl of strength V per component. c: memories, starting at 1.

**N1. One number for harm and drain.** Copies with random couplings, allowed to vary in time with correlation g(a), g(0) = 1. Closing on pairs drops the terms that link two legs. For slow d, with g and c not negative and d's memory the longest,

    ride counted as loss of k  = k² V² int g c_d c_m da  >=  k² V² th,       drain of d = .4 u'² d² th,     th = int g c_m c_k da

(.4: the judged first slope.) So harm/drain >= 2.5 (kV/du')² for *every* g. A coupling that forgets sooner lowers both alike.

**N2. Sharing a ride.** Now the couplings to large copies are matrices. Small copy i rides sum_e m_i^e V^e. Harmless shuffling of i and j needs m_i = m_j (judged T1). Right payment to every large copy needs sum_i m_i m_i^T = 1, hence m_i.m_j = 0. **Both together are impossible.** If only the mean payment is right, a ride shared by g copies is drained g times too fast.

**N3. Pairs at places don't hold the ride.** Take two laws of a uniform ride with the same V²: Gaussian, or Gaussian plus a two-valued part. With suitable coloured stirring all two-time averages at places agree, for every swirl. The exchange at weak coupling is .794 against 1.048 (`laws.py`). So a closure on these averages alone must assume the ride's law, or be given the answers G too.

**N4. A wave is everywhere, a ride is somewhere.** In a marked particle's frame the push on wave k is i k.v_d (u_k - u_(k-d)). Keep averages wave by wave, and the ride costs *twice* what it did at places: the rescue sits in averages between k and k-d.

*Not covered:* couplings that differ by component of V; processes that aren't copies; closures without a process.

| Exit | What it costs |
|---|---|
| couplings white in time | harmless, possible; but the lifetime comes from outside, a sudden addition is wrong, the gradient is missing from the memory (record) |
| marked centre (form Q; Belinicher and L'vov) | process and ride; sameness of places; averages between waves *and* the centre's height |
| ride followed (form A) | N2 |
| no process: memory belongs to the trio | proof of possible averages. **Taken below** |

## 2. The lead: Gaussian given the ride
*Uniform ride:* swirls at one time don't know V, so the start given V is the strangers' start. "Ride averaged last" means only: **average the product of the three legs, not each leg.**
*Finite swirl:* given V(x), small swirls have answered its strain. The right start holds R(given strain), so the lopsided trios' own exchange, an unknown. My forms leave it out: an error of first order in the strain.

## 3. Forms
S = 2A(R,R) on each leg, L exact linear motion, E(a) = exp(L a) with no slip. La(u) v = 2A(u,v), carrying *and* straining, summed over the legs.

**W, whole trio.** *Assumed: the sea that disturbs a trio is Gaussian, and is met twice.*

    dt/da = (L+L+L) t + int_0^a K(a-s) t(s) ds,     t(0) = S,     T = int_0^inf t da                    (1)
    K(b) t = < La(u(b)) [g_1 g_2 g_3](b) La(u(0)) t >,     < u_d(b) u_d^H(0) > = g_d(b) R_d              (2)

All nine pairs of legs stand in (2). Pairs at places (P, with C = G R) keep the three equal ones. For a uniform V, La t = i(k1+k2+k3).V t = 0. For a slow d, La t is the change of t between neighbouring trios, plus the strain: **the border between carrying and disturbing is how smooth t is.**
What are the g of the foursome in (2)? *W1:* E. *W2:* P's legs. In W2 the foursome is swept again, so a uniform ride does harm.

**V, riding legs.** *Assumed besides: a swirl's memory is one curve, what its trios feel on average; disturbers have the same curve.* g_k = h_k E_k, T = int h_k h_p h_q (E E E) S da:

    dh_k/da = int_0^a s_k(b) h_k(a-b) db,       h_k(0) = 1                                               (3)
    sum_(t with k) w_t [s_k + s_p + s_q](b) = sum_(t with k) Re b_t^H [K(b) S]_t      for every k         (4)
    b = R^-1 on each leg of S,      w = b^H S >= 0

The disturbers ride too. Solve (3), (4) together, forward in age.

**H,** made first: (4) with the weights at age a. It finds no answer beyond ages .6 to 2.3, nor do two variants (K, S in the logs). I think the weights change sign; not checked.

**Choices**

| | forced by |
|---|---|
| Gaussian start, C = g R | nothing. **Gap** |
| met twice | the assumption |
| the sea's own answer and the push on pairs left out | nothing. **Gap**: judged as large as what is kept |
| W1 or W2 | nothing |
| V: one number per swirl, read at birth, in b's ruler | the ruler is the strangers' own measure of a trio; the rest is not forced. **Gap** |

## 4. Demand by demand

| | P | W | V |
|---|---|---|---|
| Uniform ride | harm | W1 exact; W2 no | exact, by hand |
| Slow finite ride | harm stays | harm as (d/k)², computed | same for h |
| Its strain, first order in size | no | second order in its strength; start wrong (section 2) | only through h |
| Energy per trio | yes | yes, 6e-16 | yes |
| Possible R | not shown | not shown | not shown |
| Damped or unstirred swirl fed by lasting pushers | by hand, yes | by hand, yes | yes, less as their h falls |
| Weak exchange | leading order | leading; next order lacks the sea's answer | leading only |
| Equal energies; first slope | T = 0; exact | same | same |
| Gradient, no slip, steady waves of the mean | in L and E | same | same; no wall run |
| Memory ends | fell in all cells | **no** at strong exchange: W1 grows, W2 still at full size at age 8 in one cell | fell in all ten cells; no proof |

## 5. Checks
**Fading** (`fade.py`; made-up smooth averages, trios away from the net's edge): whole over single-leg harm .437, .111, .029, .007 for d = 1/2, 1/4, 1/8, 1/16. With edge trios .76, .47, .24, .12: a cut net spoils riding.
**(2) against random seas:** ratio .95, 1.03, 1.01 on three trios, 40 draws (`t2`). Without exchange (1) gives linear motion (`t1`).

**Real waves** (`run.py`; free-slip planes, gradient 1, 19 waves of size 1 to 2, a streak of wave 1/4 added; the flow's R given; reference: the same truncated equations drawn). Miss of the energy handed over by like-sized trios, trio by trio; in brackets the net push on stress over the exact one.

| exchange | streak's energy | P | W2 | V |
|---|---|---|---|---|
| weak, nu .15 | 0 | .05 (1.0) | .05 (1.0) | .10 (1.0) |
| | 3.7 | .53 (.4) | **.14** (1.0) | **.15** (.9) |
| | 15 | .62 (.3) | .40 (.9) | .46 (.7) |
| middle, nu .05 | 0 | .53 (1.1) | .34 (1.1) | .74 (1.3) |
| | .5 | .24 (.9) | .48 (1.2) | .70 (1.2) |
| | 1.8 | .17 (.8) | .65 (1.3) | .59 (1.1) |
| | 5.7 | .38 (.7) | .67 (1.3) | .56 (1.0) |
| strong, nu .02 | 0 | .61 (1.1) | .37 (.9) | .77 (1.2) |
| | 1.1 | .47 (1.1) | .48 (1.0) | .70 (1.2) |
| | 3.2 | .44 (1.1) | 5.2 (1.1) | .61 (1.3) |

- Draw noise is .03 to .15. Half the step moves the misses by .006 or less in the two cells tried.
- W1: like W2 at weak exchange without streak, worse elsewhere. W2's 5.2 isn't settled.
- Without a streak P is too strong, and the ride's harm weakens it: at nu .05 **two faults may cancel.** My reading, not shown.
- Trios *with* the streak: V misses by .32 to .99, though its total drain is within 7% in five of seven cells.
- *Uniform ride added, V = 2:* P's miss goes .05 to .72 (weak); W2's .05 to .14 (weak) and .34 to 1.8 (middle). At V = 8 the step was too coarse: no result.

## 6. Cost at Re_tau 180 (counts, line 30 core hours)
- *V:* stores what 1c stores, plus one number per wave and age. But (4) sums over trios *and* disturbers: 2e6 wave trios x 5e3 waves x about 1e7 for the heights = 1e17 or more per age, against 1e14 in the whole line. With 60 ages that is **6e4 times the line for one round,** more for several; growth at least Re^7.
- *W:* 2e6 x 260³ numbers, 4e13. Out of reach.
- Sampling the sum in (4) would be a numerical limit, not a cutoff. Uncounted.

## 7. Relatives (search summaries only)
- Random coupling stands behind DIA, which fails a random Galilean change: [review](https://arxiv.org/abs/1011.2383), [Kraichnan 1964](https://scilit.com/publications/b5dcc6b30d2cbb73e07956e9dda542fb). N1 and N3 sharpen this.
- Lagrangian history, Kaneda, test field: [Bos and Bertoglio](https://arxiv.org/abs/1301.5519). V is nearest to the test-field model, with a trio's cross terms for the test field. Strain form: from memory only, nothing found.
- Marked centre: [Belinicher and L'vov](https://www.weizmann.ac.il/chemphys/lvov/sites/chemphys.lvov/files/publications/_1987-jetp-66-303-belinicher_lvov_0.pdf); [critique](https://arxiv.org/abs/nlin/0506064).
- Self and cross terms cancel by the Ward identity of moving frames, used at [large wave numbers](https://arxiv.org/abs/2205.01427).
- Rheology's covariant memory, mean-Lagrangian averages: not searched.
- *Ours* (ride, carried, sweep, co-moving, test field): T1 to T3; form Q; `system-behind` 1; glue. No novelty claimed.

## 8. What would kill them
- *N1, N2:* a copy process on pairs with both numbers right. *W:* harm in exact draws that doesn't fall as d². *V:* a feeding memory, or R driven negative. *Core* ("average the trio, not its legs"): an exact exchange changed by a uniform ride, which can't happen.
- **PARKED:** (4) without the disturbers' sum. Missing: the cross terms from pairs.

**Not checked:** walls, R marched, the slaved case by program, N1 to N4 by a second hand. **Slips:** V was made after H broke, with P's and W's numbers seen; the reason was H's breakdown. Nothing refused, no closed file opened, repository untouched.
**Files:** `net.py`, `lad.c`, `ext.c`, `build.py` (committed one), `forms.py`, `run.py` (w, s, x, b, u, d), `forms_h.py`, `t1.py`, `t2.py`, `fade.py`, `laws.py`, logs. In logs 1 = W1, 2 = W2, B = V (not the project's form B); a number behind the letter is the uniform ride.

---
## Lab book entry
### Can pairs ride along? (Walrada, 28 December 2026)
**Question.** Can a closure on pairs treat a large slow swirl as a ride, with energy, possible averages, whole memory and no dividing size?
**Reasoning.** In copies that close on pairs, k² V² th (ride counted as forgetting) and .4 u'² d² th (drain) hold the same th, for couplings of any memory. Sharing a ride asks m_i = m_j, right payment m_i.m_j = 0. So the memory must belong to the trio: dt/da = L t + int K t, with all nine pairs of legs. Then slow swirls cancel by themselves, as (d/k)².
**Outcome.** A no-go with four exits, and forms W and V. Weak exchange with a streak: miss by trio .53 (pairs) to .14 and .15. Strong exchange: no gain, often worse. Cost between walls at least 1e5 times the line.
**Label.** HINT, one hand, unjudged.
**What broke.** "Strangers are the worst start for the ride": not for a uniform one. "A coupling that remembers could help." "Take the ride off, and pairs get better": only where the ride is the main fault.
**What it taught.** (1) Harm is averaging three legs apart. (2) The border between carrying and disturbing is an output: how smooth the exchange is from trio to neighbouring trio. (3) A wave can't ride, only a trio or a place can. (4) Disturbers must ride too, or the harm returns one floor up.
