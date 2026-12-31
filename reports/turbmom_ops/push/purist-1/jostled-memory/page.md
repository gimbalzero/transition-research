# The jostled memory: ground check, one repair, prediction (Thorgunn, 31 December 2026)
**Unjudged throughout.** Claim and lines: [claim.md](claim.md). Numbers of step 1: [ground.txt](ground.txt). Of steps 2 and 3: [order_g.txt](order_g.txt).

## 1. The ground (own programs: mem.c, phi.c, slow2.c, lya.c, all `.c.txt` here)
- **Stress memory closes.** V(T) = Var(int S)/2T: 2.31, 2.92, 3.38, 3.65, 3.79, 3.86, 3.88, 3.90, 3.93 at T = 64 to 16384; B = 3.93 +- .02 (claimed 3.98 +- .04).
- **There is no long tail to cut.** The deficit halves at each doubling of T, which any memory with a finite first moment gives (about 36 time units here). The few-parts guess rested on reading this as a tail.
- **Current memory** agrees to about 3% (window 1024; theirs 128).
- **The slow law**, derived again (same equations) and solved by another scheme that passes the volume-measure test: at g -> 0 `<m>` .762, `<E_0>` .364, ratio .535, spread 1.35; with B = 3.98: .755, .362. **Their limit stands.**
- **Every run mixes:** 2000 starts, Lyapunov exponent .334 +- .027 at T = 2000, none low; long averages of each run agree with the even ones within noise.

## 2. The repair: what the order-g term is
The stated repair was: read both memories on a rung jostled by neighbours moving on their own, and by the mean flow. Deriving order g gives something else.

**Setting.** Fast: each rung's direction on its sphere. Slow: h = (m, energies). Generator L0 + g L1 + g^2 L2; L2 (push, viscosity) acts on h alone, so it adds no order-g cross term. Averaging to third order: g^2 [drift and scatter] + g^3 L3.

| Step | Status |
|---|---|
| The whole flow without push and viscosity keeps volume, so the weight W = prod e_n^(3/2) of h is exact at every g | exact |
| It is also unchanged under (x, m, t) -> (-x, -m, -t) | exact |
| Third moments of exchange with an odd number of energy currents vanish (j is odd under time reversal of its ring). Left: <(int S)^3> and <int S (int j_0)^2> | exact |
| These two identities fix L3 from those third moments, apart from parts that need a neighbour read three times | derived by hand, not checked by anyone |
| Those neighbour parts are zero: two joined rings, +g and -g, give even parts of <S> and <j> of -.003 +- .06 and .03 +- .03 (times g^2) | **measured at one energy ratio, two rungs only; no proof. A gap** |

With d_S = d/dm and d_1 = d/de_1 (at fixed total), M = -<(int S)^3>/6T = +65 E_0^2, and C = half of <(-int S)(2 int j)^2>/T = -2 E_0^2 E_1 G(2 sqrt(E_1/E_0)):

    drift of m      g (d_S^2 (W M))/2W          = g 455 (m^2 - E_0)/10 approximately
    scatter of m    D_m + g 3 d_S(W M)/2W       third moment of m: g 6 M
    drift of e_1    g d_S d_1(W C)/2W           scatter of e_1: + g d_S(W C)/2W ; with m: g d_1(W C)/W ; third (m,e_1,e_1): g 2 C

**What this says about the stated repair.** The mean flow cannot change the memory of m in the whole flow at first order (the scatter must be even in m). On a rung *held* at its energy under a shear it does, and there the stress is <S> = 3.93 eps - 34.5 eps^2; but that drops the part where the rung's energy moves, and it has no third moment. So "read the memories jostled" is not equally forced, and it is not carried as a second reading. Independent neighbours change nothing at order g.

**Two checks of the derivation, neither on the target flow.**
1. Held ring under shear: the eps^2 part of <S> must be -M/2 = -32.5. Measured **-34.6 +- 1.3** (therm.c).
2. One rung and the mean flow only (f = 2, v = .8), full equations: slopes in g of `<m>` **6.85 +- .33**, `<E_0>` **3.43 +- .16** (g = .008; .004 agrees); the law: 6.7 +- .6, 3.3 +- .3 (one.c, slow1r.c). Even part .7553 +- .002 against .756.

## 3. The prediction
slow5.c draws the law with the third moments as compensated jumps. O(g) = O(0) + g O1, O1 from runs at +g and -g with the same random numbers. Currents below rung 1 carry no third-order term (they do not involve S).

**A step check failed first, and why.** The expansion needs a rung that is fast: it breaks where E_0 is of order (10 g m)^2, and there the truncated law drains a rung to zero and leaves the mean flow running away. A finer step resolves more of this: at +-g = .001 the slope of `<m>` was 7.5 at step .001 and 9.1 at .0005. **Repair of the solver, not of the law:** M and C are multiplied by exp(-(E_c/E)^2), which keeps the two identities, and O1 is taken as E_c is lowered. With E_c = .1, .05, .025 the slopes agree and steps .001, .0005, .00025 agree (order_g.txt). O1 is the first-order response; where it is not uniform, finite g is not covered.

## Free choices (rule 11)
| Choice | What forces it, or not |
|---|---|
| First order in g | the expansion; nothing gives second order. **Gap**, and large at the known g |
| Energy held by the rung's own scaling (radius and direction) | the ring's exact scaling |
| Neighbour parts left out | measured zero for two rungs; three rungs untested. **Gap** |
| Third moments as jumps; share of the scatter given to them (.3) | nothing; the first-order result must not depend on it (checked: order_g.txt) |
| Cut-off exp(-(E_c/E)^2) in the solver | numerical: the answer is its limit E_c -> 0 |
| Straight line O0 + g O1 rather than the truncated law run at finite g | the truncated law is only a first-order object (at g = .002 it breaks down in its tails) |
| G(s) between measured points: cubic spline in ln s, constant below .25, zero above 4 | nothing; the whole C term moves the slopes by about -.3 and -.4 |
| M = 65 E_0^2 (direct, 390 +- 10); the held-ring test would give 415 +- 16 | the direct measurement |
| Even wandering; g small; the ring, joints, rungs, f, v1 | as in the few-parts claim |

## Versions tried (all counted)
1. slow3: third moment of the stress only, +g only, one jump share (.5): slope of `<m>` 13 at g = .001. Superseded: one-sided, so it mixed in the second order; not used.
2. slow4 with +-g: g = .0005 and .001 agreed at step .001; +-.002 broke down; with and without the C term. Its halved step failed (above).
3. slow5, the same law with the cut-off: E_c = .1, .05, .025, two to three steps, two g. This gives the prediction.
Nothing was chosen by how near the known rows it came: the prediction is version 3 (mean of its runs; versions 2 and 3 differ by less than their errors). I had seen all four known rows while working.
