Two separate reports follow; one hand-back is all I can send.

---------------- REPORT 1 ----------------

JUDGE REPORT  mode=GATE  item=B1D Launder-Sharma part 1  commit=456ed33c

**1. Equations: FROZEN WITH LIMITS**
- Damping functions, D, E and wall conditions match NASA TM-110446 and Hunsaker et al. The sink, jet, wake and mixing decay terms match my derivation.
- C1 = 1.44 is right. NASA's eq. 3.5 prints 1.45, but its own table on p. 84 gives 1.44 for this model. The page misses that.
- E with the normal derivative is what both written sources give, and it was fixed (29ff402) before any solve.
- **decides: "up to 0.30%" understates the choice.** My off-row annulus solves, first start, 800 intervals, tensor form against chosen form:

| radius ratio, R_b | inner C_f | outer C_f |
|---|---|---|
| 0.05, 5000 | −4.95% | −0.10% |
| 0.12, 8000 | −0.92% | −0.06% |

The inner-wall limit is 1%, so the reading can decide thin-annulus rows. State this, and print the tensor value beside every r-coordinate row, never scored.

**2. SPEC: FROZEN WITH LIMITS**
- Consistent with k-ω and SST: mean Coriolis only, shear-only production, same supersonic energy equation.
- **limits:** SPEC names k and ω only. The ε ambient, ε starts and this column need a recorded SPEC entry.

**3. Sink floors and march: FROZEN WITH LIMITS**
- Acceptable. Each floor moved a hundredfold in total changes results by at most 1.1·10⁻⁵%. The march changes only the path; both starts agree.
- **limits:** shown at one K, 400 intervals and the first ambient level only. From the sixth reduction the ambient k falls below the k floor. Print the accepted level; if it is six or more, the floor test must be repeated there.

**4. Owed before rows run**
- **decides: second code, 0.1%, off-row:**
  - every wall flow, sink and supersonic;
  - extremes: channel Re_τ near 200 and 4000, pipe near 2·10⁴ and 8·10⁶, annulus ratio near 0.03, Couette near 3500, Mach 3, sink K near 1.6 and 2.65·10⁻⁶;
  - free shear at r = 0.3, plus the jet and wake equations by manufactured solution.
- **decides:** runner tests (none exist), a lock naming "ke", and an adapter/publisher path. Hashes are in place.
- **limits:** calibration labels; the laminar check for this model, or a stated reason to inherit it.
- Held correction is done: largest 4.4·10⁻⁸ against 10⁻⁵.
- **minor:** the log shows 17 wall cases, not 19. The off-row guard tests exact equality, not 2%.

NOT CHECKED: the 1974 paper (not held); rough-wall literature; logs read, not rerun. No scored row, no scores file.

---------------- REPORT 2 ----------------

JUDGE REPORT  mode=GATE  item=B1D rotation columns difference check  commit=0bfc56a

VERDICT: FROZEN WITH LIMITS. The F3 rows may run once SST's run 2 is published and the launch permission names `sa_rc` and `sst_vrc`.

- **Deciding question: no further case is owed.** N was derived independently, and the codes agree in turbulence up to Ro 1.0 and N 0.7. That is enough for columns never scored.
- **limits:** every turbulent row above Ro 1.0 or N 0.7 must carry: "no turbulent two-code comparison at this rotation". An off-row case there would lift it. The turbulent/laminar status of such rows is likewise single-code.
- Names, labels, cause statement and SPEC section 7 are as ruled. `b1d_rc.py` is unchanged, and the solver hashes equal the main branch's.
- Extremes: 14 of 14, largest 0.0065%, laminar cases declared.
- Runner: separate records and run list, own permission names, cap 3200 fixed in the hashed file. 13 tests pass (rerun).
- **minor:** the cap was exercised only at 400, so the first capped record should be inspected before the rest are launched.

NOT CHECKED: extremes log not rerun; no row solved, no scores opened. Worktrees removed.

---

JUDGE REPORT  mode=GATE  item=B1D k-epsilon part 2  commit=f2cdfdf1

VERDICT: NOT TESTABLE at this commit; no launch ruling.
The false convergence is not confined to injection/suction. I found it independently in Couette-Poiseuille flow, where it changes the answer.

Against 9a4de317, only the F4 hold-back differs (runner, its test, one page line).

FINDINGS

1. **decides: false convergence in CPQS (near-zero-stress wall).** Off-row, Re 4500, P 0.0041, 800 intervals, start x1. "FPG" is the friction-carrying wall, "APG" the near-zero-stress wall.

