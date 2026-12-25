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
