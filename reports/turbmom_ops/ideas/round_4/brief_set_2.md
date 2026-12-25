# Brief for the second set of inventors (round four, 2026-12-25)

**Why it matters.** The project looks for ONE governing equation for the mean of turbulent flow, with no fitted or tuned number, for every flow: channels, pipes, boundary layers, jets, wakes, rotation, curvature, unequal walls; rough walls and heat later. Several honest attempts have failed. You are asked for something they did not try. Disagreement with this brief is wanted.

**The blocker.** Equations for averages of pairs of swirls with memory are too dear between walls, and in one exact test the same averages went with different answers. Equations that follow real motion in time cost about as the square of the speed or more. Wanted: a **steady** equation whose unknowns depend on height and at most one or two further variables, solved without following motion in time, which still carries what pair averages lose. If you can show that this is impossible under stated conditions, that is a result as well: write the argument.

**Read** (in /tmp/claude-0/s/755704392552/scratchpad/wt_launch, read-only, folder reports/turbmom_ops): `ideas/round_4/README.md`, `ideas/round_4/marks.md`, `ideas/round_4/test/severin.md` (section (d) above all), `requirements.md`, `lessons.md`, `discriminator/assumptions.md` (what is already ruled out), `ideas/v2_requirements.md`, `ideas/v2_equation_8.md`. Look at the list of `ideas/v2_*.md` so that you don't repeat one. Think first, for yourself, before you read them; note your first core in one line.

**Hand in** at least three candidate mechanisms from your starting point, each a physical claim in words with at least two forms; then work out the best one as far as you can. For it:
- the closed equations, complete, with unknowns and conditions counted; exact steps, assumptions, choices and missing numbers listed apart; where each number comes from. No number may come from an experiment, a simulation or a known answer.
- energy, possible averages, uniform carrying (a large slow swirl must not disturb small ones), turning, no-slip and y³, laminar limit, rotation; what it says in a box, a jet, a curved or turning channel, between unequal walls.
- what it carries that averages of pairs lose, shown on a small example that can be done by hand or in seconds.
- operation count of one solve at Re_tau 180 and how it grows with speed.
- one surprising prediction, the condition that would kill the claim (not only the form), and the weakest point.
- who has had the idea before, as far as you know or find; searches are welcome, no project details outside.

**Rules.** You don't compute the slope constant, the box constant or a weak-shear number of your form: say in words what you expect. Algebra checks on random fields of under a minute, one process, are welcome. No simulation, no stepping of a flow in time, no solve of a benchmark flow. Never pick a number because it gives the right answer; never declare your own idea dead or true. Reductio and failed tries are worth reporting in a line each.
Closed: scores files, run*/, b1d/distance.md, sealed and vault files, data/channel_injection_suction, data/homogeneous_shear_stationary. Commit nothing, delete nothing, never clone, start no agents.

Work in your own directory (`mktemp -d /tmp/claude-0/s/755704392552/scratchpad/<yourname>.XXXXXX`). Write `card.md` there, at most 180 lines, plain English, equations in text; scripts and their logs beside it. Answer with the path and at most eight lines: the core, the best form, count of assumptions, choices and missing numbers, cost and growth, the weakest point.
