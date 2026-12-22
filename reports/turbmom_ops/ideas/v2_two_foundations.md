# Two foundations for version 2, compared

2026-12-22. By the author of [v2_rival.md](v2_rival.md) ("mine"), after reading the other line for the first time: `ideas/v2_foundation.md`, `ideas/v2_nonlinear_part.md`,
`b1d/screen_v2_1.md` ("theirs", branch `claude/b1d-v2-derivation` at 1568303) and the two rulings. Written **before S-RENEW is run**. Nothing was computed for this page.

**Correction to my page first.** My statement N, taken at a point, is their candidate D's nonlinear part: same linear operator, same isotropic return, same loss `3 n·R·n/q²`.
That law is already in this repository as LOOP12, and with its rate tied to dissipation **it failed a blind test under rotation**: in a contraction (HOM12) its rotation effect was three times
too large. It also lost 51% of the shear stress too much in the strongest stabilising curvature. I cited its passes and missed these failures. They are the strongest evidence against N, and they were on record.

## 1. Where the two agree independently

| Point | Mine | Theirs |
|---|---|---|
| S-RDT left out the swirl's shear | E5 | section 3 |
| The state must know the eddies' direction | E3, no-go 2 | N1 (stronger: no finite one-point state is exact) |
| Frequency of eddies along the total shear: `2Ω_n(2Ω_n + S_t)` equals `2ΩA[1 + 2ΩA/(S² + A²)]` | E5 | E4 |
| Eddies along the axis don't feel rotation | E4 | E2 |
| Rolls get nothing from the mean flow without rotation or curvature | E6 | N2 |
| Two points across the layer give the offset of zero stress; roughness has no form | sections 1, 2 | N4, candidate Y |
| Rotation can weaken the loss through the triads | E1 | derived, for pure rotation |
| Low odds of a full pass | under 3% | about 3% |

This is agreement on the exact part and on the form of the closure. Both start from the same equations and the same repository, so it is not independent evidence that the closure is right.

## 2. Where they contradict

| Question | Mine | Theirs | Who is right |
|---|---|---|---|
| Does `<u_r u_θ> = 0` fix the swirl? | no: aligned eddies satisfy it for any swirl | yes, by the root for `A` | their reading failed (L1). Mine holds for aligned eddies only: the sum over all eddies does not vanish at the simulated swirl |
| Pipe and convex wall | one stability number | different cases of one operator | both: the formula is one, and at `S = 0` it gives their roll result. Which eddies carry the stress differs |
| Does rotation enter the loss? | no (A3) | yes, but only sketched with shear | open; section 4 |
| Constants for the layer form | 2, plus a choice | at least 3 | theirs. A local rate from a two-point state needs choices I did not count |
| Is the response to rotation linear? | my bet | 15% after S-V2-1 | theirs is better supported now |

Only mine: the ceiling `-uv/k ≤ 0.281` for equal lives and isotropic return. It applies to the lifetime used in S-RDT and S-V2-1, so both ran a model that is already short of stress in plain shear.

## 3. What S-V2-1's failure means for statement N

- **It does not kill N.** S-V2-1 used equal lives and solved for the swirl shear. N ends lives by direction, and S-RENEW takes the simulated swirl.
- **It removes one support.** I leaned on aligned eddies to expect small `u_θu_z` and zero `u_ru_θ`. With equal lives the sum over all eddies does neither: at N = 1 the ratio is 1.35 with no swirl shear
  and 2.39 at their root. `<u_r u_θ>` is still positive at the simulated swirl for N 0.25 to 4; its size was not printed.
- **So N now rests on one thing:** that `3 n·R·n` ends the inclined eddies early enough for the aligned ones to dominate. If S-RENEW's L2 or L3 fails, that is refuted and N is dead, with no repair.
- **Lowered odds for S-RENEW** (first page in brackets): L1 20% (30), L2 35% (75), L3 25% (55), L4 35% (45), all four 4% (15).

**A fault in S-RENEW to settle before it runs.** I left the script unchanged, as asked. Its averages stop at a fixed age (14 lives for the control, 40 shear times for N), and it has no
test of that. S-V2-1 needed 27 to 137 lives without swirl shear and 12 to 18 at its roots. A cut-off average could pass or fail falsely. I propose doubling both ages and requiring agreement within 2%, as a judged change.

## 4. The one assumption I think is broken

**Superseded the same day:** [v2_coherence.md](v2_coherence.md) finds that the triad closure does not support this section, and withdraws its two-time test. The text is kept as written.

**That an eddy's coherence time is a fixed multiple of `k/ε` under rotation.** I wrote it as A3; both lines and both screens use it. It merges two clocks:

- *coherence*: how long an eddy follows the linear equations before others scramble it;
- *energy loss*: how long its energy takes to leave.

In the triad equations rotation puts the third moments out of phase. That slows the loss. It does not by itself lengthen the coherence. So `coherence time / (k/ε)` should **fall** with rotation.
Their closure ties the two again (B2: the damping is the eddies' own loss rate), so in it both slow together. I think B2 is the wrong choice; the published form they quote keeps the damping unchanged by rotation.

*Why this one.* A shorter coherence relative to `k/ε` weakens the linear rotation effect, the direction HOM12 asks for, and lowers stress per `<u_r²>` × shear × `k/ε`, the direction of the pipe data.
*What it does not explain:* the excess loss in strong stabilising curvature (sign unclear), and the marginal stress in plain shear, where it changes nothing. It is a suspicion, not a finding:
HOM12 can't separate isotropic return, the direction law and this one.

**What would prove me wrong**

| Observation | Meaning |
|---|---|
| S-RENEW passes all four lines | a fixed multiple is good enough; I am wrong |
| S-RENEW's L1 fails from **too little** stress | a shorter coherence makes it worse; I am wrong |
| Simulated decaying rotating turbulence: two-time coherence at the energy-carrying size, times `ε/k`, does not fall as rotation rises | wrong directly. This is the cleanest test: no shear, no wall, not a row |
| The same flow: loss and coherence slow by the same factor | their B2 is right |

L1 failing from **too much** stress would fit my view but not prove it. It would be no licence to add a factor: the two-clock law needs its own derivation, judged before any comparison.

## 5. What I would do next

1. Settle the averaging age, then run S-RENEW once. It is cheap and can kill N.
2. Whatever it says, derive the two clocks for pure rotation and test them on decaying rotating turbulence before any pipe or wall flow. I have not checked whether usable two-time data are free.
3. Don't build a solver for either line yet. Both nonlinear parts are contradicted by a blind test that neither repairs.
