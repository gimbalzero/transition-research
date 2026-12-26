# Repeat of the words of the exact check on box D (Marguerita)

Status: **done**, 26 December, about 21:25 UTC. All four lines hold. Nothing differs.

## Lines, committed before any word was printed here (aceb613)
1. sha256 of the 1240 snapshots in order (command in `../audit_files.md`) against
   3ecfb82512ed71f89becb0198332c7d4deb422efb531cdc0094ea45375f52963: equal or not. If not, say so and go on.
2. Hash equal: every r and d of the words within 0.002 of `../logs/D_word.log`. Hash not equal: within the stated intervals; say which.
3. The three words are the same.
4. E1 to E6 hold as before.

No setting is changed and there is no second try with another one. `word` is run without `--low`.

## Outcome
1. **Equal** (1240 snapshots, 166232 steps).
2. **Holds:** `D_word_repeat.log` is the same as `../logs/D_word.log`, character for character, below the header line.
3. **Same:** waves misses here (d); waves and heights misses here (r and d); feeds uv not shown wrong here.
4. **Hold:** E1, E2, E3, E5, E6; E4's changes are the same.

Also: all 40 block sums and 10 form files match `../logs/D_sums.sha256` bit for bit. Here all blocks were made by one commit (7500659) without a stop;
the audit file says the first run mixed two and compared only one block.

## How, and what this does not show
D at 7694e8d (`D_made_repeat.log`), sums and forms with `tools/exact_check_chain.sh` at 7500659, four samplers (`D_forms_repeat.log`), `word` at 92a3279,
one after the other with nothing beside them. 4 cores (Intel, family 6 model 167, AVX-512), 15 GB, no swap; numpy 2.5.3, scipy 1.18.1, Python 3.13.18, g++ 13.3.0.
The same programs on the same settings: this shows the words come out again, not that the programs or the label are right. The first machine's processor type
wasn't recorded in the files I read. Snapshots and sums are on this machine only.
