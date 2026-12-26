JUDGE REPORT  mode=GATE, short check  item=push/bench/real_time.md, second version  commit=7ce8d209  (Eglantine, 2026-12-26)
VERDICT: **FROZEN WITH CONDITIONS.** The program now solves the equation as the page says. The four conditions are words and conduct; the program needn't change and I needn't see it again. Runs may start once 1 to 3 stand on the page.
**(1) Faults: gone, nothing wrong came in.** The cap takes R at birth for each age, in predictor and corrector; the first birth has half weight. My own corrected program and theirs give the same energy, 6.7913 (unstirred first user, step 0.02, t = 0.4), S over R(t) at most 1.6e-8, also with a window of 0.2 that has filled. `cap_newton.py` is unchanged, only its tolerance moved. On the real net, timing only (4 steps at border 1e-6, 5 at 1e-8): no map without certificate, 9 to 12 s a step on 2 processes. Exchange off: no memory kept, averages not negative, budget second order.
**(2) Wordings A to E stand,** word for word or as well. "If one falls and the other grows: still fading" is a fair addition.
**(3) Section 6 works from a clean copy** (git archive, so the log says "commit unknown"): RTcheck 19.05937850; killed after 0.16 and resumed by the same command, csv and hash of R identical; the csv holds nothing closed; RTcompare gives its lines on made-up files.
**(4) Words on my tracks:** 4% a unit down "still fading", 3.5% up "still growing", NaN energy or budget "didn't count", -0.05 for 3 units and then dying "averages went negative; died", -0.2 "blew up", a swinging track without trend "lives", a flat one "came to rest".

FINDINGS
1. [decides, by wording] **RTcompare reads only the csv.** A RT2 that itself didn't count (budget, map) but reached t = 3 passes as "within 5%". A RT4 or RT5 that didn't count, stopped early or wasn't run has no line. If RT1 blows up before t = 3, the program says "didn't count" because of RT1's own end.
2. [limits] **Tolerance at border 1e-8.** The floor of 1e-13 is 1e-5 of that border, not 1e-7. On the real net S over R(t) grew from 1.9e-10 to 6.5e-7 in five steps, so RT5 may pass the 1e-6 of section 2. The real runs don't watch it.
3. [limits] **One map without certificate among very many ends a run.** That errs on the safe side, but can cost RT1. No looser tolerance may be put in to save it.
4. [limits] **Cressida: the control isn't void.** What she read is about a search in pseudo time, not RT1's word, and C-exact has no free number once wording D is fixed. But RT1's csv, pushed every 30 minutes, would tell her the answer.
5. [minor] C9's log is being made again; until it is in, C9 isn't shown for this program.

CONDITIONS (add to the page)
 1. Section 1, after the table: "A RT2 that didn't count itself, for any reason, counts as short of t = 3. If RT4 or RT5 didn't count, wasn't run or ended before t = 3, every sentence on RT1 adds 'window untested' or 'border untested'. If RT1 blew up before t = 3, RT2 is compared up to that time and the blow-up line decides."
 2. Section 1: "At border 1e-8 the demand is certified to 1e-5 of the border, not 1e-7. No tolerance is changed after a start."
 3. Section 7: "C-exact's program, number of draws, seeds and steps are committed before its run. Its maker states there what she had read of A1, V-A1 and A2, and until its word is committed opens neither `run_logs/` nor `status.md` of this branch, and is told nothing of RT1 to RT5."
 4. Conduct: Cdead runs first; its word is committed before RT1's is read.
NOT CHECKED: form 1c at Re_tau 150 beyond those steps; steps with 75 or 150 ages (time, memory, disk); RT2, RT4, RT5 and Cdead by their own commands; the redone validation log by `verify_logs.py` (its 0.04 row agrees with RTcheck); C-exact's program; A2. RTcheck starts 4 worker processes by itself; I held it to 2 cores.
