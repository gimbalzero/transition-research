# Repeat of the words of the exact check on box C (Wolfram)

Status: **done**, 27 December, 04:57 UTC. All four lines hold. Nothing differs.

## Lines, committed before any word was printed here (65bb6db)
1. sha256 of the snapshots in order (`cat RUN/snap_*.npz | sha256sum`) against
   3f2da05a8e958a47a97c8a5e943b4b9d4a0ec828b97c7ab98d22b3572962e6a0: equal or not. If not, say so and go on.
2. The 40 block sums, 10 form files and `run.txt` against `../logs/C_sums.sha256` (on the branch `claude/push-exact-check`).
3. Hashes of the snapshots equal: every r and d of the words within 0.002 of `../logs/C_word.log`. Not equal: within the stated intervals; say which.
4. The three words are the same, E1 to E6 as before.

No setting is changed and there is no second try with another one. A failure is reported as a failure. `word` is run once, without `--low`.

## Outcome
1. **Equal**, all 64 digits (840 snapshots, 126209 steps).
2. **All 51 files match** bit for bit.
3. **Holds:** `C_word_repeat.log` is the same as `../logs/C_word.log`, character for character, below the header line.
4. **Same:** waves misses here (r and d); waves and heights misses here (r and d); feeds uv not shown wrong here. E1 to E6 the same.

## How, and what was odd
Box at 7c320a3 with its command in `tools/chdns_queue.sh` (`C_made_repeat.log`, 22:01 to 00:52 UTC, under 3 h); sums and forms with `tools/exact_check_chain.sh` at 92a3279,
`JOBS=2`, `SCRATCH` (`C_forms_repeat.log`, 00:52 to 04:53); `word` at e33de77, once, one thread. Nothing beside them.
**The container restarted** between 03:49 and 03:53 UTC, during form `modes`. It was resumed with the same command; `modes` started again from its beginning (it had no save yet),
the finished files were kept. **The processor changed with it:** box, sums and forms 1 to 7 on Intel family 6 model 207, the last three forms and `word` on model 167
(both AVX-512, 4 cores, 15 GB). The compiled library was rebuilt for the new one. All files match all the same.
numpy 2.5.3, scipy 1.18.1, Python 3.13.18, g++ 13.3.0.

## What this does not show
The same programs on the same settings: the words come out again, not that the programs or the label are right. Snapshots and sums are on this machine only.
