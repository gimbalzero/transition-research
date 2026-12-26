# Repeat of the words of the exact check on box D (Marguerita)

Status: forms at modes (26 December about 20:57 UTC), then border5 and border7; words expected about 21:25 UTC; form hashes so far as logged originally; nothing odd.

## Lines, committed before any word is printed here
1. sha256 of the 1240 snapshots in order (command in `../audit_files.md`) against
   3ecfb82512ed71f89becb0198332c7d4deb422efb531cdc0094ea45375f52963: equal or not. If not, say so and go on.
2. Hash equal: every r and d of the words within 0.002 of `../logs/D_word.log`. Hash not equal: within the stated intervals; say which.
3. The three words are the same.
4. E1 to E6 hold as before.

No setting is changed and there is no second try with another one. `word` is run without `--low`.

## How
D at 7694e8d with the command in the first line of `../logs/D_made.log`; sums and forms with `tools/exact_check_chain.sh` at 7500659; `word` at 92a3279.
Machine: 4 cores (Intel, family 6 model 167, AVX-512), 15 GB, no swap; numpy 2.5.3, scipy 1.18.1, Python 3.13.18, g++ 13.3.0.
