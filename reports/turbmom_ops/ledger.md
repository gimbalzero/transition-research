# Operations ledger: how long each result took, and why

The parent session keeps this ledger. Rows before Result 62 are backfilled from session timestamps (created to last
update). That span includes stalls and any later follow-up, so it is an upper bound. From Result 62 on, the rows come
from each session's measured run report.

| Result | Session wall time (h) | Compute-heavy part | Known stalls / rework | Outcome |
|---|---|---|---|---|
| 50 transported sigma | 1.6 | jets in similarity form | | negative |
| 51 data-first invariant | 0.2 | a-priori only | | diagnostic |
| 52 walls = fronts | 2.0 | marched wall jet (not step-converged) | march artefact found and fixed | mixed |
| 53 carried length | 0.85 | wall jet | published wall-jet number later found machine-dependent (verify_logs: edge/y1/2 1.33 vs 1.75) | mixed |
| 56 region limit | 0.5 | similarity solves | | negative |
| 57 finite eddy | 4.4 | | usage-limit stalls, resumed by parent | negative |
| 58 shape law | 4.0 | a-priori sweeps | usage-limit stalls | negative |
| 59 front + length limit | ~5 (shared session with 54) | APG marches | renumbered | negative |
| 60 entrainment + region W | 4.6 | full scorecard, mixing-layer grid | usage-limit stall; went idle with a harness run "in progress" | mixed |
| 64 round wake k budget (data-first) | 0.33 (20 min, measured) | 4 s compute; pytest 3.3 min in background | about 1 min lost: verify_logs wiped uncommitted edits (tool fixed) | hypothesis partly refuted; structural finding (eps/P amplification) |
| 63 region-uniform nu_t | 4.1 wall (66 min active) | validation 9.4 min, verify 9.9, pytest 3.6 | usage-limit stall 179 min (03:32-06:31); first run lost in a worker restart and re-run (9.4 min); full scorecard skipped on the committed screen | negative (screen confirmed to 3-4 digits) |
| 61 D2 + D3 | 1.03 (reconstructed run report) | main script 29 min + full scorecard 21 min, run together on 4 cores (8 processes) | 19 min idle while jobs ran; 24-min Picard-cycle diagnostic mostly discarded; verify_logs 50 min | mixed; best scorecard |

Parent-side costs measured:
- verify_logs for Result 60's three scripts: about 60 min serial on 4 CPUs. pytest: 2.8 min (73 tests).
- From Result 61 on, verification runs in the background after merging (owner instruction), so it no longer blocks.

Result 61 phase breakdown (reconstructed): orient 2, target search 3, code 1, rule commit 1, compute 29 + 21 (parallel),
diagnostic 24 (stopped), write-up 25 (overlapping), idle 19, rework 2; total 62 min, then verification to +27 min.
Results 62 and 63 were stalled on the shared 5-hour usage limit from 03:43 to 06:30 UTC (about 2.8 h each).

R65 (state-dependent C_mu, screen, negative): about 10 min active (orient 1.5, rule 0.7, code 1.2, compute 0.1,
write-up 5), pytest 3.4 min in the background, no stalls or rework. Screen-only decisive answer under the stop rule.

R66 (v'^2 as the missing state, data-first, negative): about 10 min wall (orient+rule 3, compute+convergence 2,
write-up+verify 5), pytest 4.3 min in the background, no stalls. Suggested: a shared data-profiles loader
(R64-R66 each rewrote parts) and parabolic location of flat maxima by default.

R62 (transported closures on the round wake, negative): about 130 min active (orientation, code and rule ~45;
compute 30 + 11 on 4 CPUs; verify ~43; write-up ~15), about 480 min waiting (usage limit 03:43-06:30, then an
account-wide stall 07:28-12:43 that also paused R67, R68, the infra session and the parent). Suggested: screen any
new closure on the marched round/plane wake first (seconds per closure) and make it a scorecard row.

