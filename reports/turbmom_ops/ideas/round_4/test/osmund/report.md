# Forty nets by long random runs (Osmund). Table: 39d67442 (isidora/); random program: 447c0e0 (examiner/mc.c)
## Result
The word stays "no decision": D <= 0.05 in 23 of 40 (36 needed), D >= 0.20 in 2 of 40 (20 needed). Single entries of the table are wrong, one badly (net 16).
| \|D\| | at most 0.05 | at least 0.20 | median | 90% below | largest |
|---|---|---|---|---|---|
| table, its 38 settled | 23 | 2 | 0.0366 | 0.1146 | 0.340 |
| random runs, same 38 | 23 (+-0.3) | 2 (+-0) | 0.0377 +-0.0001 | 0.113 +-0.001 | 0.3387 +-0.0004 |
| random runs, all 40 | 23 (+-0.3) | 2 (+-0) | 0.0403 +-0.0001 | 0.124 +-0.002 | 0.3387 +-0.0004 |
| all 40 at theta = 1/2 by the runs' own theta | 23 | 2 | 0.041 | 0.124 | 0.339 |
Net 5 sits on the 0.05 line (0.0503 +-0.0002; table 0.0504). The nets the table calls unsettled: 13 is 0.171, 16 is 0.074.
## D entries off by more than 3 standard errors: 15 (13 of them "settled"). table -> run
- 16 (unsettled) 0.211 -> 0.0735 (-0.138); 13 (unsettled) 0.157 -> 0.171 (+0.013)
- 24 0.0386 -> 0.0438; 19 0.0165 -> 0.0132; 33 0.0889 -> 0.0915; 38 0.1120 -> 0.1100; 34 0.0764 -> 0.0783
- under 0.002 apart: 18, 2, 6, 10, 17, 31, 20, 1 (signs and all figures in table.csv)
## h of each twin (table's h = its linear program, rerun; not committed)
37 of 80 entries differ by more than 3 standard errors; 19 by more than 1%, on nets 4, 6, 7, 10, 13, 16, 19, 24, 33, 34.
Largest: net 16 first twin, linear 14% low; net 6 about 5%; nets 19, 4, 34 about 4%. D hides it because both twins shift alike.
The same nets are not at half memory: the runs give theta up to 0.536 (net 6), 0.532 (4), 0.531 (19), 0.530 (34) at the table's c.
Solving for theta = 1/2 by random runs raises c by 1% to 7% on 11 nets; no count moves (largest D change 0.004, net 33).
## The linear program's answer depends on its step cap
Rerun with the committed run.py (cap 2 x 500), 16 nets take another width; D moves by more than 0.002 on nets 2, 18, 23, 33
(33: 0.099, committed 0.089; 23: 0.013, committed 0.017), still marked settled. With cap 250 those 16 reproduce base2.log, and
then all 40 match it to 4 figures (cap250/, out_table/, cmp2.py). Computing took about 75 minutes, at most 3 processes.
## Checks on the runs
- Definitions: net 1 D 0.0619 +-0.0002 (table 0.0612), h within 0.1%; net 27 0.295 +-0.001 (0.295).
- Known answers: equal feeding (net 1 couplings) E and trios exact within 2.2 SE; weak pushing h / c^2 formula 0.972 at c/10, 0.993 at c/20;
  two faces flipped D = -0.0011 +-0.0004 (2.6 SE), longer repeat 0.0002 +-0.0002.
- Two independent runs per net: their difference over its SE has rms 1.06, largest 3.3.
- Half step (0.01): nets 1, 18, 22, 27, 30 agree within 1.5 SE; extra, after results: 6, 13, 16, 33 keep their differences from the table.
- SE of D: at most 0.0038 everywhere. Net 30 needed the planned 10 times longer runs (0.0084 -> 0.0027): 0.121, as the table.
## Where neither is good enough
No net for the counts except 5 (on the line). Tiny exchange (3, 14, 28, 30, 36, 39): runs give D only to +-0.002 to 0.004; there the table is sharper and agrees.
## Not done, and changes to the plan
Strengths 2/3 and 1/3, F = 1/3, n = k^2: not rerun (their settled test is the same). theta = 1/2 runs and half steps on 6, 13, 16, 33 were added after results.
No SHA or worktree was assigned, so verify_logs and pytest were not run. Closed files not opened; repository untouched.
## Commands (in mine/, python = .venv, OPENBLAS_NUM_THREADS=1)
gcc -Ofast -march=native -o mc2 mc2.c -lmvec -lm
python run.py base 40 3; (cd cap250; python go.py); python cmp2.py      # go.py was run for 16 nets
python run_mc.py main; run_mc.py long 30; run_mc.py half; python extra.py; python theta.py; python anal.py; python addth.py
