# What a net that could meet "net adequate" would cost (Adalheid, 29 December 2026)
**A cost count. Screen-grade, unjudged. No result at Re_tau 120, and no twin difference computed.** Exact against exact at Re_tau 90, box pi x pi/2.

## Short answer
- **No net is shown adequate.** The noise in bulk speed (2s about 1.4 to 1.9%) is wider than the 1% line, so "within" and "not within" on d are mostly noise here.
- **Ruled out at Re_tau 90:** 16+16 motions (degree 19; A 6.4% against noise 0.7%) and 9x9 waves (A 3.9% against 1.0%).
- **Smallest not ruled out:** 13x13 waves at degree 35 to 49. Degree 35 rests on 2 living runs. Scaled by 4/3 to Re_tau 120: **17x17, degree 49** (the candidate below). An estimate, not a showing.
- **The reference (25x25, degree 49) is not shown converged:** against finer motions it is within the lines, at noise level; against finer waves there is no comparison (1 of 3 runs lived).

## Convergence at Re_tau 90, against 25x25 waves, degree 49
4 runs a net, 50 units dropped, 200 averaged. d, A, A_u, A_v, A_w as in [twin_lines.md](twin_lines.md). "Noise" is the same measure between halves of one net's runs, averaged, over root 2.

| Refined | Waves, degree | Living runs | d (2s) | A (noise) | A_u, A_v, A_w | Lines |
|---|---|---|---|---|---|---|
| waves | 9x9, 49 | 3 of 4 | +1.12 (1.43)% | 3.91 (0.99)% | 3.3, 4.9, 7.8% | not within |
| waves | 13x13, 49 | 4 | +0.05 (1.93)% | 0.17 (1.08)% | 1.3, 1.1, 2.0% | within |
| waves | 17x17, 49 | 4 | -0.77 (1.65)% | 0.95 (1.22)% | 1.2, 0.8, 1.1% | within |
| waves | 21x21, 49 | 3 of 4 | -2.05 (1.75)% | 2.20 (1.02)% | 1.3, 1.7, 0.9% | not within |
| waves | 33x33, 49 | 1 of 3 | | | | not enough runs |
| motions | 25x25, 19 | 4 | -3.38 (1.37)% | 6.37 (0.71)% | 18.1, 10.6, 15.3% | not within |
| motions | 25x25, 35 | 4 | -1.20 (1.60)% | 1.28 (0.96)% | 0.6, 0.8, 1.1% | not within (d) |
| motions | 25x25, 65 | 2 of 4 | -0.50 (1.79)% | 0.77 (0.96)% | 0.9, 0.5, 0.7% | within |
| both | 13x13, 35 | 2 of 4 | -0.57 (1.52)% | 0.88 (1.00)% | 1.5, 1.4, 1.1% | within |
| both | 17x17, 35 | 4 | -1.25 (1.69)% | 1.54 (0.92)% | 3.3, 1.1, 1.2% | not within (d) |
| both | 21x21, 35 | 3 of 4 | -1.41 (1.70)% | 1.68 (1.16)% | 2.5, 1.1, 0.6% | not within (d) |

That 21x21 fails on d while 13x13 passes is what noise of this size does; it isn't a trend.

## Cost at Re_tau 120, core hours for one group of 6 runs
| Waves, degree | Role | Step | Memory a run | Exact, T 500 | Twin, T 500 | Exact, T 1500 | Twin, T 1500 |
|---|---|---|---|---|---|---|---|
| 17x17, 49 | candidate | .005 | 85 MB | 0.9 | 3.0 | 2.6 | 8.5 |
| 17x17, 65 | motions check | .005 | 120 MB | 1.3 | 4.4 | 3.6 | 12.5 |
| 25x25, 49 | waves check | .004 | 140 MB | 2.6 | 22.5 | 7.3 | 63 |
| 25x25, 65 | its reference, or a safer candidate | .004 | 210 MB | 3.4 | 30 | 9.6 | 86 |
| 33x33, 65 | reference for the safer candidate | .0025 | 340 MB | 9.7 | 150 | 27.5 | 424 |

- **Candidate:** exact and twin on 17x17 (49) with exact reference 25x25 (65): **about 7 core hours at T 500, 21 at T 1500.**
- **Safer:** exact and twin on 25x25 (65) with exact reference 33x33 (65): **about 43 to 123 core hours.**
- Runs are independent, so wall time on 4 cores is about a quarter. Pilot, settling tests and step tests are not counted.
- **If the step has to be halved, every figure doubles** (see below).

## How each number was got
- **Convergence:** `adequate.py.txt drive`, then `table` ([log](adequate_table.log.txt)); every run through the row guard. Guard lines and states are outside the repository, so `tools/verify_logs.py` can't replay it. Resume check: 0 of 22 entries differ.
- **Seconds a step and memory:** `adequate_time.py.txt K N exact|twin`, one process on an idle core ([log](adequate_times.log.txt); K is half the waves less one).
- **Core hours:** 6 runs x ((50 + T)/step x seconds a step + 2T x seconds of sums a sample).
- **Scaling 90 to 120:** same box in gap units, so waves and degree times 4/3 to keep the spacing in wall units.

## What isn't known
- Whether the 90 ranking holds at 120. No net was compared at 120 for this page.
- The noise at 120. If it goes as 1 over root (runs x T), 6 runs give 2s of about 0.9% in d at T 500 and 0.5% at T 1500: still above the 0.25% the frozen length rule aims for.
- **Steps:** after .5 units, h against h/2, total energy agrees to 0.05% or better on every net, but the outermost waves' energy differs by 0.6 to 10% (reference 6%). The frozen step line is 1%, so most of these nets fail it at the step used. Effect on the averages: not tested.
- Waves and motions were each refined at one value of the other only.
- **Deaths at Re_tau 90:** swirls died in 9 of 47 runs within 250 units. A try at 600 units, to narrow the noise, lost more runs (13x13 at 35 went down to 1 of 4; one reference run died) and was stopped, with no comparison printed from it ([log](adequate_longer.log.txt)). The 84 runs of the twin run at 120 had no death.
- 13x13 at degree 35 was added after the first table had been read.

The sealed files of the twin run were not opened or changed.
