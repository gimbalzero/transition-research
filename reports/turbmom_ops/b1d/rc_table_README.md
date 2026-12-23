# Reading the side-column table ([rc_table.md](rc_table.md))

Audit (judge, at e00f653): **upheld with limits**, [`../judge/b1d_rc_audit.md`](../judge/b1d_rc_audit.md). The table is a
faithful, reproducible reading of the sealed records; its S-A-RC misses belong to the model as NASA's page states it. The
table and its script are not edited. Read it with this page. **The equation residual of these rows has not been read by
anyone.**

## Rows by status (54 row records, 27 per column; not a score)

| column | inside the limit | outside | laminar | unconverged | not converged to 3200 |
|---|---|---|---|---|---|
| S-A-RC | 0 | 20 | 7 | 0 | 0 |
| SST-VRC | 1 | 9 | 2 | 3 | 12 |

## What the table's labels get wrong

- **"Laminar: the correction removes the turbulence here; no turbulent answer to compare."**
  - Wrong for the rotating channel at Ro 2.1 and 2.7: the DNS is itself nearly laminar there (mean Re_tau 319 and 301
    against a laminar 300 at Re_b 30000, `data/rotating_channel_dns/brethouwer2017_table1.dat`).
  - "Removes" is too strong where some eddy viscosity remains (S-A-RC channel at Ro 2.1 and 2.7, SST-VRC pipe at N 2).
  - It is apt for S-A-RC on the pipe at N 2 and N 4 and for SST-VRC at N 4: the eddy viscosity has vanished while the
    reference is turbulent.
  - S-A-RC on the pipe at N 1 has a second state that both starts missed (judge's audit, finding 3). Both states count
    as laminar, so the status stands; agreement of the two starts did not show uniqueness there.
- **"Unconverged" for SST-VRC on pipe N 1 and curved channel R3 (both walls)** describes our two starts and our
  iteration, not the model. Started from elsewhere, the judge found converged steady turbulent states for all three
  rows, and R3 may have more than one. Those were screens: no number of theirs is a result, and the status stands under
  SPEC.
- **Convex R3, the two finer-grid labels** read like a contradiction. The accepted pair is start 2 on 800/1600
  intervals. Grids 3200, 6400 and 25600 failed; grid 12800 converged and moved 0.35 %, against a 0.1 % limit. "Possibly a
  coarse-grid state" is supported.
- **One convention matters for the S-A-RC channel rows:** `S~` is built on the relative vorticity
  ([baseline_rc.md](baseline_rc.md) section 3, choice 2). NASA's page does not settle it for `S~`. The published Shur
  curve supports the choice made.
- "fail" (the parents' published word) and "outside the limit" (the side columns') stand side by side; they are not two
  scores to compare. The one "inside the limit" (SST-VRC, pipe N 0.25) is not a pass.

## What may be said (judge's words)

- "S-A-RC as given on NASA's page, with S-tilde on relative vorticity, solved in 1-D: every row where it stays turbulent
  (20 of 27) lies outside the row's limit, by 2.8% to 45%. Independent solvers reproduce these values."
- "It is laminar on 7 rows. On the three pipe rows (N 1 and above) the reference is clearly turbulent. At Ro 2.7 the DNS
  is itself within about 1% of laminar."
- "SST-VRC gives ten turbulent values, one inside its limit. It gives no converged answer from our starts on 15 rows and
  is laminar on 2."
- As a yardstick for version 2: "Both corrections respond in the right direction on the turbulent rows, but not by the
  right amount."
  - In the pipe, S-A-RC falls too fast with N: -7%, -33%, then laminar at N 1.
  - On the convex wall the error runs from +14% (R40.5) to -45% (R3) for S-A-RC, and from +18% to -13% (R6) for SST-VRC.
    It crosses zero on the way, so a small error at R10 is a crossing, not accuracy.
  - On the concave wall both stay low, by 8% to 21%. Dean cells are missing there.

## What may not be said (judge's words)

- That S-A-RC "misses every row", or "removes the turbulence" at Ro 2.1 and 2.7, or fails there.
- Any score, count of passes, mean or rank, or "better than S-A or SST".
- That SST-VRC has no solution, or that its 15 rows are misses of some size.
- That rotation corrections fail in general, or anything about Smirnov and Menter's strain-based model.
- That beating these columns shows version 2 is right, or that matching them is a target. They are published attempts,
  not data.
- That the N 0.25 row validates SST-VRC.
- The judge's screen numbers (findings 2, 3 and 5) as table values. They are not in a committed log.
