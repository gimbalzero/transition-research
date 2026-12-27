JUDGE REPORT  mode=AUDIT  item=push memory-measured trios  commit=e9d1ad672fb82951cd1ec21a32bb7585cbf97d44   (Mirela)
VERDICT: UPHELD WITH LIMITS
All numbers and words reproduce from the committed data, under rules frozen before the windows. A known-answer test of my own shows that the shortness is not made by the reading or by the theory's kernel. "Alike" is right as defined, but it says less about partner size than the page's first line does.

Files without a path are in reports/turbmom_ops/push/memory-measured/. "f" is the page's f.

## Decisive test (mine; not in the repository)
Start from a Gaussian field with set 4's mean spectrum, no viscosity, no stirring. There Kaneda's curve must be right at early lags, with all sizes distorting at once. I used the author's box, classes, signs, particles, reading and theory (N 96, step 0.006, 69 draws). f at each lag, +- one standard error:

| Class | Gaussian start, lag 0.048 | lag 0.120 | lag 0.240 | Set 4, lag 0.048 | Set 4, lag 0.240 |
|---|---|---|---|---|---|
| L | 0.989 +- 0.006 | 0.979 +- 0.006 | 0.959 +- 0.009 | 0.80 | 0.80 |
| M | 0.999 +- 0.003 | 0.992 +- 0.003 | 0.975 +- 0.003 | 0.81 | 0.77 |
| E | 1.002 +- 0.002 | 0.994 +- 0.002 | 0.976 +- 0.003 | 0.78 | 0.74 |
| S | 0.998 +- 0.007 | 0.953 +- 0.005 | 0.837 +- 0.009 | 0.55 | none, curve below zero |

- Reading and theory together return about 1 where 1 is the right answer, for L and for E. This closes the gap the gate left open (one steady flow of one size).
- In the runs f is about 0.8 (S: 0.56) from the first lag, 0.024, on. So the shortness of L, M and E belongs to the developed flow, not to the method.
- ln f(E) - ln f(L) is slightly positive here (+0.01 to +0.02) and negative in the runs. So the sign of D_L is not made by the reading either.
- For S, up to 0.16 of the shortfall at late lags appears from a Gaussian start too. Set 4 has viscosity and stirring and this test has neither, so the columns are not strictly like with like.

## Rulings by claim
1. UPHELD WITH LIMITS (findings 2 and 3). My f at other cuts (theory at 5, 10, 20, 50, 80%) stays at 0.78 to 0.83 for L, 0.77 to 0.80 for M, 0.74 to 0.78 for E, in all three sets. Leaving out blocks of 6 to 7 windows gives standard errors of 0.013 to 0.020 in ln f at the frozen cut. No word changes.
2. UPHELD WITH LIMITS (finding 1).
3. UPHELD WITH LIMITS (finding 4). That it says nothing on partner size is right.
4. UPHELD. firm.py on my own reruns gives the committed log line for line. Set 6 passes the plan's rule for all four classes; S passes by point value only (-0.089 against 0.10, interval without zero), as the page says.
5. UPHELD as a list of disclaimers.
6. Section 4: UPHELD WITH LIMITS (findings 5 and 6).

## Findings
1. [limits] **"Alike" is close to built in, because the third swirl's own memory hardly matters in class L.** I changed only the memory of the large partner (waves 1 to 2.5) in the theory, on set 4's spectrum (sets 5 and 6 agree within 0.02):

   | f of the large partner | 0.4 | 0.77 | 1 | no eddy forgetting at all |
   |---|---|---|---|---|
   | f(L) | 0.78 | 0.96 | 1 | 1.08 |

   - With both shared legs at 0.77 and the partner exactly as the theory says, f(L) is 0.79 and f(E) 0.77: alike.
   - Starting from the theory, the partner's own f must fall below about 0.56 to move ln f(L) by 0.14. No partner memory, however long, does it the other way.
   - So D_L does not test whether the theory treats the large partner's own memory rightly. It tests whether being in a trio with like-sized swirls, and not with a large one, brings an extra error. For that it has the power: its half width is 0.02 to 0.04, so a true difference at the line would hardly ever have read "alike".
   - The page says "the test sees only what the third one changes". It does not say how little that can be.

2. [limits] **Answer line 1 misstates what is alike.** The question is put as "is the memory of three like-sized swirls the same as with a much larger partner?" and answered "yes". The memories are not the same: at lag 0.24 in set 4, E has 0.110 left and L 0.211. What is alike is the factor by which each misses its own theory curve.

3. [limits] **"Forget 1.3 times faster" holds for the eddy part only.** Viscosity is left out of f. The whole memory (rho) is 14 to 17% shorter for L, M and E, and 19 to 25% shorter for S. Answer line 2 and section 4 ("wrong by about 1.3", "about 2") give the factor without that. Section 1 does define f correctly.

4. [limits] **S is less certain than "about 10%".** Its f also depends on the cut:

   | S, theory cut at | 5% (frozen) | 20% | 50% | 80% |
   |---|---|---|---|---|
   | set 4 | 0.48 | 0.51 | 0.54 | 0.56 |
   | set 5 | 0.55 | 0.58 | 0.61 | 0.64 |
   | set 6 | 0.53 | 0.55 | 0.57 | 0.59 |

   "Fails badly" stands with the frozen cut, also after adding set 6's shift of 0.09 to set 5 (0.60). It would not be safe at the second speed with an early cut plus that shift. The second speed has no finer-grid run of its own. "Too short" is safe everywhere.

