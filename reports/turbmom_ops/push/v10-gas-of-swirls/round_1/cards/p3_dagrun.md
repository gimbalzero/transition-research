# P3 Momentum that jumps (Dagrun). Commit 2cd8e23. Screen-grade. D=derived by hand, C=checked by program (p3.py, extent.py), G=guessed, M=from memory

## Core, everyday picture, what is carried
Momentum passes between two swirls that don't touch each other's fluid: the velocity each has outside its own vorticity exists at once, through pressure, and the level between them passes momentum although neither swirl crosses it. Newton's cradle. Given up: momentum. Carried: vorticity (material when nu=0), so the "bodies" are not chosen by us.
In nature this needs: an important part of -<uv> is a pair effect, and two swirls' places are not independent.
**Narrowed from the seed.** "Most momentum is handed, not carried" is not established and, on a flat level, has no pressure meaning.

## First question, answered as far as I got
1. **A flat level passes no x momentum by pressure** (D). Pressure pushes along the level's normal y only; <dp/dx>=0 along the stream. All of it is <uv> - nu dU/dy. A jump must sit inside <uv>. (Elsewhere pressure does hand momentum over: a rough wall; a mean flow that varies along the stream.)
2. **The split that survives** (D, C). Cut vorticity into swirls a. <uv> = sum_a <u_a v_a> + sum_{a<b} <u_a v_b + u_b v_a>. A swirl wholly on one side of level y gives exactly zero own flux there. So across a gap free of fluctuating vorticity the whole flux is the pair term. In plane Fourier modes, A below, B above, gap d, potentials a(k), b(k):
   F = -2 sum_k k_x |k| e^{-|k| d} Im(a_k b_k*)   (same at every level of the gap; check: 1.689103e-3 both ways)
3. **Extent** (D). Reach across a gap = 1/|k|: the swirls' size in the plane, not a new length. Structures uniform along the stream (k_x=0) pass nothing this way; their stress must be carried by vortical fluid at the level.
4. **Strangers pass nothing** (D; C: random relative place gives mean/rms 0.04 in 4000 draws). The jump is wholly the two swirls knowing of each other. Occupied fraction cannot fix it, unlike hard rods.
5. **Two meeting swirls in shear, done exactly** (2-D point vortices, U=Sy, total circulation G; D, C). Relative path: S Y^2/2 - (G/2pi) ln R = const.
   - Turning with the mean flow's rotation: they pass, offset restored: nothing handed over in the end.
   - Turning against it: within a band they **swap lanes** (Y -> -Y). x momentum of swirl 1 changes by -2 Y G1 G2/G (swirl 2 gets the opposite). A real jump.
   - Length: Y* = sqrt(G/2 pi S), where their own induction equals the shear.
   - But the band is not set by the pair alone: it grows as sqrt(ln) of the upstream distance (half width/Y* = 2.38, 3.20, 3.85 for starts at 10, 100, 1000 Y*). G=0 pairs exchange nothing.
   - Equal swirls swapping changes nothing in the fluid. Mirrored approaches cancel. A net result needs unequal swirls with a gradient in their number (= mean vorticity gradient).
"Pressure or carried" is otherwise a choice of level: fixed level, all carried; level made of fluid, all pressure form stress <p d(eta)/dx> (M: Andrews-McIntyre).

## Form 1: the pair ledger with strangers before meeting (integral over neighbourhood)
-<uv>(y) = -[own flux of swirls cut by y] - sum over pairs <u_a v_b + u_b v_a>(y)
Claim (could be wrong): swirls are strangers until they come within reach; all their correlation is made by meetings of two, under the exact two-body equations in the local shear.
Inputs: S, swirl size/strength/number. Constants: none; **the last three are not determined** (open). No calibration.
Exact: the identity; zero for strangers; independent of frame (vorticity differences only); zero without swirls (laminar). Under x->-x, t->-t (inviscid, plane walls) uv changes sign (D), so the sign can only come from "strangers before, not after". Claimed: two-body truncation.
Plain shear: own flux does not vanish (rapid distortion gives it, no partner needed); the pair part vanishes at first order from strangers (G).
No shear: zero for an isotropic start. nu=0: allowed. Wall: y^3 is inherited only if the pieces obey no-slip together; not shown per piece.
Kills it: a 3-D two-body computation from strangers in shear whose pair flux, over all approach places, is zero or negligible beside own flux.

