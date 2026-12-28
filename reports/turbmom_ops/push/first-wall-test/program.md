# The twin run's program (Adalheid, 28 December 2026). Unjudged; nothing has run at Re_tau 120

Lines: [twin_lines.md](twin_lines.md). Hashes: [hashes.txt](hashes.txt). Check log at Re_tau 90: [checks.log.txt](checks.log.txt).

| File | What |
|---|---|
| `signed.c.txt`, `twin.py.txt` | the signed term (C, through `chdns`' `nonlinear` hook; `chdns.py` unchanged), nets, starts, sums, profiles |
| `run.py.txt`, `drive.py.txt` | one run (resumable, guarded, prints only done / died / stop); all runs of a phase, four at once |
| `step.py.txt`, `pilot.py.txt` | the step test (relative changes only); scatter, yes/no, deaths, settling time and length |
| `read.py.txt` | the one reading; refuses until every run is in, and a second time |
| `checks.py.txt`, `hashes.py.txt`, `common.py.txt` | checks; hashes; loading |

## Order, after the word
`cleared.txt` = sha256 of `hashes.txt`; without it, or if a file differs, nothing runs at 120. With `WT_RE=120`:
`drive.py.txt spin`, `step.py.txt` (writes `step.json`), `drive.py.txt pilot`, `pilot.py.txt` (writes `length.json`), `drive.py.txt prod`,
`hashes` of the sealed files pushed, `read.py.txt`. Drives go through `tools/run_resumable.sh`. Sealed files stay outside the repository.

## Choices the lines don't force (for the judge)
1. **D has no E2 or F5:** it takes 7x7's must-pass and must-fail.
2. **5x5 has no F5:** its numbers are reported with "no word".
3. **Twice the width (B):** Lz = pi with k_z to 6, so the shortest wave is 7x7's.
4. **16+16, 24+24:** `chdns` degree 19, 27 (16 v and 17 eta motions; 24 and 25).
5. **Starts:** random coefficients on every wave, decay exp(-motion/3); E = int <u_i u_i> = 10 (random), 3 (rolls), 30 (blunted).
6. **Samples** every .5; a run is dead if E < .1 (or not finite, or over 1e6) at a sample.
7. **Step:** spin-up 100 units at h = .0025 (not itself tested; guard on its second half); change = |value at h / value at h/2 - 1|; exact and twin must both pass; no h below .000625.
8. **Pilot:** one-way F test on bulk speed, three kinds, per exact and per twin; scatter from the settling time to 300.
9. **Length:** T = window x (var exact + var twin)/6 x (2/.0025)^2, up to the next 10, in 500 to 1500. Production averages from settle to settle + T.
10. **Test:** V is numpy's linear 95th percentile of all 462 values, the true one among them; "largest" means above each of the other 461.
11. **F5, F10** run by `chdns`' class weights (checked equal to the factor trio by trio).
12. **Reported by band:** the band's part of d (they add up to d) and of each energy.
13. **Guard:** bulk speed averaged over the window. A stop, or a comparison the guard can't make, deletes the state and stops the net.

## To know before the word
- **The step will likely be below .005** (dry runs at other speeds, made-up short states: .0025 to .000625). Cost then about 4 to 8 times `twin_lines.md`'s step; the signed term in C is about 20 times faster than its estimate, so wall time is still hours.
- **The check against the copies** passes at h = .000125 (1e-5 to 9e-4). At h = .001 the gap is .44 in the whole state and .04 in the mean: the step error of `chdns` over one time unit, falling at least 8 times a halving.
- **Dry run of the whole chain** (Re_tau 75, durations cut to 1/50, its numbers unopened): every phase and the reading ran; no crash. In its 34-unit production some runs died on every small net, exact ones too. The real pilot is 300 units and production up to 1700, so a net can pass the pilot and still be lost to one exact death in production; the lines then give counts only.
- **Cost if the step comes out as in the dry run:** about 70 core hours (my estimate from single timings), against 40 in `twin_lines.md`; on 4 cores about 18 hours.
- The pilot runs 6 twins on N (21x21), as the lines say, though no line uses them; they are its dearest runs.
