# Check 5 run: progress notes (no flow value is recorded before the end)

Command (from the repository root; resume with the same one): see `hst_dns.md`, check 5. Checkpoint:
`data/sources/hst_run5/check5.ckpt.npz`, local only. Started 2026-12-23 11:40 UTC.

## The run as started, and one deviation

Command (`go.sh`): `--grid 240 160 80 --box 6 4 2 --re-z 2000 --energy 0.19 --k-peak 8 --t-end 450 --every 0.25
--discard 40 --save-minutes 20 --workers 4 --wall-minutes 110` (the last two only set how it is computed).

- **Start used:** the driver multiplies `--energy` by (S Lz)^2 = 4, so the initial k is 0.19 (S Lz)^2 = **0.76 in code
  units**, seed 1, k_peak 8.
- **Deviation:** I meant the level of the published run, whose k is 0.19 **in code units** (0.047 (S Lz)^2); I took that
  number as if it were in (S Lz)^2. The start has four times the intended energy. The run is not restarted.
- **Discard, frozen before the run** (`tools/hst_dns_published.py`, driver `--discard 40`): S t < 40. Not changed.
- **Is the start forgotten by S t 40?** Not shown for this run: nothing sealed has been opened. What speaks for it: the
  stationary level is set by the box and Re_z, not by the start; short coarse runs of mine from this same start had come
  down to a k of the published order by S t 10 to 30; the paper itself discards about 30 shear times, and its bursts last
  about 25. What could speak against it: the first shear times have more dissipation (and a smaller k_max eta) than
  intended, and 40 is under two burst periods.
- **The comparison is not touched by the units:** the six numbers are ratios; k_max eta is formed from nu = 0.002, the
  run's own dissipation and the box, all in code units; the published values used are ratios from the same record.

## Progress

| UTC | S t | steps |
|---|---|---|

**Driver order.** Segment 1 (from 11:40 UTC) runs the driver as of `1a20b466`, which pauses before the due sample is
taken: its field is unaffected, and at most one sample, at the pause, is taken one step late. Later segments take the
sample first (bit-identical series; tested by pausing after each of 39 steps).
Later segments run from a frozen copy of the code (commit `2dd29339`), so that changes on the branch cannot reach them.
| 12:10 | 10.9 | 1519 |
