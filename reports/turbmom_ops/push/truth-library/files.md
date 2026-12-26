# Snapshots outside git: hash, size, command

Hash of a run: `cat runs/chdns/D/snap_*.npz | sha256sum`. All made with `tools/chdns_queue.sh` (settings there).

| Run | Snapshots | sha256 | Made again elsewhere |
|---|---|---|---|
| D, t 0 to 310 | 1240 | 3ecfb82512ed71f89becb0198332c7d4deb422efb531cdc0094ea45375f52963 | **yes, bit for bit**: Aurelio's copy on another machine, 1240 snapshots, starts with 3ecfb82512ed71f8 (their figure; I compared the first 16 digits) |

A, B and C follow when they have ended. D isn't released for use: that is for Ada and a judge.
