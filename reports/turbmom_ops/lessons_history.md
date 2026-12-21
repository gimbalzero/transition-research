# Process lessons: dated history

Archive, not instructions. The rules drawn from these entries are in [lessons.md](lessons.md); where the two differ,
that file holds. Numbered lessons keep their numbers because other files cite them.

1. **Usage-limit stalls dominate long runs** (Results 57, 58, 60: 4-5 h wall for 1-2 h of work).
   Change: sessions commit and push intermediate state at each phase. The parent checks children whenever a limit
   resets and resumes them at once.
2. **Going idle while a background job runs loses the job** (Result 60: "harness run in progress", then idle).
   Change: the brief says never end a turn with a job running; use Monitor or a blocking wait.
3. **Plan-index merge conflicts** happen whenever two results run in parallel (Results 58, 59, 60).
   Change, from Result 64: sessions do not edit the plan index. They put their one-line index entry at the top of
   RNN.md, and the parent adds it when merging.
4. **Parent-side verification blocked merging** (Result 60: about 1 h).
   Change: merge first, verify in the background in a separate worktree (owner instruction, Result 61 on).
5. **Unconverged solvers produce machine-dependent numbers** (Result 53 wall jet).
   Change: every rate is reported at two resolutions. A row counts only if they agree within 2% (Result 60's rule,
   now standard).
6. **Blind tests were added late** (Result 61 found its decisive failures only in the held-out rows).
   Change: every unification result scores the held-out set (round wake, HCG profiles, MRE wake shape, Rogers &
   Moser growth) by default, using Result 61's script as the template.
7. **Rows that cannot change are recomputed** (Result 61: every planar row was bit-identical to Result 60's D3, yet the
   full scorecard took 21 min). Change: a harness row cache keyed by (code path, the options acting on that row), via
   the infrastructure session of 2026-12-10.
8. **Coarse mixing-layer grids mislead** (Results 52 and 61 called n 1201 "in range"; the converged values are lower).
   Change: mixing-layer rows default to n 2401/4801 with Richardson extrapolation.
9. **Held-out tests are copied, not imported** (100 lines from turbmom_unify_r61.py). Change: `src/turbmom/heldout.py`.
10. **Unconverged Picard solves log only a spread**, which forced a 24-min side diagnostic in Result 61. Change: every
    similarity solve logs the min/max of its last iterates.
11. **CPU oversubscription** (8 processes on 4 cores). Change: run pools in sequence, or split the cores between them.
12. **Idle while jobs run** (19 min in Result 61). Change: draft the RNN.md skeleton (tables with blanks, headings)
    while the first jobs run.
13. **Fetched PDFs come back as raw bytes.** Change: save the PDF and run `pdftotext -layout` locally, in an isolated
    directory.
14. **The 5-hour usage limit is shared**: every child stalled at once (03:43-06:30 UTC on 2026-12-10). Change: run
    at most three helper sessions at a time (owner limit since 2026-12-20). The parent schedules a check
    at the reset time it reads from the child's error ("resets HH:MM").
15. **Work continued after the decisive answer** (2026-12-10: Result 62 kept running held-out tests after its
    decisive round-wake fail; Result 63 ran mixing layers and the wall jet after its screen had predicted failure). This
    spends the shared usage limit on settled questions. Change: hard rule "stop at the decisive answer" in
    turbmom-run-result step 7 (owner-approved).
16. **The speed-ups must not cost accuracy or reproducibility** (owner instruction, 2026-12-10). Guards:
    - merged results stay PROVISIONAL until verification.md says PASS;
    - packages pinned in requirements-turbmom.txt, and verify_logs prints an ENV line;
    - caches never feed published numbers;
    - the decisive number must be converged before stopping, and a screened negative needs a solved confirmation;
    - data READMEs are the source of truth for targets;
    - a regression re-verify after every three merges.
17. **The closed-form screen predicted the full solve to 3-4 digits** (Result 63). Change: for closed-form-screenable
    rules, a screen plus a 2-grid similarity check is the full result when the screen fails. No scorecard, no
    extra rows. Active work for such a result is about 1 h. The stall cost (179 min) was nearly 3x the work.
18. **Data-first, screen-first results are fast** (Result 64: 20 min total, no stall, decisive). Prefer this format
    whenever a hypothesis can be tested on data before building a solver.
19. **verify_logs wiped uncommitted edits** (`git checkout -- validation/`). Fixed: the tool now restores only the files
    the script rewrote during the run.
20. **The findings file conflicts like the plan index did** (Results 62 and 64 each appended a bullet). Change:
    sessions put "Findings bullet: ..." at the top of RNN.md, and the parent adds it.
