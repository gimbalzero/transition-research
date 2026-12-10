# Process lessons (applied to the session brief and the parent's prompts)

Each lesson: evidence, then the change made. The parent updates this after every run report.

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
