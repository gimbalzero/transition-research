JUDGE REPORT  mode=GATE  item="v4 sizes runs"  commit=e80709f08d5acd4c99b26434ba9e7f521862c3e2  (counting page: 4bc9019b9)
VERDICT: NOT TESTABLE as committed. The fixes are small; with B1-B4 done it would be FROZEN WITH LIMITS.
Reason: the derivation holds, but the program stops at 8 core hours, not the stated 10, the step table can assert something its own printout contradicts, and the noise streams of different draws overlap.
(Paths below are under reports/turbmom_ops/push/v4-mean-and-swirls/.)

REQUIRED BEFORE THE START
B1 (decides). The cap is 8 core hours, not 10. programs/sizes/sizes.py:5 sets w.CAP=10*3600, but where.py `def run(d, jobs=jobs, cap=CAP)` bound its default when it was defined, and sizes.py calls w.run(a[1], jobs) with no cap. inspect.signature shows 8.0 h while w.CAP shows 10.0. My estimates of the need are 7.0 to 7.6 core hours (short timings; where_launcher.log.txt), against the lines' "about 8". The margin is thin or nil. A stop gives "REPORT ONLY: not run", and the saved time file makes a restart stop at once.
B2 (decides). The step for NOT TOLD APART can be false. The word uses p=.18 only; .07 and .35 "decide nothing". Fours alone is one curve at every p, so if either is printed ABOVE or BELOW while .18 is not, fours alone is told apart, yet the step says "say so: fours aren't excluded". The table must not allow that sentence in that case.
B3 (limits). Draws do not have separate random streams. seed() differs by 10 between neighbouring draws of one arm. ex.c builds 16 lane states from consecutive splitmix outputs, so seeds 10 apart share 11 of 16 lane states exactly, 20 apart 6, 30 apart 1. One S arm has 768 lane streams, 262 distinct. "294 different noise seeds" (sizes_checks.log.txt) does not show independence, and the t bar assumes it. In S the shared lanes get identical stirring; in U identical starts. My short test (S, p=.07, batch series of different sign draws) showed no excess correlation: mean .15 over six planned pairs against .21 with unrelated seeds, after one first pair at .48 against .22. So an effect is not shown, and a small one is not excluded. The earlier where runs (seed step 100) have no such overlap.
B4 (limits). Power is stated only for the joint word at .18. Power at each p, what the table's sentences may say (items 1-4 below) and "adds to W_4 alone" (finding 5) should be right in the file before the run.

CLAIM 1, steps 1-6 ("By hand"): correct.
- Walsh expansion, closedness, F(p)=sum W_m(1-p)^m, g(p), even sizes, no size two and the flip of all signs re-derive. g'(0) = sum m w_m.
- Counts rerun: sizes_count, sizes_cases and `sizes.py checks deep` are identical to the committed logs. My own recount at 94 waves gives 774 trios, 1116 fours, no trio with all couplings zero.
- The stated assumption is stronger than needed (minor). Start and noise are symmetric under turning one wave, so the identities hold for the expected run average even with several steady states or finite run time. W_m then belong to that average. The rival "more than one steady state" cannot produce odd or size-two sets.
- Step 6 is not a check on step 4 (minor). u -> -u maps any quadratic net onto the all-flipped one whatever the counting, so it can only catch a program fault or seed scatter.
- The hand-formula check in sizes_cases.py sums over all subsets, so it checks the Walsh identity and not closedness (minor).

CLAIM 2: the first half is right, the second is mis-stated.
5 (limits). g = 1-(1-p)^4 for fours alone has nothing free. But "such a term ... adds to W_4 alone" is false. Members of the four-corner term that hold each trio twice go to W_0 (dropped-term/page.md section 5: 1296 of 8208, worth -.0013 S and -.0024 U). Four couplings reduce mod 2 either to nothing or to a closed four, so it is W_4 and W_0 only. W_0 cancels from g, so the curve argument stands.

CLAIM 3, "What the curve can and can't say": right as far as it goes, not complete.
- BELOW also excludes fours alone, since it needs some W_m with m>=6, and a negative one. The table says only "report".
- NOT TOLD APART does not point to fours: signed mixtures can hide (item (a)).
- "Can't be the whole gap" holds only as "cannot reproduce the stress at all p". A four term could still equal the gap at p=0.
- "Lines blind to signs" must be read as lines that do not change with p. The solved state's averages do (item (b)).

CLAIM 4, programs: otherwise as the lines say.
- y = (a - f) - g4(all - f), the sign s=sign(G) (G is negative) and the flow-error coefficient 2(1-g4)fe are right. 294 runs is right. Signs are nested in p, U and S have separate sign draws, the put() pairing is consistent and energy is kept.
- Noise is independent between arms. The pairing is of signs only.
- U is unstirred (q=0), so its "noise seeds" set only the start (minor).
- No time-step or second-resolution check is in the run (limits). The earlier judge excluded a step effect only to about a tenth of the gap, against a fours-to-sixes distance of .148. Screen-grade.
- "About .145" for the random arm: the shares are .138 to .146 (minor).
- U and S are one net, so "ABOVE in both" is not two independent looks (limits; the lines do not say it).

CLAIM 5, steps and words. The words can fail either way.
6 (limits). "No work of version 4 goes into a first-order correction by fours" does not follow from ABOVE. ABOVE is compatible with fours carrying most of the gap: a difference of .05 of the gap, just outside the bar, leaves the "at most" figure near .9. It is a choice about effort and should be labelled as one.

