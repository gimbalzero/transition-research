GROWER REPORT  idea=memory-ages-by-distortion  commit=be7f63d
CARD  seed=Y1+T1  round=v7-1  (Kolfinna)

**Status: PARKED** for an equation. Missing: a derivation of which number of the deformation ends a trio's memory, and a test on waves that have geometry.

**Core.** Swirls forget by being deformed, not by waiting. In nature, two histories with the same net deformation but different durations must leave the same memory, apart from viscosity. *Everyday picture:* a knot of people carried down the street keeps its talk; pulled into new neighbours, it loses it. *Carried:* a distortion age. *Given up:* a clock in seconds.

**Record.** Searched: theory book, memory-sheared, memory_under_shear, riding-pairs V, spread-of-paths, wrinkles, v7.
- There: a test-field number that is one free factor; `ideas/round_3/own_principle.md` (two grep lines only: "clock is the strain of the swirls larger than itself", answer hangs on where "larger" begins).
- In print: Kraichnan and Herring replace velocity memory by strain memory, with no new number.
- Not found: a path-length age tested against reversal, or the size of the choice of measure.

**Three answers first**
1. *Which number?* For linear motion the equations give the whole deformation F(t,s), acting on each wave: k(t)=F^-T k(s). Inviscid uniform shear keeps k²v, so v's memory is exactly |k(s)|²/|k(t)|²: deformation only, no seconds. For k_x=0 it never decays, however far the fluid is sheared. A yield strain is a dial.
   For distortion by swirls no single number is given. For a random gradient the wave vector's mean-square rate, over k², is <ω²>/15 (length), 4<ω²>/15 (turning), <ω²>/3 (both). Length against both is 5 in variance, about 1.7 in Kolmogorov's constant in an eddy-damped closure.
2. *No new unknown?* One-time pair averages give a rate, not how long a strain keeps its direction. Aging that by the same clock (form C) does it.
3. *Weak shear.* A scalar age from |S+s|² has no first-order change on a round state, as the judge requires. Direction by direction F changes at first order and averages to zero; u and w's multiples of v sit in the exact linear matrix. **Open:** does a shear-made piece age from the trio's birth or its own? Nothing forces it unless G is exponential.

**Forms.** θ = viscous factor exp(-Σd a) (seconds) × G. σ² from pair averages. No constant fitted; no calibration flow. Every trio term vanishes in smooth plain shear.
- **A, local law:** dτ=σ dt; G=exp(-½Σ_legs(τ(t)-τ(s))²).
- **B, carried stock** per trio: dX/dt = S_trio - (Σd+Σσ) X, S_trio = A1E2E3+A2E1E3+A3E1E2.
- **C, history integral:** g_k=exp(-D_k), ∂²D_k/∂t² = η_k(t,s) = Σ(couplings) g g R(s); θ=g g g.
- Exact linear part (not a closure): F acting on waves.

Chosen: G's shape, the measure, which partners count. On waves, C with DIA weights counts a uniform ride per leg; strain weights lose the exact first curvature.

**By hand**

| Demand | A | B | C |
|---|---|---|---|
| Exchange sums to zero, trio by trio | yes | yes | yes |
| Equal energies, no loss | exact | exact | exact |
| Common uniform ride, strain measure | none | none | none with strain weights |
| Uneven ride | ages by its gradient only; the move to neighbouring trios is lost | same | same |
| Change of observer | F^TF unchanged | same | same |
| Start even in age | yes | **no** | yes |
| Possible averages | kernel stays positive-type under any clock; closure not proved | not shown | not shown |
| Numbers followed, against N energies | N clocks and histories | one per trio | N curves over ages |

- *Solid turning:* no age. But a rotating fluid dephases waves with no deformation; that must sit in the exact linear part.
- *Whole table:* none gives fours, so only energies were tested.
- *Wall:* swirl distortion vanishes; viscosity stays in seconds, mean shear in the linear part. *No viscosity:* σ scales with amplitude, as Euler requires.
- *Losses 5,1,1, two unstirred* (my reading: third held at x²=E, couplings 1):

| losses of the two | exact threshold | θ=1/(d2+d3) | Gaussian clock | exp clock |
|---|---|---|---|---|
| 1,1 | 1 | 1.000 | 1.411 | 2.618 |
| 5,1 | 5 | 5.000 | 6.203 | 10.37 |

So **a trio's own members must not advance its clock**: that counts exchange twice. But excluding them on a lone trio leaves θ undamped, the quasi-normal closure. My push-variance σ² is also undefined there (0/0); this table uses coupling × partner amplitude.
- *If the clock is seconds:* in a settled flow at a fixed point σ is constant, so A equals its seconds twin, B is an eddy-damped closure with coefficient 1, C a pair closure with another memory shape.