R67 (what sets B = -uv/v'^2 in wall flows, data-first, negative): about 14 min active, 321 min lost to the
07:22-12:43 restart (no work lost). Data defect found: apg_bl_dns b2n vv is not v'^2 (vv/uu 10.9); needs re-extraction.

R60 final run report arrived 12:50 (after a 9.1 h stall): about 16 h 20 wall, 3 h 10 work. Main scorecard 41 min,
verify_logs about 62 min. Speed-ups it names: cap the round-jet Picard loop at a 1% spread (about 5x on that job);
use the shared harness, not a bespoke scorecard (about 30 min of duplicated compute).

R68 (what predicts v'^2/k, data-first, negative): about 30 min active (orient 10, rule 5, code 4, write-up 6),
about 5 h lost to the worker restart during orientation; rework 3 min (caught before results).

R69 (mean-profile Rayleigh mode as predictor of phi, data-first, negative): 15 min wall, decisive at 6 min,
compute under 1 min per run, rework 2 min, no waiting. The fastest run so far.

R70 (v'^2 as carried memory, within-class, negative): about 12 min active (inventory 2.4, rule 0.8, digitise+code
2.5, write-up 3), pytest overlapped, no stalls. Papers missing: Marasli et al. 1989, Oster & Wygnanski 1982,
Ho & Huang 1982, Weisbrot & Wygnanski 1988.

R71 (remembered eddy length, data-first, negative): about 6 min wall plus a 2 min amendment, compute 3 s. Every
input was already in the R64/R66/R70 logs: the parent should have screened it without a session (lesson).

R72-R78 batch (seven sessions in parallel, 2026-12-10 13:30-13:55): R72 22 min (inventory 9), R73 20 min, R74
about 20 min, R75 17 min, R76 9 min, R78 18 min (literature only). pytest (3-4.5 min) was the longest single step in
every one. All six finished within 25 min of launch with no stalls; the R78 lead was then screened by the parent in
2 min from data R75 had just committed (a sequencing lesson: launch the literature synthesis before the data sessions
it may feed).

R80 (wall-layer velocity scale, a priori, negative): 13 min total, compute 6 s per run, pytest 4 min the longest step.

R81 (lagged pressure-gradient damping, negative): 13 min, decisive solve 43 s, pytest 3.5 min. Lesson from the child: an a-priori screen that ranks by near-wall l only should also carry an outer-band metric.

R79 (temporal plane jet against plane wake, undecided): 12 min, compute 1 s, digitisation 5 min the largest phase. The child's pre-screen corrected the parent's brief (the repo's plane-wake 0.189 was the W&M experiment with an assumed k shape, not MRE).

R77 (blind high-Re pipe and boundary layer, negative on the pipe criterion): 46 min, compute 16.5 min of predictions plus a 16.5 min verify_logs re-run; about 10 min idle waiting on boundary-layer marches.

R83 (shape-free measures and convected frame, negative): 17 min, inventory 6 min (flaky AGARD server), compute seconds.

Infra session (held-out module, row cache, converged mixing-layer mode): 205 working min; a worker restart cost about 295 min idle; verification 108 min. Next saving named by the child: the round jet's 900-iteration Picard cycle (1436 s) is the critical path of scorecard and held-out set.

R85 (blind test of the excursion scaling, inconclusive): 20 min, compute 1 s, data search and figure reading 8 min.
R86 (blind self-similar pressure-gradient layers, negative): about 1 h 25 min to write-up, of which about 1 h is 35 serial marches on 4 cores; verification another ~1 h because the single script is serial. Lesson: split long validation scripts so verify_logs --jobs can run the pieces in parallel; stop sink-flow marches once the key quantities settle.
R87 (held-out annulus test of the D5 width, negative): about 10 min by the child's clock, compute 1 min; verify_logs --jobs 3 16 s with pytest (173 s) alongside. A coding error in the cylindrical stress integral was caught and disclosed; a unit test now covers it.
R88 (D7 rule in a ZPG boundary layer, negative): 16 min, compute 1.5 min, verify 1.5 min with pytest (3.3 min) alongside; 3 min rework because run times printed inside result lines broke verify_logs (lesson: never print timings on result lines).
R89 (Couette-Poiseuille held-out test of l_s vs W, negative): 16 min; code+compute 4 min; verify_logs --jobs 3 on 7 short scripts 15 s, pytest 2.8 min alongside. Split-by-dataset scripts made verification fast.

R84 (outer length with edge fall-off, negative as committed): 63 min wall; screen 21 min (14 of it a lambda bisection, a secant would take 3), decisive 5 min, verify_logs 26 min.
| 90 | 2026-12-10 19:25–19:36 UTC (11 min; compute <1 min, pytest 6 min critical path), child opus/medium, branch research/turbmom-r90 e4f4e5c, PASS on decisive criterion | | | |
| 91 | 2026-12-10 19:38–19:49 UTC (11 min; compute 1 min, verify+pytest 5 min), child opus/medium, branch research/turbmom-r91 46b6d0c, PARTIAL (1.841 vs pass line 1.83) | | | |
| 92 | 2026-12-10 19:48–19:59 UTC (10 min; compute 23 s, pytest 4 min), child opus/medium, branch research/turbmom-r92 18b91b8, FAIL | | | |
| 93 | 2026-12-10 20:16–20:25 UTC (about 11 min; compute 2 min, pytest 2.7 min), child opus/medium, branch research/turbmom-r93 64bdfdb, PARTIAL | | | |
| 94 | 2026-12-10 20:26–20:38 UTC (about 16 min by the child's count; compute 3 min), child opus/medium, branch research/turbmom-r94 3374345, NOT CONFIRMED | | | |
| 95 | 2026-12-10 20:39–21:28 UTC (about 50 min; compute 14 min; 16 min lost to an oversubscribed verify run), child opus/medium, branch research/turbmom-r95 5793fac, CONFIRMED on criterion | | | |
| 96 | 2026-12-10 21:35–21:48 UTC (about 15 min; compute 3 min), child opus/medium, branch research/turbmom-r96 cb211f2, status table | | | |

| 97 | 2026-12-10 22:12–22:52 UTC (about 40 min; compute 14 min; 9 min lost to a wait that did not return), child opus/medium, branch research/turbmom-r97 fc67352, decisive PASS (jets) | | | |
| 98 | 2026-12-11 02:43–02:51 UTC (about 20 min by the child; compute < 1 min), child opus/medium, branch research/turbmom-r98 5a87c93, FAIL (not distinguishable); three judge gates before launch | | | |
| 99 | 2026-12-11 03:08–03:14 UTC (about 6 min; compute 1.6 s), child opus/medium, branch research/turbmom-r99 a5530e9, CORE SUPPORTED (diagnostic, partly seen); discriminator design + one gate | | | |
| 100 | 2026-12-11 03:53–03:59 UTC (about 6 min; compute under 1 s), child opus/medium, branch research/turbmom-r100 e3b42b5, CORE SHARE NOT CONFIRMED (assumption test); one gate, one audit; would have fitted lesson 23 (run in the parent) | | | |
| 101 | 2026-12-11 04:33–04:37 UTC (about 25 min incl. data search, gate and fixes; compute about 1 s), run in the parent (lesson 23), REPRODUCED AT MATCHED RE (assumption test); one gate, one audit | | | |
