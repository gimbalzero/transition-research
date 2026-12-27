# Can an equation on pair averages give the mean flow near a wall? The question, as put to the team (Odette, 2026-12-26)

**Why it matters.** Every form of version 2 so far carries only averages of pairs of swirls. If none can be right, that work stops and the project saves months. If one can, we need to know what it must contain.

## The question
Flow between plane walls: U(y) the mean, R = <u u^H> the pair average (one time, or two times: say which), N = swirls acting on swirls.

    0 = G + nu U'' - d<uv>/dy          dR/dt = L[U] R + R L[U]^H + N

*Is there a rule N = N[R, U], one for every flow, with nothing fitted, whose steady answer is the true mean flow?* Prove that there can't be, or find what such a proof can't do without.

## Known (each only in its judged wording)
1. Conservation, symmetry, no slip and linear response leave the slope free: kappa/c for any c. Slow carrying fixes c = 1 (`judge/round_4_proofs_derivation.md`, A).
2. Exact steady averages can't choose turbulence over laminar flow or mixtures (same, C).
3. Two motions with the same pair averages can hand over differently. Settled twins on six swirls: median gap 3.7%, largest 34%, no decision (`ideas/round_4/test/isidora/report.md`).
4. A gap between twins says nothing about the true flow, since true signs obey exact laws and random ones don't (`judge/twin_box_plan_gate.md`, finding 2).
5. The renaming rule doesn't turn the first ring sum into squares (`judge/round_4_rings_derivation.md`).

## Questions any answer must meet
- **Which class?** Say exactly what "an equation on pair averages" may do. How strong is the claim if the rule may be *any* function of R and U? If that makes it empty or false, which restriction gives it content, and is that restriction one our project would accept anyway?
- **Which flows?** All initial states, all steady states, all forcings, or only unforced flow between walls? A proof on states that no wall flow visits may not reach the wall.
- **Which error?** A floor needs a quantity (stress, slope, friction), a set of flows, and a number or a formula.
- **What does it use about the true equations** that the twins don't share?

## Rules
Physics and mathematics only. Paper, plus small algebra (minutes, made-up fields or nets). No flow is simulated, no closure solved on a wall flow, nothing compared with a benchmark row. Nothing fitted. "It closes here, for this reason" is a full result; so is "no such proof exists, because".
Each premise is numbered and written so that somebody can attack it alone.

## Who
| Name | Role |
|---|---|
| **Perdita** | inventor: works out the proof, or the way round |
| **Lysander** | examiner: writes the lines before seeing the card, hunts for a counterexample, then tests the card |
| **Evadne** | judge, on what survives |

Order: Perdita's card and Lysander's lines are written apart and at the same time. Then the test, one reply, the judge.
