# Repeat of the words of the exact check on box C (Wolfram)

Status: forms 1 to 8 done at 04:24 UTC; the container restarted between 03:49 and 03:53 UTC (27 December) during form `modes`; resumed 03:53 with the same command, `modes` from its start; expected end about 04:55. **Odd:** the processor changed with the restart (family 6 model 207 before, 167 after).

## Lines, committed before any word was printed here
1. sha256 of the snapshots in order (`cat RUN/snap_*.npz | sha256sum`) against
   3f2da05a8e958a47a97c8a5e943b4b9d4a0ec828b97c7ab98d22b3572962e6a0: equal or not. If not, say so and go on.
2. The 40 block sums, 10 form files and `run.txt` against `../logs/C_sums.sha256` (on the branch `claude/push-exact-check`).
3. Hashes of the snapshots equal: every r and d of the words within 0.002 of `../logs/C_word.log`. Not equal: within the stated intervals; say which.
4. The three words are the same, E1 to E6 as before.

No setting is changed and there is no second try with another one. A failure is reported as a failure. `word` is run once, without `--low`.
The programs stop by 08:30 UTC on 27 December.

## How
Box C at 7c320a3 with its command in `tools/chdns_queue.sh` (4 threads, as there); sums and forms with `tools/exact_check_chain.sh` at 92a3279,
`JOBS=2` and `SCRATCH` (pressure table on disk) as on the first machine; `word` at e33de77. One after the other, nothing beside them.
Machine: 4 cores (Intel, family 6 model 207, AVX-512), 15 GB, no swap, 57 GB of disk free; numpy 2.5.3, scipy 1.18.1, Python 3.13.18, g++ 13.3.0.
