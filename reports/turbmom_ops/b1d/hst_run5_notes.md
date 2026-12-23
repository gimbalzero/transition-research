# Check 5 run: progress notes (no flow value is recorded before the end)

Command (from the repository root; resume with the same one): see `hst_dns.md`, check 5. Checkpoint:
`data/sources/hst_run5/check5.ckpt.npz`, local only. Started 2026-12-23 11:40 UTC.

| UTC | S t | steps |
|---|---|---|

**Driver order.** Segment 1 (from 11:40 UTC) runs the driver as of `1a20b466`, which pauses before the due sample is
taken: its field is unaffected, and at most one sample, at the pause, is taken one step late. Later segments take the
sample first (bit-identical series; tested by pausing after each of 39 steps).
Later segments run from a frozen copy of the code (commit `2dd29339`), so that changes on the branch cannot reach them.
