# Version 2 without a fitted number: what one equation must satisfy

**Status:** Clara, 2026-12-24, on the [decision of the same day](https://github.com/gimbalzero/transition-research/blob/6b6ad6d/reports/turbmom_ops/b1d/version2_direction.md). Paper, from committed pages; two stress profiles were read from committed plate files, nothing solved. Not judged. Grades: **X** exact, **M** measured.

## Answer
1. **A law that reads only the stress profile can't be version 2, however good its wall layer.** Rotating and non-rotating channels, and rotating and non-rotating pipes, have the same stress profile (section 4a). This is worth more than the four demands.
2. **So I disagree with one point of the order of work.** Computing the wall layer without rotation first is right. Choosing the *assumption* there isn't: that flow can't show whether it survives rotation. The one assumption should be written for the fluctuations with S, Ω, ν and the boundaries in it, and pass section 1 on paper, before y⁺ 5 to 20 is worked out.
3. Among the four demands, one pair clashes for every profile law (channel against pipe), one demand contradicts itself as worded (fading), and the others don't clash.

## 1. Exact demands
| Flow | Exact | So the equation may not |
|---|---|---|
| all | same form in every steadily moving frame; energies never negative; pressure only redistributes among the components at constant density (it can also transport); the mean force appears in no fluctuation equation | use velocity itself, or the force, or the total stress *as such* |
| all, turning frame | rotation enters only as the Coriolis force: no work, no place in the energy equation, but in the equations of the single stresses. Turbulence uniform along the rotation axis doesn't feel it | see the strain rate alone, or add rotation as a term of its own |
| wall | S⁺ + (−uv⁺) = τ⁺; −uv vanishes at least as y³; production at most τ²/4ν; the laminar flow stays a solution | take the wall stress as its unit: it fails where that stress is zero (4c) |
| free shear | no wall and no wall stress exists; far outside the turbulence dies out | need a wall distance or friction velocity |
| jet, wake | momentum flux, or momentum deficit, is constant along the stream. On a symmetry axis shear and stress vanish, turbulence need not | set the turbulence to zero where the shear is zero |
| rotating channel, pipe | the total stress stays linear. Fully developed pipe: no net torque, so the turbulent swirl stress balances viscosity alone | get its response to rotation through the stress profile |
| curved | r²τ_rθ changes only through the pressure gradient; U = Ωr is rest seen from a turning frame, so curvature and rotation are **one** effect; large radius gives the plane flow | have separate curvature and rotation terms |
| contraction with rotation | zero effect in any model whose only state is the stress and whose coefficients ignore rotation ([map](what_a_rule_needs.md), condition 8). That an effect exists is M | carry the stress alone |

**Not exact, though often used as such:** the log law, independence of Reynolds number, self-similar spreading, equal lives, local balance. They may come out; they may not go in unnamed. "Its own term" should mean its own *closure* term: Coriolis and 1/r terms belong to the equations.

## 2. The two failed routes
| | What happened | What broke | What it forbids |
|---|---|---|---|
| **LRA-T** | log-law constant 1.47 on the coarse grid, 1.43 on the fine; formal verdict **UNCONVERGED**, not a valid value; 1.43 to 1.93 in all valid states, about 0.4 measured. Later variants never reached a value; the last derivation was unsound, line benched | *leading suspect, not proved:* an exponential memory, about 5 times too short. *Second:* large, stress-free motions fed the stress-carrying ones, and the edge of the computed range moved the result by 31% | a memory that starts at its final rate; a result that depends on where the range of sizes is cut; calling it number-free: it carried a chosen 0.256, a cut-off and a window |
| **linearised, white stirring** | 0 of 10 planes; vertical motions 3 to 4 times too small in scale, no long streaks near the wall. Its own grid check also failed | stirring that is equal at all sizes; the damping, taken from the *measured* mean, wasn't tested apart | choosing the stirring freely: that moves the unknown. *Exact:* a linear equation has no level of its own, so nonlinearity must set the stress |

Neither forbids two-point statistics or the linear operator. Common lesson: **the unknown moved into one function (memory; colour of the stirring) that was then assumed.** The new assumption must say what fixes that function.
*One lead the decision page doesn't name:* a two-point closure without a wall gave the shear stress of uniform shear within 2 to 4% with nothing tuned to that flow (`first_principles/NOTES.md`, screen-grade, data seen, one normal stress 76% off). Its one constant was fixed through the number 1.72 that the LRA theory derives for the energy spectrum, not through a measured one; that chain must be checked under point 1. Its linear part would carry rotation and shear exactly; walls are the open part (its damping has no derivation there).

## 3. Rules that contradict the decision (listed, not edited)
| Place | Says | Conflict |
|---|---|---|
| `AGENTS.md`, turbmom paragraph; research rules 1 and 3 | "one small set of constants, fitted once"; "calibrated constants"; "Fit once" | none may be fitted in version 2 |
| `requirements.md` R4 | fitted once is allowed; a published theory's number may be used as "chosen" | first part. Second part: the decision keeps the rulings behind it, yet its table forbids "chosen". Needs one sentence |
| `goal.md`: the claim, conditions 1 to 3, tiers 0a to 2 | a frozen fitted set is the goal | changes only with the owner; its zero-constant rulings are the ones to bring back |
| `b1d/SPEC.md` section 9 | calibration list, both exceptions (B_s = 8.5; rotating shear), "Constants", gated calibration fit, "keeps a number of an earlier version", sentence for a full pass | void for version 2. The list is still needed for *what has been seen* |
| `b1d/SPEC.md`, rough and supersonic rows | rough rows need k_s, defined by the measured 8.5; the supersonic rows' models use a turbulent Prandtl number of 0.90 | **13 rough rows have no number-free input yet; 7 supersonic rows need a derived heat flux** |
| `lines.md`, `constants.md`, skill `turbmom-idea-round`, agents `turbmom-grower`, `turbmom-examiner` | set constants on calibration flows | growers would be told to fit |

No conflict: judging, freezing, the row guard, the final check, version 1. *Proposal:* one sentence in R4, "from version 2 on: fitted 0, measured 0, chosen 0, assumptions listed in words", and the others point to it.

## 4. The four demands, for any law S = F[stress profile, ν, distance]
*Such a law gives one answer for one input. Two demands clash for the whole class only if two flows have the same input.*

**a. Same input, different flow (X, given M that the flows differ).**
- *Rotation:* total stress linear in both channels, walls at rest. The solution without rotation satisfies every condition of the law at every rotation rate; likewise the axial flow in the pipe. No response, or no unique answer.
- *Pipe and channel at Re_τ 181:* same profile; the shear rises by 0.110 and 0.057 (in ln, y⁺ 10 to 40; codes differ by 0.017). One of the two is missed by at least 0.027. Known (map, condition 14). The equation must see the converging wall.

**b. "Fades by about 300" contradicts itself (X).** From l²S² = τ − S: if the shear no longer changes, the length must still be shorter, by ½ ln[(τ − S)/(1 − S)]. At Re_τ 300 that is 0.04 at y⁺ 20 and 0.08 at 40. In the simulations the shear's rise is about 0.03 at 361 and the length still 0.08 short. **Demand it of the shear, not of the length.**

**c. Zero wall stress (X).** A near-wall shear that depends on y⁺ alone whatever the profile gives S/τ → 0 at fixed y as the wall stress goes to zero, where no-slip asks for S/τ → 1 at the wall. So the insensitivity seen above Re_τ 300 can't be a law for all profiles. No clash if the scales come from ν and the stress around y, not at the wall.

**d. Plates.** The stress in plates 252 and 359 lies, from y⁺ 5 outwards, nowhere below that of channels at Re_τ 257 and 374. So any law whose length only shortens when stress is removed shortens it there at most as in those channels. Channels at 109 to 150 and the plates don't clash; a law that fades too slowly hits the plates, as the [deductible](https://github.com/gimbalzero/transition-research/blob/6b6ad6d/reports/turbmom_ops/judge/deductible_derivation.md) did.

**So no further contradiction can be proved from these demands alone.** Different profiles can be given different answers; what rules out the rest is structure (one height, one power, smoothness), which is an assumption.

## 5. Proposed entry test for the one assumption, on paper
1. Written in words, for the fluctuations, with S, Ω, ν and boundaries; no measured number.
2. It says what sets the *level* of the stress and what fixes the memory or the stirring.
3. It is tried on every line of section 1; rotation and curvature must come out of the same term.
4. It gives different answers in a pipe and a channel at equal stress, and a finite one at zero wall stress.
5. Only then y⁺ 5 to 20.

**Not checked:** whether any published closure passes 1 to 4 (prior art not asked); the origin of the two-point closure's constant; the exact statements of section 1 against their sources one by one. A judge should attack 4a and 4b first.
