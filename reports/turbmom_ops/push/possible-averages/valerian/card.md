# Averages possible by construction: a clash, and what survives it (Valerian, commit 3236781, 2026-12-26)
Labels: [P] proved here on paper; [N] checked numerically, made-up or small cases; [A] argued; [M] from memory; [S] stored report of ours, source not reread.
I read `prior_art_before.md` (Crispin) after my argument was formed and before the card was written. No box constant, skewness or weak-shear number was computed.

## Answer in five lines
1. **D0 to D5 clash if N is a smooth rule of the present averages.** The culprit is D1(b), exact linear motion while three swirls remember each other. Slow carrying isn't needed for this (Theorem A). It holds for any rule, whatever process stands behind it.
2. So something like 1c's cap isn't an accident: a present-average rule that is right for weakly stirred settled flow and possible from every start **must** be singular where a swirl is absent.
3. Keeping the past (two times) lifts that clash, but in the only class with a known process (many copies, Gaussian noise and loss) slow carrying then breaks (Theorem B).
4. **Cheapest to give up: D1(b).** Then a process exists, with existence and limit proved on finite nets. It keeps D0, D1(a), D2(a, b), D3 and has Kaneda's numbers in round steady turbulence. It is a relative of **our own seventh form**, not new.
5. The seventh form as written has a fault I found on the way: in lopsided states very large swirls keep an effect that doesn't fade (Theorem C). One change cures it without walls. Between walls the cure is only sketched.

## 1. The demands made exact
State: R (one wave or plan wave each; heights and components inside the matrix), U, trios (a,b,c), true couplings B with b_a + b_b + b_c = 0.
| | Exact form used here |
|---|---|
| D0 | for every R(0) >= 0, singular ones included, a random process exists whose pair average obeys the equation |
| D1a | L[U] R + R L[U]^H stands in dR/dt |
| D1b | in weakly stirred, settled, linearly stable flow, N -> N2 to leading order: N2 = B T + mirror, T = ∫_0^inf ds (e^(L_a s) x e^(L_b s) x e^(L_c s)) sigma(R), sigma = the three products B R R. Exact there (`counterexamples.md` item 4) |
| D2a / D2b | trace of N over each trio's three legs is 0 on average / in each draw |
| D3a | L -> L - i k.V leaves N unchanged |
| D3b1 | the same, V drawn anew but **shared by all copies**: follows from D3a, one draw at a time |
| D3b2 | V is itself a swirl: it stands in R, each copy has its own |
| D3c | D3b2 as the limit of swirls r times larger at fixed energy; effect falls at least tenfold from r = 30 to 300 |

D3b1 and D3b2 are different demands, and the brief's (b) covers both. Frozen random couplings meet the first and break the second.
**Jointly possible:** D0+D1a+D2ab+D3abc yes (section 5). D0+D1ab+D2ab+D3a+D3b1 yes (frozen couplings, two times). D1ab+D2a+D3abc without D0 yes (form 8). D0+D1b with smooth present averages: no.
D0+D1b+D3b2 with two times: not in the copies' class; outside it open.

## 2. Theorem A: present averages, exact memory and possibility exclude each other [P]
**Premises**
- **P1** N = N[R] depends on the present averages (U, walls, stirring given).
- **P2** averages stay possible from every start (D0).
- **P3** D1b as above.
- **P4** the small-swirl limit is regular: N[eR]/e² -> n2[R], uniformly for bounded R, with n2 continuous up to the border (R singular).
- **P5** for some trio, the push on leg a isn't an eigenvector of L_a.

**Proof**
1. *Door condition.* If R f = 0 at the start, then d/dt f^H R f = f^H (N + Q) f, Q the stirring (the linear part gives 0). Since f^H R f is 0 and may not become negative, f^H (N + Q) f >= 0.
2. *n2 = N2 on settled states.* These are the R = ∫ e^(Ls) Q e^(L^H s) ds with Q > 0. P3 gives n2 = N2 there; by P4 also on their border.
3. *A border state.* Let L_b b = l_b b and L_c c = l_c c, both decaying; stir only b and c, along these modes. Then R_b = bb^H, R_c = cc^H, R_a = 0, Q_a = 0 is settled at leading order (limit of Q_a = d -> 0).
4. *N2 there.* With e = B_a(b,c): sigma has one term, T = -(L_a + l_b + l_c)^(-1) e, so **N2_aa = e T^H + T e^H**. This matrix has rank at most two and eigenvalues
   Re<T,e> -+ sqrt(|e|²|T|² - (Im<T,e>)²). The lower one is **negative unless T is parallel to e**, that is, unless e is an eigenvector of L_a.
