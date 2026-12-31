# Snapshots outside git: hash, size, command

Hash of a run: `cat runs/chdns/D/snap_*.npz | sha256sum`. All made with `tools/chdns_queue.sh` (settings there).

| Run | Snapshots | sha256 | Made again elsewhere |
|---|---|---|---|
| D, t 0 to 310 | 1240 | 3ecfb82512ed71f89becb0198332c7d4deb422efb531cdc0094ea45375f52963 | **yes, bit for bit**: Aurelio's copy on another machine, 1240 snapshots, starts with 3ecfb82512ed71f8 (their figure; I compared the first 16 digits) |
| C, t 0 to 210 | 840 | 3f2da05a8e958a47a97c8a5e943b4b9d4a0ec828b97c7ab98d22b3572962e6a0 | **yes**: Aurelio's copy, first 16 digits equal (compared by the judge Alaric on Aurelio's status page) |
| A, t 0 to 210 | 840 (9.6 GB) | eb9f46e4d455dea762ff5566d0f634b50fa0e0381b5b0774717ad38534f0c2be | no |
| B, t 0 to 210 | 840 | f8b2033566cb66c60eafd33331acc7987de0e436c7f3fa22fb7fbb70444d2309 | no |
| E, t 0 to 50 | 200 (9.4 GB) | a60dee3897238ac61789d1e1fdb607e2d26bf6f01f275dcfde431dc36c988904 | no; on Marisol's machine only |

E: commands in [amendment_E.md](amendment_E.md). A and B to 110 with `tools/chdns_queue.sh`, on to 210 with `tools/chdns_extend.sh`; averages with `--t0 10`.
States to start from, each the last snapshot: `start_A.xz`, `start_B.xz` (t 210, packed: `tools/chdns_pack.py unpack`), `start_C.npz` (C, t 210), `start_D.npz` (D, t 310); use with `--start`, the clock goes back to 0.
C and D are released, each only against itself: terms in [howto](howto.md).
What is only on the machine: [left_on_machine.md](left_on_machine.md).
