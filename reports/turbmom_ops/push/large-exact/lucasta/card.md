# Card: who pays whom, and why no border can be harmless (Lucasta, 2026-12-26; paper, unjudged)

**Answers in five lines**
1. The slope error comes, I think, from one part of the dropped piece: **the energy that waves of one length pay to waves of other lengths** (the *bill*). Without it long waves live free, need less shear, and the slope constant rises. HINT, with a test that can refute it.
2. The dropped piece can be put back exactly, with no number and no border, but only as an endless chain of equations. Every cut of the chain that I found needs the answer of like-sized swirls.
3. Yes, on paper: add the larger swirls one thin slice at a time (form 1). Its simplest cut is our own older stage rule (Runa), which already misses the box mark. **It closes there.**
4. Form 1: no finite count. Form 2: 20 to 26 core hours at Re_tau 180, growth about 1.1. Form 3: about 44, growth 0.3 to 0.9. All good to a factor of 3 at best.
5. **A general limit:** if the place of the border truly never matters, following the large motions was not needed. If it matters, mark 3.3 bites.

**Where I disagree with the brief.** The restricted model doesn't follow "the largest" motions. It follows those that don't vary along the stream, of every width. What it drops is the exchange among waves *as large as* the ones it keeps. So "largest exact" and "restricted model" are different ideas, and the 0.77 says little about the first.

## Question 1. The bill
K = everything uniform along x (mean, streaks, rolls), w = waves (kx not 0), N = the part of w-on-w that lands on waves.

    dw/dt = A[K] w + N ,     dK/dt = B(K,K) + <B(w,w)>_x + ...                          exact
    each length kx, long-time average:   take(kx) - viscous loss(kx) = bill(kx) ,   sum over kx of bill = 0      exact

- N never pushes K directly. It acts on the mean only through which waves live, how strong they are, and their shape.
- **Without N** every living length has bill 0, so its long-time growth on K is exactly 0. Also exact: put any factor c in front of the wave stress and w -> w/sqrt(c) removes it. The mean can't know how strong waves "should" be.
- **Selection.** Suppose the kept flows form one family ordered by shear S, and each length kx breaks even at its own S(kx). Then the restricted flow settles at the *cheapest* length: S = min S(kx). So
      (all waves) has the least shear and the largest slope constant;  fewer waves: more shear;  bills on the donors: more shear.
  The family is the assumption, and is the weak step. With no family ordered by S it is only a picture.

