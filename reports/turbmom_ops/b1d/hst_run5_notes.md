# Check 5 run: progress notes (no flow value is recorded before the end)

Command (from the repository root; resume with the same one): see `hst_dns.md`, check 5. Checkpoint:
`data/sources/hst_run5/check5.ckpt.npz`, local only. Started 2026-12-23 11:40 UTC.

## First start (dropped)

Command (`go.sh`): `--grid 240 160 80 --box 6 4 2 --re-z 2000 --energy 0.19 --k-peak 8 --t-end 450 --every 0.25
--discard 40 --save-minutes 20 --workers 4 --wall-minutes 110` (the last two only set how it is computed).

- **Start used:** the driver multiplies `--energy` by (S Lz)^2 = 4, so the initial k is 0.19 (S Lz)^2 = **0.76 in code
  units**, seed 1, k_peak 8.
- **Deviation:** I meant the level of the published run, whose k is 0.19 **in code units** (0.047 (S Lz)^2); I took that
  number as if it were in (S Lz)^2. The start has four times the intended energy.
- **Discard, frozen before the run** (`tools/hst_dns_published.py`, driver `--discard 40`): S t < 40. Not changed.
- **Is the start forgotten by S t 40?** Not shown for this run: nothing sealed has been opened. What speaks for it: the
  stationary level is set by the box and Re_z, not by the start; short coarse runs of mine from this same start had come
  down to a k of the published order by S t 10 to 30; the paper itself discards about 30 shear times, and its bursts last
  about 25. What could speak against it: the first shear times have more dissipation (and a smaller k_max eta) than
  intended, and 40 is under two burst periods.
- **The comparison is not touched by the units:** the six numbers are ratios; k_max eta is formed from nu = 0.002, the
  run's own dissipation and the box, all in code units; the published values used are ratios from the same record.

## Second start: the run that is compared

**Decided by the coordinator, 2026-12-23 12:11 UTC:** restart with the intended start. Reasons: the start was not the stated
one; "likely forgotten" is not shown; only about 40 of some 1300 minutes are lost. No result was involved: nothing sealed
had been opened. The first run stopped at **S t 10.9** (1519 steps); its checkpoint and log are kept unread as
`dropped_start_energy_x4.*` (local), and it is never compared. It wrote no sealed file.

- **Command** (`go.sh`): `--grid 240 160 80 --box 6 4 2 --re-z 2000 --energy 0.0475 --k-peak 8 --t-end 450 --every 0.25
  --discard 40 --save-minutes 20 --workers 4 --wall-minutes 110`. Everything else as frozen (seed 1, discard 40, limits).
- **Initial k, read back from the checkpoint's first sample:** 0.19 code units, as intended.
- **Code:** frozen copy of commit `86599132` (samples are taken before a pause in every segment).
- **Started** 12:13:46 UTC.
- **Speed:** 0.74 s per step and 0.66 s per sample on the idle machine, so about 0.76 s per step. The first run's 1.2 s was
  mostly other work of mine on the machine while it ran (tests and replays; the FFT's threads stall when a core is taken),
  and in part memory being returned to the system and re-faulted each step: keeping it (`MALLOC_*` settings) takes a
  step from 0.83 to 0.74 s, bit-identical on a 195-step test.
- **Expected end:** about 66,000 steps at 0.76 s, some 14 hours: **about 02:00 to 03:00 UTC on the 24th**, if nothing else
  runs here.

## Progress (second start)

| UTC | S t | steps |
|---|---|---|
| 12:42 | 14.2 | 1583 |
| 13:13 | 22.6 | 3107 |
| 13:45 | 39.6 | 6335 |
| 14:17 | 54.1 | 8628 |
| 14:48 | 76.9 | 11619 |
| 15:19 | 88.0 | 13135 |
| 15:50 | 107.1 | 16272 |
| 16:21 | 126.4 | 18534 |
| 16:52 | 137.5 | 20055 |
| 17:23 | 158.8 | 23166 |
| 17:54 | 172.8 | 25388 |
| 20:46 | 229.8 | 33925 |

The account's usage limit stopped this session from 17:58 to 20:40 UTC. The segment that was running ended cleanly at 19:34
(pause at S t 229.78) and nothing ran until 20:46, when the run was resumed from that checkpoint (read back whole: step
33925, all values finite; same code copy and packages). From here the notes get a row only when a segment ends.

| 22:36 | 294.0 | 43845 |

Segment ended 22:35, resumed at once; expected end about 03:10 UTC on the 24th; nothing odd.

24th, 00:26: S t 360.2 (step 53527), segment ended and resumed at once; expected end about 03:00 UTC (one more pause near 02:15); nothing odd.

24th, 02:16: S t 426.8 (step 63350), segment ended and resumed at once; expected end about 02:55 UTC; nothing odd.

24th, 02:55: done at S t 450.005 (66876 steps). Check 5 passed; result in `hst_dns.md`. The run had been resumed several times.
