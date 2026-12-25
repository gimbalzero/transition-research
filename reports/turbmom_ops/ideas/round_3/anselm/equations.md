# Core 1 in equations, and what it must give (pushed before any number)

2026-12-25, paper, unjudged. The core was worded before I read the archive but saved after it; see the note in `core.md`.

**Is the core already there?** Partly. The archive has "uniform carrying drops out" as a demand, Kaneda's memory (pressure and viscosity only) and random coupling (each member forgets alone, too fast). I found no memory in
which the *shared* part of a kick is subtracted by the kicks themselves. In the literature the subtraction is known as a vertex correction (from memory, not looked up); no novelty is claimed.

## Exact steps
Waves k+p+q = 0. R_ij(k) = P_ij U(k), U = E/(4 pi k^2). T = <u(k)u(p)u(q)>.
- E1. Energy: d(R_ii/2)/dt = Re[(i/2) P_iab(k) ∫ T_iab(k,p,q) d^3p] - 2 nu k^2 (R_ii/2). Zero sum over each triad.
- E2. dT/dt = sigma(R) + (fourth-order remainder) - nu(k^2+p^2+q^2) T, sigma the Gaussian source from all three members.
- E3. A velocity w acts on a product as a sum over its members, L = A_k + A_p + A_q. For uniform w the sum is k.w + p.w + q.w = 0.

## Assumption (one)
**H. The remainder is the wear of the relation by kicks from strangers:** independent copies w with the flow's own R, short-lived against the relation. Then remainder = -M T with
 M T = -∫ d^3l tau_l < (A_k+A_p+A_q)(l) (A_k+A_p+A_q)(-l) > T.
Written out: three terms on one member, and three *pairs* (each twice), in which the relation (k-l, p+l, q) feeds (k, p, q). For l -> 0 the nine terms cancel.

## Forms (what a kick does)
- **Form A, kicks that carry:** A_k(l) v = -i P_k (w_l.k) v, that is -P(w.grad u): carrying, and the pressure it makes. A is antisymmetric, so **M >= 0** as an operator: wear never creates.
- **Form B, kicks that carry and stretch:** A_k(l) v = -i P_k [(w_l.k) v + w_l (v.k)], the full linearised coupling. Antisymmetry is lost, M can have either sign.

## Choices, the same in both forms
- C1. One time per triad: T = theta sigma, fixed by projection on the source, <sigma|M[theta sigma]> = |sigma|^2 at every triad.
- C2. A kick has one life tau_l, whoever it hits. **Needed** in this form if uniform carrying is to drop out: with a time that depends on the member hit, the nine terms no longer cancel and the integral diverges at small l as l^(-4/3).
- C3. How tau_l follows from theta isn't fixed by the claim. All versions, listed before any result:
  - V1: tau_l = theta(l,l,l), the relation of three equals.
  - V2: tau_l = 3 theta(l,l,l), wear shared equally by the members; the only one of the three that gives a lone swirl 1/(nu l^2) under viscosity.
  - V3: tau_l = mean of theta over all triads holding l, weighted by the size of their exchange.
- C4. The state is steady over the memory.

**Count:** 3 exact steps, 1 assumption, 4 choices of which one is forced. Numbers: only 2, 3 and pi, from geometry and from counting members.
**V1 and V2 must differ by a factor 3^(1/3) = 1.44 in Ko**, since Ko ~ (tau/theta)^(1/3) at fixed shape. So the claim as it stands can't give a number better than that until C3 is settled by argument. Said before seeing any number.

## Properties
| Question | Form A | Form B |
|---|---|---|
| Conserves energy | exactly, triad by triad | the same |
| Uniform carrying | nothing changes, exact | the same |
| Average negative, round states | impossible where theta >= 0: then it is the average of a real process, triads with random strengths of variance 2 theta | the same condition, less likely met |
| Average negative, other states | **no guarantee**; the difficulty of the eighth form is inherited | the same |
| Turning | enters sigma and M through the exact linear motion of the three members | the same |
| Viscosity alone | T dies at nu(k^2+p^2+q^2), exact | the same |
| Wall | P and the waves become the wall operators; kicks vanish at the wall with w | the same |

## Predictions, box turbulence without mean flow, E = Ko eps^(2/3) k^(-5/3)
Checks of the program: (a) theta = 1/(mu_k+mu_p+mu_q), mu = lambda [∫_0^k p^2 E dp]^(1/2) must give the published lambda = 0.218 Ko^(3/2) within 3%. (b) lowering the smallest l by 10 must change the wear by under 2%.
1. Wear is finite at both ends of l. If not, the core is wrong about sharing.
2. Form A: theta > 0 for every triad. If not, form A loses its positivity even in round states.
3. **Ko within 1.5 to 1.7** is asked of every form and version. Outside: a miss, reported as such. I expect at most one of V1 and V2 to lie inside, and that will **not** be a reason to prefer it.
4. Form B wears more than form A, since stretching is added: a guess, no mark.

