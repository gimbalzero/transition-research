GROWER REPORT  idea=draws_not_averages  commit=c75e53c
# Carry draws, not averages (Tancred, round 4, 2026-12-25; paper, unjudged, screen-grade)

**Core.** A few real swirls move by the exact equations among themselves. Whatever stands for the swirls not carried is worked out from those same swirls, because the
ones not carried are like them. *Picture:* to know how a crowd pushes a cart, follow some people exactly. Let each absent person push as the followed ones do **in the same
situation**, with their scatter, not only their average.
**What must be true in nature:** swirls of one size, at one height, under the same local pull of the larger flow, are alike in their statistics wherever they sit.

**Main result of this card: a limit on every thinning** (algebra below, second order only).
> You can thin waves or places. If small swirls are thinned more than large ones, no exchange that keeps energy exactly within each group of three also gives both the
> right loss and the right kick-back. One of them is wrong by the ratio of the thinnings.

*Why.* Let a carried wave k stand for n_k real ones, energy = sum of n_k|u_k|²/2. Keeping energy within a trio needs one common strength W: n_k du_k/dt = W b_k u_p u_q. A trio of cells holds T real trios.
At second order the kick on k is right if W² = T n_k; its loss, through the response of p, only if W² = T n_p. Both hold only if n_k = n_p = n_q.
- **Equal thinning is harmless at this order.** It is just a smaller plane, i.e. an ordinary small box, and needs no stand-in.
- **Spacing by ratio is not equal thinning.** Besides, most of its trios are missing: the small waves lie on a coarse net and repeat in lockstep, so they can't feel or answer the slow variation of the large ones. I think
  this is why such nets distort constants (70 against 8.4 in Isolde's note); not proven.
- **Way out:** let energy balance *on average*, not trio by trio. Form B does that, exactly in its mean.

---
## Form A. Missing trios drawn by lot between draws (waves; built on trios)
M draws a = 1..M, each a real flow on a graded net of waves K (steps double per octave), full profile in y:

    n_K du_K^a/dt = n_K L_K u_K^a + sum over own trios (K+P+Q=0)           W_t b u_P^a u_Q^a
                                  + sum over missing trios (K+P+Q=d, d≠0)  W_t f_t^a e^{i d.X} b' u_P^{π_t(a)} u_Q^{σ_t(a)}
    dU/dt = force + ν U'' - d/dy sum_K n_K <u_K v_K*>

b exact Navier-Stokes coefficients. b' the same at true waves k'+p'+q'=0 inside the three cells, amplitudes turned from K to k' at equal length. f_t a random phase, one per trio, shared by its three members.
π, σ random reorderings of the draws. W_t² = T_t·max(n), T_t counted from the net. X the shift of the frame.
- **Exact:** own trios (n = 1); energy over all draws (checked, 2e-17); viscosity, no-slip, rotation, shear in L. Averages come from real flows, so are possible always.
- **Limits:** all waves carried: Navier-Stokes. All n equal, no own trios, M to infinity: Kraichnan's random-coupling model (1961, from memory), solvable but wrong in how carrying fades memory.
- **Assumed:** waves in one cell are alike; missing trios are many, weak and unrelated.
- **Choices (5):** ratio of steps, waves per octave, M, largest wave, W_t² uses max(n). *Computed effect of the last:* the kick from small swirls back on large ones is max(n)/n_large too strong,
  4 for neighbouring octaves in a plane. That is large.
- **Uniform carrying:** exact with the counter-phase e^{id.X} (checked, 7e-16; without it 68% off). **Not removed:** carrying that varies with height, and carrying by long waves. Both make lot trios forget too fast.
- **Between walls:** as written. **Jets, wakes:** same, in coordinates that widen with the flow. **Rotation:** in L. **Curvature:** L and b in cylinder coordinates, waves in angle.
- **Cost, Re_τ about 180:** about 240 waves, 96 heights, 5.8e4 trios at about 60 operations: 3.3e8 per draw and step, 0.1 s. 16 draws, 9000 steps: 4 core hours, **say 4 to 12**.
- **Not a coarse simulation:** nothing is cut at the small end; the gaps between the waves are filled by other draws.
- **Surprise:** energy of a single draw isn't kept by its own nonlinear terms, only that of all draws, and still averages stay possible.
- **Killed by:** friction that moves when M or the ratio moves by 1.5. **Weakest point:** long-wave carrying. **PARKED for walls and high speed**; missing: a lot that undoes carrying at each place.
  Usable now in a small box.

## Form B. Windows in windows: carry a few places, all sizes (places; built on the stand-in's statistics). **My best form**
Thin *where* swirls are followed, never *which sizes*. Level n is a window of plan size L_n = L_0/r^n over the full height. It carries the waves with |m| < r exactly (the last level: all, down to viscosity).
Each window has r² places for windows of level n+1. A few, c, hold a real child. The others get a stand-in.

**Parent** (real velocity U, exact terms D/Dt, pressure p, rotation Ω), place s:

    dU/dt + U.∇U + 2Ω×U + ∇p - ν∇²U - force = - div τ,    div U = 0,  U = 0 at walls
    place with a child:     τ_s(y,t) = <w w> over the child's plan
    place without a child:  τ_s(y,t) = C(y):A_s(y,t) + e_c(y, t - t_s)

**Child** (real velocity w, periodic in plan, zero plan mean), with A = parent's velocity gradient averaged over the window, at every height:

    dw/dt + U_s(y).∇w + w.A + w.∇w - <..> + 2Ω×w + ∇q = ν∇²w - (its own children's stress),   dk/dt = -Ā_∥^T k

**Stand-in, from the children alone:** C(y) = <τ A><A A>^{-1} (least squares over children and time, 8 gradient entries per height); e_c = τ_c - C:A_c, the remainder of a randomly picked real child c, played back as it ran,
from a random time t_s. C and e_c are part of the solution, found together with it. U_s and V are written so that carrying moves energy nowhere; div τ is the exact transpose of the window-averaged gradient.

- **Exact given the equations:**
  1. every level feels full viscosity, no-slip, pressure at the walls and rotation;
  2. a child gains exactly what its place loses (checked with rotation on and turning waves, 1e-14);
  3. **stand-in places lose, on average and at each height, what the real children gain per place**, if A has the same second moments there. That is a property of least squares: the remainder doesn't correlate with A (checked, 2e-16);
  4. joint second moments of (τ, A) at one time come out as in the children (checked, 3e-16), kick-back included. So the limit above is avoided, at the price that energy balances in the mean only;
  5. all fields are real flows: averages are possible always. τ from the stand-in need not be a possible stress at every instant, but U stays real whatever it is.
- **Assumed:** (i) sameness of places given A; (ii) a child feels its parent only through the plan-averaged gradient. Dropped: the parent's bending inside a window, swirls crossing window edges, and the change with height of the part
  that turns the child's waves (Ā_∥ is the height average; it has zero divergence because V = 0 at both walls); (iii) the remainder doesn't depend on A in any other way.
- **Choices (6), each to be moved by 1.5 either way:** ratio r; waves carried per level; children per parent c; largest plan L_0; same-time gradient as the only input of C; coupling through the gradient only. The first four are numbers.
  No spacing in size exists: neighbouring levels touch.
- **Where the numbers go:** c to all places makes the stand-in idle and exact in its place. r^n at one level with a growing L_0 is Navier-Stokes itself. More past times in C converge to the full linear answer. So every choice has a direction
  in which it stops mattering. Whether it stops soon enough isn't known.
- **Uniform carrying:** exact at every level; windows move with their place and see gradients only.
- **Walls:** all windows reach from wall to wall, so there is no wall law, distance or damping. No y³ rule is imposed; w = 0 and div w = 0 give it.
- **Jets, wakes, layers:** same windows across the flow, over the whole width, sides at rest or in free stream. The 1-D row is solved in coordinates that widen as the exact momentum integral says; the growth rate comes out.
  Flows whose growth depends on their start keep that dependence: it lives in the draws.
- **Rotation, curvature:** -2Ω×u at every level does no work; cylinder metric in the exact terms; windows are sectors. C may differ at the two walls; no symmetry is put in.
- **1-D mean:** plan and time average of level 0: 0 = force + νU'' - d/dy(<uv> of level 0 + <uv> of level 1 + ...), each child weighted by the area it speaks for.
- **2-D, 3-D:** level 0 becomes the whole unsteady flow, windows become boxes following the fluid, attached to walls where they touch. Same tensor equations. Undefined yet: a corner inside a window.
- **Laminar:** children die, τ, C and e_c vanish. A start with live children is needed; both answers can exist, as in nature.
- **Surprise:** *two solves with the same average law C, one with the children's remainder and one without, give different mean flows.* Someone who believes in an eddy viscosity, however good, expects the same.
  Supporting fact: Langford and Moser found the part a one-point estimate can't predict nearly as large as the small-scale force itself.
- **Kills the form:** friction that keeps moving as c grows; or exchange across the r boundary well off in a box where all is known. **Kills the core:** with A given in full, stress at the places still depends on where they are.
- **Weakest point:** swirls of nearly equal size on the two sides of a level boundary. They trade most of the energy, and there "the child feels only a mean gradient" is a poor approximation. It has no small number behind it.

**Cost of one low-speed wall solve (Re_τ about 200, r = 4, two levels).** L_0 = 1200 x 600 wall units, child 300 x 150 on 32 x 32 x 97 = 1.0e5 points; c = 3 of 16 places; parent 16 x 16 x 97 = 2.5e4 points. Total 3.2e5 points.
About 1 µs per point and substep, 3 substeps: 1 s a step. 50 h/u_τ (10 to settle) at 0.25 wall units: 4e4 steps. **11 core hours; I would say 8 to 25.** Times and speeds are my estimates, nothing was timed. C and e_c cost about 1%.
- Against it: the same plane fully resolved, 16 places, is about 55 core hours by the same count. **So at low speed B saves a factor of 5, no more**, and one lone small box is cheaper still.
- At high speed: points grow like Re_τ times the number of levels and steps like Re_τ, so cost goes about as Re_τ² ln Re_τ, against nearly Re_τ⁴ for the full plane. At Re_τ 5000 that is still about ten thousand core hours. Hundreds of rows are out of reach this way.
- **Why not a coarse simulation:** a coarse one drops sizes and guesses what they do. B drops places and keeps every size down to viscosity. But its parent level alone *is* a coarse simulation, with a law taken from its own children.

## Form C. Few moving swirls, least remainder (objects; built on the motion's geometry)
u(x,t) = sum over j = 1..N of curl curl [ y²(2h-y)² a_j e^{iφ_j} g(x; X_j, k_j, S_j) ] + mean. Each swirl has a place X, wave k, strength a, and an envelope g of free shape S (Gaussian), all moving. Near a free edge the wall factor is absent.

    rates θ' = argmin | u'(θ,θ') - F(u) |² ,   F(u) = Navier-Stokes right side with mean, rotation, pressure
    remainder r = F(u) - u',   |F|² = |u'|² + |r|²

- **Exact:** u itself is among the allowed directions, so the remainder does no work and the energy budget is exact (checked, 4e-17). |r|² measures at every instant what is being thrown away. Uniform carrying exact (X moves).
  Turning and stretching by a uniform gradient are exact for free swirls, since a Gaussian stays Gaussian. No-slip by the wall factor. Momentum in the plane is kept if the mean profile is free.
- **Stand-in:** what r would have made is a new swirl like the others. When the running sum of r along some swirl's shape outgrows the weakest carried one, that swirl is born and the weakest leaves.
- **Assumed:** swirls are packets; sameness of the born ones. **Choices (4):** N, packet form, when a swirl is born, who gets the leaving swirl's energy. The last two are **not derived**.
- **Limits:** N to infinity: Navier-Stokes. One weak swirl in shear: exact linear motion, except near walls.
- **Walls, jets, rotation, curvature:** F changes, nothing else. Unbounded flows are its home: empty space costs nothing. **Mean:** plan average of uv over swirls and time.
- **Cost, Re_τ about 180:** N about 2000, 50 neighbours, 1250 pairs each, 1e4 operations per trio: 2.5e10 a step, 6 s; 1e4 steps: 17 core hours, **say 20 to 50**. Least squares may be nearly singular when swirls overlap.
- **Not a coarse simulation:** no grid or cut; resolution sits where the swirls are.
- **Surprise:** just before a strong burst the remainder, not the energy, rises: the moment can be read from what is being thrown away.
- **Killed by:** a remainder that doesn't fall as N grows by 1.5. **Weakest point:** birth and death. **PARKED**; missing: a derivation of who leaves and where its energy goes.

---
## Which terms vanish in plain shear
Steady plain shear: 2Ω×u, curvature and V vanish, so that flow says nothing about them. Nothing here is set on a calibration flow: **measured or fitted numbers: 0 in all three forms.** Chosen numbers: A 4, B 4, C 1 (plus two missing rules).

| Limit | A | B | C |
|---|---|---|---|
| Wall, no-slip | exact | exact | by the shape |
| No viscosity: energy kept | all draws, exactly | child and its place exactly; stand-ins in the mean | exactly |
| Uniform carrying | exact; varying carrying not | exact | exact |
| No shear or no turbulence | viscous motion only | same | same |
| Everything carried | Navier-Stokes | Navier-Stokes when one level holds all | Navier-Stokes |

## Sampling noise, all forms
Noise of a mean = scatter/√(independent pieces). In B, in the middle of the channel: about 4 independent large swirls at a time, renewed every 0.5 h/u_τ. 40 h/u_τ then give about 320 pieces: <uv> to about 6% locally, and I guess about 1% on the
bulk velocity, as the total stress is fixed by the force. Near the wall it is several times better. A friction within 1% needs 40 to 150 h/u_τ. **Tests of a choice need more than that**: they compare two noisy numbers. C(y) also carries noise: 8 inputs
per height against hundreds of pieces is safe; adding past times or other heights soon isn't, and cutting that off would be a hidden number.

## Where I disagree with the brief
1. **Waves spaced by ratio are the wrong things to thin** (limit above). Thin places. I changed the form, not the core.
2. **"Sameness" must be sameness in the same situation.** Copying a carried swirl to absent places without its A gives lockstep or energy errors.
3. **Draws don't abolish closure.** C is still an average of pairs. It is taken from real flows in the same solve, so shared pushes are in it, but only at one time.
4. **In a box where every place is carried, B is the exact equations. A pass there is empty.** A test must thin, and ask how the answer moves with c, r and the waves per level.
5. A and B are computed as unsteady 3-D flows. If "one governing equation" means a short equation for the mean alone, none of these is that.

## Near relatives (novelty is not claimed)
Kraichnan's random-coupling model and decimation; Langford and Moser 1999, [optimal large-eddy simulation](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/optimal-les-formulations-for-isotropic-turbulence/70E8F0564EADC6DB0DBA1CF2450A791F)
(the conditional average gives the right one-time statistics; they fed it simulation data, B its own children); Carney, Engquist and Moser 2020, [near-wall patch](https://arxiv.org/abs/1910.06957). From memory, unchecked: surface-sampled simulations
(Sandham and others), superparameterization in climate models, reduced wave sets (Eggers, Grossmann), log-lattices, Dirac-Frenkel least-residual motion for C. The pages found were read as search summaries only. A's lots and B's own-children law
with remainder may each exist already.

## Every form tried: 10; kept 3
| Tried | Why left |
|---|---|
| Net spaced by ratio, no stand-in | lockstep, most trios missing |
| Copies under an exact symmetry of the flow | exact, but an ordinary simulation of a special flow |
| Fading and noise kernels from measured responses | about 1e4 core hours (my count), mostly for the responses |
| A random part of the trios, redrawn each step | exact for fast redrawing, but all waves are still carried: no saving |
| A with carrying by the longest wave dropped | also drops the turning of waves by gradients, which passes energy down |
| One child serving S places with weights g (sum 1, squares sum 1) | keeps energy exactly, kick-back S times too strong: this led to the limit |
| Absent places take the draw with the nearest gradient history | needs a measure of "near" and very many draws |
| **A, B, C** | kept (A parked for walls, C parked) |

**Cheapest next test (needs the owner's yes: it is a simulation).** One periodic sheared box, two levels. All 16 places carried, then 8, 4 and 2, with and without the remainder; and first, both levels against one full box, which tests the weakest point alone.

## Checks and disclosure
`check.py`, `check.log` beside this card: random states, no time stepping, 2 s. Not checked: anything in motion, walls, V, stability, costs. A's check used T = 1. I did not compute a box constant, a weak-shear number or a slope constant.
My role notes close `requirements.md` and older idea pages; the brief named some of them, so I read exactly those named. No scores, sealed files or closed data opened.

## QUESTIONS FOR THE LIBRARIAN
1. Has a window or patch scheme taken its missing stress by least squares from its own patches, with the remainder played back?
2. Is the limit on unequal thinning published (reduced wave sets, decimation)? Where do 70 and 8.4 come from exactly?
3. Has a random-coupling model with some trios kept exact been run, and what did it do in shear?