5. Take f along that direction: f^H n2 f < 0 with R_a f = 0 and Q_a = 0. This contradicts step 1 for small e. QED.

The sign of the eigenvalue doesn't depend on the inner product (congruence), so heights and pressure change nothing. Normal L (rotation, waves) is enough; transient growth isn't needed.
**Between walls** [N] (`a_walls.py`; true linear operator, no slip, true push, least damped modes; lowest over greatest eigenvalue of N2_aa, three trios each, 48 and 64 points):
| | trio 1 | trio 2 | trio 3 |
|---|---|---|---|
| Couette, Re 300 | -0.326 | -0.025 / -0.001 (*) | -0.220 |
| Poiseuille, Re 1000 | -0.726 | -0.370 | -0.461 |
| no main flow | -0.028 | -0.033 | -0.036 |

(*) Not settled between grids. Couette modes come in pairs with equal decay, and I think the program picked different partners; not checked. The sign is the same.
Real flow isn't in conflict: there R_a isn't zero but of order e², and at that size N does change by a finite fraction. A smooth rule can't see this.

**What each premise buys when dropped**
| Dropped | What is then possible | Example | Price |
|---|---|---|---|
| P1 | D0+D1ab+D2ab | frozen random couplings with two times | slow carrying (Theorem B) |
| P2 | D1ab+D2a+D3 | form 8 / 1c without cap | negative averages, also steady ones (JUDGED, `version2_equation_8_derivation.md`) |
| **P3** | D0+D1a+D2ab+D3 | section 5 | straining is absent from the three-swirl memory |
| P4 | D0 and D1b together, singular rule | **1c's cap** | a rule without a limit where a swirl is absent; steady states hard to find |
| P5 | everything smooth | L a number on every pushed leg: round box, viscosity only | no shear, rotation or walls |

*The cap falls under P4, exactly.* For settled R, e^(Ls) R e^(L^H s) = ∫_s^inf e^(Lr) Q e^(L^H r) dr <= R, so the cap is **idle** on all settled weak states and 1c keeps P3 [P; its fading vanishes in this limit]. The judge of 1c found
"no limit" where survivors and R vanish together. Theorem A says such a point has to exist. **I disagree with the brief here:** no equation of motion asks for the cap, but P1, P2 and P3 together ask for something singular.

## 3. Theorem B: with the past kept, copies are carried apart
**Class:** two-time pair equations of a process with Gaussian noise D and causal loss S whose law depends on averages, dC/dt = L C + S*C + D*g^H, dg/dt = L g + S*g. Per trio D_a = Gam(t,s) times (b_a)² C_b C_c. This holds all known processes of the many-copies kind.
1. *Energy fixes the loss* [P]. Asking the trio sum to vanish for all b with b_a + b_b + b_c = 0, with memories that multiply, forces S_a = Gam b_a b_b g_b C_c + (b,c swapped), the same Gam on all three legs.
2. *Possible for all C forces |Gam| <= 1* [P]. Take C_b = C_c = 1 at all times: Gam itself must be a positive kernel. Full strength at age zero (exact) is Gam(t,t) = 1, so |Gam(t,s)| <= 1. No positive kernel can give back memory that carrying has taken.
   Undoing it would need exp(+k²V²(t-s)²/2) > 1. And D1b requires Gam -> 1 for weak swirls.
3. *A held uniform swirl velocity V* [P for copies -> infinity; N: random matrix 1500 x 1500 agrees within 0.001 at kVt = 0.5, 1, 2, 4]. With Gam = 1, g' = -k²V² g*g, so g = J1(2kVt)/(kVt), while the true carrying of one draw only turns a phase. The like-size memory is then at most
   ∫|g|³ dt = **0.694/(kV)** when p and q are as fast as k. It goes to zero as V grows; the exact N doesn't change at all. D3b2 and D3c broken.

