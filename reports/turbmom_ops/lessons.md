# Lessons, as rules

Each of these cost this project time or a wrong number. The dated entries with evidence, and the old lesson numbers cited
elsewhere, are in [lessons_history.md](lessons_history.md).

## Designing a test
- Search before reserving. Grep the results, logs, data READMEs and derivations for the quantity you are about to
  predict. If a committed file already settles it, it is a reading, not a test. Search the literature too.
- A criterion whose every row a standard model also passes is not evidence for our rule.
- Say so when a test is only a consistency check. Spend sessions where the rivals predict different outcomes.
- A frozen rule defines every symbol it uses. "y" once had two readings, one giving FAIL and one PARTIAL.
- Check a derived formula's stated limits at one point numerically before the test runs.
- Every simplification a frozen prediction depends on is first measured against its fuller version on one solved state,
  and its size is written in the freeze. One that changes the transfer or the rates by more than about 10% is removed.
- Check an exact identity's condition number before using it to reduce data: a small residual once became a factor of 3.
- Before normalising by a maximum, check where in the data that maximum sits.
- Two failed designs in a row: stop and close the question or re-derive. Do not adjust the tolerance.
- An idea that looks good on data alone may be circular. Check that the screened quantity is not defined by the target.

## Numbers
- A shared harness is not a convergence guarantee. Check two resolutions of every number you quote. The
  adverse-gradient march needs dx 0.0025; mixing layers need n 2401/4801.
- Different solvers of one rule differ by up to 2.4 points through near-wall treatment and stress definitions. A gain
  smaller than that is not evidence. Reconcile two implementations before quoting either.
- Mark calibration rows as fits in every table, and say when a choice was made after seeing a "held-out" flow.
- Scope a negative to the forms tested. Blame an assumption only in a rule whose equations contain it.
- Data READMEs are the source of truth for targets.

## Logs and CI
- Send only stdout to a log. Keep timings, dates and progress lines from parallel jobs out of it: they change on replay.
- Compare floating-point references across machines with a relative 1e-12; use `==` only within one process.
- Split long validation scripts by flow family so replays can run in parallel, and size `--jobs` to the cores each uses.
- Run the repository check on its own. `check | tail && git commit` committed a red check, because the exit code was
  `tail`'s.
- Look at the date of the last green main CI, not only the latest run: a backlog can lock it red.
- After a correction to a shared function, check that branches cut earlier do not still carry the old one.

## Working
- The work that paid off was one physical suspicion, an exact property it must satisfy, and a check of a few minutes
  with its rule written first. Check every operator that way before a long run.
- A question whose inputs are already committed is answered in the main session, not by a helper.
- Stop at the decisive answer, once it is converged.
- Take timestamps from `date -u`, never from memory.
