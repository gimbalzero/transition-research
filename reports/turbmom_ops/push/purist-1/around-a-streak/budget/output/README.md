# Budget runs: record

Scripts in the folder above, unchanged, one after the other. Nothing here is opened or interpreted.

- `theory_step.sh .75` from the t = 90 save of the step .15 run: 01 January 2027 17:06 to 17:08 UTC. Non-finite values: none.
- `budget.sh .75 128`: 17:08 to 17:16 UTC, finished, no resumes. `e.75.log`, `e.75.sealed`, `e.75.budget` pushed; the two binary files unopened.
- `budget.sh .25 256`: 17:16 to 17:29 UTC, finished, no resumes, same three files.

The saves (`*.ck`) are on the machine only.

## Repeat and new-draw runs (same program, `HELD=1 CKEVERY=200 NX=3 NY=2 OMP_NUM_THREADS=4`, started 17:30 UTC)

- `r.25_71` (`HS=.25`, 128 draws, seed 71): finished 17:37 UTC. Files pushed, binaries unopened.
- `r.25_73` (`HS=.25`, 512 draws, seed 73): finished 18:09 UTC. `.log` and `.sealed` only pushed.
- `r.5_73` (`HS=.5`, 256 draws, seed 73): finished 18:23 UTC. `.log` and `.sealed` only pushed. No resumes in any of the three.

- `theory_step.sh 0` from the t = 90 save of the slope 0 run: 01 January 2027 20:16 to 20:18 UTC. Non-finite values: none. `theory0.txt` pushed.