*Loophole, named:* let Gam of long trios forget very fast. Then D1b is given up for these trios and a rule for "how fast" is needed. White couplings are the end of that road.
*Not covered:* processes that aren't Gaussian given their averages, or closures that carry more than pairs. **So this isn't "no process can".** The exact equations are a process that meets everything; they only fail to be an equation for pairs.
*One such process, open:* a population of trios, each moving by the exact three-swirl equations with exact L, partners redrawn at a rate. It meets D0, D1ab, D2ab, and long swirls disturb nobody else's trio [A]. It carries the law of three swirls, not R; and the redrawing rate,
and how many trios a swirl sits in at once, are numbers to find. With many weak trios at once it becomes the class above.

## 4. Theorem C: a possible one-time process may not put structure into the memory of a carried swirl [P]
Let a long trio with uniform V act on R by noise and linear loss, sum_n X_n R X_n^H - A R - R A^H. If this is to vanish for all R, every X_n is a number.
*Proof.* Take R = ff^H and project off f: sum_n |P X_n f|² = 0, so X_n f is parallel to f for every f. QED.
For couplings M^H B(Mu, Mu) one finds X = kV M^H M and the effect is -(1/2)[X,[X,R]]. So shear motion, a fading that depends on height, or one that depends on direction, all disturb slow carrying **if they sit on the two carried swirls**.
Our seventh form has them there (its A_s isn't even Hermitian between walls). Its judge checked that uniform carrying adds nothing to the *fading*; the *exchange* is where it fails, and only in lopsided states or between walls. In round states A_s is a number, and nothing is wrong.

## 5. The process that survives without D1(b)
**W, in words:** many copies of the flow. Swirl a of one copy, b of another and c of a third push each other by the true coupling, dimmed by how much the three still remember, with a sign that is drawn afresh at every moment.

    du^i = L[U] u^i dt + (1/M) sum over copies j,l and labels s >= 0 of  w_s(u^j, u^l) o dW_s^(ijl)          (Stratonovich; one W for the three members of a trio)
    U:  mean momentum equation with the stress averaged over copies

Two choices of w_s; A_c(s) is the memory of one swirl (below):
- **W0** (our seventh form): w_s(u,u) = A^H B(A u, A u). Energy: <u, A^H B(Au,Au)> = <w, B(w,w)> = 0, any A. D3c fails by Theorem C.
- **W1** (carrier form): B is a sum of three pieces, "c carries a and b": ∫ u_a.(u_c.grad)u_b. Each conserves energy by itself, for any solenoidal carrier without flow through the walls. Put the operator memory on the **carrier only**: w_s = sum over c of g_a g_b (A_c u_c carries a, b),
  with g = [tr(A^H A)/tr(1)]^(1/2) a number. For a uniform carrier X is then a number, so the effect is zero.

**Random:** signs W, start, stirring. **Shared between copies:** U, A, L. **Depends on averages:** U and A (through R).

**Pair equation (M -> infinity), trio by trio:**

    N_aa = ∫ds [ w_a (R_b x R_c) w_a^H - Z_a R_a - R_a Z_a^H ],   Z_a = -(1/2)[ w_a(w_b(.,R_c)) + w_a(w_c(.,R_b)) ]

**Existence and limit** [P, finite net, R bounded at the start]
1. In every draw the couplings keep sum_i |u^i|² exactly, so E(t) <= E(0) e^(2Kt), K the largest growth rate of L; with U moving, the same with U's energy. No blow-up, for each M.
2. For trios of three different waves, the Itô drift of the sampled average R^ is exactly the right side above at R^. Two like members in one trio add O(1/M).
3. The random rest has variance at most const E³ t/M. The right side is locally Lipschitz: A obeys dA/ds = -(1/2)(h + V)A with h >= 0 and V >= nu k² > 0, so |A| <= e^(-nu k² s/2) and differences in R stay integrable over s.
4. Gronwall and Doob: E sup|R^ - R|² <= C/M on any finite time. So R is a limit of averages: R >= 0 from every start, singular ones included, one solution, no cap.

For white random couplings this is a theorem and not only counting as in Known item 1. Not covered: infinitely many waves, nu -> 0, times growing with M.
**Check** [N] (`b_process.py`; three legs of three components, non-normal L, three operator memories, W0 couplings, rank-one start with leg a **empty**): traces of R at t = 1
| | a | b | c |
|---|---|---|---|
| pair equation (steps 0.01 and 0.005 agree to 1e-4) | 0.688 | 1.072 | 1.436 |
| 8 copies | 0.704(14) | 1.098(15) | 1.460(23) |
| 24 copies, step 0.02 | 0.687(15) | 1.106(20) | 1.450(32) |
| 24 copies, step 0.01 | 0.686(16) | 1.104(18) | 1.377(28) |

Largest gap 2.1 standard errors. Spread of one draw falls from 0.24 to 0.12 for leg a. Couplings sum to zero at 3e-16. Lowest eigenvalue 0. The exact settled rule N2 from the same start, leg a unstirred: lowest eigenvalue over trace **-0.072** by t = 0.05 (Theorem A at work).

**Slow carrying** [N] (`c_carry.py`; true couplings without walls, lopsided smooth R, made-up memory matrices): effect on R_k over k²V²R_k
| memory | r = 10 | 30 | 300 | 3000 | fall 30 to 300 |
|---|---|---|---|---|---|
| a number | 1.7e-2 | 1.9e-3 | 1.9e-5 | 1.9e-7 | 100 |
| matrix on all three legs (W0) | 2.0e-3 | 2.9e-4 | 1.3e-4 | 1.3e-4 | **2.2** |
| matrix on the carrier only (W1) | 7.1e-3 | 7.6e-4 | 7.6e-6 | 7.6e-8 | 100 |

**The memory A.** Taken from the seventh form: dA/ds = -(1/2)P(h_s + V)PA, h_s the pressure fading, computed from R with gradients only. It is an assumption, and Theorem B says why it must be separate: the process's own response is damped by white carrying at a rate of order k²V²theta.
In a process of this kind that obeys D3b2, memory can't be the process's own response.
**Round steady turbulence** [P by algebra, given the judged reduction of the seventh form]: A² = G(s), all three pieces carry the same number, W0 = W1, trio time ∫GGG ds: Kaneda's theory. So D5 is inherited, both numbers, the skewness included, which lies above the band asked. I expect nothing better.
**Turning, as an option.** The turning half of L (L minus its mirror, halved) is unitary and can go into the couplings without touching D0, D2b or D3b2; lags must then interfere (`ideas/v2_spin_in_memory.md`, judged without walls only). The straining half can't: it breaks D2b
(<u,[L,B]> = <u,(L+L^H)B>, not zero).

**Between walls**
- Energy trio by trio with a memory that depends on height: **yes**, W0 and W1, exactly. *Slow carrying as well:* W0 no; W1 yes, if the carrier is dimmed rightly.
- *Dimming rightly* [A; the bound is P for flat walls]: weight the carrier's **vorticity** by the memory at height y and recover a solenoidal velocity w with no flow through the walls. Then ||grad w|| = ||curl w|| <= max(g) ||grad u_c||, so a nearly uniform carrier stays nearly uniform. Weighting its velocity
  makes shear out of nothing.
- The carried swirls keep one number per plan wave, the same at all heights. That is crude: a plan wave holds near-wall and outer motion. Moving their dimming onto the carrier's vorticity too is possible; I have no rule for how. PARKED: a rule from the equations.
- The dimmed carrier may slip at the wall. This puts the y³ law of -<uv> at risk. Not checked.

## 6. Process against demand (own algebra)
| Process | D0 | D1a | D1b | D2a/b | D3a, b1 | D3b2, c | D4 | D5 |
|---|---|---|---|---|---|---|---|---|
| Exact equations | met | met | met | met/met | met | met | met | not an equation for pairs |
| Frozen random couplings, two times | met (counting) | met | met: Gam = 1 | met/met | met: phases cancel, k = p+q | **broken**: g = J1(2x)/x | met | broken: k^(-3/2) [S] |
| White couplings, strength given | met [P] | met | **broken**: no memory | met/met | met | met: [1,[1,R]] = 0 | **broken**: strength | depends on it |
| Clipped Markov closure | met, by clipping | met | broken where it clips (Thm A) | met/no | met | broken: its rate counts V [S] | met | no |
| Form 8, 1c without cap | **broken**: eT^H + Te^H | met | met | met/no process | met | met: gain GRG^H = loss | met; choices | Kaneda |
| 1c | singular where R vanishes; no process known | met | met: cap idle when settled | met/no process | met | met without cap; cap not checked | met; choices | Kaneda |
| W0 = seventh form | met [P] | met | **broken** | met/met | met | round: met; else **broken** (Thm C) | met; choices | Kaneda |
| **W1** | met [P] | met | **broken** | met/met | met | met without walls | met; choices | Kaneda |

## 7. Every number and choice in W1
| Item | Origin |
|---|---|
| Couplings, L, 1/2 in the drift | exact |
| Trio time ∫ds over labels, equal weight | Kaneda's in the round state; elsewhere a **choice** |
| h_s and its 1/2 | seventh form's assumption: grip is lost as pressure and viscosity change a particle's velocity |
| Which leg takes the operator (carrier) | forced by Theorem C, given D0, one time and D3b2 |
| g as root of a trace | **choice**; free of R, so it also exists at R = 0 |
| Present R in the memory | choice; exact when settled |
| M | goes to infinity |
| Fitted | none |

## 8. What would kill it
- *Theorem A:* a rule of present averages, smooth up to the border, right for weakly stirred settled flow and never negative. Or an error in step 2: that settled states reach the border state.
- *Theorem B, step 3:* a process in the class with Gam(t,t) = 1 whose like-size exchange survives V -> infinity without a fast-forgetting Gam. *Theorem C:* one matrix X, not a number, with zero effect for all R.
- *W1 as a form:* an effect of swirls 30 to 300 times larger that falls less than tenfold with its **own** h_s; or a round answer that isn't Kaneda's; or a miss in shear beyond the marks.
- *The core ("possible because something real has them, memory without straining"):* evidence that straining inside the three-swirl memory carries most of the momentum at the shear of a wall layer. **I expect this to be the danger.** In a log layer the shear is as fast as the swirls,
  so nothing small protects the omission. In weak shear W lacks one of the first-order parts; I can't give its sign.

## 9. Weakest step, and what I didn't check
- **Weakest:** calling D1b the cheap one. By logic it is one premise of five; by physics it may be dear in shear, as said. If the examiner finds shear badly wrong, the next cheapest is P1: a process that carries trios, not pairs.
- P4 is a real restriction: 1c lives by breaking it. Theorem A doesn't call the cap wrong, only unavoidable in kind.
- Theorem B binds one class. I know no argument for two-time pair rules without a Gaussian process behind them.
- Not checked: W1 between walls in any program; W1 with its own h_s; steady states of W (existence, uniqueness, whether turbulence lasts unstirred); cost; whether D3c fails by much in the seventh form with its own A_s. The pair equation was checked against copies for W0's kind of coupling only.

## 10. Earlier work of ours, and papers
**Searched** in derivations, ledger, ideas, judge, push: realizab/realisab, random coupling, random Galilean, decimation, trilemma, embedding, relabel. **Hits:** `ideas/v2_equation_7.md` (W0, complete), `v2_spin_in_memory.md` (interfering lags), `v2_equation_8.md` and its judge (negative averages, also steady),
`prior_art_reports/lra_t_optriad_checked_before.md` (the trilemma as a remark), `ideas/v2_one_or_two_times.md`. **Mine, as far as this search goes:** Theorem A and the place it gives the cap; Theorem C and the fault in the seventh form; the carrier form; the proof of the copies' limit for white couplings.
**Papers, none reread for this card:** Kraichnan 1961 (copies) [M]; Kraichnan 1971, JFM 47, 513 (invariant one-time model; search result only); Frisch, Lesieur & Brissaud 1974, https://doi.org/10.1017/S0022112074001303 (white random couplings) [S]; Gotoh, Rogallo & Herring 1992, Kyoto repository (one-time Kaneda theory,
said to be possible) [S]; Bowman, Krommes & Ottaviani 1993, https://www.math.ualberta.ca/~bowman/publications/rmc1.pdf [S]; Krommes 2002, https://bp-pub.pppl.gov/pub_report/2001/PPPL-3546.pdf [S]. The door condition is textbook (Nagumo), as is the semicircle law [M]. In the round box W is therefore published ground.

## 11. Draft lab book entry
**Question.** Can averages be possible by construction and the linear motion exact in the memory? **Reasoning.** Empty one swirl a and let b, c push it: N_aa = e T^H + T e^H, T = -(L_a + l_b + l_c)^(-1) e, negative in one direction unless T is parallel to e.
**Outcome.** `HINT`, unjudged: no smooth rule of present averages can do both. **Broke on.** D1(b). **Taught.** A cap is the price of exact memory in a present-average rule; a memory with structure belongs on the carrier, not on the carried. **Unsure.** How dear the missing straining is in strong shear.

Files beside this card: `a_walls.py`, `b_process.py`, `c_carry.py` and their `.log` (1, 22 and 2 seconds).
