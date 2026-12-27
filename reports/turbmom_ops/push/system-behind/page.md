# Is there a made-up system behind the next form? (Hildburg, 27 December 2026)
**JUDGED (Reinhild, `judge/push_system_behind_derivation.md`, 27 December 2026): sound with limits. Three conclusions are wider than their proofs and may not be used; the text below is as written:**
- *"No such system stands behind (3) to (8) or Kaneda's theory."* Earned: "In the path system with one frozen scalar coupling for all sizes, mixed copies can't be labelled anew by place; so this family doesn't supply a system behind (3) to (8)." Our own record has a random process that gives Kaneda's theory in round steady flow (`push/possible-averages/report.md`).
- *"One linear Langevin equation can't serve (3)."* Only this route to a proof is missing; impossible averages don't follow.
- *"Either the cap stays, or the labelling at each nudge goes."* Doesn't follow; a direct proof or failure, other couplings and candidate B stay open.
- *Numbers:* exact s⁴ is .02583 and .01296 at a = 0 and 1 (not .0243, .0126). The row "carried back, linear" also makes the bent swirl linear; the true row is .0102 and .0087 at a = .5 and 1.

Read at commit c6aced4f. **HINT: one hand, unjudged. A candidate is no evidence.** Numbers are screen-grade.

## Answer in five lines
1. **At places: no.** Random couplings between copies, zero energy per trio, and no effect when each copy is carried at its own speed can't hold together. Together they force the copies to be separate, unmixed fluids (section 1, proof).
2. **On paths: yes, but only with the paths labelled once, at the start.** Section 2 writes it down. Energy, linear motion, main flow, viscosity and carrying are exact. Its answer at second order is that of (3) to (8): miss 1e-11 to 7e-6 in six cases.
3. **What it can't keep is a new labelling.** Mixed copies have no common "place", so averages by size at a later time don't exist in it, nor does a steady state by size. Kaneda's theory and (3) to (8) label anew at every nudge. **No such system stands behind them.**
4. So it singles out **none** of the listed choices. It has its own closed equations, where C isn't G R and Kaneda's equation comes back at second order only.
5. No other demand I tried chooses either. In one random uniform gradient every listed choice misses the exact fourth order. Dividing by the full answer blows up there.

## 1. At places: why none
Copies a = 1..N, du^a/dt = L u^a + sum phi_abc b(u^b, u^c), b the true coupling, the same phi for all sizes. Zero energy per trio needs phi symmetric in all three. Write (x o y)_a = sum phi_abc x_b y_c.

Give copy b the uniform speed V^b. Wave k then turns by exp(-i t k.Psi), Psi_ac = sum_b phi_abc V^b. This is harmless only if a trio k = p + q turns as a whole. At first order in V, with p and q not parallel:

    (V o x) o y  =  V o (x o y)  =  x o (V o y)        for all x, y, V:   the product is associative

- phi symmetric means that every matrix Psi is symmetric. Associative means that they commute, so one turn of the copies makes all of them diagonal: phi_abc = lambda_a if a = b = c, else 0. **These are N separate fluids. Nothing is averaged, and there is no direct interaction.**
- *Averages don't rescue it.* A trio started by phi keeps the share <phi| exp(-iHt) |phi> / <phi|phi>, H the three turnings added. Averaged over V this stays 1 only if H phi = 0, which is the same condition. Seen (`assoc.py`): 16 random copies keep .25, .03, .001 at t = .25, .5, 1; unmixed copies seen in turned axes keep 1.0000.
- *Only one common speed can be saved.* A review reports a version by Kraichnan with a three-number group of shifts, too small for random carrying [1].
- *Ways round, with a price:* couplings less random for larger partners (a size ratio is put in); couplings white in time with a memory of their own (our parked process, which leaves shear out).

## 2. On paths: the system
y = where the main flow alone would have carried the piece, xi^a = its shift in copy a, u^a = its velocity beside the main flow. Waves move with A.

    d xi^a/dt = u^a + A xi^a
    d u^a/dt  = -A u^a - sum_c D_i^ac lam^c + nu sum_c (D_j D_j)^ac u^c,        sum_c D_i^ac u_i^c = 0
    D_i^ac    = delta_ac d_i + N^(-1/2) sum_b phi_abc [ (div xi^b) d_i - (d_i xi_l^b) d_l ]

