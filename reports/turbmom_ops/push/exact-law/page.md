# Swirls and memory kept whole: the exact two-time law and what it leaves open (Volkrun, 28 December 2026)
**JUDGED (Ermgard, [report](../../judge/push_exact_law_derivation.md), whose wordings bind): the exact law is sound with limits; the page is unsound as worded; form P is not ready to freeze. New there: P can't keep alive a swirl that viscosity damps faster than about twice the rate at which its pushers forget. "The fault is in W, not in C" is wrong.**
**Before the ruling: one hand, screen-grade.** Read at b7e14fbb. Nothing fitted, no scored flow, no measured number. u = swirls, no slip; U = steady mean; R = <u u^H>; C(a) = <u(t) u(t-a)^H>; L = exact linear motion about U; n = swirl on swirl less its mean; W = <n u^H>.

**In four lines**
1. The exact law holds in *any* steady state, driven, viscous, between walls. "Needs equilibrium" is wrong for it.
2. Alone it renames: every smooth possible C obeys it, for any R. It gives no energy and no stress. It does give all possible memories, without a limiter.
3. Memory K and exchange W must be assumed. Form P does it with one sentence, no limiter, and held trios that exchange nothing.
4. **Price:** P works at fixed places, so slow carrying counts as forgetting. That old obstacle stays. On marked fluid the law is exact too, but a closed form there loses "the same at every place", and costs too much between walls.

## 1. The exact part
In a steady state <d(f g*)/dt> = 0, so the time derivative is antisymmetric under the average, damped and driven or not. Split du/dt into its part along u and the rest F:

    dC/da = Om C - int_0^a K(b) C(a-b) db,   C(0) = R                              (1)
    Om R  = L R + W,        Om R + (Om R)^H = 0  (it only turns)                   (2)
    K(b)  = Phi(b) R^-1,  Phi(b) = <F(b) F(0)^H>,  Phi(0) = <n n^H> - W R^-1 W^H   (3)

- **Om is not L:** Om = L + W R^-1. The half of (2) that doesn't turn *is* the energy balance. Feeding and viscosity cancel against exchange at age zero; all forgetting sits in K.
- F(b) moves with its part along u removed at every moment, so Phi isn't the two-time average of n.
- **Walls:** no boundary term, by no slip and no flow through the wall. F vanishes there; n with its own pressure alone doesn't, so use no-slip motions.
- **Changing flow:** the same with Om(t), K(t,r) = Phi(t,r) R(r)^-1, R' = Om R + (Om R)^H. White stirring needs an extra term in (2).

**What follows exactly**
- *Possible:* for R > 0, C is possible if Phi is. Conversely every possible C with finite curvature has such a Phi. G R G^H <= R, enforced by our cap, then holds by itself for G = C R^-1.
- *End:* if Phi has finite area, and strength at every frequency in every direction, C has finite area. If a part C_w lasts for ever at frequency w, the force has none there: Phi_w R^-1 C_w = 0.
- *Left free:* R (so stress and energy), the turning half of W, and Phi. The balance fixes W + W^H only once R is known; Phi(0) needs averages of four.

*Check* (`exact.py`; six numbers, chaotic, damped, driven, L not normal): balance .9%, (2) 2%, Phi(0) read from C against (3) 5%. Om - L is .97 of L.

**The archive's two reasons.** *Equilibrium:* not needed for the ladder; without it one doesn't know R, hence the rungs' sizes. *Cut ladder:* right. Below nothing is cut, since K is tied back to C at all ages.

## 2. Closures without a limiter
V = exact coupling, k = p + q, c = C R^-1. No number is chosen in any.

### P. One curve
**Sentence:** *two swirls that push are strangers, and each goes on as its own average does.*

    Phi_k(a) = sum V_k [C_p(a) x C_q(a)] V_k^H                                     (4)
    W_k      = int_0^inf V_k [c_p x c_q](a) s c_k(a)^H da                          (5)
    s        = 1c's source: V_k^H, V_p^H, V_q^H with R_p R_q, R_k R_q, R_k R_p

