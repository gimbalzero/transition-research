GROWER REPORT  idea=S3 neighbourhood that reproduces itself  commit=be7f63d
CARD  seed=S3  round=v7-1  (Jorunn)

**Core.** What lies below a plane is bath to what lies above. Carry its whole influence, start at the wall, add one layer at a time. Nature must (i) pass that influence only through things on the plane, and (ii) let an object much smaller than the flow reproduce itself. (i) is exact; (ii) is not shown.

**Record.** Banked unworked. No Riccati, impedance or imbedding in height found (word search; ideas/, judge/, closed files not searched). Near: log-layer/nogo.md (scale-free half space; large waves put no wall stress; wall forgotten as 1/ln; unjudged); free-swirls (1% of numbers slaves the rest, split by size, screen). Web search found no such imbedding for turbulence; for linear layers it is standard (memory).

**(1) The object.** g=(u,v,w) on the plane, reply s=(tau_x,tau_z,p), tau=nu du/dy. Pressure is no extra route: each side follows from g's history; p is part of the reply, instant along the plane. But s is a function of g's history only if the lower fluid forgets its own start. Exact sufficient condition: two solutions with the same g differ by d with
d/dt ∫d²/2 = -∫d·S·d - nu∫|grad d|²,
so they merge if h² < pi² nu/c (c = largest compression rate; h<4.4 wall units with mean shear alone, less with swirls). Published runs (Wang & Zaki, arXiv 2111.12004; 100k of 102k characters, summarised): wall layers thinner than about 32 wall units follow their top plane, up to Re_tau 1000; thicker ones don't. So above that the object is a **random** map: a law P(s|g) with chance made below.

**(2) One layer.** Exact, linear in h:
du/dy=tau_x/nu, dw/dy=tau_z/nu, dv/dy=-u_x-w_z
d tau_x/dy = u_t+u u_x+w u_z+v tau_x/nu+p_x-nu(u_xx+u_zz)   (z alike)
dp/dy = -v_t-u v_x-w v_z+v(u_x+w_z)+nu(v_xx+v_zz)-d tau_x/dx-d tau_z/dz
Swirl on swirl inside the layer is a product of plane values: the step needs no closure. It isn't small against the linear terms; all are of order h. The closure problem returns **as a ladder in powers of the plane's motion**, at the average.

**Forms**
A. *The map.* Write these as g'=Ag+Bs, s'=C[g]+D[g]s, and s=Z_y[g]:
dZ/dy + (dZ/dg)·(Ag+BZ) = C[g] + D[g]Z.
Start: still wall. No constant. Expanded Z=Z1 g+Z2 gg+..., each rung needs only lower rungs (no closure for the kernels). Price: rung n holds about M^n numbers (M plane wave-frequency modes), the flow M x heights: rung 2 is bigger than the flow once M exceeds the heights.
B. *Law of the plane, carried in height.* dP_y[g,s]/dy + div(V P_y)=0, V the right sides above. Exact and linear in P. Its moments climb: each needs the next. Marching (g,s) upward is unstable (e^{+ky}), so the decaying branch must be picked, which returns to a random A.
C. *Mean reply plus own noise*, s = Zbar g + f, per wave and frequency. Zbar obeys the linear Riccati about U plus terms from Z3 and Z2·Z2 weighted by the plane spectrum; f from Z2. Stopping there is exact only to second order in the plane's fluctuation: a closure, and the stopping point is an unforced choice.
D. *Chain of thin slabs*, each thin enough to be a single-valued two-plane map M_n; join by continuity of s: M_n^top[g_{n-1},g_n] = M_{n+1}^bottom[g_n,g_{n+1}]. Exact, no closure; turbulence is the many solutions of the chain. It is direct simulation written in height.
E. *The repeating object.* Plane frame moving at U(y); Z=u_tau z(kx y, kz y, sigma y/u_tau), sigma=omega-kx U. Then y d/dy = chi·grad with sigma's component (sigma y/u_tau - kx y/kappa): **the slope sits in the drift**. Mean momentum holds by itself. Solve with U'=1/y; if the repeating stress is T, kappa=sqrt(T) (as nogo.md S2). Left free: the log law's added constant (fixed only by marching from the wall); which solution, if several; the upper side, a second object recursed downward and matched. The map may repeat while the plane's own motion does not (nogo.md: <uu> grows like ln(h/y); unjudged).
No constant, so no term for a list to set.

