JUDGE REPORT  mode=DERIVATION  item=push/other-foundations, A, B, C and F2 (pair laws)  commit=32195390  (Ludmilla)

**VERDICT: UNSOUND as a set.** Two statements must be rewritten before use: B ("never a finite slope" doesn't follow) and F2 (its formula doesn't give its result, and trio laws don't rescue it). **A: SOUND WITH LIMITS** (stronger than claimed on a net). **C: SOUND WITH LIMITS.**

Ran: `laws.py` (log identical); my `walls.py`, `rare.py`, `f2.py` with logs beside this file. Everything marked "hand" is one judge's paper work.

## 1. A: right on a finite net, with conditions
**Rederived.** Any symmetric T is a sum of w v⊗v⊗v, w > 0. Chance ~a^-3 at size a leaves T and adds ~1/a to R. The mean can be exactly zero: put w at v and 2w at -v/2 (the cube keeps 3/4). A Gaussian base with R - O(1/a) > 0 then gives R and T *exactly*. The set of N is all that spends no quadratic invariant, by linear algebra: Q is orthogonal to every N exactly when x.Q B(x) = 0 for all x.
1. [limits] **What it leaves out.** "Steady pair laws" = averages at one time of d(u_i u_j)/dt = 0, with U sharp, plus the mean balance. Left out: laws for averages of four and more, all averages at two times, any bound on strength. The state isn't stationary; its fourth averages grow without limit. In the exact undisturbed motion on a net with fixed driving, strength is bounded, so T can't be arbitrary at given R. R > 0 matters: an empty swirl can't be fed freely.
2. [decides, sharper] **Trio laws add nothing either.** Events of chance ~a^-4 meet the laws for averages of three as well. Net of six, all 83 laws up to degree three: met to 1e-12, while the added energy falls from 10 to 0.025 as a goes from 10 to 3000 (`rare.log`). Needs kept volume and no cubic invariant.
3. [limits] **The count depends on the net.** Wall net, no slip, 32 swirls: one law. Streamwise-constant swirls between walls: two (energy along the stream and across it, apart). The coarsest wall net: 13. In 2-D without walls also enstrophy.
4. [limits] **"Without walls also helicity" is wrong for the full equations.** With no slip the vorticity has no part normal to the wall, so swirl on swirl keeps helicity there too (hand): the steady law is <∫ w.curl w> = 0, w the vorticity. A cut wall net breaks it, so the net's count isn't the fluid's. The law is empty for mirror-symmetric averages (plane channel, also with rotation about the span).
5. [limits] **Infinitely many waves: not proved.** Any finite list of wave-by-wave laws can be met while energy leaves to ever smaller swirls; in the limit only "production >= loss" is sure. Equality needs finite loss and events smooth enough that nothing leaks. R > 0 is then not uniform, and whether a given N is reached exactly is open.

## 2. B: doesn't follow as worded
What follows: such a principle returns one answer for all c, the truth is kappa/c, so it is right for at most one c. "0, infinity or no log law" assumes in addition that the principle *itself* obeys kappa/c. Nothing makes it.
1. [decides] **Counterexample (hand).** Least ∫ (y U'² - 2 u_tau U') dy over averages obeying A's laws. No c in it. Outside a thin wall layer it gives U' = u_tau/y: finite, constant 1. The energy law is met at high enough speed by adding small swirls (production grows as ln Re, the least loss stays bounded). It is contrived, and wrong as physics, but the wide sentence is false.
2. **What saves a narrow B.** If the ranking also doesn't change under u' -> s u' at fixed U, then the state with s² tau has the same U, so K = sK: 0, infinity or none. This needs the mean's viscous stress to be negligible and the slope free of the viscous and outer layers (the judged condition). Plain disorder and "most momentum at given U" pass this; a ranking that contains u_tau or a thermal level doesn't.
3. [limits] Principles with more than one-time averages, or with N written out (closures, two-time averages, growth of exact motion), contain c and aren't touched. "This may be why published bounds have no log law" is a guess: some published bounds do use logarithmic trial profiles, in convection (from memory).
4. **Rotation: right, and firmer than the slope.** Coriolis does no work and drops from the mean balance. True if the ranking doesn't contain rotation either.

## 3. C: right, with three conditions
Needs div B = 0, a *separate* fact: x' = -y², y' = xy keeps energy, yet -x only grows. It holds for complete Fourier nets and for our wall nets (1e-15); not for any set of modes one picks. Then the average over each sphere is zero in every finite dimension and degree. In infinitely many dimensions there is no such average.
1. Degree three adds nothing: its top part must be a cubic invariant. Right if there is none (generic) and what is bounded has degree two at most.
2. [limits] "E² + cubic + quadratic is the first" holds for **polynomials**; E + cubic/(1+E) isn't excluded. With helicity, H² and EH also stand at the top.
3. [limits] It also needs the mean flow **inside** the state. With U held sharp, a single wave has B(v) = 0; if it gains energy from U, rare strong events of such waves meet the degree-four laws too, and E² adds nothing (hand).

## 4. F2
1. [decides] **As written it gives laminar flow, not tau/2.** The quantity is never above zero, and is zero at p = p_th. The thermal rest with U' = tau/nu obeys the mean and energy balances (with agitation in the laws, exactly), and rare events supply the other pair laws. So its supremum is thermal rest with **-<uv> = 0** at every speed. Without agitation, my box at nu = 0.03 gives -<uv>/tau = 0.4998, 0.045, 0.0004 for thermal level infinite, 1e-2, 1e-4. `laws.py` leaves p_th out.
2. **With plain disorder (no p_th) the result is right.** Uniform stress tau held fixed, box without walls, u = -<uv>: R^-1 ∝ nu² k² + (tau - 2u) S, S the shear form, and tau - 2u must lie between 0 and the energy-stability value sigma*. Hence, for **any** number of waves, (tau - sigma*)/2 < u < tau/2, sigma* = 2 nu² k_min². So "countless small swirls" isn't the reason: speed is. With many waves the small ones take the energy, and the largest, near neutral, carry the stress.
   Between walls the half slope should hold outside a thin wall layer *at fixed stress*. At fixed speed difference the same principle gives another state (centre slope half of the mean laminar slope, stress ~ speed squared). Hand, not solved.
3. [decides] **"Slope, rotation: enter with trio laws" is wrong.** With products of two and three swirls the exponent's top part averages to zero on spheres (C), so the formula can't be normalised unless that part vanishes. By 1.2 all these laws are met at vanishing cost in disorder (`rare.log`: cost bound 5.9 -> 0.013). The answer is that of the energy balance alone. No state attains it, already with the full pair laws. The planned test on 40 nets, and "as many unknowns as trios", therefore test nothing new. *Not killed:* least commitment with laws of degree four, or with bounded strength.

## 5. Against the book
- No contradiction with the judged kappa/c rule or "identities don't choose"; A sharpens the second: up to trios, the laws limit R by the energy balance only.
- It corrects `first_principles/EXTREMUM_from_equations.md` section 5 (not judged): adding *component budgets* doesn't tighten the bound; their trio terms are free.
- **Closed:** bounds and least-commitment principles using only one-time laws up to degree three, as sources of anything beyond mean and energy balance (finite nets, kept volume). **Not closed:** any closure with N written out (1c, the next form), laws of degree four with the mean in the state, two-time laws, slow carrying, F1 at n >= 2, F3 to F5.

## 6. Exact wording
- **A.** "On a finite net, any R > 0 that obeys the mean balance and the balance of each quadratic invariant of that net (usually energy alone) meets all steady one-time pair laws with some trio averages; rare strong events supply them. If volume is kept and there is no cubic invariant, the trio laws can be met too, with R changed as little as we like. Such states aren't stationary. For infinitely many waves this isn't shown."
- **B.** "A principle over pair averages in which c doesn't appear gives one answer for every c, so it can be right for at most one, and can't say why. If its ranking also stays the same under u' -> s u' at fixed U, it has no finite log slope, provided slope and viscous and outer layers are independent."
- **C.** "Where swirl on swirl keeps energy and volume on a finite net, a polynomial V can bound a quantity of degree two only if its top part is an invariant. Without a cubic invariant degree three adds nothing. With the mean flow in the state, E² + cubic + quadratic is the lowest polynomial that can."
- **F2.** "Greatest plain disorder (no thermal reference) at fixed uniform stress in a box without walls, under the energy and mean balances, gives (tau - sigma*)/2 < -<uv> < tau/2, so U' -> tau/(2 nu) at high speed. With thermal rest as reference it gives laminar flow. Trio laws change neither."
- Strike "*Without walls also helicity*"; write "also helicity in the full equations, walls or not; empty for mirror-symmetric averages".

**May not be said:** "no optimum over pairs can have a log slope"; "pair averages can't work"; "exact laws leave everything free"; "F2 waits for its trio laws"; that this explains the published bounds.

**Prior art: search needed before any claim of novelty.** From memory, unchecked: quadratic V equals the background method (Chernyshenko); E² + cubic + quadratic in sum-of-squares stability work (Goulart, Chernyshenko, Huang, Fuentes, Goluskin); greatest disorder not attained because of far rare events (Junk; Hauck, Levermore, Tits). I expect A's core and C to be known.

**Not checked:** the papers; F1, F3 to F5 and all costs; F2 between walls by numbers; infinitely many waves; `ladder_candidates.md` (not at this commit); curved flows.
