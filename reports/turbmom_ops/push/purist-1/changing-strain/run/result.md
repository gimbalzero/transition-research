# Changing strain: late rates, own program

Written from `task.md` alone. K = sqrt(6) tau; q = (1 - L/(6 tau))/K^2; r = (1 - M/(8 tau))/K^2. Errors are one standard error (jackknife, 200 batches).

## Numbers (step tau/16, slope over 8 tau to 16 tau)

| K | draws | q | r |
|---|---|---|---|
| 0.1 | 8e6 | 4.065 +- 0.042 | 2.575 +- 0.054 |
| 0.15 | 6e6 | 3.694 +- 0.026 | 2.428 +- 0.032 |
| 0.2 | 5e6 | 3.324 +- 0.019 | 2.179 +- 0.023 |
| 0.3 | 4e6 | 2.604 +- 0.013 | 1.795 +- 0.014 |

One draw is a +G / -G pair.

| K -> 0 | q0 | chi2/dof | r0 | chi2/dof |
|---|---|---|---|---|
| straight line in K^2 | 4.038 +- 0.022 | 36/2 | 2.583 +- 0.028 | 9.4/2 |
| parabola in K^2 | 4.331 +- 0.054 | 0.9/1 | 2.769 +- 0.069 | 0.6/1 |
| extra: cubic through the four (step corrected) | 4.44 +- 0.13 | - | 2.65 +- 0.17 | - |

The straight line does not fit, so its errors mean little. The parabola's error is statistical only; the cubic (added after seeing chi2) shows how much the form of the fit can still move q0 and r0: about 0.1.

## Method
- G = sqrt(3/4)(A + A^T - 2/3 tr A) + sqrt(5/4)(A - A^T), A nine independent unit Ornstein-Uhlenbeck processes.
- Per step the end value of A and its integral over the step are drawn jointly and exactly. p and a then take one RK4 step with the generator frozen at the step integral (no point values of G). p is kept near unit length.
- a0 = x and a0 = y are carried together and averaged (same expectation by symmetry about p(0)).
- Pairs +G, -G. Control: the second-order term of the observable on the same path, whose mean is exact (-3V for <a.a0>, 4V for <a.a>, V the variance factor of the integral of exp(-|t-s|/tau)), with a weight fitted per time from the batches ("opt").

## Checks
- Covariance of G, 8e6 draws, all 81 entries: largest error 0.004 at lag 0, lag tau and for the step integral (sampling sd 0.002). Trace zero to 3e-15.
- a.p: RK4 does not keep it exactly. Largest |a.p|/(|a||p|) over all draws and checkpoints at tau/16: 6e-9 (K = .1) to 2e-6 (K = .3); falls about 16 fold per halving.
- Step (same paths, tau/4, /8, /16): q(/8) - q(/16) = +0.0045, +0.0039, +0.0033, +0.0023 at K = .1, .15, .2, .3; r: +0.0027, +0.0024, +0.0020, +0.0017. The /4 differences are 5 times these, as h^2. Remaining bias at tau/16 about 0.0015 or less.
- Pairs and control: raw, pairs, pairs + fixed control, pairs + fitted control agree within errors (table in `numbers.txt`). The control's sample mean matches its exact mean (largest |z| 2.25 over all times and K).
- Second scheme (independent seeds, point values of G linear in the step, no pairs, no control): K = .1: q 4.10 +- 0.09, r 2.73 +- 0.12; K = .2: q 3.33 +- 0.03, r 2.11 +- 0.04. Within 1.5 sigma of the main run.
- Window: 8-16, 12-24, 16-32, 8-32 tau agree within errors. 4-8 tau is too early (K = .1: q 4.36 +- 0.02, r 2.90 +- 0.03). Local slopes at K = .2, .3 are flat from about 6 tau.

## Chosen
- "d is 1 for equal indices" read as the usual Kronecker delta; exp(-|t-s|/tau) applies to every entry.
- <...> averages over G; a0 averaged over the two directions normal to p(0).
- Window 8-16 tau: fixed in the analysis after an 80,000-draw pilot (whose noisy values I saw), before the production run. It is the earliest window clear of the start, where the heavy tail of <a.a> costs least.
- Primary estimator: fitted control weight, because its error is the smallest, or within 3% of it.

## What went wrong / not done
- The fixed-weight control helps r at small K but worsens q (the expansion is poor once the accumulated strain is of order 1); hence the fitted weight.
- Runs took about 13 minutes, not 10.
- Not run: K below .1 or above .3; a tau/16 step check with the second scheme.

## Files
`strain.c.txt` (program, build line inside), `analyse.py.txt`, `extra.py.txt`, `numbers.txt`, `check.txt`, `run.log` (seeds, sample counts). Seeds 1001-1004 (K = .1, .15, .2, .3), 2001 and 2002 (second scheme); batch files not kept in the repository.
Commands: `strain check`; `strain main tau seed 200 draws/200 main_K.bin`; `strain plain ...` (6e6 at K = .1, 3e6 at K = .2).