**Limits, by hand unless said**
| | A, D | B | C | E |
|---|---|---|---|---|
| still, laminar | exact: Z=nu g/y - Gy/2 solves A | exact | exact | stress-free, excluded |
| linear | exact: Z=nu L coth(Ly), L²=i omega/nu, obeys Z'+Z²/nu=i omega | exact | exact | needs solving |
| no slip, y³ | automatic (v_y=-div u) | automatic | kept | wall only as 1/ln |
| uniform ride (wall too) | exact | exact | a cut about rest breaks it | kept by frame |
| two walls | Z_low[g]+Z_up[g]=0 | two laws joined | same, cut | n/a |
| nu=0 | only v passes; slip free; p=Z[v] | same | same | used |
| numbers | full flow | unbounded moments | 9M plus noise | one function of 3 variables, linear rung only |

Energy: exactly, ∫(g·sigma - v|g|²/2) dt >= 0 from rest, sigma the traction on the lower fluid. A cut ladder can break it.

**Screen runs** (scratch: lin.py, ladder.py and logs; made-up problems only)
1. Linear shear layer: marching the map and marching (g,s) agree to 3e-11.
2. Same: a still layer always takes power (S=0: smallest eigenvalue +0.016); sheared, it can give power back (nu=.02: -0.19; nu=.05: -0.14; nu=.2: none found).
3. One-variable layer u u'=nu u'': rungs close downward; the series converges only for |g|h/nu < 5.28 although the exact map exists for every g. Cut at order 2 and g h/nu=-4 it gives negative dissipation (-5.3).

**Surprising prediction.** Shake an interior plane of a turbulent channel gently: at some wave and frequency the averaged fluid below *gives power back*. So its influence can't be written as damping. Support is run 2 only (linear, made-up, no swirls); it surprises damping pictures, perhaps not linear sheared models.

**Reach.** Wall flows; free shear flows need two decaying-side objects. In 2-D and 3-D a surface grows out along the normal, same equations, no scale repeat.

**What would kill.** A/D as savings: no compression of Z below the flow's size. C: third rung not smaller than second at the real amplitude. E: no repeating solution, or a continuum with different stress. Core: the random part of P(s|g) needs as many numbers as the flow that made it.

**Weakest point (fact).** Past about 32 wall units the lower fluid is not a function of the plane, and nothing here gives the law of its own noise without either a cut ladder or computing the flow.

**Forms tried: 6.** A to E; dropped: marching (g,s) up (unstable). Failed assumptions, repaired: "a function of the plane's history" (now random); "the thin step closes everything" (only the step). Run 2's still case caught a row-order coding error. Comparisons: laminar, Stokes, runs 1 to 3.

**State:** PARKED as a way to an equation. Missing: a derivation of the noise law of the lower side that is not a cut, or a computation of the conditional part's size on a true flow (Z's rank; independent lower states under one plane history).

---
**Lab book entry (proposed).** *12-29, can the influence of the fluid below a plane be carried wall-outward? (Jorunn)* Question: which object, and does one layer need closure? Reasoning: Cauchy data (g,s) obey exact first-order equations in y; the map s=Z_y[g] obeys A's Riccati-type equation. Outcome (HINT, one hand): step exact; kernels close downward; object random above a slaved depth; series has a finite radius. Broke: "function of plane history". Taught: the closure sits in the average and in the lower side's own noise, not in the layer step.

**QUESTIONS FOR THE LIBRARIAN**
1. Has a plane-conditional or two-copy run (same plane history, different lower states) been done in exact-check or twin-box work?
2. Is there a judged statement on whether the large-scale slip at height y leaves the response repeating?
