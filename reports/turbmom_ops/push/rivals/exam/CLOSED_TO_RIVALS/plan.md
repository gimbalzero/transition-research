# The exam: flows and programs (Osburga, examiner). CLOSED TO THE RIVALS: don't open
Status: pilot done (`pilot.log`: all six piloted flows settled, control fails as it must, resume bit-identical); draws running (over half done at 16:25 UTC), yardstick after them, expected end by 20:00 UTC, 28 December. Odd: the yardstick's solve needed a path (below).
Lines and words: `lines.md`. Programs: `programs/` (stored as `.txt`; `FROZEN.sha256`).

## Flows
The model of `../../../many-waves/plan.md`: free-slip planes, U = S (y - pi/2) held, waves 1 <= |k| <= 2, three swirls each, noise stirring q/(mx mz) per swirl.

| choice | value | many-waves | why |
|---|---|---|---|
| viscosity | .02 | | S/nu = 75, against 50 (S, U), 67 (S+) and no gradient (G) there: a new ratio, stronger couplings against losses |
| gradient | S = 1.5 | 1 (0 in G) | another gradient, asked by the brief; with S/nu new it isn't their flow in other time units |
| stirring | q = .01 (q/S^3 = .0030) | .004 (q/S^3 = .0040) | stirred, so that every cell has a settled state; less of it relative to the gradient |
| box | mz^2 = 9, mx^2 = 2 and 8 | mz^2 = mx^2, or 5, 16 | wave sets never run: 19 and 41 waves (29 and 155 trios); small enough for dearer forms; kz spacing 1/3 holds the slow wave |
| twins | one sign per whole trio, sign draws 71, 72, 73 | 1 to 8 | three, so that the twin's miss has a spread; new draws |
| slow wave | k = (0, 1/3), flat cos(0) only, u along x, coupled both ways; own loss .05 in place of viscosity; stirring .1 V^2/2 = .25, V^2 = 5 | (0, 1/4), V^2 = 16 | carries waves along x (rate up to 2 V, about the waves' own rates) and strains them (V/3, about S/2); loss .05 makes it slow against S. Made up, as there |

Cells per size: **P** plain; **X1, X2, X3** its twins; **W** P with the slow wave. Ten flows. The slow wave has no twin: random signs would destroy the ride itself.
Two sizes, so that a miss that depends on the size is seen twice; more waves would cost the dearer forms too much.
No unstirred cell: it may die out at this size, and a form's answer at zero stirring is not unique by construction.

## Exact side
`exact.c`: RK4 between half steps of noise, 16 flows, 16 batches per half, halves a and b with their own seeds. Base step .02 (.01 for W); for P and W
also two halves at half the step. Time per half: P 30000, X 20000, W 40000; burn 100 (W 300). Third moments of every trio every .5; two-time averages
at lags 0, .25, .. 8. Seeds: 700000 + 1000 size + 10 flow + half + 2 (step - 1). Pilot seeds are 900000 + the same, and are never used again.
Raw results stay outside the repository; only their sha256 and counts are pushed.

## Yardstick and control
The plain pair closure on its own two-time average, loop closed (`pairs.py` of many-waves, unchanged, behind the exam's interface, `pairs_form.py`):
stirring in, covariances out; nothing from the draws. Ages 51.2, step .025, transform 32768; step halved; ages and window doubled.
Step .025, not .05: at .05 the closure's own third moments missed the energy balance by 1.1% (step error; .17% at .025), over the lines' 1%.
Solved first on a coarse age grid, then on the level's grid from there, because direct solves ran off from some starts: a path, not another equation.
Changed after the lines were committed and before the pilot's control was read (first: step .05, ages 102.4, no coarse stage); the control was run again with the final numerics; the lines are unchanged.
On the practice net it gives many-waves' number to the digits printed.
Control that must fail: the same with a uniform ride told to every swirl (V^2 = S^2 / mean kx^2). A uniform ride changes no exact exchange. Its ride is turned up in steps on the coarse grid.

## Pilot (settled state and control only)
Seeds 9.....; P, X1, W at both sizes, T = 3000, 16 batches: energy of the first half of the batches against the second, and the energy balance.
Control: on P at size 2, by the lines' harm rule, against the pilot's draws. Its log says yes or no and gives no value.