Products of possible averages are possible, so (4) is.
- **Held trios exchange nothing, by proof.** Let parts last at w_p, w_q and w_k = w_p + w_q. Phi_w is a sum of squares, so Phi_w R^-1 C_w = 0 makes each trio's source vanish on its three lasting legs. A held motion is one that nobody pushes at its frequency. *Not covered:* slow tails.
- *Weak point beside carrying:* (4) lacks "- W R^-1 W^H", for which I have no rule at later ages (PARKED). So where viscosity rules, a small swirl forgets at its viscous rate, not its pushers'.

### D. Two curves (Kraichnan 1961)
**Sentence:** *what partners take goes to strangers, and what strangers bring is Gaussian.*

    G' = L G - int Sigma G,   Sigma from G_p C_q,   C = int int G Phi G^H,   W = gain (C C G) - loss (G C C)

A random system stands behind C, so its K is of positive type too. L stays whole in G. Known, not ours. As I read it, **no limiter was ever needed at fixed places if C has its own equation;** ours came with C = G R and with paths.

### Q. P or D as marked fluid sees the flow
**Exact:** let X be a marked particle, uniform over the channel. Volume is kept and nothing crosses a wall, so field and X are steady together: (1) to (3) hold for v(r,t) = u(X(t)+r, t), with the averages R of u. A uniform speed drops out; a large slow swirl fades with distance over size. This is Belinicher and L'vov's frame [1].
**Sentence:** *seen from marked fluid, pushers are strangers.*
**Weak point:** the centre is special. Exact averages are the same at every place; the closed form's are for sure only through second order. Between walls X's height joins the state: not affordable.

### K. One wave on paths, no main flow

    c_k' = - int_0^a [ sum_p J_kp R_p c_p(b) c_k(b) ] c_k(a-b) db,    J >= 0, Kaneda's factor

**Sentence:** *what makes marked fluid forget is partner times swirl, unrelated.* Second order is Kaneda's; c is possible. It is the judged "form 1" with another stranger. With main flow PARKED: energy by label isn't steady.

## 3. Tests on paper and small checks

