JUDGE REPORT  mode=GATE  item=B1D SSG/LRR-omega wall rows  commit=6eaf39fa
VERDICT: NOT TESTABLE for rotating channel and rotating pipe until finding 1 is settled. FROZEN WITH LIMITS for channel, pipe, Couette and curved channel.

FINDINGS
1. **[decides] The laminar test has two definitions.** Page section 3: the laminar test uses nu_t = k/omega. Section 5 and the code use shear stress over strain rate. My off-row solves (200 cells):

| case | shear nu_t/nu | k/(omega nu) |
|---|---|---|
| channel Re_b 40000, Ro 1.6 | 0.63 | 49 |
| same, Ro 2.0 | 0.11 | 7.8 |
| pipe Re_b 150000, N 1.4 | 0.33 | 59 |

 One definition says "laminar" (a fail whatever the error), the other "turbulent". Rows at Ro 1.5-2.7 and N 2-4 may turn on it. It must be fixed before they run, and stated in SPEC for stress models.

2. **[limits] A failed solve leaves no evidence.** The record says only "iteration did not converge". A solver failure and dying turbulence look alike.

**1. Earlier conditions:** met, except two-code agreement near Ro 2.5 and N 3, where there is no converged state to compare. Text-only code: six cases within 2.8e-5 (log read). I found both codes converge and agree within 1.1e-4 at Ro 1.6, Ro 2.0 and N 1.4 (400 cells), so the page's "unconverged, not laminar" is too general. My runs are not committed: until such cases are, rows above Ro 1.0 or N 0.7 carry "no two-code comparison at this rotation".

**2. Runner:** yes. Permission, hashes, lock and separate run list work; 9 tests pass. Published options, grids, starts and stopping follow SPEC section 4. minor: 39 row cases, not 45 (six are trials).

**3. Held correction:** acceptable. Local k with a 1e-6 floor matches SPEC's scale for k. Planted errors were caught: 1e-4 of k in one wall-cell stress gave 2.4e-5; 1e-4 in omega or U gave 1e-4. It tests only whether the discrete equations are solved, not a wrong branch or wrong equations.

**4. "Unconverged":** fair. SPEC's "laminar" needs a converged solution, and both statuses count as fail, so no model gains. The row must also print the last k, nu_t/nu and distance from laminar friction, and may not be called a solver failure or a laminar prediction without them.

**5. SPEC text:** my wording, correctly inserted; eddy-viscosity models' scoring is unchanged. Missing: a section 12 entry for this change, this column in section 7, and the laminar definition.

**6. In parts:** allowed. SPEC scores each row once; it does not require one launch.
- Now: channel, pipe, Couette, curved channel, once finding 2's outputs are recorded (that changes the hashed files).
- Rotating flows: after finding 1.
- Rough walls: nothing to run, "cannot run".
- Others: SPEC does not require a second code for them; without one they are "single-code". They still need a runner.
- Keep values unopened until all parts are in. Solver and settings stay identical, or the finished parts are rerun. F1 and F2 get no family score before then.
- I found no reader for this record format in the publishing or adapter tools; it must be frozen before values are opened.

NOT CHECKED: extremes and comparison logs not reproduced (my rerun of the comparison timed out); N 2.2 and above not finished; second code not audited line by line. No row solved, no scores opened, worktree removed.

---

**Coordinator's decision on finding 1 (2026-12-22, before any row was solved with this model).** A model that transports the stresses is laminar if its
largest k/(ω ν) is below 1. The test asks whether turbulence has died; strong rotation can suppress the shear stress while turbulence lives, and the
row's error limit judges that. The shear ratio is printed beside. Eddy-viscosity models are unchanged. The amendment goes to the judge with the new hash.
