# Does a wall's flatness turn with a streak? Claim and lines, before any program (Ada, 1 January 2027; paper)
**The turning rule (free fluid, wide streak; judged in `judge/purist_1_buckling_sheets_gate.md`, `push_shear_alone_derivation.md`).** A streak of slope g turns the direction of the shear S by g/S, and the swirls' shape turns with it: -<v'w'> = (<w'^2> - <v'^2>) g/S. Write rho = -<v'w'> S / [g (<w'^2> - <v'^2>)]; there rho = 1. This stress is the swirls' push on the roll.
**What a wall changes, by hand.** Near a wall swirls are flat for two reasons: the shear squeezes them, and the wall stops up-and-down motion. The second doesn't ask which way the shear points. *Only the shear-made part can turn.*
At birth this is exact: kicks without preferred direction, made to respect the wall, have <w'^2> > <v'^2> near it and <v'w'> = 0. First order in time gives nothing to <v'w'> either: each shear term brings one d/dx, and the kicks don't know left from right along x. So **rho = 0 near the wall at birth, where in free fluid it is 1 from the start.** Later the shear adds its part.
**Claim:** *near a wall the push on the roll is much weaker than the swirls' flatness suggests; any rule that ties it to <w'^2> - <v'^2> overrates it there.*

**Set-up (linear swirls, nothing acts on anything else):** half space y > 0, U = S y, no slip; wide weak streak U_s = A y cos(bz) (the wall's shear varying across; no curvature in y, so viscosity leaves its shape alone but for b), b = k/4; births steady, one size 1/k (shell of wave vectors), round, projected on flows that don't cross the wall; no slip then acts through viscosity; equal lives T; viscosity .04 S/k^2. Lid far up, free slip.
**Checks first:** far from the wall rho within 10% of the free value at the same b and T; flatness there as in `two-brakes/out2.txt`.
**Lines,** S T = 4, height y = 1/k:
| rho(wall) / rho(far) | wording |
|---|---|
| .5 or less | "the wall's own flatness doesn't turn; the rule overrates the push there" |
| .85 or more | "the claim is wrong in this form" |
| between | the number |

Also read: the sign of the push from y = .5/k up; I stake that it stays (towards the roll that feeds the streak). If it turns over near the wall, that is said first.
*A right idea could miss* if the swirls' later life forgets the birth: then the shear-made part rules and rho comes back to 1. That is the real question.
Resolution: two grids in y and two in wave vectors, within 2% at the height read.
*Choices, none forced:* births by kicks projected on no-crossing; one size; equal lives; b; the streak's shape in y.