With one copy and phi = 1, D_i is the true gradient at the moved place, short of its part quadratic in xi. In 2-D nothing is missing.
**Second way to the same system:** without viscosity it is free motion on the surface div xi^a + N^(-1/2) sum phi_abc (1/2)[div xi^b div xi^c - d_i xi_j^b d_j xi_i^c] = 0. "Volume is kept" is what gets randomised; pressure is the force that keeps a system on its surface, so it does no work.

| Property | Why | Check |
|---|---|---|
| Energy | D is antisymmetric: pressure does no work, viscosity takes nu sum of (D u)². Production is exact | 4 copies, 26 waves, shear: balance miss falls 2e-6, 3e-7, 3e-8 as steps halve |
| Linear motion, shear, viscosity | xi = 0 in D leaves them whole | in the second-order check |
| Carrying | only d xi enters D: any shift or speed of any copy drops out | algebra |
| **Second order in the partners = (3) to (8)** | one pair, one pairing, weight 1; the quadratic part left out averages to zero there (it is antisymmetric in one wave) | 6 cases, A up to 8, nu 0 to .2, lopsided complex partners, against Sieglinde's kernel: miss 1e-11 to 7e-6, the largest within step error |
| S t³ | a corner of the line above | not run apart |
| Possible averages | they are averages of a system | by construction |
| Bounded in strong shear | energy <= start x exp(2 e t), e the fastest squeezing (S/2 in simple shear), as in the real fluid. From a Gaussian start G R(0) G^H <= R(t) | algebra. **At finite time only; not for given partners** |

**What it returns for many copies.** Put W_j = D_j u beside xi, u, lam as fields; then every product joins two fields. With E the linear part, V the products and N -> infinity, by Kraichnan's argument (used, not proved again here):

    E G = 1 + V V (G x C) G          E C = V V (G x C) C + F G^H,      F = 1/2 V V (C x C) >= 0

- **C = G R becomes an equation of its own.** Only C(t,0) = G(t,0) R(0) stays exact, from a Gaussian start.
- F is a real noise: it is the average of a square. Its loss is made of the same V, and *that* is what energy conservation demands: noise and loss from one vertex. Energy alone fixes one number per trio, not F.
- **Not Kaneda's equation.** There the partners' averages are labelled at the earlier time, here at the start. The two agree at second order. Section 3 shows them apart.
- **Not unique in 3-D.** The quadratic part of D can be left out or put in with random couplings of its own; both are equal at second order. In 2-D this freedom is absent.

**Where it breaks.** To label anew, the D_i must be derivatives along places, so they must commute. At second order in xi, for two shifts b and c, the leading part of D_i D_j - D_j D_i holds [Phi^b, Phi^c] (d_i xi^b.r d_j xi^c.r - d_j xi^b.r d_i xi^c.r), Phi^b = phi_.b. and r the wave acted on. The part quadratic in xi is symmetric in b and c and can't cancel it. So all Phi commute, which is section 1 again: **places exist only for unmixed copies.** One property is given up either way: at places, carrying; on paths, the freedom of when to label (and with it kept circulation). This is for one phi at all sizes and scalar couplings; other kinds aren't excluded.

**Next best, and its limit.** In (4) the integral starts at the nudge s, so the loss in (3) depends on s. One linear Langevin equation has a loss that doesn't know when it was nudged. So (3) in any choice is a family of equations, one per s, and one noise can't serve them all. If one writes C = G R in a steady round state all the same, averages are possible exactly when the cosine transform of G is nowhere negative. That is a test on a solved G, not on a choice.

## 3. Which demand chooses? (`uniform.py`)
**One random uniform gradient,** round, Gaussian, held in time, <B:B> = s²; no main flow; viscosity a = nu k². Exact by 400,000 draws (s⁴) and 40,000 (ages). All forms agree at s². Coefficient of s⁴ at age 1:

| Choice | a = 0 | .5 | 1 | 2 | later ages, s = 1 |
|---|---|---|---|---|---|
| **exact** | **.0243** | **.0174** | **.0126** | **.0052** | falls to about .585, .21, .055 (a = 0, .25, 1) near age 3, then grows; positive |
| as printed | .0088 | .0084 | .0066 | .0029 | to -.02 |
| bent swirl linear | .0088 | .0076 | .0058 | .0028 | to -.06 |
| k inside linear | .0088 | .0076 | .0056 | .0021 | to -.10 |
| both linear | .0088 | .0068 | .0048 | .0020 | to -.19 |
| carried back, divided by the full answer | .0088 | .0093 | .0077 | .0034 | **blows up** at a = .25 and 1 |
| carried back, linear | .0088 | .0093 | .0078 | .0037 | stays positive, goes to 0 |
| copies on paths | .008 ± .001 | - | - | - | .47, -.02, -.04 at age 4 for a = 0, .25, 1 (as printed: .12, -.02, -.02) |

