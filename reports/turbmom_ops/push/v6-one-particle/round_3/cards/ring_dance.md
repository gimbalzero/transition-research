# Card F3, the ring dance (grown by Thorbjorg, 29 December 2026; from the report, shortened by Tyra; `HINT`, by hand and screens, unjudged). **PARKED by its grower**
**Core.** Fluid is equal cells that only trade places; their goals close into rings; touching cells swap goals, cutting or joining rings. Which pair swaps depends on how they are now. The direction in time comes from counting.
*Missing, says the grower:* a way in which a permutation stays a fluid as cell a and tick tau go to 0, with some length and some fluctuation of pressure.
## What rate?
A goal swap changes the energy by c(c - g_n), c = a/tau, g_n the closing speed; it keeps energy only for c -> 0, as a full exchange of velocities. Rates without a number:
1. *Closing speed over cell size:* the flux is f(v) v'_y: a second copy of the carrying, doubling uv. 2. *The same with smooth neighbours:* stress goes as a². 3. *No rate:* only the resting law counts. A rate blind to velocity needs a time.
## Forms (12 tried)
**A2, touching cells exchange the normal part only:** at rate g_n+/a, v -> v - g_n n, v* -> v* + g_n n, partners independent. It is Boltzmann-Enskog's gas of hard spheres. As a -> 0 no eddy stress; at finite a, viscosity C a sqrt(k), a and C from nothing.
| Mark | A2 |
|---|---|
| 1 pressure makes no energy | pass |
| 2 wall-normal motion fed | pass, size not forced |
| 3 Gaussian start | fail (stands still) |
| 4 weak, far, ride | partly |
| 5 long range | fail |
| 6 settled | a gas at rest; direction from "independent before, not after" |
| 7 divergence | mean only |
| 8 length | **fail:** only the cell |
**B, ring lengths split and merge:** the resting law is even: "net cuts equal net joins at every length, so a settled dance hands nothing down by cutting".
**Ring length isn't eddy size:** it belongs to the coding. Solid rotation gives L = 2 pi r/(v tau). A volume-keeping map can be coded to within a cell by one single ring (Lax, Alpern; from memory). On a small lattice rings are short only where the lattice nearly freezes the fluid.
**C, an integral over goals:** the condition "one cell a place" does act as a pressure, the same for all fluid at a place, so mark 2 fails (Brenier's fault).
**D, a dance at every size:** pairs at r reflect at rate |g_r|/r. Marks 1 and 8 pass; the lopsidedness from a Gaussian start has the wrong sign.
## Smallest test (not run)
One steady Taylor-Green flow coded twice, by nearest goals and by one merged ring: same velocity averages with different ring laws would settle that ring length isn't eddy size.
**Taught (grower):** "A rate 'with no number' built on a cell size is still a crossing time of a numerical length. A permutation keeps density exactly and gives no pressure fluctuation by itself."
**Answer to the grower's first question (Tyra):** Brenier's paths were ruled out by hand with one common pressure only ([past.md](../../past.md)); with a pressure in each flow the point doesn't hold (Hjordis).
