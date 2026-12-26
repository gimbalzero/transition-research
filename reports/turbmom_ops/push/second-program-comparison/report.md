# Casimira: first program (RealTime, bde046e6) against the second (604f2f9), cases S and N
**WORD, case S: agree. Case N: agree** (page's lines; same words under the strict and the finer-step reading).
Three qualifications:
- Strict leaves few times: S at 0.4, 1, 1.5, 2; N at 1.5, 2 only. If one failing time voids a whole run, neither case has a word.
- The page gives no width line for single waves and I applied none (fixed before the runs). If its 0.5% "energy" width covers
  each wave too, **N is open in both readings** (E10 up to 1.01% wide at t = 2; also E11, E20, E21 at some times). S stays agree.
- The second program's "largest <uv>" is not the value at the 24 points (see below). It changes no word.

## Largest distances (relative to the second's step-zero value)
| case, reading | energy (line 0.2%) | <uv> (0.4%) | wave >1% of energy (0.5%) |
|---|---|---|---|
| S strict | 0.099% (t=0.4) | 0.004% | 0.132% (E20, 0.4) |
| S finer | 0.139% (t=0.2) | 0.055% (0.2) | 0.180% (E20, 0.2) |
| N strict | 0.014% (t=2) | 0.029% | 0.029% (E01, 1.5) |
| N finer | 0.174% (t=0.2) | 0.057% (0.2) | 0.357% (E22, 0.4) |

Widest intervals (first program): energy 0.39%, <uv> 0.42%, wave 1.01%. No number is disagree, so the no-cap / no-fading /
one-state ladder was not run. N finer takes the second's step zero from 0.005/0.0025 at t = 0.2, 0.4, 1 and 0.01/0.005 at 1.5, 2 (0.0025 ends at 1.235).

## Fault test: first birth given full weight while the window isn't full (scratch copy fault/)
| case | strict | finer | largest energy distance |
|---|---|---|---|
| N | **open** | **open** | 0.92% (t=0.2), 4.6 x line, under the 5 x for disagree |
| S | **open** (0.2125% at t=0.4, barely) | **open** | 0.585% (t=0.2) |

Caught in both cases, never as "disagree". S with the fault ran at step 0.01 only to t = 0.4. N strict is open through wave E10 (0.585%).

## Start, definitions, checks
- RTcheck: energy 19.059378496634217, sha256 of R 49a59b5f..., "row guard: clear". Passes.
- t = 0: energy, eight wave energies, lowest agree to 2e-10. Energy formula, wave ordering, signs match; direct quadrature of energy to 2e-15.
- t = 0 <uv>: first 5.745378, second 5.742193. Same averages (their <uv> agree to 3e-13 at all 26 of the second program's heights). That program
  interpolates from 26 heights to the 24 points with degree 25, but <uv> has degree up to 30. Exact value of its R: 5.745378.
  Applying its reading to the first's R (step 0.02, to t = 1) moves <uv> by at most 0.08%. Nothing was repaired.
- First program: no map without certificate; budget miss by unit at most 0.63% (step 0.02), 0.16% (0.01).
- Second: no cap without certificate; border 1e-6 against 1e-8 at most 0.016% (N only to t = 1.75); budget at 0.01 misses 1% at S 0.2, N 0.2, 0.4, 1.
- Lowest average (no line): S below zero in neither. N: first is below zero at t = 1.5 and 2 (-8e-12, -2.6e-10 at 0.02;
  -9e-13, -3e-11 at 0.01); second never. At step 0.01 the first's positive values are up to 70 times smaller than the second's (t=0.2). Not explained.

## Commands (in this folder; OPENBLAS_NUM_THREADS=1; Python of the repo's .venv, -I)
    git archive bde046e6... <paths> | tar -x -C first      (also b1d/frozen_inputs.json, validation/turbmom_v2_bench_checks.py)
    python -I -c "runpy tools/v2_bench_channel.py RTcheck rtcheck"
    bash go.sh $PWD/first orig ; bash gof.sh               (run.py ROOT CASE STEP OUT; gof.sh stopped by me after N 0.01)
    python -I run_short.py fault S 0.01 ... ; run_uv.py ; startcheck.py ; uvcmp.py ; sec_check.py
    python -I judge.py orig ; judge.py fault ; extra.py
Numbers: all_numbers.csv (raw), judged_orig.csv, judged_fault.csv (per number: interval, distance, word). Readings fixed: definitions_of_readings.txt.
Row guard around every run as in real_time(); its closed files hold bulk numbers and were not read.

## Deviations and what was not checked
- RTcheck ran the program as written, with 4 workers (over the 3-process limit, about 4 s). Later runs: at most 3 processes, no worker pool
  (same maps, program's 4 threads). Computing about 43 min of wall time.
- The archive of push/bench also unpacked run_logs/ (RT3, Cdead and others). Not opened; my copies are deleted. A grep showed me one line of
  cdead_reading.md (who ran Cdead and that RTcheck matched; no result).
- Not checked: case B, Re_tau 150, border 1e-8 on the first program, step 0.005 on the first, the wide span, the second program's solve itself
  (only its t = 0 start was rebuilt). "agree" says nothing about the equation or the net.
- Repository unchanged (HEAD 16f4949f, status clean).
