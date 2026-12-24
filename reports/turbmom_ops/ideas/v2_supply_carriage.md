# Made further out and carried in (screen-grade, asked by the owner, 2026-12-24)

Script and log `validation/turbmom_v2_supply_carriage.*`; equation, assumptions and line are in its header, written before the run. **Exploration, never evidence.** Its author closes the form only (rule 6).

    0 = M − 12 V/y² − (2/3) ε V/(1.55 τ) + d/dy[(1 + ν_t) dV/dy],   V = <vv>,   M = (2/3) production × b/b_log

**On paper: passes.** V ~ y⁴ and the exact wall balance; what is made at s arrives at y < s as (s/7)(y/s)⁴; V tends to 1.55 τ in a log layer; V ≥ 0; no production, no V; M never above production. The equation says nothing on u and w,
so the wall limit that stopped form A of [the pressure transfer](v2_pressure_transfer.md) isn't tested. The 12 is exact at the wall only; using it at every y is an assumption. 1.55 is a published value.

**Against simulations** (line 15% at y⁺ 5 to 30, Re_τ 182 to 2004): **fails.**

| Over simulation, 182 / 2004 | y⁺ 5 | 10 | 20 | 30 | 50 | largest miss, 5 to 30 | speed effect at 10 (simulation −0.50) |
|---|---|---|---|---|---|---|---|
| the equation | 2.5 / 1.5 | 2.8 / 1.6 | 1.8 / 1.1 | 1.3 / 0.8 | 1.0 / 0.7 | 182% | +0.04 |
| the same, M read from the simulation | 0.69 / 0.70 | 0.75 / 0.78 | 0.84 / 0.90 | 0.86 / 0.91 | 0.84 / 0.88 | 31% | −0.54 |

- **What breaks is the supply M:** 3 to 6 times too large at y⁺ 10. The carriage is 10 to 30% low and equally so at every Re_τ.
- **The second line is no evidence for the speed effect:** its M is taken from the budget of V itself, so the effect may be fed in (the trap found in [the blocking page](v2_wall_blocking.md)).
- This is the third form in a row that hands out too much energy near y⁺ 10. All three let pressure share the energy of the point, whatever its shape.

**An exact fact none of them uses:** what u gives up is −Π_uu = 2<u ∂p/∂x> = −2<p ∂u/∂x>. **A streak that doesn't vary along the stream gives nothing, however strong it is.** So the supply must depend on how fast streaks vary along x, not only on their energy.
What sets that length without a fitted number is open. Count: 2 forms on 4 channels, 8.
