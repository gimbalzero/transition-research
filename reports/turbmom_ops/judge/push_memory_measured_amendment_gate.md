JUDGE REPORT  mode=GATE  item=push/memory-measured/amendment.md  commit=7a27dea4eb3a1084ad15b14e071c7e6f70ea256c   (Annelise)
VERDICT: FROZEN WITH LIMITS
The new reading is sound as far as I could test it, and sets 4, 6 and 5 may run once three conditions are met. The added outcome contradicts itself, and D_S does not measure the effect of partner size.
MAY IT START: yes, with named conditions (B1 to B3 before the start, R1 to R3 before the windows are read).

FINDINGS (most serious first; A1 to A5 are the sections of amendment.md)

1. [decides, for the added outcome] A4's new outcome cannot occur if its own premise is true.
   It needs "all classes fail alike AND the product line lies in each interval of rho". I ran the product of analyse2.py on set 1's spectrum, with the new edges and T = 0.48:

       class   product rho   same thing as f   word that f would give
       L       0.828         0.75              fails
       M       0.831         0.76              fails
       E       0.807         0.71              fails
       S       0.724         0.41              fails badly

   So if memories simply multiply, D_L = -0.06 and D_S = +0.55. That is "not alike, E longer", far outside +-0.14. "Alike" and "on the product line in every class" exclude each other at the planned precision.
   A4 gives only lengths (0.81, 0.81, 0.79, 0.72), which look alike. It does not say that the words on f, by its own expectation, will not be alike.
   Further faults of the same outcome:
   - The product has no error bar.
   - "Each interval" does not say whether set 4, set 5 or both are meant. With both, eight intervals of about 93% coverage all hold a true value only about half the time (0.93^8 = 0.56, if independent). Missing the outcome would therefore mean little.
   - "Alike" is defined for L and S only, never for M.
   - Its reading ("the theory's error is that it takes average and answer for equal") goes against plan section 6, row 5: "If answers and averages differ, no such reading is made from the words."
   - It rests on single curves that the opening paragraph itself sends to an audit.

2. [decides, for what D_S may say] D_S mixes size of partner with size of wave.
   S reads waves 16 to 23.5; E reads waves 5 to 12.7. set1.log already shows the two-time average falling with wave size alone: f 0.77, 0.63, 0.45, 0.28. The +0.55 above contains no effect of partner ratio at all.
   "S not alike" is thus the expected result even if partner size is irrelevant. The plan calls D_L and D_S "the main answer". After set 1, D_S cannot carry that reading, and the amendment does not say so. D_L is much cleaner: two legs and the output band are shared, and the product predicts -0.06.