## Form 2: lane-swapping gas (carried quantity: circulation x shift)
Plane, two-body. Momentum passed = G_a * (cross shift). Cross-stream diffusivity of swirls from swaps: D = n S Y_s^4/4 (equal circulation labels), transport needs unequal ones.
Extent from the gas itself: upstream distance = distance to the next partner, L = 1/(2 n Y_s), so with z=Y_s/Y*, mu = n Y*^2:  z^2 = 1 - 2 ln(2 mu z)
mu = 0.001, 0.01, 0.1, 0.3 -> z = 3.3, 2.6, 1.8, 1.25 (C). The band comes out; it depends on crowding through a logarithm.
Choices not forced: "next partner" and its order-one factor; ln L for ln R; equal swirls; no third body (fails for mu of order 1, the dense case the seed wants).
Constants: none fitted; mu and G not determined. No calibration.
Exact: frame free; no swirls or no shear (Y_s undefined, no swaps) gives nothing. No viscosity used. No wall form.
Plain shear: flux gradient is zero in uniform shear: **the list cannot see this form at all there**, and it gives no value of <uv>, only its change with y.
Kills it: the known result that two-body transport of a point-vortex gas vanishes in a monotonic shear (Chavanis; Dubin & O'Neil: search snippets only) extending to horseshoe meetings at all strengths; or mu >= 1 in real flows.

## Form 3: locked pair (carried quantity: the relative phase theta)
Two vorticity waves on two layers d apart where mean vorticity has gradients:
flux proportional to |a||b| k^2 e^{-kd} sin(theta); theta' = k*(mean velocity difference + self speeds) + pull e^{-kd} (trig in theta).
For two equal and opposite vorticity steps the two lock only if |1-kd| < e^{-kd}: **kd < 1.2785** (D, C): an extent that is a pure number of the equations. This is Rayleigh's shear layer and the counter-propagating wave picture (M); not new.
Constants: none. Missing: the amplitudes |a|,|b| (no saturation law) and which pairs exist. No calibration.
Plain shear: **vanishes** (no mean vorticity gradient, no lock). Nu=0 exact linear; wall by image; frame free. Laminar state satisfies it with zero amplitude: it needs instability to say why turbulence lasts.
Kills it: stress-carrying pairs found at kd well above 1.3, or unlocked phases carrying the flux.

## One prediction that would surprise
Across a band with no fluctuating vorticity between two turbulent regions, the momentum flux is set only by how the two sides are phased: slide one side along the stream by a quarter wavelength and the flux changes sign; slide it at random and it averages to zero, however intense each side and however close. A gradient-diffusion model gives nu_t dU/dy there regardless. (D at one instant. With mean shear in 3-D the band fills with vorticity at rate S. Potential-flow workers would not be surprised: Phillips 1955, M, has <uv>=0 for one-sided irrotational fluctuations.)

## Reach, 2-D and 3-D
If 3-D meetings give a flux: wakes, jets and mixing layers (two sides that can be phased), channel core; near walls through the image partner (G). Not: stress of stream-uniform streaks by jumping. 3-D: same Biot-Savart pair integral with tensor <u_i u_j>; the lane-swap and locking results are 2-D, and stretching has no counterpart there.

## What would kill the core
In computed turbulent flow, cut into swirls by several different cuts, the pair term is small beside the own term for every cut; or it depends on the cut so strongly that no reading survives (trap 1: only the gap statement is cut-free, and real turbulence may have no gaps).

## Missing (PARKED on these)
(1) The 3-D two-body meeting in shear with strangers before: a computation. (2) What sets swirl size, strength, number. (3) A cut-free meaning of the pair term where vorticity fills the level. No form gives a number for any benchmark row.

## Forms tried: 7 (3 standing, 4 dropped)
1-3 above. 4. Rod ledger, jump/ride = phi/(1-phi): dropped, strangers pass nothing at any phi and phi is not determined. 5. Pressure form stress on fluid surfaces: dropped, exact, but the surfaces fold without end and no law closes. 6. Share of the pressure push from another level (velocity-difference writing): dropped, a place's share; integrates to zero at each level. 7. Force between vortex elements as the handed momentum: dropped, element-pair laws are not unique (M: Ampere vs Grassmann; not checked here).
Comparisons with measured data: none. Seed's spin handedness: not examined; what I found instead is a handedness from mean rotation (only counter-turning pairs swap).

## Questions for the archive reader
Has any page computed two vortices or swirls meeting in uniform shear, or the cross-swirl part of <uv>? Is there a 3-D two-body computation we hold? Has the counter-propagating wave picture been weighed here?

## Sources
Point-vortex kinetics: search snippets only, [arXiv cond-mat/0703023](https://arxiv.org/pdf/cond-mat/0703023), [arXiv 2505.07332](https://arxiv.org/pdf/2505.07332v2). Rayleigh, Andrews & McIntyre, Phillips, Heifetz et al. (counter-propagating waves): from memory. page.md sections 3, 5; seed eindride.md; requirements.md: read.