| | P | D | Q | K |
|---|---|---|---|---|
| Energy per trio | yes | yes | by hand | with 1c's exchange |
| Possible C, no limiter | proof | known | proof | proof |
| R stays possible | not shown (the inner-limit proof's bound holds) | yes | as P, D | not shown |
| Second order, with shear and viscosity | yes, checked | yes | by hand | neither included |
| Uniform or slow large swirl | **counts as forgetting** | **the same** | harmless | harmless |
| Shear at short age | first slope L R + W exact | same | S t³ not worked out | missing |
| No slip | in no-slip motions | yes | not written | not written |
| Memory ends | not shown; held trios harmless | not shown | as P, D | not shown |

- **Carrying** (`sweep.py`, frozen Gaussian uniform speed V, given to all): P's C comes out fairly (area 1.00/kV, exact 1.25). But three such legs give a trio .69/kV, where the true trio never forgets. *The fault is in W, not in C.*
- **Second order** (`march.py`): sheared copies with random couplings, where D is exact for very many copies. P - D is 3.7e-3, 4.4e-5, 3.9e-7 as the squared coupling falls tenfold each time.
- **Strong exchange, settled** (`settle.py`; draws of 32 copies give uv .92 against D's .95, `truth.py`). The set-up favours D by design:

| shear; losses | P: uu, vv, uv | D | memory area P / D |
|---|---|---|---|
| 2; .3, .6 | 2.10, 1.36, .72 | 2.83, 1.76, .95 | .49 / .40 |
| 1; .1, .1 (one step size) | 2.75, 2.61, .55 | 4.25, 3.99, .84 | .36 / .29 |

  **P's energy and stress are 23 to 35% too low.** Both stay possible to the step's error.
- **Held legs** (`held.py`, one trio, given R): with a motion held at full size the exchange integral moves by .3% after age 20.

## 4. With the mean flow
Unknowns U, R, C. A round: march (1) once in age, (4) coming from ages already found; form (5); correct R by (2) and U by nu U' - <uv> = -y. Laminar flow solves it too.
**Cost at Re_tau 180, counted from 1c's timed sums, not timed:** (4) sits inside (5)'s gain, so no new sum over partners; the march adds about .1 core hour a round. Ten rounds: 4 (24 ages) to 11 (60 ages); 22 rounds: 9 to 24. Line: 30. D: two to three times that. The number of rounds is a guess.

## 5. Cheapest tests (somebody else fixes the lines)
1. **P, minutes:** the same copies plus a group with ten times the loss. *Kills P as printed:* stress or energy of the weakly damped groups off by over a quarter. It is at that line already.
2. **Q, under an hour:** few waves, two dimensions, fourth order. *Kills:* <v v^H> depends on distance from the particle as strongly as the exchange itself.
3. **P and D on a small wall net against exact draws.** *Kills:* exchange by wave beyond the line set for the capped forms. Few waves say nothing on carrying.

*Cores:* (1) is an identity, so nothing kills it, and it can't be evidence. P's core dies if rings carry most of K.
**My disagreement.** Don't put P between walls because it is clean: at high speed carrying starves its exchange. In P, limiter and last age for held trios don't arise, because forgetting isn't a rate. Carrying is a separate problem. Open: a trio memory for (5) that ignores carrying *and* keeps R possible.

## 6. Not checked; sources
R >= 0 in P; tails; real waves or walls in any program; Q and K in any program; Phi from `exact.py` carries noise (lowest eigenvalue -8e-4 of the highest).
**Archive** (mori, zwanzig, lanczos, langevin, projection operator, okamura): summed ladder; "pressure partner"; tree of strangers. I found (2) for a driven state in none.
**Print:** the projected law is textbook. Okamura and Mori close K by its likeness to C, in one-dimensional [2] and round turbulence [3]; P is a relative, nothing is called new. Force relation in steady states [4]; sheared steady states, R taken as input as here [5]; learned memories [6].
[1] [JETP 1987](https://www.weizmann.ac.il/chemphys/lvov/sites/chemphys.lvov/files/publications/_1987-jetp-66-303-belinicher_lvov_0.pdf); critique [nlin/0506064](https://arxiv.org/abs/nlin/0506064). [2] Phys. Rev. E 79, 056312, via its [project page](https://kaken.nii.ac.jp/en/grant/KAKENHI-PROJECT-21560067). [3] Phys. Fluids 27, 055102, [open copy](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/1909872/okamura2015.pdf), refused to me (403). [4] [2104.05222](https://arxiv.org/abs/2104.05222). [5] [0710.4188](https://arxiv.org/abs/0710.4188), [1509.08707](https://arxiv.org/abs/1509.08707). [6] [APS 2021](https://archive.aps.org/dfd/2021/a11/2). All by abstract or search summary; Kraichnan and Kaneda from memory and our record.

## Lab book entry
### Memory kept whole: the exact two-time law (Volkrun, 28 December 2026)
**Question.** Can swirls and memory be treated exactly in a driven steady flow between walls, with no limiter?
**Reasoning.** In a steady state the time derivative is antisymmetric under the average, so C' = Om C - int K C, with Om R = L R + W pure turning and K R a force's average with itself. Any such K gives a possible C. K from products of two C, and the exchange from three legs C R^-1, keep energy per trio. A lasting part is one the force doesn't touch, so held trios exchange nothing.
**Outcome.** The law is exact but holds for any R: it renames memory and fixes no stress. Form P needs no limiter; in sheared copies with random couplings it is exact at second order and 23 to 35% low when settled. Kraichnan's pair of curves needs no limiter either.
**Label.** HINT, one hand, unjudged, made-up systems.
**What broke.** "The projected law needs equilibrium." "Om equals L." The hope that whole memory also fixes the exchange. Still broken: carrying, now located in the exchange.
**What it taught.** (1) In P no limiter and no last age for held trios are needed, because forgetting isn't written as a rate. (2) At fixed places C may forget by carrying and be right; the trio may not. (3) Marked fluid keeps the law exact and moves the price to "the same at every place".
