JUDGE REPORT  mode=AUDIT  item=v7 fives given exactly, page section 10  commit=2bf5a34688faa73da0fe26bfd3492fb9f6088202
VERDICT: UPHELD WITH LIMITS
The runs replay and the pre-set lines are met as stated; but "possible", "only in tiny nets", "more so the larger the net" and the candidate sentence go further than the runs or the algebra allow.

Paths below are in reports/turbmom_ops/push/v7-kept-and-dropped/. "B" = fifth cumulants with a repeated swirl given from the draws. "Equal" = all energies equal.

CLAIM BY CLAIM
1. Program does what the page says: **UPHELD WITH LIMITS.**
2. MENDS at 6 and 9, HOLDS at 12 and 15: **UPHELD.**
3. "No energy goes negative with them on 52 nets; 37 go negative without": **UPHELD WITH LIMITS** (true to t = 6; it is not "stays possible").
4. "Right only in tiny nets; from 12 swirls on equal energies is nearer": **NOT UPHELD as worded** (holds at 15, and at t = 4 at 12; not at 12, t = 2).
5. "Impossible and wrong are two faults; the strength fives cure the first; the second needs the others, more so the larger the net": **NOT UPHELD as worded.**
6. The candidate sentence: **not fit to be worked on as written; excluded by an exact result.**

FINDINGS (most serious first)
 1. decides (claim 6). page.md, "What might fix them": <s_a X> - <s_a><X> = sum_c C_ac dT/dR_c is false at first order in time on one trio. Gaussian strangers, ds_a/dt = 2 A_a X: to order t the left side is t[2A_a E_a E_b E_c + 2E_a²(A_b E_c + A_c E_b)], the right side only the second term (C_ac = 2E_a² δ_ac + O(t²); dT/dR_a = t(A_b E_c + A_c E_b) under any reading of "which past"). Left minus right = 2t A_a E_a E_b E_c. Exact draws agree (judge3/sentence.log.txt: .101 against .100 at t = .05; 1.06 against 1.0 at t = .5, with dT/dR taken through the starting energies). What it drops is the strength the exchange has itself made. It is of the same order in the coupling as what it keeps, so many partners don't remove it. The three misses of a trio add to zero, so a total-energy check won't see it. On nets of 6 at t = .5 the miss is 0.8 to 2 times the left side. What is exact for this start is the same form with the *starting* strength and *starting* energy.
 2. limits (6). Choices in the sentence: what dT/dR_c means (owned as open); "first order", in what (not said); C_ac at one time; no past. "No number stands in it" does not make it free of choices. And it would not supply set B: it speaks of strength × exchange, while B hands over every five with any repeat. Giving only the pattern (a,a,b,c,d), the one section 8 names, still leaves 8 of 24 nets of 6 and 2 of 12 of 9 with a negative energy, median error .225 and .205 (equal: .189, .138); giving all repeats *but* that pattern: 4 and 5 negative (judge3/variants.log.txt).
 3. decides (3, 5). No negative energy is not possible averages. I took the whole table <phi phi>, phi = (1, u_i, u_i u_j), along B's own course. It gets a negative direction by t = 6 on 12 of the 52 nets: 1/24, 3/12, 5/8, 3/8 at 6, 9, 12, 15; six before t = 2; lowest -1.5 (net 9-7) and -3.7 (12-3), against +.15 or so for the true draws. Four nets rerun at half step: same (judge3/half.log.txt). So "the strength fives cure the first [impossible]" and the title "possible, but not right" are false; "no energy goes negative" stands. The other 40 are not thereby possible (the test is necessary only). This is the trap already in lessons.md and in the author's note of 15:00.
 4. limits (3, 5). The result hangs on one bookkeeping choice the page does not list: what is handed over is the fifth *cumulant*, with the lower products rebuilt from the run's own averages. Hand over the exact fifth *average* for the same entries instead (same information at the true state) and every net tried goes negative, 24/24, 12/12, 8/8, all with impossible tables (15 not run). So positivity is not a trivial effect of forcing from the true course; it belongs to this split. Nothing on the page forces the split.
 5. decides (4). page.md, section 10 result and "For Ada" 17:25: "From 12 swirls on B is worse than the bare guess at both times". At t = 2, N = 12, only the medians say so (.174 against .158); net by net B is *nearer* on 5 of 8 (judge3/pairclosure.log.txt). At 15 it is worse on 8 of 8 at both times; at t = 4, 8/8 at 12, 10/12 at 9, 6/24 at 6. "Right" has no line: the pre-set lines compare B only with A. "Only in tiny nets" rests on 8 nets each at 12 and 15 and nothing larger. The bare guess was added after the result, which the page says.
 6. limits (4). The fairer comparison is missing (lessons.md asks for pairs beside every closeness figure). I solved the pair closure with memory (direct-interaction equations, no number, nothing handed over; energy kept to 1e-15; steps .05 and .025 agree to three places). Median errors, t = 2 / t = 4:

    | N | B (handed exact fives) | pair closure | equal |
    |---|---|---|---|
    | 6 | .013 / .030 | .108 / .057 | .189 / .071 |
    | 9 | .058 / .065 | .071 / .033 | .138 / .036 |
    | 12 | .174 / .169 | .135 / .023 | .158 / .024 |
    | 15 | .190 / .200 | .066 / .014 | .085 / .014 |

    B beats it clearly at 6 and at 9, t = 2, only. At 15 it beats B on 8 of 8 nets at both times. My own program, one hand, to t = 4.
 7. decides (5). "The fives of five different swirls count as much" (For Ada 17:25) and "more so the larger the net" are not shown. At 12 and 15 D (only those given) has median .359 and .414 against B's .174 and .190, with 6 and 2 negative nets against none: not "as much". B over A goes .04, .12, .31, .30 and B's error .174 to .190: it rose to 12 and then did not. That B's error is due to the omitted fives is true by construction (all given, C, is exact); it says nothing about what a rule needs.
 8. minor (1). Program read line by line: set partitions, cumulants up to four with means, the rate of each average, the four masks, run-off handling and packed averaging are right. All four logs replay byte for byte; `check` gives the same lines for nets 6-0 and 9-0; my own integrator reproduces A, B, D (judge3/replay.log.txt). Limits: C is an identity of the sampled set, so it checks the code and not the draws; the number of draws (40000) was never varied; no half step at 9, 12, 15 in the author's run.
 9. minor (2). Both sets of lines are committed before their results (8b2057c before 8490b40; 8490b40 before 2bf5a34). The program first appears with the first results. The validity line (C) was met. "Every number but two within .001": all are within .001.