| Starting u_tau, FPG / APG | Re_tau | Newton correction | Largest eps residual |
|---|---|---|---|
| 0.09 / 0.09 | 397.772 | 4e-9 | 4e-14 |
| 0.09 / 0.003 | 398.783 (+0.25%; limit 0.1%) | 2e-9 | 8e-3 |

   - In the false state k is about 1e-12 near the APG wall, and the k difference step is up to 6 times k. The solver still reports "converged".
   - Start x10 at 400 intervals is also false: eps residual 2e3, correction 2e-10.
   - At Re 9000 the same start x10 failed to converge on 400 and 800.
   - My own solver gives 397.755 from six starts.
   - So neither "converged" nor the held-row check is evidence at this hash.

2. **decides: starts.**
   - Two walls with their own values: annulus, curved channel, KKH, and Corenflos where both walls are scored.
   - Not so for 6 rows, where the scored wall's value is copied to the other wall although the source files give one:
     - five CPQS rows: `data/couette_poiseuille_cpqs/README_source.txt`, tau_APG/tau_FPG;
     - Corenflos intermediate: `corenflos_cases.dat`, 0.036 against 0.141 m/s.
   - `solver_equations.md` choice 10 allows copying only where there is "no reference value". SPEC section 4 asks for that wall's value.
   - The copying is in the shared `b1d_rows_map.start_guess`. It hid finding 1.
   - The rotating channel uses the rms of both walls on a half domain (choice 8). This is `minor` here: the model has no rotation term, so both walls are equal.

3. **limits: second code.**
   - Numerics are independent: spectral elements, ln k and ln eps.
   - Equations are not independent of the page. It was written from the page, so it repeats any page error.
   - My own finite-volume solver, which imports nothing from the repository, agrees:

| Off-row case | Mine | First code | Second code |
|---|---|---|---|
| Couette Cf | 0.0040934 (extrapolated) | 0.0040939 | 0.0040938 |
| Annulus 0.3, inner / outer | 0.0072159 / 0.0062825 | 0.0072162 / 0.0062827 | 0.0072159 / 0.0062825 |
| Annulus 0.03, inner / outer | 0.0111578 / 0.0062718 | 0.0111582 / 0.0062720 | 0.0111580 / 0.0062718 |

   - **Free mixing remains evidence.** With no floors I get S 0.070763. The second code gives 0.070763. The first gives 0.070757, and 0.0707625 on 3200. The floors must be stated on the page.
   - Jets and wakes are single-code.

4. **limits: runner.**
   - The plan covers every row once except the two F4 rows. Records are one per case, so two-wall cases hold two rows. The 13 rough rows get "cannot run" answers.
   - An existing record is skipped without checking its source hash, so the new hash needs a fresh `--out`.
   - `e_tensor` stores a bare value from one start, with no laminar or convergence label.
   - F4 will read "not run", so F4 gets no family score.
   - The six runner tests pass.

**What the reader and page must do**
- Everything on my 74e7983e list.
- Show agreeing second-code evidence per flow in a form the scorer accepts; otherwise single-code rows read "not run".
- Keep rough rows as "cannot run" answers, not absent ones.
- Particular to this model:
  - tensor-E value beside each row solved in r;
  - ambient level, and floor test if reached, on sink rows;
  - "no rotation term";
  - calibration "unverified";
  - primary paper not read;
  - F4 reason.

**What the new hash must show**
1. The equation residual, evaluated directly and scaled locally, printed and limited for every accepted grid, check solve and finer grid. It must not use the Jacobian.
2. The held check rejecting stored false states: the F4 one and the CPQS one above.
3. The step limit covering k and eps on every flow, with an off-row check that it does not move good solutions.
4. CPQS and Corenflos off-row from each wall's own value, both starts, going on to at least 3200 intervals.
5. All comparison, status, manufactured-solution and sink logs rerun at that hash. F4 off-row settled in both codes, or still held.

