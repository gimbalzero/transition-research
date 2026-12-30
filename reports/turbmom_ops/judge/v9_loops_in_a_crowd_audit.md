JUDGE REPORT  mode=AUDIT  item=v9 loops in a crowd, result  commit=80ccbae7db3c03636ea5535648e7221d8c2b0ed0  (Ragnheid)

VERDICT: UPHELD WITH LIMITS
The formulas are right and complete at their order and the logged numbers reproduce. Claim 3's sizes belong to the page's own choices, claim 4 is not converged, and claim 2 needs narrower words.

PER CLAIM
1. Follows, by the lines as frozen: 4 last, 3 cancel, 1 not settled (own reader, ragnheid_reader.py). The one unsettled cell is a program artefact (finding 2).
2. "L is not zero" holds. The wording around it goes further than the lines (finding 4).
3. Holds only for loss k^2, reading along P and these four trios. Does not hold as a statement about energetic waves (finding 1).
4. Not established (finding 3).
5. Counts right; two sentences unsupported or loose (finding 5).

FINDINGS (most serious first)
1. [decides claim 3] The size is carried by choices nothing forces. Same P, K, L, other choices that are as fair (ragnheid_fair.py n=3 radius 6; ragnheid_fair6.py n=6 radius 5 confirms the rows quoted here). L/K along P:
   loss constant in k: trio 1 -.18 (U1), -.22 (U2); trio 2 -1.72 (U1), -.28 (U2).
   loss k^(2/3): trio 1 U2 -.17; trio 2 U1 -.77, U2 -.16.
   loss k^2, further trios with energetic waves: (100; 120) U2 -.27; (110; 112) U2 -.15.
   So among energetic waves L reaches 1.7 K, not 11%. The page's trios 1 and 2 give 3 to 11% only with loss k^2.
   Reading one wave instead of along P (ragnheid_nt.py, n=4): trio 1 U2 gives .17, .10, .03 for the three waves, so one cell reads "lasts" or "cancels" by the choice of wave.
   "As large as K in some trios of small waves": trio 3 has a wave of length 1, the most energetic there is under U2, so it is not a trio of small waves. Trio 4 with U2 is .14.
   With other spectra (exp(-k^2), k^4 exp(-2k^2), n=3 only) K changes sign in trios 3 and 4 and L/K runs from -8 to 12: the ratio is then set by cancellation inside K.