OPEN QUESTIONS
- No negative energy: does not mean possible (finding 3).
- Trivial reason: not outside forcing alone (finding 4). But B's fives are a given function of time; a rule that makes them from the followed state, with the same values along the true course, could behave otherwise. Not tested by anyone.
- Fairer comparison: finding 6.

WHAT THE RESULT MAY CLAIM: On 52 lossless made-up nets with Gaussian strangers, averages up to four that receive, from 40000 draws of the same net, the fifth cumulants with a repeated swirl kept every energy positive to t = 6 (without any fives 37 did not), and their energy errors at t = 2 were far below the no-fives ones (B over A .04, .12, .31, .30). By the lines fixed first: MENDS at 6, 9; HOLDS at 12, 15. At 15 swirls, and late at 12, they are farther from the truth than equal energies. Label: SCREEN, a diagnosis.

WHAT IT MAY NOT CLAIM: that the strength fives keep the averages possible; that "strength fives" cure it regardless of how they are handed over, or that the strength-times-exchange pattern alone does; that equal energies is nearer at 12, t = 2; that the different-swirl fives count as much, or matter ever more with size; that the candidate sentence is a lead; anything on losses, stirring, shear, waves, stress, or nets above 15.

NOT CHECKED: whether the tables that pass are possible (necessary test only); the exact-average variant at 15; more draws or a second draw set; the pair closure past t = 4 or against a second code; the sentence or its dT/dR in print (not searched); sections 1 to 9 of the page; any closed file; no wall flow solved.
