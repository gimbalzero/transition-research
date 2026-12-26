JUDGE REPORT  mode=GATE  item=push/exact-check/plan.md  commit=6cb6b45  (Matthias, 2026-12-26)
VERDICT: **FROZEN WITH CONDITIONS** (four, below).
**S1 may start now**, once `validation/turbmom_chdns_checks.py` passes on the machine that runs it. S2 to S6 wait for C1 to C4 pushed, K5 held, and Bertrand's marks.
Reason: the comparison is like with like and the program does what the page says. Open are: noise that shifts instead of scatters, a weak test that would read "not shown wrong", and commands with two readings.

## Conditions (exact wording)
**C1. Add under "Intervals 95% ..." in section 3, and build it into `word`:**
"For r and d the shift 4 x (mean of the five left-out values minus the value from all the time) is printed, and its size is added to the interval. If the word isn't a miss and the half interval of r or of d, everything added, is above 0.25, the word is 'no answer (too noisy)'."
**C2. Add to section 2, and build the count and E6 into the program:**
"Commands. S2: `sample` with --Nv 48 and with --Nv 64, 20 blocks; every block must hold all its snapshots (60 in D, 40 in C), else it stops. S3: `form --name main`, defaults. S4 and S5 all use --first 0.005 --ratio 1.21: `ages`; `border5` (--border 1e-5); `border7` (--border 1e-7); `modes` (--Nv 64); `left0` to `left4` (--leave 0 to 4). `ages` is compared with `main`, the others with `ages`.
E6: energy summed over the gap and over the other direction, its largest value over that of the last wave, for kx and for kz. S6: the same commands and lines on box C, t = 10 to 210. The words of D and C stand side by side; neither replaces the other."
**C3. Replace "Compared with the committed averages of D: ... (then said)" in S1 by:**
"Made with the committed program and the command for D in `tools/chdns_queue.sh`; `validation/turbmom_chdns_checks.py` passes on this machine first. If the bits differ, it is a second sample of the same flow, and that is said. After the marks have passed, U, rms u, v, w and -uv at Bertrand's heights are compared with his D: a difference above twice the joint 95% interval means no answer until its cause is found. Only 'agrees' or the quantity that doesn't is printed, no bulk speed."
**C4. Replace "so every trio D has is in the form's sum and none is outside" in section 1 by:**
"so the form's sum over partners holds every trio D has and no other. Its fading h also uses pressure waves k+p beyond D's last wave, as form 1c is written; D has none there."
**and add at the end of section 4:**
"A miss says whether r, d or both crossed the line. After this run form 1c has seen these data. Any form changed or proposed with this table in view is a new idea, says so, and can't use D or C as a test. The table sets no number, picks no term and ranks no form."

## Question 1: like with like
1. **Yes.** (minor) Read line by line: N = <n c^H> + h.c. on one side, Y + Y^H on the other, same basis, same energy norm, same folding by both mirrors, same wave weights. The moving frame's phase cancels at one time. Products of degree 211 and projections of degree 131 are integrated exactly (limit 239). The plane average is removed from both factors, U and W.
   Two-thirds rule: D is a closed set of equations on its waves, and the bench's sum is exact on the same waves. K1 fixes the norm, K2 the factors of F and S at age zero. Nothing but K5 checks S, G and the fading together at later ages, so K5 must hold first, as the plan says.
2. **"None is outside" is false for the fading** (limits, C4). Second program page, item 2: q = k+p isn't restricted. I shut those waves off on a made-up net (6 x 6 waves): with spectra falling 99 (kx) and 1680 (kz), r moves 0.006 and d 0.012 at most; with steeper spectra 0.001. Harmless if E6 holds.
3. **Noise of R: it doesn't make a right form look wrong here** (limits, C1). Made-up channel, Re 150, known R, N from a sampled R against N from the true one; 26 motions per block:

| Independent samples | error of r | d (should be 0) | without cap: d |
|---|---|---|---|
| 60 (two draws) | -0.06 to +0.07 | 0.12 to 0.16 | 0.15 to 0.16 |
| 300 (one draw) | -0.02 to -0.01 | 0.05 to 0.06 | 0.04 to 0.05 |

   The cap cuts more motions (9 to 12 instead of 6) but adds little. d is pushed up by noise in every case, and the leave-out interval didn't reach back to zero in 4 of 6 rows at 60 samples. So a form near d = 0.2 could cross the line by noise alone. The shift catches a quarter to two thirds of it. The snapshots (1200) are far more than the 49 motions per block, but slow streaks give fewer independent ones.
   **A wrong form can look right** only by wide intervals: the page then says "not shown wrong here". C1 closes that. No check in the plan covers the shift; E2 tests the exact side only.

