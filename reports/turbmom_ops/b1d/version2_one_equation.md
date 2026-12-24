# Version 2 without a fitted number: what one equation must satisfy

**Status:** Clara, 2026-12-24. Paper, from committed pages; two stress profiles were read from committed plate files, nothing solved. [Judged](../judge/version2_one_equation_derivation.md) (Tobias): **UNSOUND AS WRITTEN, the cores of 4a and 4b upheld with limits.** The answer and sections 1, 4 and 5 are corrected to the ruling; the first text is in b22533b0. Not judged: sections 2 and 3, and this corrected text. Grades: **X** exact, **M** measured, **A** assumed. Quotes are the judge's.

## Answer
1. **Rotation must stand in the equation.** "A closed law in which rotation appears in no equation, coefficient or boundary condition keeps its non-rotating solution at every rotation rate. If that solution is unique, the law can't give the measured difference in channel or pipe." A law of the stress profile, distance and viscosity alone is of that kind, however good its wall layer.
2. **So the one assumption is tried on rotation, on paper, before y⁺ 5 to 20 is worked out** (accepted by the coordinator). A flow without rotation can't show whether it survives.
3. Of the four demands, two pairs can't both hold as first worded: pipe against channel near Re_τ 181 (4a), and "length recovered" with "shear unchanged" (4b). Whether the demands are otherwise compatible is open.

## 1. Exact facts, and what follows from them
Constant density and steady rotation throughout.

| Flow | Exact | What follows, and what doesn't |
|---|---|---|
| all | same form in every steadily moving frame; energies never negative; pressure redistributes among the components and transports; the mean force is in no fluctuation equation | Velocity itself and the force can't be inputs of a closure for the fluctuations. *The total stress can:* it is νS − uv, made of legitimate state variables |
| all, turning frame | rotation enters as the Coriolis force: no work, no place in the energy equation, but in those of the single stresses. Turbulence uniform along the rotation axis doesn't feel it | Seeing the strain rate alone gives no response. Ω may enter through a coefficient or through stress equations |
| smooth, impermeable wall, plain shear | S⁺ + (−uv⁺) = τ⁺; −uv vanishes at least as y³; production at most τ²/4ν; the laminar flow stays a solution | A law must have a regular limit as the wall stress goes to zero. *Wall units as such aren't forbidden* |
| free shear | no wall and no wall stress; far outside the turbulence dies out | It can't need a wall distance or a friction velocity |
| jet, wake (no pressure gradient, thin layer; with a coflow the excess flux) | momentum flux, or deficit, is constant along the stream. On a symmetry axis shear and stress vanish, turbulence need not | Turbulence needn't be zero where the shear is zero |
| rotating channel, pipe | the total stress stays linear. *In the channel its zero moves:* wall Re_τ 544/544 without rotation, 535/304 at Ro 0.45 (M). Fully developed pipe: no net torque, so the turbulent swirl stress balances viscosity alone | see 4a |
| curved | r²τ_rθ changes only through the pressure gradient; large radius gives the plane flow | **Locally** curvature and rotation are one effect: production and Coriolis terms contain only ω = Ω + U/r and S = r d(U/r)/dr. *Wall curvature and the 1/r terms in transport and pressure are separate* |
| contraction with rotation, homogeneous, stress axisymmetric about the axis | zero effect in a model whose only state is the stress **and** whose coefficients ignore rotation ([map](what_a_rule_needs.md), condition 8) | That an effect exists is M. A stress-only state with coefficients that see rotation isn't excluded |

**Not exact, though often used as such:** the log law, independence of Reynolds number, self-similar spreading, equal lives, local balance. They may come out; they may not go in unnamed. Under the goal a flow may have no closure term of its own; Coriolis and 1/r terms belong to the equations.

## 2. The two failed routes
| | What happened | What broke | What it forbids |
|---|---|---|---|
| **LRA-T** | log-law constant 1.47 on the coarse grid, 1.43 on the fine; formal verdict **UNCONVERGED**, not a valid value; 1.43 to 1.93 in all valid states, about 0.4 measured. Later variants never reached a value; the last derivation was unsound, line benched | *leading suspect, not proved:* an exponential memory, about 5 times too short. *Second:* large, stress-free motions fed the stress-carrying ones, and the edge of the computed range moved the result by 31% | a memory that starts at its final rate; a result that depends on where the range of sizes is cut; calling it number-free: it carried a chosen 0.256, a cut-off and a window |
| **linearised, white stirring** | 0 of 10 planes; vertical motions 3 to 4 times too small in scale, no long streaks near the wall. Its own grid check also failed | stirring that is equal at all sizes; the damping, taken from the *measured* mean, wasn't tested apart | choosing the stirring freely: that moves the unknown. *Exact:* a linear equation has no level of its own, so nonlinearity must set the stress |

Neither forbids two-point statistics or the linear operator. Common lesson: **the unknown moved into one function (memory; colour of the stirring) that was then assumed.** The new assumption must say what fixes that function.
*One lead the decision page doesn't name:* a two-point closure without a wall gave the shear stress of uniform shear within 2 to 4% with nothing tuned to that flow (`first_principles/NOTES.md`, screen-grade, data seen, one normal stress 76% off). Its one constant was fixed through the number 1.72 that the LRA theory derives for the energy spectrum, not through a measured one; that chain must be checked under point 1. Its linear part would carry rotation and shear exactly; walls are the open part (its damping has no derivation there).

