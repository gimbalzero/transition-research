# What stays on the machine of the truth library (Bertrand, 31 December 2026)

Nothing has been deleted, and no file is missing: all snapshots of A to D were hashed again today and agree with [files.md](files.md).
Averages, bars, wave histories, marks, start states and run logs are in git. What is below goes when the machine goes. sha256 of a row with many files: `cat FILES | sha256sum`, in the order of their names.

| Files (in `runs/chdns/`) | Size, bytes | sha256 | Made again from git? Run time on 4 cores |
|---|---|---|---|
| `A/snap_*.npz`, 840 | 10218519360 | eb9f46e4d455dea762ff5566d0f634b50fa0e0381b5b0774717ad38534f0c2be | yes, spin-up first: 17 min + 10.8 h; the same moments not shown |
| `B/snap_*.npz`, 840 | 4754030400 | f8b2033566cb66c60eafd33331acc7987de0e436c7f3fa22fb7fbb70444d2309 | yes, spin-up first: 17 min + 3.9 h; the same moments not shown |
| `C/snap_*.npz`, 840 | 2537935680 | 3f2da05a8e958a47a97c8a5e943b4b9d4a0ec828b97c7ab98d22b3572962e6a0 | yes, 2.8 h; done once elsewhere (first 16 digits compared) |
| `D/snap_*.npz`, 1240 | 1460968000 | 3ecfb82512ed71f89becb0198332c7d4deb422efb531cdc0094ea45375f52963 | yes, 1.1 h; done once elsewhere (first 16 digits compared) |
| `A/series_*.npz`, 66 | 285716924 | 726f481e27559bc39d62ac6ab6270460c42c800c9c7bbe4650e192648d7b40cc | with A |
| `B/series_*.npz`, 25 | 232941590 | bcf0704ba431407260e857121fe6745e2cbba0fffea1e3cc1029f31349d2e956 | with B |
| `C/series_*.npz`, 17 | 242478638 | 5fcb9b19f1488c967f813d000a945e7e3e3161a9afa2fbd4c4fd0c4b1352d71c | with C |
| `D/series_*.npz`, 7 | 317197178 | 3426577d666db7e23cba7ed0e73dda96f96c721cf30ccb6323daa2b65ef88c80 | with D |
| `A/ckpt.npz`, t 210 | 24324392 | 5682bc6c579f39d435de815d01760dc09b063a90f9f01c993ba2e714d9b10fc6 | with A; [start_A.xz](start_A.xz) is the same moment, rounded |
| `B/ckpt.npz`, t 210 | 11313960 | 32375a8fa2a5a0250f508670f2377458b8b218ba5f0ece5dd765a79f8f1aad34 | with B; [start_B.xz](start_B.xz) likewise |
| `C/ckpt.npz`, t 210 | 6037288 | fa010519343f505aa9475b2cec53c74024dfeaba0105abee16fbcb96799692fb | with C; `start_C.npz` in single precision |
| `D/ckpt.npz`, t 310 | 2351240 | 194fbbb1b5a152a3efca24eeca89087fffb1a92845a0ce0ecc3145ca07d564e0 | with D; `start_D.npz` in single precision |
| spin-up state `snap_00020.npz`, start of A and B | 5659560 | 66146d54f74675049fa8938c4e9541c610d29294bef645698c7cc636e8b2049b | yes, 17 min, commands below |

The series hold, every 10 steps, volume averages, the mean U and 85 waves at nine heights; git has four of those waves (`data/*_waves.npz`).

**Commands.** Spin-up, then `tools/chdns_queue.sh SPINUP.npz` (D, A, B, C) and `tools/chdns_extend.sh SPINUP.npz` (A and B on to 210):

    python tools/chdns_run.py runs/chdns/spin  --T 20 --Kx 47 --Kz 47 --N 80 --snap 0.5 --seed 1        (stop it once snap_00001.npz, t = 0.5, is written)
    python tools/chdns_run.py runs/chdns/spin2 --T 10 --Kx 47 --Kz 47 --N 80 --snap 0.5 --seed 1 --start runs/chdns/spin/snap_00001.npz        (its snap_00020.npz is SPINUP.npz)

I wrote these two lines from the saved settings; they haven't been run again. The spin-up began before the last edit of the driver (137012ee, 05:19 UTC on 26 December).

**What would really be lost.** The very moments of A and B, if another processor type rounds otherwise: turbulence then parts from this run after some time units. A second run gives averages that agree within their bars, not the same snapshots.
C and D did come out the same on another machine. For A and B nobody has tried. Any later check on A's own snapshots (a new average of the *same* run) needs A's 10 GB, or `start_A.xz` and a new stretch of run.

**New in git with this page:** `start_A.xz` and `start_B.xz`, the last snapshots (t 210), packed like `start_E.xz` (`tools/chdns_pack.py unpack`); no stress moved by more than 1.5e-4 of its largest value, U not at all.
`data/run_log_queue.txt` and `data/run_log_extend.txt`, the runs' logs, with the path of the start file shortened. Terms of use don't change: these states belong to A and B ([howto](howto.md)).

**Not worth keeping, not listed by hash:** trial runs for timing (box D's settings to t = 12, 41 MB), trial packings, test output, the spin-up's other snapshots and series (about 135 MB). The averages of A and B to t 110 are in commit 00cc7fa.
**Not pushed for its licence:** the published file used for mark M4 (292204 bytes; named in [plan.md](plan.md)), to be had from its source.
**Box E's** snapshots were never here: they are on Marisol's machine ([files.md](files.md)).
