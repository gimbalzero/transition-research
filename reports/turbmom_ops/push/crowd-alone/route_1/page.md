# Route 1: pairs, whole memory, weak shear against fast swirls (Waltraute, 1 January 2027; unjudged)
**JUDGED 1 January 2027: sound with limits** ([report](../../../judge/push_crowd_alone_derivation.md), Brunhilde; only its safe wordings may be used). Every number recomputed and upheld inside this closure. But .777 is only the part forced by the shear, an unforced part outlasts it (T1041 again); its second shape has the wrong sign against a published simulation; "this is Kaneda's" isn't upheld; "no totals" holds for the weak-shear expansion only.
Endless space, no viscosity, no run of any flow. Closure equations solved by quadrature. Commit read: 1f265cbe.

## Plain words first
1. The plain pair closure (Kraichnan's) can't be used here; its version along fluid paths (Kaneda's) can, and it gives numbers with nothing fitted.
2. At small sizes, shear feeds lopsidedness, larger swirls hand more of it down, and the pressure makes it round. To first order in the shear the momentum spectrum is -E12 = 0.777 S eps^(1/3) k^(-7/3).
3. A slightly lopsided spectrum goes round at a pure-number rate, but there are TWO shapes of lopsidedness, so there is no single number.
4. **No totals.** A, B, C can't be had from a weak-shear result: the totals sit at the large end, where shear and turnover are equally fast.
5. **Not even the small sizes are clean:** the same operator has an unforced lopsided part that fades more slowly than the shear's own. Its size is set by the large end.

## 1. Where plain pairs fail, and what the repair costs
Eulerian answer function: rate of forgetting at wave number k from partners p << k is ~ k^2 int E(p)dp (carrying). With E ~ p^(-5/3) in endless space this diverges as p_low^(-2/3) at p -> 0.
Along paths (Lagrangian velocity), the initial second derivative of the answer, averaged over Gaussian partners, is exactly
    eta'(0) = int d3p Q(p) p^2 k^2 (1-mu^2)^2 / |k+p|^2,   -> (8/15) int p^2 E dp at small p: converges (strain, not carrying).
Closure (choice): answer g obeys dg/dt = -eta g, eta = int d3p [same kernel] int_0^t g(p,s)ds; two-time = answer x one-time. This is Kaneda's; I rederived the kernel, not from his paper.
Cost: the answer is that of a particle's velocity; which variable is followed is not forced (Kraichnan's strain history is another).
Tensor form used for lopsided partners: kernel 2 (P_k p)_i (P_k p)_j k_a k_b Q_ab(p)/|k+p|^2.

## 2. Round state
Energy flux Pi = K^(3/2) x 0.442451 eps, so E = K_o eps^(2/3) k^(-5/3) with K_o = 1.7222, a number out of the closure (it agrees with the value I remember Kaneda publishing for it, 1.72).
Below, eps = 1 and all rates are in eps^(1/3) k^(2/3); loss rate of energy at a size: eps/(k E) = 1/K_o = 0.581.

## 3. Order 1 (symmetric strain S_ij only; turning gives nothing at this order)
Two shapes and no others (n = k/k): X = P S P,  Y = (n.S.n) P.
Q_ij = (E/4 pi k^2) [ P_ij + (k^(-2/3)/sqrt(K_o)) (x X + y Y)_ij ];  shell stress of the change is (7x - 2y)/15 x S.
Shear feeds, exactly: -(E/4 pi k^2) (2 X + (11/3) Y) (linear terms with rapid pressure).
Answer function changes: direct (minus t P S P' along the path), |k| moving along the path, and partners' lopsidedness through the kernel (self-consistent, solved by iteration).
Balance: 0 = fed + (passed + rounded)[x, y] + (extra from memory changed by shear). Solved:
    x = -2.2776,  y = 0.9053,   **-E12 = 0.777 S eps^(1/3) k^(-7/3)**  (S = dU/dy)
Per size, for the momentum, feed = 1: fed 1.000 + passed down from larger sizes 1.471 = rounded by pressure 2.471. (The memory terms are inside these.)
The answer's change, as coefficient of g k^(-2/3) S/sqrt(K_o) at age z = sqrt(K_o) k^(2/3) t:
    z = 0.5, 1, 2, 3:  X: -0.50, -0.94, -1.52, -1.70 (direct part -z);  Y: 0.23, 0.83, 2.73, 5.00;  plus a part along n, -z (Pv) n^T, v = S.n.
How much the choices matter: without the change of the answer from partners' lopsidedness the number is 1.43; without the other memory terms 0.907. So the memory is not a small correction.

## 4. Going round (no shear; lopsidedness held with the same slope as the energy, k^(-11/3) per wave)
Rate matrix on (x, y): [[-1.222, -0.020], [-1.096, -0.796]]  (= sqrt(K_o) x code matrix). Eigen rates 1.270, 0.749.
Shell stress of shape X alone: 0.909; of Y alone: 0.725. Over the energy loss rate (x K_o): **1.57 and 1.25** (eigen: 2.19, 1.29).
Pure numbers, yes. One number, no: it depends on the shape.
Passing among sizes is zero for this slope (got 1e-6, as it must: the flux of lopsidedness is then the same at all k). All of the going round is pressure.
**Same integral?** No. Energy loss = slope-derivative of the round (l=0) transfer; going round = the l=2 projection at fixed slope, with the answer's own lopsidedness. Same g, same triads, different angle weights.
With answers left round: 0.898 and 0.774 (so here the answer's change is small).

## 5. The slow part (the worst news)
The same operator, unforced, has det = 0 at lopsidedness k^(-g0) relative to round, **g0 = 0.5482** < 2/3. Stress of that mode: (7x-2y)/15 = 0.254, not zero.
So far below the large end -E12 = 0.777 S eps^(1/3) k^(-7/3) + C k^(-5/3-g0), and the second term **wins** as k grows, by k^(0.118). C is set by the large end.
The 0.118 is already on record (T1041, Marcellus' team / Adelheid, for form 1c; that line also names Kaneda's theory). Mine is a separate code, theirs not read. Not checked: complex roots with smaller real part.
Over three decades of k the factor is only 2.3: the two can't be told apart by range.

## 6. Order 2 and the totals
<w^2>-<v^2> and <u^2> live in a spectrum ~ S^2 k^(-3). NOT computed (needs second order with the turning part, and l = 0, 2, 4).
Size counting only: -<uv> from k > k0 = 0.777 S (3/4) k0^(-4/3); K = (3/2) K_o k0^(-2/3); with a sharp cut A = 0.23 x0, x0 = S/k0^(2/3) (large swirl turnover x shear).
* Both integrals sit at the large end (60% of that stress and 37% of that energy below 2 k0). The factor changes with the shape of the large end, which this theory does not give.
* A is not a number here: it is proportional to x0. Without a box the large end is where S x turnover = 1, and there the expansion has failed.
* B ~ x0^2, same objection. C (loss x length / speed^3) is set by the round large end too; weak shear does not fix it.
**So a weak-shear result is of use only for small-size spectra, and even there section 5 stands in the way. It gives no A, B, C.**

## Checks
Equipartition transfer zero (2e-17 against pieces 0.03). Kernel with round partners reproduces eta (5 figures). Flux integral zero at -5/3 slope (1e-7).
A general strain gives only the shapes X, Y and the pressure shape (1e-9). Passing part zero at the static slope. Resolution (triad size, angle, time) 10x10x28, 14x14x36, 18x18x44: rates agree to 5 figures, N 0.77664/0.77663/0.77663; g0 0.54820/0.54820 (first two). Finer age table, change-of-answer grid and kernel grid (fine2.py): N 0.7767, rates the same to 4 figures.
Exact demands: energy only moved by swirls (yes, form), no push from uniform stream (yes), turning axes (yes), round stays round (yes), no negative energies (NOT shown for this closure under shear).

## Choices, and what forces each
| choice | forced by |
|---|---|
| closure at pair level, third-order cumulants from one answer function | nothing |
| followed variable = particle velocity (Kaneda) | nothing beyond removing carrying |
| answer x one-time = two-time | nothing (exact only in equilibrium) |
| with shear: kernel geometry taken at the present time, partners' history along their own distorting paths | nothing (T0802 is on record: a related choice could not be forced) |
| with shear: direct part of the answer = the linear response of the path velocity | first order in age exact; later ages nothing |
| memory taken as settled (stationary) | the question asked |
| static lopsidedness has the energy's slope | definition of the rate asked for |

## What broke, what is open
Broke: plain pairs (section 1). Totals from weak shear (section 6). "Small sizes are universal" (section 5). "One rounding rate" (section 4).
Open: order 2; the direct-shear memory against the exact short-age series (T0714) at the next order; complex roots; whether real turbulence has the slow part (T1041 asks the same);
the large end itself, where S x turnover = 1: this needs the closure at strong shear with no expansion, on an anisotropic spectrum of all l (a computation, not a paper step; T0799, T1077 tried).
Record read: T1041, T0714, T0715, T1077, T0799, T0802, T0805, T0806, T0947, T0948, T0588, T0273.
Scripts: resp.py (g), aniso.py (kernels, transfer), flux.py (K_o), run2.py (order 1), nomem.py, root.py, scan.py (g0), equi.py, form.py, dg.py.