## 3. Rules that contradict the decision (listed, not edited)
*Since settled by the owner (main, 4923cec): `AGENTS.md`, `goal.md` and R4 now say "no fitted or tuned number"; the 13 rough and 7 supersonic rows stay and count as not passed until their input is derived. Still open: SPEC section 9, `lines.md`, the skill and the two agents. The table is the state before.*

| Place | Says | Conflict |
|---|---|---|
| `AGENTS.md`, turbmom paragraph; research rules 1 and 3 | "one small set of constants, fitted once"; "calibrated constants"; "Fit once" | none may be fitted in version 2 |
| `requirements.md` R4 | fitted once is allowed; a published theory's number may be used as "chosen" | first part. Second part: the decision keeps the rulings behind it, yet its table forbids "chosen". Needs one sentence |
| `goal.md`: the claim, conditions 1 to 3, tiers 0a to 2 | a frozen fitted set is the goal | changes only with the owner; its zero-constant rulings are the ones to bring back |
| `b1d/SPEC.md` section 9 | calibration list, both exceptions (B_s = 8.5; rotating shear), "Constants", gated calibration fit, "keeps a number of an earlier version", sentence for a full pass | void for version 2. The list is still needed for *what has been seen* |
| `b1d/SPEC.md`, rough and supersonic rows | rough rows need k_s, defined by the measured 8.5; the supersonic rows' models use a turbulent Prandtl number of 0.90 | **13 rough rows have no number-free input yet; 7 supersonic rows need a derived heat flux** |
| `lines.md`, `constants.md`, skill `turbmom-idea-round`, agents `turbmom-grower`, `turbmom-examiner` | set constants on calibration flows | growers would be told to fit |

No conflict: judging, freezing, the row guard, the final check, version 1. *Proposal:* one sentence in R4, "from version 2 on: fitted 0, measured 0, chosen 0, assumptions listed in words", and the others point to it.

## 4. The four demands
*Shorten the length in channels at Re_τ 109 to 150 and the pipe at 181; fade by about 300; leave plates alone; stay finite at zero wall stress. For a law S = F[stress profile, ν, distance].*

**a. One answer for two flows.**
- *Rotation:* the sentence in the answer above. X: the stress stays linear and the non-rotating solution stays a solution. A: that it is unique; a law with several solutions isn't refuted, but doesn't say which occurs. M: that the flows differ, far beyond error (pipe: U_b⁺ 20.7 at N = 1 and Re_τ 412, against 16.7 without rotation). It also covers laws with carried quantities, if Ω is nowhere in them. Not covered: Ω in a coefficient, stress equations with Coriolis terms.
- *Pipe and channel:* "Near Re_τ 181, a law with one solution that uses only nearest-wall distance, viscosity, half-width and the shear-stress profile gives pipe and channel the same shear. Simulations differ by 0.053 in ln over y⁺ 10 to 40, so it misses one by at least about 0.026 on source means, 0.018 for the closest pair." The scatter between codes is 0.017. Not covered: the pressure gradient beside the slope, wall curvature, a distance averaged over directions, cylindrical transport. Which part of the geometry acts isn't shown, and no failed row follows.

**b. Length and shear.** "Where the stress is below the reference, length and shear can't both keep their high-Re values. At Re_τ 300 with unchanged shear the length is 0.04 (y⁺ 20) and 0.08 (y⁺ 40) shorter." X is only the identity l²S² = τ − S. A recovered length is consistent with a shear lower by 0.05 and 0.07; that the shear isn't lower is M. At 361 the pipe's shear is still 0.034 up, twice the scatter (one simulation), so **"faded by 300" isn't shown for the shear either.** The demand has to name its quantity.

**c. Zero wall stress.** "Shear that depends on y⁺ alone down to the wall, for every profile, violates the wall conditions at zero wall stress." What is seen above Re_τ 300 covers y⁺ 10 to 40 only, and no-slip doesn't forbid it there.

**d. Plates.** "A law whose length is monotone in the stress at every height shortens it on plates 252 and 359 by no more than in channels at 257 and 374." An upper bound, not a sign of a fit, and tight: against channels at 260 and 377 the order already fails. Laws that read the slope escape it.

**No other contradiction was found. That none exists isn't shown:** with monotonicity, continuity or wall behaviour added, more may be provable.

## 5. Entry test for the one assumption, on paper
1. Written in words, for the fluctuations, with S, Ω, ν and the boundaries; no fitted, tuned or measured number.
2. It says what sets the *level* of the stress, and what fixes the memory or the stirring.
3. **Rotation first:** Ω stands in an equation, coefficient or boundary condition; the rotating channel and pipe then have another solution than the resting ones, or it says which of several occurs.
4. It is tried on each *exact* column of section 1. The local part of curvature comes out of the rotation term; wall curvature and 1/r transport come from the geometry.
5. Near Re_τ 181 it can tell a pipe from a channel, and says through what.
6. It has a regular limit at zero wall stress that keeps the wall conditions.
7. Only then y⁺ 5 to 20.

A candidate is turned away only for breaking an exact fact or for lacking an answer to 1, 2, 3 or 6, never for its choice of variables.

**Not checked:** sections 2 and 3 by a judge; whether any published closure passes (prior art not asked); the origin of the two-point closure's constant; the sources' statistical errors.