(Late columns: a = 0, .25, 1 only. A below-zero *answer* isn't by itself an impossible average.) All listed choices coincide at a = 0, since B_w = 0 there. **None is exact at s⁴ at any a.** The exact late growth comes from rare strong draws held for ever, which a fluid doesn't do.

| Demand | Who survives | By |
|---|---|---|
| Very large partner, all orders | nobody | table above |
| Small fast partner = eddy viscosity | all, if the bent swirl dies at once by viscosity: then G_m and G_k sit at one time. **If it lives, the demand isn't local on paths:** c_q(t,r) -> 2 tau R_q k for every earlier r, since a shift stays. Then choices differ and nothing here decides | algebra |
| Equal sharing, no viscosity, no main flow | all: B = 0, so S and Z drop out | algebra |
| Composition G(t,s) = G(t,r) G(r,s) | none exactly. At a = 0 the forms give exp(-c t²), and it fails. "Carried back" takes it for true | algebra |
| Two dimensions | removes the freedom left in the *copies*, says nothing on the listed choices | algebra |
| A system behind it | none of them | section 2 |

## 4. Candidates (untested)
- **A. Copies on paths** as a closure in its own right. *Forms:* the D form; the surface form; their many-copy equations. *Core:* volume is kept only on average between strangers. No constant, no flow label; D stays antisymmetric between no-slip walls. *Weakest point:* it never loses its start label, so R by size at later times, hence a steady channel, is out of reach. A curved U(y) isn't written. Unlike our parked process it keeps shear inside the memory. *Kills the form:* its many-copy answer far from the true one where S times age is about 1. *Kills the core:* the same for every way of labelling.
- **B. Start anew at each nudge.** A fresh system A at every s, given R(s) as a Gaussian start. Each single G(t,s) then belongs to a system. **PARKED:** the missing step is R at later *places* from averages by *label*; any fixed age for restarting would be a chosen number.
- **C. Copies at places with the main flow:** Kraichnan's own system with shear in L. Possible and bounded, but it breaks random carrying. A control only.

**My view (disagreement wanted):** stop looking for a proof of possible averages for (3) to (8) through a system. Either the cap stays a second assumption, or the labelling at each nudge goes.

## 5. Not checked
A second hand on anything; the many-copy equations written out in components, solved, or compared with draws; walls; whether D D stays invertible when shifts are large; couplings of other kinds (matrices, per trio); strong shear with main flow, given partners (left to the test under way; I ran nothing near it); the choices "partners linear" and "D kept in C"; the copies' s⁴ at a > 0 (too noisy).  Whether section 1 or 2 is in print I don't know: a review says no such system was known for the Lagrangian variants [1].
**Ours, searched** (book, lab book, `push/`, `judge/` as listed in the task): random couplings, copies, carrying, labelling. Hits: lab book 12-26 "Can averages be possible because a real process has them?", `push/possible-averages/report.md` (its table already lists frozen couplings as breaking carrying). I didn't search the full derivations log or ledger.

**Sources.** [1] Eyink & Frisch, [Robert H. Kraichnan](https://arxiv.org/abs/1011.2383), II.A and II.B, read in part: notes 10 and 16-17, "so far no random coupling model has been found for the Lagrangian variants of DIA". [2] Kraichnan 1961, [Dynamics of Nonlinear Stochastic Systems](https://www.osti.gov/biblio/4098774), record only. [3] Herring & Kraichnan 1972, [Comparison of some approximations](https://www.doi.org/10.1007/3-540-05716-1_9), record only. [4] Hu & Rosenhaus, [Random coupling model as a classical SYK model](https://arxiv.org/abs/2303.03421), word search only. Arnold's picture of Euler flow and the algebra: textbook, from memory.
**Programs** (`programs/`, logs beside them): `assoc.py`, `paths_second.py`, `full_copies.py`, `uniform.py`, `copies_four.py`; `sieglinde_kernel.py` is her `kernel.py`, unchanged.

**Status (coordinator, 27 December 2026):** a hint, stored word for word; judge Reinhild rules on it. The new labelling's price and "at places: none" are used by nobody before that.
