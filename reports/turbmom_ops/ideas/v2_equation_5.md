# Version 2, fifth form of the equation (2026-12-24, screen-grade, not solved)

One equation for 1-D flows between smooth plane walls, nothing fitted to a flow or an experiment. **No velocity profile has been computed from it.** It answers the ruling on [the fourth form](v2_equation_4.md) ([report](../judge/version2_equation_4_derivation.md)).

> **Judge: SOUND WITH LIMITS** as the statement of one closed, unsolved equation between smooth plane walls ([report](../judge/version2_equation_5_derivation.md)). Not derived from the Navier-Stokes equations, not one assumption, and not all exact demands hold. Added after the ruling: the Hermitian reading, one more choice, two more limits. Next: [plan of the first solution](v2_first_channel_plan.md).

**In words:** *swirls act on each other for as long as they keep their size. They lose the memory of each other at the rate at which being carried by their surroundings changes that size.* Size is what viscosity alone reads, one velocity component at a time, without pressure.

## The equation
For each wave k = (kx, kz) along the wall: u_k(y) solenoidal, no slip; R_k(y,y') = <u_k u_k*>. L: exact linear Navier-Stokes operator (carrying and stretching by U, turning of the frame, viscosity, pressure). B: exact nonlinear term with pressure. P: projection on solenoidal fields without flow through the wall. V_k = nu (kx² + kz² − d²/dy²), zero at the walls.

1. **Mean flow, exact:** viscous stress − <uv> = the total stress that driving and shape require.
2. **Fluctuations:** du/dt = L u + ∫ A_s^T B(A_s u, A_s u) dxi_s,  A_s = exp(−s P(h + V)P / 2).
 Noise: Stratonovich, real, one for each triad and s, the same for its three members, independent between infinitely many copies; covariance fixed by one condition: where h + V is a pure number on each swirl, the averages are the classical closure with memory exactly 1/(sum of the three).
3. **Averages of 2:** one closed equation for R, quadratic in R apart from h.
4. **Fading rate:** h_k(y,y') is one Hermitian kernel per wave (complex when there is mean shear), the same for every component; ^T is the conjugate transpose:
 h_k = sum over stirring waves p of ∫ds < D_s^T D_s >,  D_s = e^(−s(h+V)_q/2) C[A_s a] e^(−s(h+V)_k/2),  q = k + p,
 **C[a] = ln Λ (a·grad) − (a·grad) ln Λ**,  Λ_k = (kx² + kz² − d²/dy²)^(1/2), zero at the walls.
 a_p has the statistics R_p and is independent of the swirl. In 4 the swirl is treated as a passively carried scalar with the fluid's own viscosity.

R = 0 (laminar) always solves it: the starting disturbance has to be stated. h stands inside its own definition: which solution to take, if there are several, is open.

## Why no pressure in "size"
The fourth form read size with the Stokes operator, pressure included. Next to walls, turning about the wall-normal axis, an exact symmetry, then changes "size". The obvious repair, turning the velocity components as well, collides with the streaks: to first order in the gradient of a it needs c (grad a)^T u − (1 − c)(grad a) u; the first part lets streaks tear streaks, the second lets them tear the cross-flow motion, and no c removes both. Without pressure in the size, neither part is needed. **This drops the exact term P(u·grad)a from the fading, on purpose:** it is a choice.

## Demands, written before the run (`validation/turbmom_v2_component_size`), between walls
| Demand | Result |
|---|---|
| Streaks tear nothing, neither streaks nor cross-flow motion (exact) | holds, exactly 0 |
| Uniform carrying along the wall gives no fading (exact) | holds |
| Turning about the wall-normal axis gives no fading (exact) | holds, falls as (size ratio)² |
| The size change settles, 80 to 160 modes within 2% | holds, 0.00% for four swirls |
| Small stirrers don't make it blow up (below l^(4/3)) | holds, l^0.85 |
| Finite without walls | holds |

**Kolmogorov constant as output: 2.029.** Measured about 1.5 to 1.7, known beforehand; not blind, not adjusted, 20 to 35% too high. All values seen so far, in every form and time rule: 1.34, 1.77, 1.99, 2.03, 2.07, 2.75, 2.89, 3.66, 5.08.

Conservation, positivity and closed averages: judged sound with conditions for this construction with any positive fading operator; P(h + V)P is one. Judged sound for this form, same conditions.

## Choices, none a number from data
Random-coupling motion for the true one; white noise; rates of three swirls add; fading = change of size; size = length, read by viscosity alone; its logarithm; in step 4 the swirl and the result fade as scalars, the stirrer as a fluid motion; P(u·grad)a left out of the fading; transposed receiver; shear and turning of the frame stay out of the memory.

## Exact demands it violates or that are open
Spin alone doesn't slow the exchange in a round state; shear in the memory doesn't weaken it; the source of wall-normal vorticity goes as y, not y² (judge: too strong as an admission test, size of the error open); helicity, and enstrophy of plane motion between walls: not guaranteed. Very long streaks count as tearing for swirls that vary along the flow, the same shear in the mean flow doesn't. For weak turbulence the viscous memory acts half on each side, the exact one on one side; they differ between walls, size not computed.

## Open, in the order it can kill
1. Does a turbulent steady state exist in a plane channel, and with what slope? Nothing known.
2. Memory length at walls (earlier wall forms: 3 to 6 times too short); h with its own memory settles to one answer from three starts in the judge's small test, 8 to 14 waves; open for a real state.
3. Pipe, annulus, curved channel (39 rows): -Laplacian on Cartesian components exists there and commutes with their symmetries, by argument; not written out. Open channel, free shear, sink flow (17 rows): not written out.
4. The spin demand in rotating channels (12 rows).
5. Rough walls and supersonic heat flux (20 rows): not contained.
6. Cost.