5. [limits] **Section 4, first bullet.** It repeats the plan's sentence that a memory wrong by less than 1.5 can't be the main cause of misses of 1.8 to 2.5.
   - That sentence is an assumption of the plan (section 5). I found nothing in this folder that shows how an error in memory carries over to those misses, which are in other flows (weak shear, small box).
   - The page gives S (about 2) beside it, but not the two-time average at waves 8 to 12.7 (f 0.45 / 0.52, also a factor of about 2), which is on the other side of 1.5.
   - So the bullet neither clears memory nor blames it.
   Second bullet: supported for these two classes and waves, read with finding 1. The "Not said" list is right and needed.

6. [limits] **What is measured is what a trio does to itself.** The random signs average away whatever one trio hands to another (plan.md, section 3). By the same argument, when two legs change together and the trio becomes another trio of the class, that is counted as lost. The theory's product of three memories has no such exchange either, so the comparison is fair. But it is not the full answer of a class of trios, and report.md does not say so. This is an argument from the reading's definition; I did not run it.

7. [limits] Section 2 says memory falls short more at smaller waves "whatever the partner". No committed measurement by partner exists at small waves; that comparison was given up at its gate (small_plan.md). The support is the single swirls only.

8. [minor] "The difference is measurable" holds for each set's own interval (set 6, my computation: [-0.090, -0.015]) and for the 12 chains together: 11 of 12 are negative, mean about -0.05. Single sets are weaker when whole chains are the unit: set 5's run from -0.001 to -0.109.

9. [minor] Answer line 3 says a single swirl's answer lasts "as long as the theory says", without the range. It holds at waves 2.5 to 12.7 only; from 16 there is no joint word (section 3 of the page has it).

10. [minor] The starting states of check_step2 and check_twin2 and the raw windows are not committed, so those two logs and the packing step can't be replayed.

## Were the frozen rules kept?
Yes; I found no change after the freeze.
- plan.md, amendment.md and all programs used for the words are unchanged since bd573df (26 December, 17:25). The first windows of sets 4 to 6 were committed at 23:19.
- Windows (84, 48, 60), seeds, groups (28, 16, 20), lags, order 4, 6, 5, lines and cut are as fixed. The record shows each set committed complete before its reading.
- Steadiness (0.96, 1.06, 1.02) and k_max eta (1.52, 1.97, 1.52) pass.
- B1 to B3 are in the text. R1 and R2 have logs committed before any set was read. R3 was kept: no product line is printed.
- The outcome was expected beforehand, and the page says so.

## Could something else make the result?
- Reading and theory's calculation: no for L, M and E (decisive test).
- Cut and window: no for L, M and E; S moves in size (finding 4). D_L stays between -0.03 and -0.08 at all cuts.
- Statistics: no. Larger blocks keep the words.
- Changing energy: no. The theory averaged over sixths of set 4's windows, sorted by energy of the large waves, moves f by 0.3% or less.
- Stirring: it acts only on waves up to 2.5. The partner's memory hardly enters f(L), which limits its effect there. I did not vary the stirring.
- Choice of f: with rho the gap between E and L is also small (0.835 / 0.858, 0.827 / 0.850).

## Baselines, ingredients, kind of run
A measurement against one theory. No rule is scored, no constant enters, no standard model applies. It may not be cited as evidence for a law.

WHAT THE RESULT MAY CLAIM
- "In a steady stirred box at R_lambda 42 and 53, moving with the fluid, trios with two legs at waves 5 to 12.7 lose their own memory faster than Kaneda's theory says on the same waves and measured spectrum. The eddy part of the forgetting runs about 1.3 times faster (f 0.74 to 0.80); the whole memory is about 15% shorter."
- "The theory misses by nearly the same factor whether the third swirl is like-sized or 2 to 13 times larger (difference in ln f -0.06 and -0.05, line 0.14). The two classes share two legs, and the large partner's own memory hardly enters. So this shows no large extra error for like-sized trios, and not that the large partner's memory is right."
- "Trios at waves 16 to 23.5 fall short by more (f 0.48 and 0.55 with the plan's cut; the size depends on grid and cut). This says nothing on partner size."
- "It was expected from the single swirls. For waves 5 to 12.7 it is not made by the method: from a Gaussian start the same program gives the theory's value at early lags (judge's test)."

WHAT IT MAY NOT CLAIM
- That like-sized trios and trios with a large partner have the same memory, or that partner size does not matter in general.
- That the theory treats a large partner's memory rightly or wrongly.
- That whole memories are 1.3 or 2 times too long.
- That memory is, or is not, the cause of form 1c's misses; that transfer or stress is wrong; any correction factor.
- That memories multiply or don't; any cause beyond "the developed flow, not the method".
- That small waves fall short "whatever the partner".
- Anything on shear, walls, high speed or larger size ratios; a blind prediction.

WHAT I RAN
- analyse2.py on sets 4, 5 and 6: logs and json files byte-identical to the committed ones. firm.py on my json files: identical to firm_sets_4_5_6.log.
- check_prod.py LME 64 12 75: all numbers as in check_prod.log.
- My own, in /tmp/claude-0/s/114099247258/scratchpad/mirela_work/ : gauss.py and ganal.py (Gaussian start), sens.py (partner's memory, energy sixths), an.py (cuts, blocks, chains).

NOT CHECKED
- The runs themselves; only the packed data. check_prod for S, check_trio, check_twin2, check_analyse2, check_cover, check_step2 and check_small_gate were read, not rerun.
- Kaneda's formula against the paper. The Gaussian test supports its kernel at early lags only.
- The Gaussian test at set 5's spectrum, with viscosity on, or on a finer grid.
- The single-swirl results (audited by another judge) and the papers named in section 6.
- tools/verify_logs.py was not used: I ran the scripts directly and compared the output.

HOUSEKEEPING
No closed file was opened. The worktree is unchanged; I stopped only my own two processes. My folder stays because it holds this report. An attempt to delete my temporary files in it (tmp/ and three *.wide.json) was refused by a safety check, so they are still there.