2. [limits claim 1 and the table] K is not converged in the ball radius, and the cause is in the program. crowd.py.txt, kernels(): partners p run over the ball, q = k - p is unbounded, weight 1/2. A pair with one member outside counts half. For |k| near 3 the missed pairs hold an energetic q. ragnheid_cut.py (n=3, radius 4 to 8) settles from radius 5 to 6:
   trio 3 U1: K.P/PP .0623, .0489, .0486 (flat after). Radius 4 is 28% high. "Not settled" is an artefact; settled, the cell is L/K about 16, i.e. "lasts".
   trio 3 U2: L/K -.96 at radius 4, -.87 converged (the table's -.96 is 10% off).
   The other six cells move under 2% of K or keep their side of .1 (trio 4 U2 at n=3: .159 to .157).
   The lines allowed 5% between radii; research rule 7 asks 2%. Trio 3 U2 passed at 4.97%. The frozen count stands as frozen; "doesn't settle" may not be repeated as a fact about the loop. With radius 5 or more the count would be 5 last, 3 cancel: still "depends".
3. [decides claim 4] The whole-wave numbers are one coarse net, n = 2, radius 4.
   n: the same sums at n=1 give L/K .19, .14, .37, .14 (ragnheid_total.py) against .01, .09, .07, -.11 at n=2. n=2 to n=4 is untested for K; L/P at n=2 and 4 differ by up to 2.7 errors (owned).
   radius: never varied for whole waves. At n=1, radius 4 to 5 moves k=3 U1 L/K .37 to .43 (same half-counted pairs, in y as well).
   time step: fixed at 200, never varied. At n=2, k=3 U2, on a sample of 295 partners, K/P is -.0933 at 200 and -.0906 at 600 and 1200: outside 2%.
   "A tenth or less" (section 5, point 3) is false on the page's own table: -.115, which by the plan's threshold would be "lasts".
4. [limits claim 2] "Pairs alone are wrong at the first order beyond pairs, however many waves" is what section 5 of the lines attached to the outcome "last" (6 of 8). The outcome was "depends", with 3 cells registered as "cancels". What is shown: L tends to a nonzero limit as the box is refined, at fixed spectrum, in all 8 cells (7 by the run; the eighth by finding 2). It is this one pair closure, per trio, energies held, no mean shear. "However many waves" means a denser box, not a wider range of scales. "Random signs make it vanish" is certain in advance (independent signs, n^3 terms weighted n^-3): a program check, not evidence. A nonvanishing coupling correction in Navier-Stokes is, from memory and not looked up, standard closure theory; no novelty is shown.
5. [limits claim 5]
   "The flow's loops run through the mean": no committed support that I found. The many-waves audit says the run does not say which rings, how long or which waves.
   "Agrees: the fault doesn't fade": the flow fault is all orders, solved energies, held gradient, up to 192 waves, trend not settled; this is one order, given energies, no gradient. Say "neither shows it vanishing".
   "L undoes K only partly in trios 1 to 3": trio 3 U2 is .87 to .96, nearly all.
   Sign counts (3 of 8; 3 of 4) are right, for these choices.
6. [minor] No gate. It did not let in held-out data or a number into a form, and the lines and program preceded the numbers (dd7384f4; lines 1-6 and the trio code unchanged; section 7 and `total` added after, declared). It matters in this: a gate would have met a radius limit looser than rule 7, no time-step test, and the half-counted pairs.
7. [minor] Logs are .log.txt, run by hand; the result stays PROVISIONAL.

(b) L AND K: CONFIRMED (no finding)
ragnheid_exact.py expands the stationary moments of a truncated periodic box straight from Navier-Stokes: own polarisations, no coupling tensor of the author's, white stirring holding every equal-time 2x2 energy through second order. It includes every coincidence of corners and waves. Against the author's P, K, L on the same set of waves:
   26 waves (trio 1 U1, U2; trio 2 U2), 80 waves (trio 1 U1; trio 4 U1, U2), 170 waves (trio 3 U2).
   Order 2 equals P. Order 4 equals K + L to 3e-5 of L or better (4e-4 at 170 waves).
So the sum over w takes each drawing once with the right weight, K holds the pair closure's whole next term, and no drawing is missing. By hand: with the read vertex fixed the three other vertices are told apart by the read wave they hold, leaving one free wave.

(c) REPLAY
Identical to the log: trio runs (1 2 8 4), (2 1 8 5), (3 1 8 5), (3 2 8 4), (4 1 12 4), (4 2 8 4), (1 1 12 4); wave (6 2 4 4 2000000); total (6 2 2 4); `check`; crowd_read.py.txt. K and L by own program: (b).
(d) Time step for the trio runs: 500 against 2000 moves L/K by under 2% (trio 3 U1 1%). Fine.

WHAT THE RESULT MAY CLAIM
1. "By the frozen lines: 4 last, 3 cancel, 1 not settled at radius 4; it depends on the trio. With the radius converged the eighth cell lasts."
2. "For these four trios and two given spectra, loss k^2, no mean shear, the order-four term the pair closure (energies held) lacks, L, does not vanish as the box is refined."
3. "With loss k^2, read along P, |L/K| is .03 to .11 in trios 1 and 2 and .14 to 1 in trios 3 U2, 4. Other losses or trios give up to 1.7 among energetic waves and more elsewhere."
4. "At n=2, unconverged: |L/K| .01 to .12 for one wave's total. No claim about the limit."
5. "The flow record says pairs too strong; here the sign goes both ways and decides nothing."

WHAT IT MAY NOT CLAIM
"3 to 11% among energetic waves" as a property of energetic waves; "a tenth or less" for totals; "small in the total"; "doesn't settle" for trio 3 U1; anything on real strength, sign in a flow, shear, walls, other pair closures, or channel flow. The page.md status line's "3 to 11%" and "about a tenth or less" carry the same limits.

NOT CHECKED
Holding the stirring instead of the energies (it changes K); n above 2 for whole-wave K; radius for whole waves above n=1; the other three total runs at n=2 (my own loops over the same sums ran at n=1, and on a sample at n=2); the other three wave runs; verify_logs.py; prior literature; the flow record's numbers beyond reading its audit. Other-choice variants were run at n=3 and, for those quoted as confirmed, n=6, not to 2%. No closed file opened; nothing written in the repository (git status clean). My programs and short logs went to the top of the shared scratch folder, not a directory of my own; I removed the logs and unused scripts by name. If another run had used one of those names (nt2.log, nt3.log, fair.log, total_replay.log), it was overwritten.

PROGRAMS (beside this report, /tmp/claude-0/s/982888984227/scratchpad/; each takes the folder of crowd.py.txt as first argument, the reader takes the log)
ragnheid_exact.py, ragnheid_cut.py, ragnheid_fair.py, ragnheid_fair6.py, ragnheid_nt.py, ragnheid_total.py, ragnheid_nt2.py, ragnheid_reader.py
