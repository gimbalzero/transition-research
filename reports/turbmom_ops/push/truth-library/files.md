# Snapshots outside git: hash, size, command

Hash of a run: `cat runs/chdns/D/snap_*.npz | sha256sum`. All made with `tools/chdns_queue.sh` (settings there).

| Run | Snapshots | sha256 | Made again elsewhere |
|---|---|---|---|
| D, t 0 to 310 | 1240 | 3ecfb82512ed71f89becb0198332c7d4deb422efb531cdc0094ea45375f52963 | **yes, bit for bit**: Aurelio's copy on another machine, 1240 snapshots, starts with 3ecfb82512ed71f8 (their figure; I compared the first 16 digits) |
| C, t 0 to 210 | 840 | 3f2da05a8e958a47a97c8a5e943b4b9d4a0ec828b97c7ab98d22b3572962e6a0 | **yes**: Aurelio's copy, first 16 digits equal (compared by the judge Alaric on Aurelio's status page) |

States to start from, each the last snapshot: `start_C.npz` (C, t 210), `start_D.npz` (D, t 310); use with `--start`, the clock goes back to 0.
A and B follow when they have ended. C and D are released, each only against itself: terms in [howto](howto.md).