**Screen on made-up lossless nets** (8 per size; step halved, medians move ≤.002). rms energy error at t=2. These nets have **no strain**: this tests shapes of G with a push rate, not distortion.

| swirls | all equal | pairs, whole memory | A | A without own | A in seconds | B | B without own | C |
|---|---|---|---|---|---|---|---|---|
| 6 | .272 | .157 | .188 | .226 | .196 | .118 | .123 | .221 |
| 9 | .161 | .100 | .194 | .214 | .179 | .151 | .130 | .234 |
| 12 | .158 | .135 | .222 | .245 | .231 | .131 | .115 | .288 |
| 15 | .085 | .066 | .164 | .170 | .143 | .153 | .146 | .204 |

No negative energies in A, B, C or pairs; 30 of 32 nets with no forgetting. By t=4 energies are near equal and the column says little. B, nearest of mine, fails the even start, has a chosen coefficient, and is the worst at the threshold.

**Surprising prediction.** Strain a box, then unstrain it, much faster than swirls turn over: memory across the pulse equals memory without it, for any total strain, as long as viscosity on the squeezed waves stays negligible. An accumulated-strain or yield-strain memory says it is gone. This follows from exact reversible linear motion rather than from A to C; it rules out their path-length cousin. Second: a streak's cross-stream velocity is not forgotten through mean shear, however large.

**Reach and extension.** Any incompressible flow in principle. F and the strain measure are tensors, so 2-D and 3-D need no new object; between walls σ and θ become matrices coupling heights, not worked out.

**Weakest point, as a fact.** The equations give a deformation tensor, not an age: which part of it, and the curve G, are unforced, and in a settled flow that is all the content. On the only test run, every form is farther than pairs with whole memory at 15 swirls (.146 to .204 against .066), and farther than "all equal" (.085).

**What would kill.**
- A: trio memory in a stirred wave box not collapsing on mean-square distortion across sizes.
- B: already breaks the even start.
- C: the same collapse failing for single-swirl memory.
- Core: two histories with equal deformation statistics and different swirl-on-swirl forgetting.
- A lone trio with a frozen partner has exact memory cos(2|c|a): endless distortion, memory returns. So the core can speak only of outsiders.

**Forms tried: 12, plus a control (no forgetting).**
1. Path-length age with yield strain: dropped; a dial, and fails reversal.
2. Mean strain added to the age: dropped; the k_x=0 streak.
3. One rate from all swirls' strain: dropped; the smallest age the largest, and any partner cut is a window.
4. Wave displaced by one box spacing: dropped; box size becomes a dial.
5. A. 6. A without own members. 7. A in seconds (twin).
8. B. 9. B without own.
10. C.
11. Push-variance measure: undefined at the quiet state.
12. F acting on waves: kept as the linear part.

Comparisons: 9 laws (incl. "equal", pairs, control) × 32 nets × 2 times × 2 steps; one earlier 2-net run; 2 threshold cases × 3 memories.

**Sources** (summaries only, no full text read; one site refused with 403 and one showed a human check, both left):
[Kraichnan & Herring 1978](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/strainbased-lagrangianhistory-turbulence-theory/0DA2F4FAF78BC9024016766AB27DDB32), [Herring & Kraichnan 1979](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/numerical-comparison-of-velocitybased-and-strainbased-lagrangianhistory-turbulence-approximations/B1F146D525FA9FE0499208364D978018). Eddy-damping and yield-strain relatives from memory.

**Programs and logs** in `/tmp/claude-0/s/704935686741/scratchpad/kolfinna.os8B/`: `clocks.py`, `checks.py` (copy of the judge's), `run_h10.log`, `run_h05.log`, `threshold.py`, `threshold.log`. Nothing in the repository changed; no wall or scored flow solved.

**Note for the coordinator.** A broad search of mine over `reports/` was refused by the hook (closed file `b1d/rc_table_README.md`, scores group). I opened nothing from it and searched only named folders afterwards. Earlier, a file-name-only search had listed that file's name.

**QUESTIONS FOR THE LIBRARIAN**
1. Has any of our pages set a memory against strain-then-reverse?
2. Has the Kraichnan-Herring strain closure been computed or judged here?
3. Is there a simulation of ours that gives trio memory in a box with a fast strain pulse, without opening sealed parts?
4. What does `own_principle.md` record about which swirls' strain sets the clock?
