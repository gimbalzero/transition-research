# Verification replay of Result 116: run record (in progress)

Pinned commit **e8dcf3a** (R116 run commit, on `claude/r116-band-edge` history), per the coordinator's re-pin.
A first launch at aad6f4b (12:44 UTC, 305 jobs done) was stopped at 12:49 and its checkpoint and worktree deleted;
it counts for nothing.

Replay: detached worktree of e8dcf3a with no `turbmom_r116_rescore.ckpt/`, 4 cores, `--jobs 4`, threads pinned to 1,
started with `tools/run_resumable.sh` (fresh). Total jobs: 542.

| Time (UTC) | Launches (fresh/resume) | Jobs done / 542 | Note |
|---|---|---|---|
| 12:49 | 1/0 | 0 | fresh start at e8dcf3a |
| 13:18 | 1/0 | 461 | running, 0 errors so far |
| 13:47 | 1/0 | 490 | STOPPED on the owner's instruction (relayed by the coordinator); process killed, checkpoint (490 job files) kept in the local worktree of e8dcf3a, not committed. Resume only when told, with tools/run_resumable.sh (mode resume). The checkpoint is lost if this container is reclaimed. |
| 12-18 14:40 | 1/1 | 490 | resumed from own checkpoint on the owner's approval in this session; the container had restarted, but the checkpoint was intact |
| 12-18 15:41 | 1/1 | 509 | running, 0 errors |
| 12-18 16:42 | 1/1 | 522 | running, 0 errors |
| 12-18 17:43 | 1/1 | 529 | running, 0 errors |
| 12-18 18:44 | 1/1 | 533 | running, 0 errors |
| 12-18 19:46 | 1/1 | 536 | running, 0 errors |
| 12-18 20:47 | 1/1 | 540 | running, 0 errors |
| 12-18 21:48 | 1/1 | 541 | running, 0 errors; interim check: the 541 finished jobs are identical to the committed .json (values, sha, capped, error) |