**Also check:** the frozen k-omega and SST solves use a similar step for k (scaled with the field's maximum) and the same held check. I did not test whether they are affected.

MAY CLAIM: the page's equations are reproduced by three discretisations on the cases above.
MAY NOT CLAIM: that any status or "converged" at f2cdfdf1 is verified.

NOT CHECKED: no committed log was replayed; `test_b1d_ke.py` was not run. My own solver did not cover supersonic, sink, rotating pipe, curved channel, jets or wakes. My solver and outputs are not committed. No row was solved.


---

JUDGE REPORT  mode=GATE  item=B1D side columns, matrix guard and residuals  commit=723cddba

VERDICT: FROZEN WITH LIMITS. **Both parts may be repeated once at 723cddba. The other parts stay at 214ddad.**

**1. Guard**
- **decides:** It does what SPEC section 4 asks. A numerical breakdown is a failed iteration on that grid, and the doubling goes on. Memory and other errors still end the run.
- **limits:** "Bit-identical" holds only where no matrix has a non-finite entry.
  - In my test SuperLU raised "exactly singular" on a NaN, but returned a finite answer on an infinite entry. So 214ddad could step through such a matrix, and its Newton-correction check could look small.
  - The guard did not fire in the six logged runs or in my off-row SST-VRC solves. Only the unit tests (9 pass) exercise it.
  - Label the other parts "solved without the guard".
- **limits:** Section 10 covers part 005 only and speaks of "the single part". Part 013 must be added before its repeat.
- Repeat each part whole, keep the failed events, and print the outcome whatever it is.

**2. Residuals**
- **decides:** No sign of false convergence. The 15 are round-off swirl: |w| is at most 2e-21 of |u|, and the other unknowns are solved to 2.3e-9. The logged FAIL rightly stays.
- For SST-VRC on the rotating channel nothing was checked, because nothing converged.

**What the table may say of such rows**
- "Not converged to 3200 intervals; SPEC's 25600 not tried", with no value or error.
- It may add: "off the rows, at Ro 1.0 and 2.2, a second code does not converge either, though it does without the correction".
- Not "fail", not SPEC's "unconverged", and not "no solution exists".

**Late commit (540d7061):** `minor`. It changes only the control, not the criterion or the SST-VRC solves. The page discloses it, but the order rests on the helper's word.

NOT CHECKED: the two failed parts, any record, and replays of the logs. Neither off-row case I tried reproduced the breakdown.



---

JUDGE REPORT  mode=GATE  item=B1D baseline k-epsilon, second gate  commit=c75d57e3

VERDICT: FROZEN WITH LIMITS. **Launchable on the 99 wall rows, with F4 left out and labelled.** Free shear (F7) is not in this launch. My previous gate was at f2cdfdf1; I have no ruling on e26933ff.

**1. Can an unsolved state still pass? I found none.** Off-row, all wall flow types except F4.
- **decides:** 135 accepted solves (both starts, 200 to 1600 intervals): my own full correction is at most 4e-8 and moves outputs by at most 1.3e-8.
- **decides:** I planted near-zero k and eps beside walls in nine flows, 46 trials. Each was refused or returned to the right answer (within 2e-9).
- The trial runs through runner and reader. The 18 k-epsilon tests pass. The `mms`, `published`, `walls` and `sinkfloor` logs replay OK.

**2. Limit and fallback**
- **decides:** 1e-4 is well placed. Genuine states measure at most 4e-6, false ones 0.57 to 1. When I disturbed good solutions up to the limit, outputs moved at most 1.6e-5, below the 1e-4 allowed for the tolerance check.
- **limits:** The repository cannot show that the limit and fallback came before the reruns. Code, limit and logs share one commit (6de8da5). The wide gap makes this harmless.
- **decides:** The fallback opens no way round: it ends in the same residual test. With the coupled march switched off, all 15 solves I completed gave the same answers (2.4e-11).

**3. F4**
- Yes, the other rows may run. The runner excludes F4, and the reader prints "not run: not verified" with the reason. F4 then has no family score.
- I opened nothing of its rows.

**4. Row data in solver settings: none found**
- The k-epsilon run list is empty, and settings were argued on off-row cases.
- Reference friction velocities enter only the starts, as SPEC asks. All six corrected two-wall cases match their rows.
- The rotating channel still starts from the rms of both walls: `minor`, since its walls are equal in this model.

**Other findings**
- **limits:** The reader marks free-shear and F4 flows "pass" on checks 1 and 2, citing wall logs. For free shear that is the wrong evidence. The page must not be quoted that way.
- **limits:** The reader does not check that the comparison log's source hash matches the records. It matches now.
- `minor`: after a resumed part, the residual table omits solves loaded from disk.

**Conditions**
- Permission naming c75d57e3, "ke" and a fresh `--out`. Any source or tool change needs a new check.
- Held rows go to the judge blind, before any value is opened.

MAY NOT CLAIM: independence from errors in the model page (the second code was written from it); unseen calibration; anything on F4 or F7.

NOT CHECKED: `status`, `compare`, `old_states`, `transpiration` and second-code logs were read, not replayed. My runs stopped at 1600 intervals. Planted states were not tried on sink, Couette or rotating flows. No row was solved.



---

JUDGE REPORT  mode=GATE  item=RC matrix guard, third part  commit=723cddba

VERDICT: FROZEN WITH LIMITS. **008 may be repeated once at 723cddba, if its failed event meets the rule below.**

- **limits:** I cannot confirm the event. The committed `rc_runs.jsonl` is empty on both branches.
- **decides:** The text matters. "Factor is exactly singular" was already handled at 214ddad; only "failed to factorize matrix" escaped.
- **Correction:** the guard makes no finite step. It turns the error into a failed iteration on that grid.

**General rule, from now on.** Every part, past or future, must be repeated once if:
- it ran at 214ddad and left no record;
- its event is "failed", fault = false, with `RuntimeError: failed to factorize matrix`.

Repeat it whole at 723cddba, keep the failed event, open no value first, and publish whatever results. For 008 that may be "unconverged", since 25600 is the last grid. A second breakdown stays "not finished". Any other error comes to the judge.

Commit the run list before the repeat.

NOT CHECKED: the run list, any record.

