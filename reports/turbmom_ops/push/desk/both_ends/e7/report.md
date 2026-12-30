# E7 door, shown on the known dead form (Sunnhild, tester; screen-grade, made-up nets, one hand)

## Verdict
The known form FAILS check 2: 20 of 100 marched nets reach a negative energy at both steps. The exact flow, same nets: 0.

## What check 2 asks (push/test-kit/design.md, row 2 and the amendments after it)
- March: 100 nets of six swirls, four trios, unit-length couplings (checks.py `_march_one`, nets `strong_march_net`,
  seeds 71000+1000+k). Gaussian start, total energy 6, ln spread 1 (k even) or 1.5 (odd). k%4<2: free (no loss, no
  stirring); else losses exp(U(-1.8,0)) with three swirls unstirred. Times 0 to 12 every 0.1, at two resolutions.
- Settled: 40 nets, three unstirred (seeds 71000+2000+k), exchange followed up to 2.
- Fail: least eigenvalue of R below -.001 of the largest at both resolutions (first times within .02t+.1), or a run-off
  at both (recorded -9). One resolution only: can't tell. No answer: warns. The table of all averages up to four, where
  the form supplies trios and foursomes: below -.001 only WARNS (judge's gate); it cannot fail a form.
- A form is one function `form(net, ask)` in a plug file: march gives Rt (and X4t), settled gives R (and X4).

## Which version
Averages of two, three, four at one time, fives left out: page.md equations (1)-(3), which the judge ruled on (not the
fives-followed repair). Plug: forms/f_rival10.py (sha256 c926f075...), calling rival-two-accounts/acc.py (883fdec9...),
both byte-identical copies of the repository's. Settled: followed up from weak exchange; where simple repetition finds
nothing the plug uses the page's own second solver (c3b2). Neither form nor check was changed.

## How it was run
The kit stops at the first failing net (its word, out/door_word.txt: "fail", at net 0). To count, all.py calls the kit's
own `_march_one`, `_settled_one` on every net, 2 processes, OMP_NUM_THREADS=1. All 100 + 40 done.

## Marched (strength: unit couplings, spreads as above; steps h .02 and .01)
- Energy: 20 fail, 80 pass, 0 can't tell. All 20 are FREE nets (20 of 50); fed nets with unstirred swirls: 0 of 50.
  9 at spread 1, 11 at spread 1.5.
- Failing k: 0 1 5 21 24 33 37 40 41 49 52 53 56 64 69 73 80 88 92 93.
- First: net 0, -.0052 of the largest at t = 4.0 (both steps). Earliest crossing t = 1.7 (net 5, -.107), latest 9.9
  (net 37, -.0047). Sizes at first crossing -.0026 to -.107 (the march stops there).
- Half step: all 20 stay; same first time, sizes agree to better than .1%.
- Table: crosses in 79 of 100 (39 free, 40 fed), from t = 0.2; net 0 -32.8 at t = 1.4; worst recorded -155 or "-9"
  (energy gone). 59 further nets warn on the table alone.
- Beside, not part of the check: carried on to t = 12, the 20 reach -.01 to -.94; 13 run off. Both steps agree.

## Settled (exchange 2; "resolution" here is 4 and 8 following steps, not a time step)
- Energy: 38 pass, no negative energy; 2 no answer (nets 10, 33: none at .75 of the exchange) = warn. No fail.
- Table: judged in 1 of 38 only (net 24, -.055, warn): the plug returns no foursomes from the second solver (37 nets).
- Beside: table built from the second solver's R, T and birthQ: below -.001 in 15 of 38 (to -27; nets 5 7 8 11 15 16 17
  18 20 21 24 25 26 38 39). Nets 10, 33 marched from strangers run off at both steps with energies -.21 (first at t 2)
  and -.39 (t 4).
- The judge found 10 of 40 settled nets negative on HIS nets; the kit's 40 show none. So this part alone would not have
  stopped the form: the door rests on the free marched nets.

## Controls (same nets, same functions)
| | marched 100 | settled 40 |
|---|---|---|
| exact flow (4000 draws) | 100 pass, energy and table | 40 pass, energy and table |
| plain pairs, whole memory (f_pairs) | cannot: solves settled only | 35 pass, 5 no answer, 0 negative; no table |

So there is no pairs control for the marched part, which is where the fail is. The pairs' 5 "none" were not retried.

## How to put the next form through this door
1. Author hands over forms/f_NAME.py (`NAME`, `form(net, ask) -> door.Answer`) plus the program it calls, committed.
2. Real modes: net.L, net.A, net.Q, Gaussian start net.R0; say how memory and ages start from it. No constant to choose.
3. March: honour ask.times, ask.res (1, 2: halved step), ask.stop_below; return Rt = [(t, R)]; run-off is status 'off'.
4. Settled: status 'ok'/'none', R; say which solver and which solution counts; before 'none', show it isn't the solver.
5. If it has trios and foursomes return X4t / X4 = (R, T, Q) from EVERY solver; flux via door.flux_of_T.
6. 'cannot' (no march, not defined on a net of six) is "can't tell", never a pass.
7. Run, in a copy (run.sh writes attempts.log beside itself): bash run.sh.txt /path/f_NAME.py --only 2
8. Kit stops at the first bad net; count all with all.py KITDIR PLUG march|settled out.jsonl (2 processes).
9. Run f_exact beside it (all pass). A fail counts after a non-author reruns it; a pass proves nothing "at any strength".
10. Report table warns beside the verdict: an impossible table alone does not fail E7 through this door.

## Not checked
Judge's seed offset; other strengths, larger nets, waves, mean gradient; proof of anything; the fives repair; the form
against page.md beyond reading acc.py's right-hand sides; the second-solver tables by a second hand; the judge's own
settled nets (his programs are not in the repository). Gap for the owner of E7: "averages stay possible" and only the
energy line can stop.

## Files (in this folder)
out/*.jsonl (one line per net), out/beside.json, out/door_word.txt, all.py, beside.py, sum.py, kit/ (build).
