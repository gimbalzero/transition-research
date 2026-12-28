# The twin run's program (Adalheid, 28 December 2026). Third gate's changes made; short check pending; nothing has run at Re_tau 120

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

## Changes after the third gate ([report](../../judge/push_first_wall_test_gate_3.md))
- **A.** Spin-up, and the first 50 units of every run, at the smaller of .00125 and the net's step.
- **B.** Not finite, or E > 1e6: "BLEW UP", not a death. It marks the run directory (`blown`): no further run, step test, pilot or reading until a judge has seen it. Runs already going finish. A blow-up at a step on trial in the step test does the same.
- **C.** The step is accepted on settled exact and twin states (5x5, N, B: exact). A spin-up that dies is followed by the next start; none left, or no step down to .000625 passes: the net is out, "no step".
- **D.** The lived-time word, in the lines and in `read.py.txt`. Lived time is counted in samples of .5.
- **E.** No twins on N, B or 5x5, no F10. T for 5x5, N and B from the exact scatter counted twice.
- A kill between the two renames of a save: both files are deleted and the run starts again.

**Added checks** (in the log): a forced blow-up is not a death and stops the phase; D on made-up lifetimes; starts at Re_tau 90 with step x carrying speed as at 120 (h = .00125 x 50/35, 50 units; kinds random, rolls, blunted; E1 on every net, T on 7, 9, D, F5 on 7, 9).

**One line of the added checks fails, and is left failing:** none of the 33 starts blows up, but the 24+24 twin's blunted start *dies* at 23 units. At half that step it dies too (22.5), so it isn't the step; at Re_tau 90 in this box a field can die. At 120 a spin-up death takes the next start (C); a death in the pilot or production is counted as the lines say.

## Choices the lines don't force (for the judge)
1. **D has no E2 or F5:** it takes 7x7's must-pass and must-fail.
2. **5x5** has no twin now: E1 and E2 only, for the must-pass record and E1 against N.
3. **Twice the width (B):** Lz = pi with k_z to 6, so the shortest wave is 7x7's.
4. **16+16, 24+24:** `chdns` degree 19, 27 (16 v and 17 eta motions; 24 and 25).
5. **Starts:** random coefficients on every wave, decay exp(-motion/3); E = int <u_i u_i> = 10 (random), 3 (rolls), 30 (blunted).
6. **Samples** every .5; a run is dead if E < .1 at a sample.
7. **Step:** spin-up 100 units at h = .00125 (guard on its second half); change = |value at h / value at h/2 - 1|; all states tried must pass.
8. **Pilot:** one-way F test on bulk speed, three kinds, per exact and per twin; scatter from the settling time to 300.
9. **Length:** T = window x (var exact + var twin, or twice var exact)/6 x (2/.0025)^2, up to the next 10, in 500 to 1500. Production averages from settle to settle + T.
10. **Test:** V is numpy's linear 95th percentile of all 462 values, the true one among them; "largest" means above each of the other 461.
11. **F5** runs by `chdns`' class weights (checked equal to the factor trio by trio).
12. **Reported by band:** the band's part of d (they add up to d) and of each energy.
13. **Guard:** bulk speed averaged over the window. A stop, or a comparison the guard can't make, deletes the state and stops the net.

## To know before the word
- **The step will likely be below .005** (dry runs at other speeds: .0025 to .000625); the gate expects small nets to pass at .005 to .0025.
- **The check against the copies** passes at h = .000125 (1e-5 to 9e-4). At h = .001 the gap is .44 in the whole state and .04 in the mean: the step error of `chdns` over one time unit, falling at least 8 times a halving.
- **Dry run of the whole chain** (Re_tau 75, durations cut to 1/50, its numbers unopened): every phase and the reading ran; no crash. In its 34-unit production some runs died on every small net, exact ones too. The real pilot is 300 units and production up to 1700, so a net can pass the pilot and still be lost to one exact death in production; the lines then give counts only.
- **Dry run of the changed chain** (same settings, numbers unopened): spin, step, pilot, length, production and reading all ran; no crash, no blow-up, no guard stop.
- **Cost** is well under the first estimate of 70 core hours with the N twins gone; not re-timed.

## Released (28 December, on the coordinator's word)
`cleared.txt` holds the sha256 of `hashes.txt` (commit 2d1ee0f). Status: [status.md](status.md). On the failing check line: a death that depends on the sign draw (judge: two of four draws die at 90, the exact flow lives); no start blows up.
