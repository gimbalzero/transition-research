# What is only on Thorgunn's machine (31 December 2026)
Everything a number on [page.md](page.md) rests on is either committed here or remade from the committed programs. The last scripts (`an.py`, `an2.py`, `an3.py`, `slow3.c`, `sjj2.sh`, `runphi.sh`, as `.txt`) were added with this page. What is lost when the machine goes:

| Only on disk | Size | Remade by | Time on 4 cores |
|---|---|---|---|
| Block integrals of the lone ring (`a1/a2/b1/b2.bin`) | 289 MB | mem.c (steps .01 and .005, seeds 1 to 4; arguments below) | about 3 min |
| Full outputs of the Phi and Sjj sweeps (the files here keep the values used, and Sjj to 4096) | under 1 MB | phi.c (runphi.sh), sjj.c (sjj2.sh) | 3 min, 15 min |
| Per-copy outputs of the slow-law runs, slow3 to slow5, one-rung law; the small cut-off runs quoted in order_g.txt | about 6 MB | slow3/4/5.c, slow1r.c, run5.sh | about 1.5 h in all |
| Runner's checkpoints, resume and check files (hand-in files are all committed) | under 1 MB | run/task.md | about 25 min |

`mem h Tb nblock seed out`: `0.01 64 65536 1` and `... 2`, `0.005 64 32768 3` and `... 4`. Same seeds and compiler give the same draws; bit-identical output on another machine was not checked. Nothing on disk is a result that is not quoted here.
