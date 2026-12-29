# Seeds from free invention (Bjarkhild, 29 December 2026; from the report, slightly shortened by Tyra)
Drawn before any web use. The mathematics of seeds 2 to 4 exists; each source supports the tool, not the claim. Sources read as excerpts or abstracts.
## F1. The sheet ledger (invented)
Slice the fluid with a flat sheet. Since it never crowds, as much crosses forward as backward. So on every sheet, pressure plus crossing speed squared, summed over the sheet, comes to the same total. The push from everywhere is bookkeeping on all sheets through your point. Each sheet cares only about its own crossing speed.
*Principle.* Unbounded flow that dies away, R = integral over the plane n.y = s, u_n = n.u: R[u_n] = 0 and R[p] = -R[u_n²], exactly, friction included. Radon inversion: -grad p(x) = -(1/8 pi²) int n d_s³ R[u_n²](n, n.x) dn (constant from memory).
*Roles.* The push given v needs one function per direction, Q(n,h): the sheet total of u_n² at offset h, knowing v. Only its third derivative at h = 0 enters. One-dimensional problems, one for each direction. At a flat wall the parallel sheets give the usual wall-normal balance.
*Claim.* Knowing one part's velocity changes a sheet's total only within one travel distance of that part, and only by what the return flow it forces requires.
*Time and memory.* None in the identity; they must come from how Q is carried. Free flight is pure sliding in s for each n.
*Source.* https://en.wikipedia.org/wiki/Radon_transform : "The Radon transform and its dual are intertwining operators for these two differential operators". No use for pressure found in one search.
## F2. The turning couple (invented)
Each part dances with one partner at a time. Neither may crowd the other, so they keep their distance as if joined by a rod, and swing round. That turns forward motion into sideways motion. Once they have slid past each other by their own separation, they let go. The next partner knows nothing of the last.
*Equation.* Paired: dr/dt = w, dw/dt = -(|w|²/r²) r, w.r = 0; age sigma, d sigma/dt = |w|, ends at sigma = r. Every neighbour at every distance runs such a clock; the first to finish was the partner.
*Roles.* Push on you: |w|²/(2r) toward the partner. Weak motion: second order, so friction alone remains. Near a wall only partners that fit.
*Claim.* A partnership lasts exactly one own-length of relative travel, and leaves no trace.
*Time and memory.* The swing runs both ways. The one-way step is drawing a fresh partner. Memory r/|w|, from the state.
*Source.* https://arxiv.org/abs/1107.3251 : "the study of propagation of chaos and mean-field limits for systems of indistinguable particles". Rod and clock aren't in it.
## F3. The ring dance (invented; the mathematics is known)
Chop the fluid into equal cells. Not crowding means that cells only trade places, so they move in closed rings. When two cells of one ring swap their next goals, the ring is cut in two; cells of different rings join them. A long ring offers far more places to be cut.
*Equation.* Split and merge of ring lengths L_i: cut at a rate as L_i², joined as 2 L_i L_j; resting law Poisson-Dirichlet.
*Roles.* Ring length is eddy size; a swap exchanges two neighbours' velocities, keeping momentum, energy, volume. Large to small is long rings being cut; friction eats the shortest. The loss is set by the cutting.
*Claim.* Which two touching cells swap depends only on their being near now, not on how their ring was built.
*Time and memory.* Each swap is reversible; the direction comes from counting, starting away from the resting mix. Memory is a ring's life.
*Source.* https://arxiv.org/abs/math/0305313 : they "prove a conjecture of Vershik stating that the Poisson-Dirichlet law with parameter theta=1" is the only invariant one.
## F4. The least surprising uncrowded history (exists already)
Every part wanders on its own, jostled only as much as friction allows. Throw away all histories that pile the fluid up. Among the rest nature shows the most probable. The push is the price of staying exactly full.
*Principle.* Least relative entropy of path odds against free Brownian wandering, density uniform at all times: P = exp(A(start,end) + int p(t,X_t) dt) R.
*Claim.* Apart from never crowding, parts are as independent as free wanderers.
*Time and memory.* No direction; one appears if only the start is fixed (the seeder's variant). Memory spans the whole interval.
*Source.* https://arxiv.org/abs/1704.02126 : "generalized flows are no more supported by absolutely continuous paths, but by Brownian sample paths."