| Published | Fits? |
|---|---|
| Same channel: all waves 0.77, one wave (508 wall units long) 0.53, full 0.40 ([Farrell 2016](https://arxiv.org/abs/1512.06018)) | yes, in this order |
| **For one kept length N is zero anyway** (check_switches). So its 0.53 against 0.77 can't come from scrambled phases or lost pressure exchange. It is about who lives | yes; this speaks against the rivals |
| One wave 150 to 160 long gives 0.41 ([Bretheim](https://arxiv.org/abs/1412.2299)) | yes: a short wave pays viscosity instead. That it lands on 0.41 is a choice, not a result |
| Free waves: only the longest live (2772 down to about 460 long; the five longest at Re_tau 180) | yes |
| Full Couette flow, R = 600: the longest wave takes 0.0985, loses 0.0646 to viscosity and pays 0.0386 to other lengths, **0.37 of its losses**. On the true K, without N, it would grow (+0.0204). N doesn't help it take energy ([Nikolaidis](https://arxiv.org/abs/1801.02093)) | yes, the most direct evidence. But growth 0.020 and bill 0.039 aren't equal: its shape changes too |
| 0.71 at Re_tau 350, 0.77 at 950; nearly no error at 65 | yes: at low speed viscosity collects the bill. Two points only |
| Uniform shear, no walls: dropping N raises production (quoted in [part 1](https://arxiv.org/abs/2108.12395)) | yes, same sign: more stress per shear |
| Cut-moving runs, friction -20, +10, +15, +7% | **not predicted.** Friction mixes slope and level. All waves: level 14.0 against 5.1, so its line lies above the true one up to y+ 1650: friction low. One wave: level 6.6, below the true line from y+ 12 on: friction high. Two errors of opposite sign heal at different rates; that is a reading afterwards |
| Small swirls' own exchange given back at a cut of 246 wall units in width changes the statistics little ([part 2](https://arxiv.org/abs/2112.01972), run A) | allowed, not predicted: that small, they pay viscosity |

**Rivals.** (a) *Lost pressure exchange:* true in the runs (u too strong, v and w too weak), but weaker v means more shear, the wrong sign for the slope; and one wave lacks it too. (b) *Part 1's reading:* too much shear at y+ 20 to 30 must be paid back above, at fixed flow rate. That explains friction. It can't be a law for the slope in wall units, which doesn't know how the flow is driven.
**Not settled:** the level error. One wave cures most of it without any N, so I count it to the free long waves too, without an argument.

### Prediction for Calliope, made before any run
Four runs from one start, fixed pressure force, several lengths kx in the box. At every step a(kx) = Re<w,N>/<w,w> per length |kx|, over the whole depth.

    0: full     A: N removed     B: N - a w  (bill cancelled, all else kept)     C: a w alone  (only the bill)

B and C keep total energy exactly (check_switches, 1e-16), and in B every length has bill 0. D = mean of y dU+/dy from y+ = 50 to 0.5 half-gaps, f = (D0 - D)/(D0 - DA).
- **I say:** DA < D0; **f_B at least 2/3** (all of N but the bill doesn't save the slope); **f_C at most 1/3** (the bill alone nearly does).
- **Refuted if** f_B is at most 1/3, or f_C at least 2/3. No reading if D0 - DA is under four times its noise.
- *Bold because* on random fields a w is at most about 5% of N in size (N - a w keeps 0.999 or more of N's), so B is nearly the full equation. In real flow the share will be larger.
- *Second, cheaper:* keep only the longest wave (kx h = 2 in Farrell's box). I say slope constant at least 0.70. Refuted at 0.53 or less.

## A limit on every split (exact, given its two premises)
Let A(b) be the mean flow when sizes above b are followed and the rest is replaced. Premises: with everything followed A is the true one, and A depends on b without jumps (same branch of solutions).

    A(largest size) - A(true) = sum over all borders of the change per step

1. If no border matters, A(largest) = A(true): **the averages alone were already right, and nothing had to be followed.**
2. So the change per step *is* the fault of the replacement at that size. An experiment isn't needed to see it.
3. Mark 3.3 at one border says nothing about the rest. Passed at every border from h to 10 wall units at Re_tau 700 (10.5 steps of 1.5) it still allows 0.20 in the slope constant.
4. A split can pass 3.3 honestly only on a plateau: the followed part already holds what matters and the replacement is idle. That is a coarse simulation, at its price (growth 2 or more).

**So 3.3 is met by construction only by an exact replacement** (form 1), or by having no border at all (form 2, which then has an *order* that matters).

## Form 1. Add the larger swirls one thin slice at a time (exact; best answer to question 3)
Label a swirl by its wave k along the walls; heights stay whole. *Old motion at l:* only trios whose three waves are all at least l. Now let the waves P with |P| in (l - dl, l) join. Each is one wave among endlessly many, so it feels the old motion as a linear medium:

    da_P/dt = L_P[U] a_P - int_0^inf Gamma_l,P(s) a_P(t-s) ds + f_P ,     <f_P(t) f_P(t-s)^H> = Phi_l,P(s)
    Phi   = average of [sum B(u_k,u_P-k)](t) [same]^H(t-s) in the old motion         (four swirls)
    Gamma = minus the old motion's mean answer of the same sum to a weak a_P          (payment)
    d<X>_l/dl = -(second-order answer of <X> to the slice, a_P's own response included)     for every average X
    start l = infinity: only viscosity, shear, rotation, walls (L).   End l = 0:  nu U'' - d<uv>/dy + force = 0

- **Every size plays both parts:** first the large one that stirs all smaller ones, then one of the crowd. No size and no height is special.
- **Why second order is enough:** trios with two members in the slice are a share that goes to zero with dl (0.25, 0.15, 0.085, 0.046 for dl/l = 0.4 to 0.05; check_slice, weighted towards like sizes).
- **Premises:** endless plan; the old motion forgets over distance and time; it lives, or is kept alive by a source; averages exist. HINT, no proof.
- **3.3:** met by construction. The order of joining is free, because the end is the full equation. **Numbers:** 2 and 1/2 from squares. No choice.
- **THE STEP THAT CLOSES IT.** Gamma and Phi hold *four* swirls. Their change with l holds six, and so on. The chain stops only if the old motion's answer is written with pairs. The slice's nearest partners are of its own size, and nothing small controls that error: 0.46 to 0.48 of a size's payment goes to swirls within a factor 2 of it (Runa's estimate).
- **What would reopen it:** a closed equation, or a bound, for how motion of like size answers a weak wave (rings, memory: Gwendolyn, Marcellus); or a proof that Gamma depends on pairs only.
- *Kin:* Runa's forms A and D (`ideas/round_3/outside_wind_card.md`). New here, as far as I know: each slice is one weak wave against a crowd, so its dependence on the old motion is inside Gamma and Phi and not an extra error. Published: conditional shell elimination (McComb) and [exact size-flow equations](https://arxiv.org/abs/2205.01427) (Canet, box only), both seen as search summaries.

## Form 2. Its simplest cut, written for walls (Runa's stage rule; not new in physics)
For a trio let l = its smallest wave. All three legs use the memory that swirls had *before* the size l joined:

    dG_j(s;l)/ds = L_j[U] G_j - int_0^s Sigma_j(s-s';l) G_j(s') ds' ,   G_j(0) = 1 ,   R_j(s;l) = G_j(s;l) R_j
    Sigma_j(s;l) = -4 sum over p+q=j, m=min(j,p,q) > l  of  B_jpq [ G_p(s;m) B_pj(-q) , R_q(s;m) ]
    N_k = sum over p+q=k  int_0^inf ds { 2 B_kpq [R_p(s;l) x R_q(s;l)] B_kpq^H G_k(s;l)^H + 4 B_kpq [ G_p(s;l) B_pk(-q) (R_k(s;l)^H x R_q(s;l)^*) ] } + h.c.
    0 = L_k R_k + R_k L_k^H + N_k ,      0 = force + nu U'' - d<uv>/dy

- **Exact:** L (shear, rotation, viscosity, pressure, no slip); kick size; energy trio by trio, since the three legs share one memory (1e-15; unequal memories leave 0.20).
- **Assumed:** (i) *a trio is ended only by swirls smaller than all its members*; (ii) memories multiply; (iii) correlation = energy times response. **Choice (1):** what "size" means along the walls, sqrt(kx² + a² kz²) with a = 1, tested at 2/3 and 3/2. The exact answer can't depend on a, this one can: **3.3 is not met by construction**, and the drift with a measures the error.
- **Long carriers** never enter a trio of like-sized waves. In long-with-two-short trios they still do, falsely: weak point.
- **Known against it:** box constant 1.41 and 1.19 (Runa's, not mine), outside the mark. In a one-swirl example it was worse than counting everybody. (ii) is the step that failed in weak shear. In walls possible averages aren't assured, so it needs 1c's cap; in truth it is 1c's family with another memory. **PARKED.** Missing: how a larger swirl's *strain* ends the grip of a trio, without its carrying.

## Form 3. A chain of followed bands, each paying what the next is seen to take (Tancred's windows, bill settled)
Sizes h/r^n. Band n is a real field v in a tile for its size, up to a few sizes high, riding on a gradient A replayed from band n-1:

    dv/dt + (U + A x).grad v + v.grad(U + A x) + v.grad v - <..> + 2 Omega x v + grad p = nu lap v - div T
    T = lam(y) C(y):grad v + e ,   C = <T A><A A>^-1 and remainder e from band n+1
    lam(y) fixed at each height by:   energy band n loses through T, e included = energy band n+1 takes from A         one equation, one unknown

- Mends TB's fault: the kick gets a named payer, because the loss is set *after* the parent has answered.
- **Assumed:** a band feels its parent as a uniform gradient; places are alike given A. **Choices (4):** r = 4, waves per tile 48, tile width, gradient only.
- **3.3 can't be met by construction.** The border cuts through like-sized trios, about half of the payment; Severin found 0.86 of the parent-child term dropped there. **PARKED.** Missing: like-sized partners across the border, the same step as in form 1. C keeps Severin's other open points (oblong windows, a direction rule).

## What each form does
| | Form 1 | Form 2 | Form 3 |
|---|---|---|---|
| Box, no mean flow | same equation, L = viscosity | Runa's stage rule; 1.41 / 1.19, misses | bands without walls; needs a source; no answer yet |
| Smooth wall | exact, y³ | no slip in every G and R: y³; no distance used | no slip in every tile: y³ |
| Rotation | exact | in L of all three legs, so it alters memory and supply | in every band |
| Laminar | stays a solution | R = 0 solves; nothing says which state lasts | bands die, T = 0 |

## Question 4. Cost
| | What is counted | Core hours at Re_tau 180 | Growth |
|---|---|---|---|
| Form 1, the equation | n swirls need about (waves x heights)^(n-1) numbers, n without end | none | none |
| Form 2, the equation | Thorvald's 1c sum plus one memory per level (24): 15 + 5, with cap 21 + 5 | 20 to 26 (his range: a third to four times) | about 1.1 |
| Form 2, one way to solve it | memories follow in one sweep from small to large, no rounds for G at given R; rounds for R and U stay | same | same |
| Form 3 | 48³ points, 1590 operations, 100 steps x 500 turnovers, 3 rounds, L(L+1)/2 tiles, L = log2(Re/25) | 44 | 0.3 to 0.9, falling: like ln² Re |
| Any split on its plateau | whole depth followed | severin.md (a) | 2 or more |

Lines: 2.4 for growth 1, 13 for growth 0.5, stop at 30. **Nothing passes.** Form 3 shows that following motion need not cost Re²: that holds if one tile spans the *whole depth*. Steps, turnovers and rounds in it are my assumptions.

## Every form tried: 6
1. Form 1. 2. Form 2. 3. Form 3. 4. *Order by the smallest swirl of a trio:* dropped, long carriers get into every memory. 5. *Restricted model plus the bill alone:* a test (run C), not a rule: the bill is read from N itself. 6. *Let the followed part set the memory of the rest, by asking that the border not matter:* one unknown, but every average asks for its own value; PARKED, missing a reason to pick one.
**Kills.** Core of question 1: f_B at most 1/3. Form 1: a premise fails (motion that doesn't forget along the stream). Form 2: answer moves with a, or the box mark, already missed. Form 3: slope moves with r.

## Not checked
Any motion in time; whether forms 2 and 3 stay turbulent; form 1's premises; that lengths which break even order the flows. Read in large part: Farrell 2016, Nikolaidis, Bretheim, Farrell 2018 ([1808.03870](https://arxiv.org/abs/1808.03870)), GQL parts 1 and 2; none counted as in full. Abstract or search summary only: Kellam's dissertation, a cut study that may hold slopes ([UNH](https://scholars.unh.edu/dissertation/2475), download refused), Hernandez & Hwang 2020, [Risha 2026](https://www.its.caltech.edu/~jbae/publications/Risha_et_al_2026_JPC.pdf) (skimmed), Re_tau 65 (quoted by Farrell). Own work searched: renormalisation, eliminate, outside wind, nested, larger swirls + memory.
