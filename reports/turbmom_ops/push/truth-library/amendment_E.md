# Amendment 1 to the plan: box E on its own machine (Bertrand, 26 December, written with A at t = 35 and no average of any run read)

**Why.** The runs cost more than planned (about 700 steps per unit time, not 400; the machine 15 to 20% slower). After C, box E would end past 27 December, 07:00 UTC, and C3 would drop it.
E is the test of "the box props the flow up", so Ada wants it on a second machine, with the 07:00 line unmoved.

**What changes: three things.**
1. **When.** E runs beside A, B and C, not after them. It no longer waits for A's extension or a finer run.
2. **From what.** A's snapshot at **t = 40** (`snap_00160.npz`, the first step at or past 40), fixed now, before A gets there and whatever it looks like. A need only be settled, not finished.
3. **How the state travels.** The snapshot is 12 MB, over our limit for git. `tools/chdns_pack.py` rounds each wave to 2^-9 of the rms of its basis function and packs it: 4.4 MB, committed as `start_E.xz` with both hashes.
   Tried on A's snapshot at t = 34.25: U unchanged, no stress moved by more than 1.4e-4 of its largest value (ww; the others 5e-5 or less). **So "A's profiles to round-off" (C3) now reads: to round-off of the packed state, which has A's
   to 5e-4.** Pack prints that difference; above 5e-4 it isn't sent. The noise added next is 1% of the rms velocity, far more than the rounding.

**What stays.** Box 8 pi x 4 pi, waves 0..127, +-127, degree 96, seed 13, noise 1%, step rule 0.7, snapshots every 0.25, 10 thrown away + 40 averaged, the drift rule, block intervals (C1), row guard and published-data rule (C3), allowed use (C4).

**Commands on the second machine** (first `python -m pytest tests/test_chdns.py`, all must pass there):

    python tools/chdns_pack.py unpack reports/turbmom_ops/push/truth-library/start_E.xz runs/chdns/A40.npz
    python tools/chdns_tile.py runs/chdns/A40.npz runs/chdns/E0.npz --seed 13        (writes nothing unless the profiles match to round-off)
    OMP_NUM_THREADS=4 tools/run_resumable.sh runs/chdns/E runs/chdns/E.log runs/chdns/E/ckpt.npz -- python tools/chdns_run.py runs/chdns/E --Lx 8 --Lz 4 --Kx 127 --Kz 127 --N 96 --T 50 --seed 13 --start runs/chdns/E0.npz
    python tools/chdns_stats.py runs/chdns/E E --t0 10        (only after A has passed M1, M2 and M4)

**Clock.** 1.22 s x 700 x 50 = 12 hours at the speed timed alone, 14 at today's slower speed. At t = 2 the end is projected from the measured speed; if it is past 07:00 UTC, E stops there, unread. If it is still
running at 07:00, it stops, unread. Averaging takes the time after that and has no part in the choice.

**Reading, fixed now.**
- If A fails M1, M2 or M4, E is dropped unread. If A is 'not converged' or 'not settled', E is read and carries A's label.
- **E must have forgotten that it is A four times over.** Waves with odd l or odd kx number don't exist in A; they start from the noise. Their share of the swirl energy (from the spectra, all heights) must agree between t 10 to 20 and t 20 to 50
  within the joint 95% interval, by the drift rule. If not, 10 more are thrown away, once; if it still drifts, the comparison is called undecided. Without this, E could agree with A only because it is a copy.
- E gets M1, M2 and M6 printed. Against A, the quantities and heights of M3: **difference and whole joint interval inside 2%: "the box of A is not seen to matter here"; whole interval outside 2%: "it matters";
  otherwise undecided.** Forty time units may leave rms values undecided; that is then said, and E is not extended.
- E can't show motions longer than 8 pi half gaps, and a 'not seen to matter' covers only the averages compared.
