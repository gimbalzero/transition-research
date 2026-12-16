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