---
## Results of the first computation (unjudged, screen-grade)
> **Corrected after the second computation.** The table below used straight-line interpolation between shapes. At its kinks the shared part of a kick doesn't cancel, which adds false wear. **Its Ko values and its verdict on form B are
> numerically unsound**; read the second computation instead. The equal-triad remark stands in this form: relation and source both vanish there by symmetry, so their ratio is a limit, not a value.

Script and log `validation/turbmom_v2_shared_kick.py`, 2^14 points per shape. A longer run before it (2^16 and 2^17 points, no log kept) gave V1 1.94 to 1.98, V2 2.79 to 2.86, V3 1.95 to 2.07. A first program had a wrong energy formula; check (a) caught it (0.352 for 0.218) before any result was used.

| Mark | Form A, carrying | Form B, carrying and stretching |
|---|---|---|
| Checks | (a) 0.2198 against 0.218: holds. (b) **fails as fixed**: draws and cutoffs differ by up to 5% in form A and 26% for the slender shape in form B | the same |
| 1. Wear finite | holds: own wear 14,551, and 313,787 with a ten times smaller cutoff; shared part taken off, 7.7 and 8.0 | holds at three shapes; slender shapes large and noisy |
| 2. theta > 0 for every shape | holds, all shapes | **FAILS**: negative at 12 to 81 shapes, changes with every draw |
| 3. Ko in 1.5 to 1.7 | **FAILS: V1 1.93 to 1.98, V2 2.78 to 2.86, V3 1.93 to 2.05** | no converged number |

In the longer run draws agree within 0.4%; in both, a finer grid of shapes moves V3 by 6 to 7%. **Reason:** three swirls of equal size hold equal energy, and then the source sigma is exactly zero. "Time = relation over source" (C1) has no meaning there, and V1 and V2 read
their number at exactly that triad. So C1 is a bad choice, not only an approximate one, and V1 and V2 fall with it.

## Second computation, fixed now, pushed before it is run
**Form C: form A without C1.** The relation is kept whole: four numbers per shape (what mirror symmetry leaves of 2 x 2 x 2), and M T = sigma is solved for all of them at once. One choice fewer. The same with the kicks of form B, as **form D**.
The life of a kick can no longer be read from a ratio at one triad. Listed before any number:
- W1: tau_l = (energy that l exchanges, gains and losses each counted) / (rate at which that exchange is being built): ∫|t_l(T)| / ∫|t_l(sigma)|.
- W2: 3 x W1, wear shared equally by three members, as V2.
- W3: 3/4 x W1. While a kick l acts, the thing that must hold together is a relation of **four**, the three members and the kick. Wear shared equally makes its life 3/4 of a relation of three. For equal swirls under viscosity this is exact (3 nu k^2 against 4 nu k^2).

**What I have already seen, so that nobody takes this for blind:** V3 = 1.95 to 2.07. W3 was thought of after that, and it lowers Ko by 0.909. I expect W1 near 2.0, W2 near 2.8, W3 near 1.8: **three misses.** The use of the run is to show whether the miss
belongs to C1 or to the claim.
Marks: (c) two draws and two shape grids agree within 2%, else no number is reported. (d) M has no direction in which a relation would grow. (e) Ko 1.5 to 1.7.

## Results of the second computation (unjudged, screen-grade)
Script and log `validation/turbmom_v2_shared_kick_whole.py`. The form is as fixed above. The numerics were changed three times after I had seen numbers: table; table with another coordinate; then no table, but the exact tensor form with smooth
functions. The reason each time was drift with the grid. The tables gave W1 1.8 to 2.4 and still falling; the smooth form gives 1.53. Both programs agree to nine digits on the same points.

| Mark | Form C, carrying | Form D, carrying and stretching |
|---|---|---|
| (c) within 2% | **holds at 2^14 points and more**: W1 1.521 to 1.546 over draws, degrees, shape sets, cutoffs and norms. One run at 2^13 points gives up to 1.564, a spread of 2.8% with it | **FAILS**: equation missed by 16 to 67%, W1 3.1 to 8.2. No number |
| (d) no growth | relation along its source positive at every shape tried. The spectrum of M wasn't computed in the final numerics; M >= 0 is exact for carrying kicks | negative at some shapes in most runs |
| (e) Ko 1.5 to 1.7 | **W1 1.52 to 1.55 holds. W2 2.19 to 2.23 and W3 1.38 to 1.41 fail** | none |

Form A redone the same way (one time per triad): V1 1.81 to 1.86, V2 2.61 to 2.68, V3 2.11 to 2.13. **All miss.** The time is positive at every shape. The one-time equation is missed by 12 to 18% (root mean square), so these three are not converged to 2%.
Form B: negative at many shapes in most runs, not converged.

**My expectation of three misses was wrong**, because it rested on the faulty tables.
**W1 is not chosen because it lies inside.** By argument it is the weakest of the three: under viscosity alone it gives a lone swirl a third of its true life. W3 has the best argument, and misses.
