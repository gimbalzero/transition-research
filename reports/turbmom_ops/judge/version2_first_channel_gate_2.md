JUDGE REPORT  mode=GATE, second version  item=reports/turbmom_ops/ideas/v2_first_channel_plan.md  commit=1be4e6c
VERDICT: FROZEN WITH LIMITS once conditions 1 and 2 are committed; until then the table can't be applied as written.
Coarse run: ALLOW WITH CONDITIONS. Follow-ups (step 0.01, finer, wider): ALLOW WITH CONDITIONS.
Finding 7 (equation first) is left out as asked. This ruling is no permission to start while it is open.

1. EARLIER FINDINGS
 1. "Died" unreachable: CLOSED. A tiny case at Re_tau 20 now ends "died" at t = 10.3 (21.9 before). A dying flow can still need more than 30 units: with the linear operator on a frozen laminar profile at Re_tau 100, start energy 0.01 is called dead at 11.8, start energy 1 only at 37. That ends as "no answer", which is honest.
 2. Two runs impossible: CLOSED in the runner. Continuing with 0.01 works on a tiny case; size `wide` exists (it needs --box 2 as well, which the runner doesn't enforce). The table now trips over the continuation (2a).
 3. Energy from nothing: CLOSED for creation, PARTLY for accuracy. My test repeated: total minus (start + work) is negative at every step, at Re_tau 100 and 300. The early phase now loses too much instead. Fluctuation energy after 0.2:
    | Re_tau | step 0.02 | 0.01 | 0.005 |
    |---|---|---|---|
    | 100 | 56.5 | 57.6 | 58.0 |
    | 300 | 1221 | 1411 | 1518 |
    The committed check (c) shows 0.2% because it divides by the mean flow's energy.
 4. h swinging: CLOSED. Same frozen state: 48, 26, 16, 11.9, 10.98, 10.90 ... 10.975, within 1% after 5 repeats. While the state changes fast, h still lags: at most 17% (Re_tau 100) and 44% (300) at step 0.02, half to two thirds of that at 0.01.
 5. Friction line: CLOSED. No ranking against version 1; 1% in bulk velocity; steady at 0.2% leaves about 0.5%.
 6. Table gaps: PARTLY. Mixed deaths, time over, growth and negative energy are in. New gaps below.

2. NEW OR LEFT OPEN
 a. [decides] "Read from the top, the first that fits counts" fails in two places.
   - "All three die at the coarse size: nothing yet" still fits after the follow-ups, so "They die there too" can never be reached.
   - The continuation with 0.01 lasts 3 units and always ends "time over" (I ran one; no other normal end is possible before t = 6). Read literally, "any of strong-1 ... ends by time over: no answer" then blocks "alive".
 b. [decides] "h within 1%, budget within 1% of the driving over the last 3 units" isn't computed by the runner. Largest value, mean or sum, and over which driving, is open. It has to be fixed before the first run.
 c. [limits] That rule sees only the last 3 units, but the early phase decides survival, and there step 0.02 and 0.01 err the same way, towards less energy. The summed budget miss over the first 0.2 units at Re_tau 300 was 9.7 and 4.3 times the work done. A death at both steps is weaker evidence than it looks.
 d. [supports] Marching over a step agrees with direct integration to 1e-12. Second order holds in a weak smooth case. Single precision doesn't disturb the "negative energy" limit in four small cases with up to 28 modes.
 e. [minor] _checks3 (a) missed its own demand; the plan says so. No row for a follow-up that lives after coarse deaths except "disagree", which is enough. "Falls all the time" can turn a death into "no answer", not the reverse.

3. CONDITIONS
 Before the coarse run, committed as text, nothing else changed (no new ruling needed if only this changes):
  1. the table has one reading for the follow-ups and for the continuation (2a);
  2. the "counts only if" rule is written as one computable number each for h and budget (2b).
 For any "died":
  3. h distance and budget miss of the whole run, early phase included, are reported beside it for both steps. If they stay large there, the claim is limited to "at these steps".
 For the follow-ups:
  4. they start only from a coarse run that counts; `wide` with --box 2; one step timed first, as cost and memory at these sizes are not measured.
 Claims as in my first report; everything screen-grade.

RAN: all three check scripts and --resume-test (identical to the logs); own h.py, i.py, j.py, k.py here. NOT CHECKED: any solve at Re_tau 150; the coarse, finer and wide sets; single precision with 24 x 24 waves. Repository untouched.
