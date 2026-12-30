# The exact e⁶ exchange under a steady gradient: record and chain (Dagny, 30 December 2026)
**Status (30 Dec 06:42 UTC): kept for the day a form has a memory in shear to lay beside it (Ada's word). Record searched, chain written; no program.** To start: sections 2 and 3 below and section 20 of `push/v7-kept-and-dropped/page.md` (lines and checks); nearest program `push/rival-two-accounts/exact.py.txt`. *The chain is one hand's work and unjudged:* have it read before anything is built on it.
One hand, by hand, unjudged.

## 1. Record: nobody has it; three pieces are near
| Where (under `push/` unless said) | What it gives | What it lacks for this job |
|---|---|---|
| `test-kit/truth.py.txt` (`coeffs`), on `rival-two-accounts/exact.py.txt` (`series`) | exact e⁴ and e⁶ exchange (T1, T3) of small nets, constant matrix L | **settled and stirred**; no stated start, no finite time, waves don't move |
| `dressed-coupling/ord4.py.txt` | exact third order in the coupling on true incompressible waves | settled and stirred; L constant for each wave |
| `rungs/programs/ladder.py.txt`, `more.py.txt` part `march` (L(shear) identities: `tensor.py.txt`) | march of the full ladder from a Gaussian start of strangers, general L, cut at rung M | constant L in the march; made-up nets; not split order by order |
| `series-rungs/programs/series.py.txt` | order series in the coupling to high order | settled, losses only (diagonal) |

**Nearest:** `exact.series`. It is the same climb (order c^k of a product of degree d needs degree d+1 at order c^(k-1)). For this job its solve at each step becomes a march in time, L and the couplings are taken at the moving waves, and the noise term goes.
**Not this job:** version 2's "ladder" (R117, `judge/ladder_*`) is a benchmark reading. `even-ladder` is a closed ending, settled. `shear-exact` is order S t³ in short time; `system-behind` has an exact s⁴ in one random gradient; `kaneda-shear` has closures, draws and a second-order check (`cut_trio.py` is about lost partners, not orders in e). `memory.md` says no e⁶ program exists: I found none.
**Searched:** word greps in `reports/turbmom_ops/` and the derivations; program names with "ladder/rung"; word grep of `push/` on the branches of versions 3 to 6 and 8 to 10, `kaneda-shear` and three shear branches. Not searched: other branches.
**One slip:** my first, names-only word grep didn't leave out the closed `.log.txt` files listed in `leads_v3_v4_common.md`. None of them showed in the output; nothing from them was seen.

## 2. The chain by hand: it ends
u(0) = e v, v a Gaussian start of independent zero-mean swirls; du/dt = L(t)u + N_t(u,u), no stirring. M_m = full (not cumulant) averages of products of m swirls:

    dM_m/dt = L_m(t) M_m + V_m(t) M_(m+1)          (exact: each coupling replaces one swirl by two, so degree only goes up)

- M_m starts at order e^m (every swirl is a multiple of e) and odd Gaussian averages vanish. So write M_m = sum over even n >= m (odd m: n >= m+1) of e^n M_m^(n).
- **T4** = M_3^(4): driven by M_4^(4), which is the start's Gaussian fours carried by linear motion (M_5^(4) = 0, since 4 < 5).
- **T6** = M_3^(6): driven by M_4^(6), that by M_5^(6), that by M_6^(6), which is the Gaussian sixes carried by linear motion (M_7^(6) = 0). **Finite and linear. No closing step, no draws.**
- No e⁵ term in T, and T = the connected third average (means of waves vanish by homogeneity).

**Shear, viscosity, pressure don't change this.** Waves move as k(t) = F^-T k(0); a trio's k+p+q = 0 is kept, so a closed set of labels stays closed. Viscosity, production and the linear pressure are in L(t); the pressure's part of the coupling is in V(t). All depend on time, none has a power of e, none lowers the degree. Stirring would (it feeds M_m from M_(m-2)), which is why the chain above is for none.
**Yrsa's claim stands**, with two readings made exact: the "Gaussian sixes" are those of **linear** motion, not of the flow's own pair averages at time t; and the series is for fixed t and small e (asymptotic; I claim no convergence).

## 3. If it is built
- Unknowns: full averages to degree 6, only products whose waves add to zero. On six waves with two shapes each this is a small linear system; the sixes need no march (products of three linear pair averages).
- Second route: expand the swirl itself, u = e u1 + e² u2 + ..., and take Wick averages of (1,1,4), (1,2,3), (2,2,2). It shares no moment equation with the first.
- Waves with no streamwise part (k1 = 0) don't move; a set of only those would not test moving waves.

## Lab book entry
### Is there an exact number for shear acting on a memory? (Dagny, 30 December 2026)
**Question.** Does the order-by-order chain for the e⁶ exchange end with a steady gradient, and does the record already hold it?
**Reasoning.** dM_m/dt = L_m(t) M_m + V_m(t) M_(m+1), M_m = O(e^m): T6 needs M_4, M_5, M_6 at e⁶ and M_6 there is linear motion of Gaussian sixes.
**Outcome.** HINT, by hand, unjudged: it ends. The record holds e⁶ for settled stirred nets with waves that don't move, not for a stated start at finite time under a gradient.
**Label.** HINT.
**What broke.** Nothing.
**What it taught.** Without stirring a quadratic coupling only raises the degree, so each order in the start's size is a finite calculation.
**Not checked.** No program; no second hand.