## Question 2: the author's three questions
4. **D again with other bits: yes,** a second sample from the same judged program. The build is new on each machine type, hence the checks and the line in C3 (decides: the plan names a comparison and no consequence).
5. **D without a mark of its own: fair** for this question. The identity needs the exact equations on a closed set of waves. E1 tests it on D itself. It limits the claim to D's flow, never "a channel".
6. **d = 0.25: fair.** A pure factor of 1.25 gives d = 0.25, a factor of 0.8 gives 0.20. It is stricter than r on errors of pattern, which r can't see. It has no source but likeness, and was set before a number; hence "say which line was crossed" (C4). "By more than twice" rests on r alone.

## Question 3: lines, words, controls
7. Words exclude each other and the program gives them in the page's order. "Not shown wrong" was reachable with any noise (decides, C1). r's lines are older (marks.md 2.4, 2.5, last changed 25 December 22:28).
8. **Two readings of S4** (decides, C2): the page doesn't say which ages the 64-mode run uses. The program subtracts the coarse run; made on the fine ages, the change would mix two errors.
9. **Intervals: fair.** Fifths of 60 time units. For a quantity with memory 1, 9 or 20 time units I find 94.7, 93.6 and 91.2% coverage instead of 95.
10. **E2 may fail** (limits): d at most 0.10 between two halves, wave by wave, is strict for a box with two streaks. Then the answer is "no answer"; the line stays. **E3** is reachable but coarse: it shows that a missing class is seen, not that a 25% error is.
11. **E5** (limits): one side run with uncertified maps blocks all words. On my noisy made-up R all maps were certified at borders 1e-5, 1e-6, 1e-7, with 24 and 48 modes, single precision included; r and d moved by 0.002 at most. So it is reachable.
12. **E6 isn't in the program** and "fall" isn't defined (limits, C2). Nor is "d of Q3 over the true production of -uv", promised in section 3 (minor: print it or strike it).
13. Stars in the table leave out the border and mode errors (minor); "one by chance" holds only if the 20 cells are independent.

## Question 4: what may be said
MAY: "With D's true averages put in, form 1c's exchange [misses / misses by more than twice] on [question], r = .. +- .., d = .. +- .., line crossed: .. . So D's averages aren't a steady state of form 1c."
   "Not shown wrong here on [question], within these intervals." "No answer, because [check]."
MAY NOT: that pair equations fail; which part of form 1c is guilty; that agreement supports it or that its own solution is near; anything on a full channel, other speeds, slopes or benchmark rows; that it is better or worse than another form.
**Given away:** nothing on rows. Re_tau 150 was cleared by the row guard; the simulation's log and this program print no friction, bulk speed or profile. The table does show where the form errs, which is what a later design would use; C4 covers it.

## Question 5: code, order, time
14. K1, K3, K4 replayed: same words and counts (12 s). K2 with a sixth of the draws: inside both lines (56 s). **The program itself had no committed test;** I ran sample, all nine forms and word on random made-up fields (51 s): it works end to end, refuses all words there, as it should, and handles 64-type runs in their own basis.
15. Order: plan, lines and program came in one commit (05:45 UTC), before any average is committed; status pages agree. Nothing shows that a true R was read. The prediction is written down.
16. Time: about 6 h for S1 to S5 after the marks (about 11:30 UTC), 5.5 h more for S6: fits before 27 December 09:00 UTC if S6 starts by 22:00.

NOT CHECKED: K5 (not written yet; its commit and result must be on the branch before S3); `verify_logs.py` (scripts run directly); costs on 48 modes with all 484 waves; `_chdns.cpp`; the bench's fading and partner sum beyond K2, K4 and my net; whether true noise is as mild as on made-up fields (real fields aren't Gaussian).
My scripts are beside this report (noise.py, fade.py, border.py, slip.py). In my copy of the program the pool was set to 2 processes. Repository unchanged.
