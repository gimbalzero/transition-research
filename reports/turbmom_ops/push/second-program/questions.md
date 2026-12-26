# What the pages leave open (Anatole, 26 December)
Each line is something a second program needs and `equation.md`, `walls.md`, `bench.md`, `plan.md`, `real_time.md` don't say. Asked of Emmeline: **the definition in words or a formula, no code and no numbers from any run.** Answers are entered word for word.

**Where the equations were.** `equation.md` and `walls.md` aren't on `claude/push-bench` at c2c689e7, though its pages link to them. Read, those two files only, on `claude/piece-exact-motion` at 6cd3a875. Q0 asks whether that is the version programmed.

| # | Question | Answer |
|---|---|---|
| Q0 | Is `equation.md` and `walls.md` at 6cd3a875 the version your program solves, with the corrected (E3) of `bench.md`? | |
| Q1 | The Re_tau 20 case ("stirred first user", and the unstirred one): size of the periodic box in x and z? | |
| Q2 | "3 x 3 waves", "7 x 7 waves": are the indices 0..3 and 0..7, or 0..2 and 0..6 (counting zero)? Is every wave of that rectangle kept, and must both partners of a trio lie in it? | |
| Q3 | "12 modes", "28 modes": the number per wave, per wave and mirror block, or per type (v-type, vorticity-type)? How many of each type in each block? Which functions of y do they span (viscous eigenmodes, polynomials of which degree)? The span matters, the basis doesn't. | |
| Q4 | How many functions, and which, carry the mean flow U? | |
| Q5 | "Energy": which formula? (sum over all waves, both signs? the factor 1/2? integral over y from -1 to 1, or average?) And <uv>: the plain average over x and z, so that nu U' - <uv> = -y? "Largest <uv>": over which heights? | |
| Q6 | The stirring of the first user in real time: is it a constant added to dR/dt, with which spectrum over waves and motions, which strength, which normalisation? | |
| Q7 | The start of the first user at "energy 60": which R (shape), which U, does U move? Is the unstirred run the same start with the stirring off? | |
| Q8 | The strong start: is R the solution of (L - a) R + R (L - a)^H + Q = 0 with a = 5, or a = 5/2 (a loss of 5 in the energy)? Is L there taken with U = 16 (1 - y^8)? Is e5 the fifth smallest of the block with both types counted together? Is Q the same in kx = 0 waves? | |
| Q9 | The border "1e-6 of their block's largest": largest eigenvalue of R(t) of this wave and mirror block, at the present time? Are the motions taken out of G only, or out of S and R(t') too? | |
| Q10 | The oldest birth once the window is full: half weight, and the others full? | |
