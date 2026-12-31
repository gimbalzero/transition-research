# Task for the runner: a small flow of 21 variables, own program, no prediction shown
Read only this page. Everything else in `push/purist-1/` and `push/ladder-top/`, and commit messages, may hold predictions: don't open or list them. Report what comes out.

Variables: m and x[n][i], n = 0..3, i = 0..4 (i counted round a ring, modulo 5). k_n = 2^n. f = 2, v1 = .05. Time derivative = sum of
1. x[n][i]' = k_n (x[n][i+1] x[n][i+2] + x[n][i-1] x[n][i-2] - 2 x[n][i+1] x[n][i-1])
2. for n = 0, 1, 2 and all i, with c = g k_(n+1):  x[n+1][i]' += 2 c x[n][i] x[n][i+1];  x[n][i]' -= c x[n][i+1] x[n+1][i];  x[n][i+1]' -= c x[n][i] x[n+1][i]
3. m' = g^2 f - g sum_i x[0][i] x[0][i+1];   x[0][i]' += g m (x[0][i+1] + x[0][i-1])/2
4. x[n][i]' -= g^2 v1 k_n^2 x[n][i].  None on m.

**First show the program right:** with f = v1 = 0, m^2/2 + sum x^2/2 is kept to the integrator's order.
**Runs:** g^2 = 3e-3, 1e-3, 3e-4, 1e-4. Start: m = 1, normal x of variance about 4^(-n/3) x .4, different for each copy. The slow time is 1/g^2: drop 15/g^2, then average until the error of <m> is below 1% (about 2500/g^2 in all, summed over copies). At least 16 independent copies; error = scatter of the copies / sqrt(number). C, RK4, copies side by side for the compiler. Show at one g^2 that halving the step changes nothing beyond error, and that numerical energy drift is far below the viscous loss.
**Report per g^2, with errors:** <m>, <m^2>, <E_n> for n = 0..3 with E_n = mean over i of x[n][i]^2, <E_1>/<E_0>, <E_0^2>/<E_0>^2 (E_0 the five-part mean square at one moment), and the balance g^2 f <m> against g^2 v1 sum_n k_n^2 5 <E_n>.
**Hand in:** program as `.c.txt`, raw per-copy means as a small text file, `result.md` with the table, what went wrong, what you chose.
