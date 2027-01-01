# Task for the runner: two flows, own programs, no prediction shown
Read only this page. Don't open anything else in `push/purist-1/` or `push/ladder-top/`, nor commit messages: they hold predictions. Report what comes out; never tune towards anything.

## Flow 1, a net of wandering parts
Rungs n = 0..5, k_n = 2^n, N parts x[n][i] in each, and one mean flow m. Time derivative = sum of:
1. **Trios in a rung.** Q = 12000 trios of three different parts of the rung, drawn at random. Trio (p,q,r): x_p' += k_n A_p x_q x_r, x_q' += k_n A_q x_p x_r, x_r' += k_n A_r x_p x_q.
2. **Trios between rungs n and n+1**, both kinds, Q of each: (two different parts of n, one of n+1) and (one of n, two different of n+1). Same form, with g sqrt(c2) k_(n+1) in place of k_n.
3. **Coefficients.** For each trio draw three independent normal numbers, subtract their mean: (A_p,A_q,A_r), sum 0. Scale so that, over the draw, <A_p^2> = s with
   s = 2/N^2 x (N^3/6)/Q in a rung, and s = 2/N^2 x (N^3/2)/Q for each kind between rungs. (Q stands for all trios there are, about N^3/6 and N^3/2; s keeps the total strength.)
4. **Mean flow on rung 0.** S random symmetric N x N (normal entries), trace taken out, scaled to tr S^2 = N/2. m' = g^2 - (g/N) x^T S x and x[0]' += g m S x[0].
5. **Viscosity.** x[n]' += -g^2 v1 k_n^2 x[n]. None on m.

Case 1: c2 = 1, v1 = .0125. Case 2: c2 = .5, v1 = .00625. Each at g^2 = .04, .02, .01 and N = 48, 96.
**First show the program right:** without push and viscosity, m^2/2 + sum x^2/(2N) is kept to the integrator's order; a rung alone, started with one half of its parts at rest, comes to equal mean squares.
**Then run.** Start: m = 1, normal x of variance about 2^(-2n/3). The slow time is about 1/g^2: drop at least 10/g^2, average over at least 30/g^2 more. At least 6 independent draws of trios, S and start for each setting; error = scatter of the draws / sqrt(their number). Show that halving the step changes nothing beyond error (one setting).
**Report per setting:** mean of m, and E_n = mean of x[n][i]^2 over parts and time, n = 0..5, with errors; then each of m, E_0, E_1, E_2, E_3 and E_1/E_0 taken to g^2 = 0 and 1/N = 0 by the plane a + b g^2 + c/N (weighted least squares), with error and the fit's chi^2. Also the energy balance: g^2 m against the total viscous loss, per part.
C with RK4 and -O3 is fast enough; 4 cores; save after every finished setting. If the whole would take over 15 minutes use tools/run_resumable.sh.

## Flow 2, a small ladder
M' = 1 - w0^2 - v M;  w0' = M w0 - 2 w0 w1 - v w0;  wn' = 2^n w_(n-1)^2 - 2^(n+1) wn w_(n+1) - v 4^n wn. At v = 1e-6 and 1e-8, with enough rungs that the last holds nothing (say 28; it is stiff).
Report M, w0, w1, w2, w3 at late time from a start that isn't near any steady state; whether they stand still; and, after adding .001 to w0 once settled, the decay rate and frequency of the slowest swing in M (fit).

**Hand in, in the folder you are given:** programs as `.c.txt` / `.py.txt`, the raw per-draw numbers as a small text file, `result.md` with tables, what went wrong and what you chose.