3. [limits] The product line for S is not the product of the measured memories.
   analyse2.py uses theory curves stretched to the measured length. In S the measured averages go negative (-0.077), and the stretched curves do not follow that. I multiplied the measured curves themselves (each band's fluid/theory ratio, interpolated in ln k):

       class   stretched, rho (f)   measured curves, rho (f)
       L       0.828 (0.75)         0.833 (0.76)
       M       0.831 (0.76)         0.850 (0.78)
       E       0.807 (0.71)         0.840 (0.75)
       S       0.724 (0.41)         0.830 (0.55)

   The gap for S (0.11 in rho) and for E (0.03) exceeds the planned half widths (about 0.02 or less). Being "on" or "off" the line is then decided by how the line is built. D_S from measured curves is still +0.32. Waves below 4 take the f of the 2.5 to 5 band (np.interp clamps), so L's large leg is a guess.

4. [limits] The gate did not test the reading that production uses, and the amendment does not say so.
   check_trio.py passes V as a third argument to Trios. The legs are then u(X) - V(X). run2.py subtracts nothing. The only mention is a docstring in trio.py ("used by the check only"); neither the pass-line docstring nor A3 has it. The dropped term, dX_weak . grad V, is part of the Lagrangian velocity of the theory and forgets at the same order.
   I ran the missing case: same flow and seeds, first order in the weak field, legs as in production; 6 draws for L, M, E and 4 for S.

       class   gate's legs: length ratio, equivalent f   production legs: length ratio, equivalent f [95%]
       L       1.003, 1.06                               0.999, 0.99 [0.93, 1.03]
       M       1.004, 1.06                               1.001, 1.01 [0.97, 1.05]
       E       1.008, 1.14                               1.000, 1.00 [0.98, 1.02]
       S       1.003, 1.08                               1.001, 1.04 [0.99, 1.10]

   So production's reading agrees with the theory, better than the gate's version does. This removes the worry in substance. It is my run, not a committed one.

5. [limits] The carrying line is almost blind to the quantity the words use.
   Length within 15% admits any f from about 0.4 up to no forgetting at all, because the theory's curve loses only 10% by the last lag. The words need f within 0.87 to 1.15. The line does exclude the old fault (carrying, length ratio 0.16 to 0.30). It could not have caught eddy forgetting misread by a factor of 2. The numbers in finding 4 do that, but only for one steady flow of one size.

6. [limits] The intervals are somewhat narrower than A3 says.
   check_cover.py uses noise independent between windows and between lags. In set 1's single curves (8 to 12.7) neighbouring windows correlate at 0.33 to 0.35, and window energy at 0.82. Standard errors with blocks of 6 to 10 windows are up to about 20% larger than with 3. The new windows are shorter (0.48 against 0.72), so a group of three spans 1.44 time units, not 2.16. "Nearer 92 to 94%" is therefore an upper estimate.

7. [limits] Word S hangs on very small lengths. Near f = 1, d ln rho / d ln f is 0.20 for S against 0.54 to 0.60 for the others. "Holds" for S means rho within 0.968 to 1.025, so an error of 3% in length is enough to lose it.

8. [limits] The production checks are not carried over by name.
   "Unchanged" does not list plan section 7: steadiness, k_max eta, set 6 against set 4, and the halved step on 4 windows. The new reading has its own path step (2 dt, second order), and check_twin2.py uses the same step on both sides, so it cannot show a step error. A2's phrase "3, resolution of set 4" covers only one of these.

9. [limits] Timing. A2's own figures give (84 x 285 + 48 x 1180 + 60 x 1180) s / 4 = 10.5 h plus spin-up, not "about 16 hours". status.md expects the end about 14:00 UTC on 27 December; push_12_26.md rule 11 wants last results by 09:00 UTC. A stop before set 5 is likely. Then there is no joint word.

10. [minor] The lines of check_twin2.py and the scatter trial first appear in the same commit as their logs (7a27dea). "Written before its first run" cannot be checked there. The state file and trial windows are not committed, so neither log can be reproduced from the repository.
11. [minor] A4 calls single answers "near the theory" and includes f 0.82, which the plan's own rule calls "fails, too short".
12. [minor] At N = 96 the particle grid does not simply hold "waves below 24". Waves of 24 to 32 fold back onto label waves of 16 and up, inside class S. Their signs are independent, so I expect noise, not bias; set 6 folds differently and would show it.
13. [minor] check_run.py tests the resume of run.py only. I ran run2.py at N 48, stopped after one window and resumed: dF, E, eps, spec and state are bit-identical.

RULINGS ON THE CLAIMS
1. Upheld with limits. Carrying is out (finding 4). But a swirl that is only turned, not distorted, by a larger one also loses signs, since components are kept in fixed axes. The theory uses the same velocity, so the comparison is fair; the sentence "only where really distorted" is too strong.
2. Upheld, to the theory's own leading order. Label at the earlier time, reading at the later: this is the theory's order. Production legs give the theory's curve in the one flow where it is known.
3. Upheld with limits. trio.py, run2.py and analyse2.py do what A1 says; seeds, windows and lags in launch2.sh match A2; groups are 28, 20 and 16. Limit: the gate runs another variant (finding 4).
4. Upheld on the git record. Lines at 74e0c17 (13:58), first log at cd52fbd (14:21), trio.py and check_trio.py unchanged since. All four classes passed the lines as written. Limits: findings 4 and 5.
5. Upheld with limits. Without noise the program returns 0.6000. With 8 groups a "99%" interval covers 92.5 to 95%, so one miss in four classes has a chance of about one in four. Limit: finding 6.
6. Upheld with limits. Windows, lags, seeds, classes and words are fixed. The added outcome is not usable (finding 1).
7. Upheld with limits. The section openly says "too short" is expected and not blind. It does not say that its expectation is also "S not alike" (findings 1 and 2).
8. Upheld with limits. Words on f may be given class by class, and to D_L. A D_S word may be printed, not read as an effect of partner size.

COULD THE READING STILL MISLEAD, UNSEEN BY THE CHECKS?
- Wave size taken for partner size: shows as D_S > 0, with L, M and E close together. Expected.
- Fluctuating energy, theory taken at the mean spectrum: I averaged the theory over fifths of set 1's windows by energy. It shifts f by 0.3 to 0.5%. Not a danger.
- Step error in the paths: shows as a common shift, largest in S. Set 6 has another step and would show part of it; the halved step would show it directly.
- Intervals too narrow: a word won or lost by a hair, or set 4 against set 6 "DIFFERS" without cause.
- Strong distortion by many sizes at once: no check has a known answer for this. It would look like a true failure of the theory. Agreement with twin runs shows the derivative is right, not that the yardstick is.

DOES THE GATE TEST WHAT THE READING IS USED FOR? Partly. It shows that carrying is out and viscosity is seen. It does not test the production legs, nor eddy forgetting to the 15% in f that the words need. My run closes the first gap, and the second for one steady flow.

ARE THE OUTCOMES COMPLETE? The plan's are, through "a pattern without a row is told class by class, without a reading". The added one is ambiguous and cannot be met as meant. If left as it is, it could be claimed or denied after the fact by the choice of set, of product and of the meaning of "alike".

CONDITIONS
Before the start:
 B1. The added outcome is withdrawn, or restated so that it can occur and is unambiguous: which sets, which product, with what uncertainty, what "alike" means. It must not conflict with plan section 6, row 5.
 B2. The file states, in f and in D, what the product already predicts (S "not alike", E longer), and that D_S alone is no evidence on size of partner.
 B3. A3 states that the gate removed V from the legs and that production does not, and what its line admits in f.
Before the windows are read:
 R1. A committed script and log of the carry flow with production's legs, every class, its line in f fixed before the run. A class that misses is dropped, as A3 has it.
 R2. Plan section 7's production checks are named for sets 4, 5 and 6, and the halved step is done for the new reading.
 R3. The single curves behind the product are audited before any product number is quoted. Without that the line stays unprinted.

WHAT THE RESULT MAY CLAIM
- Class by class, at two nearby speeds (R_lambda about 42 and 50 to 60): the memory of a trio in the moving frame holds, fails or fails badly against this theory on the same spectrum, with side and f.
- D_L alike: no difference seen between like-sized partners and much larger ones, at ratios of 2 to 13.
- D_L not alike: a difference between these two classes.
- All fail, too short: the theory remembers too long for trios here. This was expected from set 1.
- All hold: single averages being short does not carry over to trios. This would go against the author's expectation.
- Set 4 and 6 only: words of one speed, no joint word. Undecided: nothing more.

WHAT IT MAY NOT CLAIM
- That size of partner matters, from D_S or from S alone.
- That memories multiply, or do not, from the added outcome or from the product line as it stands.
- A blind prediction; a repair, number or form for any equation; anything on shear, walls or high speed.
- That the gate proved the reading right in real turbulence.
- "Fails" or "holds" by a hair as firm.

NOT CHECKED
- Committed logs were not replayed through tools/verify_logs.py: the longer checks need about ten minutes or more on the busy machine, and check_twin2 and trial2 need files that are not committed. My run of the gate's variant used the gate's seeds with fewer draws; it gave ratios of 1.003 to 1.008.
- check_theory, check_box and check_run logs were read, not rerun. tri.cpp was read, not re-derived.
- The halved step for the new reading. The theory's published formulas against the paper itself. Any window of set 2 or of the trial.
- The gate and product numbers above are my own, from scripts and logs in /tmp/claude-0/s/114099247258/scratchpad/annelise/ (gate_prod.py, g1.log, g2.log; prod.py, p.log; corr.py). They are not committed.
- I changed nothing in the repository or the worktree and stopped no process of others. The folder is left in place because it holds this report.
