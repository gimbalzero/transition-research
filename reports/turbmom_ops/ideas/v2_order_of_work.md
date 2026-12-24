# Version 2: what goes in, one at a time (owner, 2026-12-24)

Each step stands on paper and is judged before the next one leans on it. No new number at any step. Channel run on hold.

| Step | What | Rows that hang on it | State |
|---|---|---|---|
| 1 | Rotation and the main flow inside the exchange | rotation: 17 | **open.** Without walls and in round states a repair holds ([page](v2_spin_in_memory.md)); the rule [between walls](v2_linear_motion_between_walls.md) was judged unsound |
| 2 | Memory with the right constant in that structure | all | Ko 1.82 ([partner](v2_pressure_partner.md)), a miss, and unsound with mean flow; Kaneda's 1.72 has no structure for walls and shear yet; Okamura's theory to be read |
| 3 | Rough walls: exact geometry or its averaged drag, no fitted roughness number | 13 | not started |
| 4 | Supersonic heating: density and viscosity change with height, heat carried by the same exchange | 7 | not started |
| 5 | Other shapes: pipe, annulus, curved, open channel, free shear, sink flow | the rest | by argument only |

## Demands for step 1, learned from the ruling (fixed before the next attempt)
1. Weak shear and weak turning: first-order change of the exchange equal to the classical closure's, for general states, not only round ones.
2. The noise is written out, not only its average.
3. Uniform carrying of everything in the memory, partners included, changes nothing.
4. Energy, averages never negative, closure in R alone.

**What broke (rule 6):** squeezing two times into one. Each attempt replaced the exact motion between two times by one operator at one time, and the state R stood in the wrong place between its two halves.
**Lead, not tested:** keep both times. A random-coupling motion in time carries the exact linear motion and any state by itself, stays non-negative and conserves energy (Kraichnan's model). Its known fault is that
carrying by large swirls makes it forget; the pressure memory would have to replace exactly that part.