Choices not listed (minor): one sign per wave trio for all its swirl couplings; both families must agree; the 95%, 3-error and 1% thresholds.

Record. Nothing I read answers it at 94 waves. It already leans: the seen random arm (.60 +- .11 against .46 for fours) is above fours by more than its bar, which is declared. dropped-term at size 4 already has the first-order four term with the wrong sign for the gap.

ADDITION (a): can the three p together part fours from products of fours?
Stated before any planned run. Assumed per-draw stress scatter: U .0042 for the p-arm and .0035 for all-scrambled; S .0030 and .0015 (from where's arms near p=.14). Scatter at .07 and .35 has never been measured. 24 draws, 95% bar, one family:

 p    | bar, U/S    | sixes alone | half sixes U/S | quarter sixes U/S | eights alone
 .07  | .043 / .038 | 1.00        | .64 / .75      | .20 / .25         | 1.00
 .18  | .044 / .035 | 1.00        | .92 / .99      | .38 / .54         | 1.00
 .35  | .047 / .035 | .99-1.00    | .58 / .84      | .18 / .30         | 1.00

Sixes weight needed for 80% power: U .60, .42, .64; S .53, .33, .47. The committed made-up cases use a larger S scatter and tell half-and-half jointly in only 12 of 20.
- Pure sixes or eights of one sign: yes.
- Small admixtures: no.
- Sixes against eights: no. The two difference curves over the three p are nearly proportional (singular values .40 and .017).
- Signed mixtures: no. w4=.33, w6=1.67, w8=-1 lies -.019, .000, +.026 from the fours curve at the three p, inside every bar.

ADDITION (b): the averages shift with p.
Correct, and it limits every step. W_4 is the sum of the expansion coefficients of the SOLVED steady state: it holds all orders in the couplings and the response of all energies and stresses. It is not a ring term evaluated with fixed or with the flow's own averages. A ring term on averages that change with p does not have the curve 1-(1-p)^4, because its prefactor moves with p.
1. ABOVE. Allows: in the solved state some W_m with m>=6 is not zero, and a first-order four term on p-independent lines cannot give the stress at all p. Forbids: anything about ring terms on the solved state's own averages, about closures on fours solved together, about longer lists of ring terms, or about the fours' share.
2. BELOW. The same, plus some sets work against the gap.
3. NOT TOLD APART. Allows: at this p and bar, the curve is not told from fours. Forbids: "fours carry the gap", "a ring term gets it" (the curve is divided by the gap, so it says nothing of a term's size or sign), and use against a printed ABOVE or BELOW at another p.
4. Missing run, failed check, families differ: report only.
"NOT TOLD APART in both: one ring term with the flow's own averages is worth deriving" does NOT follow. The word tests neither the term's size nor its sign (at size 4, on pair lines, the sign was wrong), and the curve is not that of a term on averages that move with p.
"ABOVE in both: no finite list of ring terms is worth more work" does NOT follow. Sixes alone gives ABOVE and is a finite list, and a finite list solved together with its lines makes all higher orders.

SEPARATE ITEM: true_fours.md, sizes_free.py and its log at 4bc9019b9. SOUND WITH LIMITS.
- The count is right. The linear algebra is correct, and my own recount at 94 waves gives 682 closed sets, rank of fours 642, 40 free signs, 40 trios in no four, 0 free on the others.
- "Every closed set among the other trios is a product of fours' signs" follows: the closed sets supported on covered trios have the same dimension as the span of the fours, which lies inside them, so they are equal. Then "fours true, rest scrambled" equals the flow with only the uncovered trios' signs free.
- It does not cover closed sets containing an uncovered trio (40 of 774 at 94 waves).
- "5% of the strength" reproduces (.051) but the committed program and log do not print it. "The ones I looked at lie at the net's edge" has no committed program or log. Both are unverified by the page's own record.
- U and S rows are one net: four nets, not eight checks (minor).
- May claim: on these four nets, keeping every closed four true fixes all sign information except that of the trios in no four. May not claim: that fours carry the gap, or that a closure on fours is good (the page says so).

WHAT THE RESULT MAY CLAIM (after the fixes), screen-grade, on this one 94-wave box net with free-slip planes and the mean shear given: how the flow-twin gap depends on the chance of a random trio sign, and whether that dependence differs from 1-(1-p)^4 at the p tested, with bars.
WHAT IT MAY NOT CLAIM: which sets; any share per size; anything about ring terms on the solved state's averages or about closures solved in full; walls, an answering mean, other nets or wider size ranges; a cause; converged numbers.

NOT CHECKED
- No planned run was completed or read. By mistake I started one (U, p=.07, draw 1, half 1): the `one` command ignores the batch-limit argument I added. My 60 s timeout killed it, I did not read its output, and it is deleted.
- My program tests used S, p=.07 sign draws at short length and printed correlations only.
- Time-step effect, resume bit-identity for sizes.py, and the launcher end to end.
- push/ pages beyond dropped-term, one-partner (in part) and the where files; my record search was by keyword.
- The page.md change in 4bc9019b9.
- tools/verify_logs.py was not used: these scripts take arguments and log to .log.txt, so I reran and diffed them directly.
- No closed file was opened. Nothing of others was changed; my scratch directory is removed; no process of mine is left running.
