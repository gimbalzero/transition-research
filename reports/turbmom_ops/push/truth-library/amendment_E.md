# Amendment 1 to the plan: box E on its own machine (Bertrand, 26 December, written with A at t = 35 and no average of any run read; frozen with conditions E1 to E5 by Theodric, `judge/push_truth_library_box_E_gate.md`, built in below word for word)

**Why.** The runs cost more than planned (about 700 steps per unit time, not 400; the machine 15 to 20% slower). After C, box E would end past 27 December, 07:00 UTC, and C3 would drop it.
E is the test of "the box props the flow up", so Ada wants it on a second machine, with the 07:00 line unmoved.

**What changes: four things.**
1. **When.** E runs beside A, B and C, not after them. It no longer waits for A's extension or a finer run.
2. **From what.** A's snapshot at **t = 40** (`snap_00160.npz`, the first step at or past 40), fixed now, before A gets there and whatever it looks like. A need only be settled, not finished.
3. **How the state travels.** The snapshot is 12 MB, over our limit for git. `tools/chdns_pack.py` rounds each wave to 2^-9 of the rms of its basis function and packs it: 4.4 MB, committed as `start_E.xz` with both hashes.
   Tried on A's snapshot at t = 34.25: U unchanged, no stress moved by more than 1.4e-4 of its largest value (ww; the others 5e-5 or less). **So "A's profiles to round-off" (C3) now reads: to round-off of the packed state, which has A's
   to 5e-4.** Pack prints that difference; above 5e-4 it isn't sent. The noise added next is 1% of the rms velocity, far more than the rounding.

4. **The drift rule, for E only.** The plan compares the first quarter with the rest. A quarter of 40 is 10, too short for the four blocks C1 asks for: the rule could never have answered. For E it compares the first half with the second.

**What stays.** Box 8 pi x 4 pi, waves 0..127, +-127, degree 96, seed 13, noise 1%, step rule 0.7, snapshots every 0.25, 10 thrown away + 40 averaged, block intervals (C1), row guard and published-data rule (C3), allowed use (C4).

**Commands on the second machine** (first `python -m pytest tests/test_chdns.py`, all must pass there):

    python tools/chdns_pack.py unpack reports/turbmom_ops/push/truth-library/start_E.xz runs/chdns/A40.npz
    python tools/chdns_tile.py runs/chdns/A40.npz runs/chdns/E0.npz --seed 13        (writes nothing unless the profiles match to round-off)
    tools/run_resumable.sh runs/chdns/E runs/chdns/E.log runs/chdns/E/ckpt.npz -- env OMP_NUM_THREADS=4 python tools/chdns_run.py runs/chdns/E --Lx 8 --Lz 4 --Kx 127 --Kz 127 --N 96 --T 50 --seed 13 --start runs/chdns/E0.npz
    python tools/chdns_stats.py runs/chdns/E E --t0 10; python tools/chdns_boxes.py A E --marks A_marks.log --run runs/chdns/E        (both only after A has passed M1, M2 and M4)

**E1, before the start.** "Before E starts: the hash of start_E.xz is the same on both machines; the five tests pass there; chdns_tile.py prints 'less than 1e-12' and 0.0; at least 12 GB of disk are free. If pack prints more than 5e-4 at
9 bits, the same snapshot is packed once more with --bits 10, and the limit stays; if it is still above, E isn't sent."

**The start, made 26 December, 08:50 UTC** from A at t = 40.0009, 9 bits: stresses moved by at most 9.4e-5 (ww), the others 4.1e-5 or less, U not at all. Unpacked and tiled here: 'less than 1e-12' and 0.0.

    start_E.xz        4383032 bytes  sha256 30dfe86892f90f0923f57df0cee0ab58197a7d29d562a1f8c934d4b32238ce14
    snap_00160.npz    (not in git)   sha256 7860f941074a67390da8a4df11f4837180d5c5345efe9dffc7a50b979af22058

**Clock.** 1.22 s x 700 x 50 = 12 hours at the speed timed alone, 14 at today's slower speed. At t = 2 the end is projected from the measured speed; if it is past 07:00 UTC, E stops there, unread. If it is still
running at 07:00, it stops, unread. Averaging takes the time after that and has no part in the choice.

**Reading, fixed now** (`tools/chdns_boxes.py`; every word it can say is tried on made-up data in `tests/test_chdns_boxes.py`).
- If A fails M1, M2 or M4, E is dropped unread. If A is 'not converged' or 'not settled', E is read and carries A's label.
- **E must have forgotten that it is A four times over.** Waves with odd l or odd kx number don't exist in A; they start from the noise, at a share of about 1e-4. **E2:** "Their share of the swirl energy, averaged over each of the four
  blocks of 10 time units from t = 10 to 50, must be at least 0.65 (full forgetting gives 3/4 less what is really alike half a box apart). For E's halves test the interval from blocks of 5 is not doubled; it is printed for the share and
  the bulk speed. If a block is below 0.65, or either one drifts, the comparison is undecided. 'None seen' is never quoted as proof that E is settled." My first form of this test could not fail on a steady drift; Theodric showed it.
- **E3:** "The program that prints M1, M2, M6 of E and the words of the comparison is committed before any average of A or E is read. Every quantity gets its own word. For the whole: 'it matters' if at least one is wholly outside 2%, and
  they are named; 'not seen to matter' only if all are inside with their whole joint intervals; otherwise undecided. All rows are printed."
- **E4:** "The rms values of A against E are taken about the average over plane AND time (C2). Both kinds are printed; if they give different words, that quantity is undecided."
- **E5:** "If M4 of A is undecided, E is read and carries that label. If E fails M1, the comparison is undecided; if E fails M2, nothing of E is used until the cause is found, repaired and judged. A means A from t = 10 to its last time under
  the plan's rules, its extension included if M6 calls for one; the comparison is made once, after that."
- **Words allowed.** Not seen to matter: "Between 4pi x 2pi and 8pi x 4pi, no compared average at Re_tau 150 moved by more than 2%, intervals included"; not "large enough", nothing on spectra, budgets, longer motions, other speeds, C or D.
  It matters: "These averages (named) differ by more than 2% between the two boxes; A carries that beside every use"; no cause, and not "E is right". Undecided: "Forty time units can't tell"; not "agrees within the errors".
  E is never extended, never "converged", never support for an idea.