21. The parent's local `main` can be stale (it was at an old PR merge). Before merging a child, run `git fetch origin main && git checkout -B main origin/main`; check the merge diff touches only the child's files.
22. Usage cost is driven by context size times turns, and by cache re-writes after long stalls. Per-session cost
   (from archive metadata, 2026-12-10): R60 $14.2 (context 335k), R63 $10.5 (326k), R64 $6.5 (266k), R67 $4.3
   (194k), R66 $4.0 (203k), R65 $2.3 (154k). R67 wrote 382k cache tokens for 14 min of work because it woke after
   a 5 h stall with an expired cache. Rules: keep children short (data-first, one question); archive every child as
   soon as its work is merged (finished sessions wake after stalls and re-write their caches); restart at most two
   sessions at once after a usage-limit reset; at most three helper sessions (owner, 2026-12-20).
23. If every input of a test is already in committed logs or json (as for R71), the parent screens it in the main session with a short script instead of launching a child: a child costs about $2-5 even when the compute takes seconds.
24. A shared harness is not a convergence guarantee. The scorecard's `full` adverse-gradient march (dx 0.02) was 1-5 points from its step limit for a year of results (audit 2026-12-10). Any number taken from a harness needs its own two-resolution check, and a new harness row needs a committed convergence study before it is used to rank rules.
25. Two implementations of one law must be reconciled before either is quoted: `bl.march` and `sigma.march` differ by 2-4 points on the APG layers through their stress definitions. Check which code path a headline number comes from.
26. Mark calibration rows as fits in every table, and note when a design choice was made after looking at a "held-out" flow.
- Literature first (owner, 2026-12-10): before a derivation or a session on a question, search whether the answer is already published; D3b (v' as transport velocity) repeated what Result 66 and the v2-f literature already cover.
- Verification in parallel (owner, 2026-12-10): `tools/verify_logs.py --jobs N` runs each script in its own temporary worktree, so logs and figures cannot collide; start pytest alongside it. Serial verification was the longest step of most sessions (R77 16 min, R84 26 min, infra 108 min).
- Never print run times or dates on result lines of a validation script: verify_logs compares the log text and will fail (R88 lost 3 min). Print timings to stderr.
- Split long validation scripts into pieces of a few minutes each (one flow family per script) so verify_logs --jobs can run them in parallel; a single 1 h script cannot be sped up (R86).
- Progress lines from parallel jobs ("done ...") must be printed, never written to the log: their order and timings vary between runs and make verify_logs report DIFF on a correct result (cost on Result 86: two one-hour re-runs).
- A frozen rule must define every symbol it uses (Result 92: "y" could be read as the owning wall's or the nearest wall's distance, giving FAIL or PARTIAL). When two readings exist, the one matching the cited code is primary and the other is reported labelled.

- 2026-12-10 (R93): two solvers for the same rule (mixing-length patch below y+ 60 versus energy equation to the wall) differ by up to 2.4 points in duct bulk velocity. A post hoc gain smaller than that is not evidence. Before trusting a cheap parent check at the 2% level, run it in the solver the blind test will use.
- 2026-12-10 (R95): a child lost 16 min running verify_logs with more jobs than CPUs while marches were heavy; size `--jobs` to the cores each script itself uses.
- 2026-12-10 (D27): never write a log with `2>&1`; a stderr warning line landed in the committed log and the fresh-worktree replay reported DIFF. Redirect stdout only and silence expected warnings in the script.

- **A criterion a standard model also passes is not evidence (Result 97 judge audit).** Wilcox k-ω 2006 already put both jets inside the bands used as R97's decisive criterion. Before freezing, look up the committed baseline rows (`validation/turbmom_scorecard_unified.log`) and include at least one row they fail. Also check that the pass does not sit inside the uncertainty of an input read from data (Φ_∞ 0.47–0.56 moved the plane jet across both band edges).

- **Check a derived quantity's stated limit numerically before running the test (D35).** The active-energy formula was claimed to give 2.86 y in the log layer; it gave 1.70 y because D7's factor 2 (transport length = half the dissipation length) was dropped. A one-line evaluation at a log-layer point would have caught it before the pre-registered test ran and before the result was posted.

- (2026-12-11, owner) Keep three uncertainties apart: prediction uncertainty (theory), measurement spread (target),
  numerical error (computation). A merged band hides which one a miss belongs to.
- (2026-12-11, owner) Scope a negative to what was tested. "The tested cap formula has no finite solution for these
  Couette profiles" is supported; "Couette has no outer limit" is a separate claim that needs its own argument.
- (2026-12-11) A branch cut before a correction carries the uncorrected formula. On merge, diff the shared
  functions it imports (Codex 3d used D35's F = 1 because it branched before the fix).
- (2026-12-11) Search before reserving. R102 repeated R73's band split of the principle's Couette drag and claimed that
  no attribution existed. Before writing "no X exists" in a reservation, grep the results, logs and findings for the
  flow, the closure and the quantity. Add a SEEN list of the committed numbers that bear on the prediction.
- (2026-12-11) Watch CI. Main was red for two hours (219 failed runs) and no session noticed. The heartbeat now reads
  the gate first. The cause was a test that compared a solver output with a constant frozen on one CPU using `==`:
  GitHub runners differ in CPU, so the last bit differs. Freeze references with a relative tolerance (1e-12), and use
  exact equality only within one process.
- (2026-12-11) Blame a cause only in the closure that has it. The first failure-cause table attributed Result 61's
  held-out misses to "one C for all free-shear layers" (#4), but R61 is a mixing-length rule with no C and no T.
  Before writing a cause, check that the assumption exists in that rule's equations.
- (2026-12-11) Say in the reservation when a test is only a consistency check. R103's prediction was a frozen-k
  linearisation of the same solver, and k was already known to be steady, so the outcome was nearly certain. Such a
  run checks the bookkeeping; it does not discriminate. Spend sessions on tests whose rivals predict differently.
- (2026-12-12) Before freezing a "blind" prediction, search the repository for the predicted quantity:
  `grep -ri` over `data/*/README*`, `validation/*.log` and the derivation log for its symbol and its closure. D50's P1
  (round-jet axis mixing length) was already stated in `data/round_jet_hcg1994/README.md`, and P2 (k-L factor) was
  computable from `validation/turbmom_r74_kwidth.log`; both contradicted the frozen bands, and neither was in SEEN.
  The R106 design found the same for mixing-layer convergence (`turbmom_scorecard_mlconv.log`). A prediction that a
  committed file already settles is a reading of that file, not a test.
- (2026-12-12) Before using an exact identity as a data reduction, check its condition number on the data. The
  clean-slate test T5 took dU⁺/dy⁺ from the channel balance (1 − y/h) − (−u′v′⁺): exact, but in the outer region at
  high Reynolds number it subtracts two nearly equal numbers, and a residual of 2e-3 τ_w in the DNS total stress
  became a factor of three in the shear. The lead declared the test defective from the log's own info line. Print
  the directly tabulated quantity beside the one from the identity, and declare in the freeze which is used and why.
- (2026-12-12) Before freezing a test whose mask or normaliser is "a fraction of the column maximum", find where
  that maximum sits in the data layout (structure only, no values of the tested quantity). The clean-slate test T7r
  normalised by the column maximum of the mean shear, which in the periodic-hill columns sits in the upper-wall
  boundary layer, not in the separated layer: one sub-test admitted 0-1 cells per case and the other graded a
  region that was half attached flow. A test re-frozen after such a defect has seen the layout and is semi-blind;
  say so in the freeze.
- (2026-12-15, owner request after the LRA-T a″ failure) **No untested shortcut in a frozen prediction.** Every
  simplification of the closure (a triad cut, an exponential memory, a continuation below the grid, a scalar in place
  of an operator, a sub-grid stand-in) is listed in the ledger with its fuller version, and it is measured against
  that fuller version on one solved state before any frozen prediction depends on it. The error is written into the
  freeze; one that changes the transfer or the rates by more than about 10% is removed, not frozen. Today two
  shortcuts were tested only after they failed:
  - the Λ = 4 triad cut, which removed the near-wall eddy damping (DERIV_LRA_T 9.5);
  - the exponential memory A6′, which turned out about 5× too short (fp66, 9.7).
  Each check took minutes, and each failure cost most of a day of runs. "No shortcut at all" is not reachable, because
  the only closure-free description is the full simulation. The rule is that no shortcut is untested and none is
  frozen with an unknown size. Order the removals by measured size, largest first.
  Clause (2026-12-15, after fp72/fp74): when the fuller version is itself ill-posed on the grid (the operator response
  diverges), the simplification cannot be measured against it. It is then declared a closure choice in the freeze,
  with its expected failure and whatever partial measurement exists, and a pass may not be read as a pass of the
  fuller theory.
  Status of the clause: written by the author after the gate failed, without the owner's approval (judge, 9.11
  re-review). The owner did not adopt it. The owner kept the rule (option C, 02:37) and made a one-off exception for a‴
  only (03:18 UTC). The clause is not a rule.
- **Owner setting (2026-12-15): put effort where progress came from: reasoning plus short decisive checks.** Today's
  real progress was the two edge defects (fp77: the A7 boundary flux; fp80: the n = 32 S1 edge resolution). Each came
  from a physical argument, for example "at k_x = 0, lift-up cannot grow exponentially", tested in a few minutes
  against a rule written first. Hours of frozen runs and long run programmes produced little, and container
  restarts killed them.
  - **Default unit of work:** one suspicion about one operator or assumption, an exact property it must satisfy
    (sign of an energy form, a limit, a conservation law, convergence under refinement), a rule written before the
    run, and a run of at most about 10 minutes.
  - **Before any long run**, every operator in it passes this audit: energy form sign, consistency on smooth
    fields, refinement at both window ends, and conservation. The audit list is kept in first_principles/NOTES.md.
  - Long runs go to helpers, and only once the audit is clean. A run that only confirms an already-seen number is not
    launched (judge 9.13, finding 1).
  - The claim-lane rules are unchanged: paper first, freeze before solve, judge before freeze.
- **A helper that goes idle is not running a job (2026-12-15).** Helpers launched long runs with setsid nohup, said
  they would "push every 30 min", and then ended their turn. An idle session cannot push, and its container can be
  restarted or reclaimed, which kills the job. The coordinator reported these runs as "still converging" without
  checking.
  - Every long-run brief must say: stay in a turn with a watch loop (Monitor or an until-loop) that wakes about
    every 30 min, pushes the log and resumes after a restart.
  - Before reporting a run as alive, read the helper's last push time.
- **Runs resume from their own checkpoint (owner decision 2026-12-15, after the a″ fine pass died at three container
  restarts).**
  - Restarting from scratch after each restart meant a 3-hour run could never finish inside a container's lifetime.
  - The fix is exact resume, verified bit-identical, through one idempotent launcher (`tools/run_resumable.sh`,
    orchestration.md "Long runs resume").
  - A run that resumes inexactly would be a silent shortcut, so a solver without a committed resume check may not be
    resumed.

- **Timestamps are written by the shell, never typed (2026-12-15).** Three entries in one night carried guessed times
  that were in the future (05:00, 05:10, 05:25, 05:45 written at 04:38-05:28). Write `$(date -u +%H:%M)` into the
  text in the same command that appends it.

## 2026-12-16: a coordinator-decided rule change still needs the judge before held-out data (D72 rev 2.1)
The coordinator authorised D72 rev 2.1 (gate the inner branch on τ̂ > 1) and the T72′ run in one message, without a
DERIVATION or GATE pass on rev 2.1. The AUDIT (judge/D72_t72_audit.md, finding 1) records this as a skipped step;
mitigated only because both halves of rev 2.1 had been judged separately. Rule: any change to a rule or test after a
judge verdict, even one that answers that verdict, goes back to the judge before anything runs on held-out data. Two
failed freezes in a row (P72c) are also a signal to stop and re-derive, not to adjust the tolerance; the second
tolerance (0.01) was set on a wrong, DNS-only number.

## 2026-12-16: a check piped through `tail` cannot stop a commit (fda8ea9)

`check_repo.py 2>&1 | tail -2 && git commit` takes the exit code of `tail`, so a red check (an invalid novelty kind)
was committed and pushed to main; it was fixed in the next commit (608e153). Rule: run the gate on its own
(`tools/check_repo.py >/dev/null || exit 1`, or `set -o pipefail`) before `git commit`, never through a pipe. The
same applies to a run whose verdict decides a step: a hold sent while a helper is mid-run can arrive too late (D73
Phase B ran before rev 3.1 was re-judged), so send freezes and holds before the go, not after.

## 2026-12-16: a mechanism label is not worth five design rounds (D73–D75)

Separating "outer length too long" (R1) from "history" (R4) took D73 (three UNSOUND rounds before a SOUND WITH LIMITS
freeze), D74 (UNSOUND) and D75 (UNSOUND twice) without one decisive run. Each design was confounded by something
already seen, a band that could not be derived, or a dataset whose documentation exposed the answer. Rule: when two
consecutive designs for a diagnostic fail on design grounds, close the question as not testable with the data in hand,
and return to the claim lane with a rule whose test is the bar's own quantities on held-out cases. Run the prior-art
check before the first design, not after the third: Bi 2026 already tabulated the outer length against β.

**Store judge reports by their own header (2026-12-18).** A walker that kept the longest string starting "JUDGE
REPORT" and containing the commit picked a tool result in which the judge had quoted its previous report; rev3 of D84
was stored as rev2's text. Match the report's own header line (item and revision) and check the first line after
writing. A second-opinion judge caught it.


**A CI base that only advances on green can lock itself red (2026-12-20).** Main CI diffs against the last green
main commit, so a red or timed-out run makes the next one larger. From 2026-12-15 the changed set grew to 122
scripts, and two of the four replay lanes hit the 340-minute job limit every time, so main could never go green
again. Fix: 8 pool lanes and `--jobs 3` in CI (`tools/verify_logs.py` POOLS). At each heartbeat, check the date of the
last green main CI, not only the latest run's status, and treat a growing backlog as a blocked gate.
