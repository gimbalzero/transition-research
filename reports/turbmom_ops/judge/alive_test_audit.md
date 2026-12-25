JUDGE REPORT  mode=AUDIT  item=pieces/wall/alive_test.md  commit=408b2530  (Cornelia)
VERDICTS
- Streak feeding (test 1): UPHELD WITH LIMITS
- Seventh form lives (test 2b): UPHELD WITH LIMITS
- Eighth form gets no word: UPHELD
Reason: my own program gives the same growth rates and the same word. At viscosity 1/100, however, 64% of the energy leaves through the put-back of the net, which the page doesn't say. A run at 1/20 shows the state doesn't need that drain.

MY PROGRAM (ex.c, my.py, streak.py; written from the form's page before I opened v2_alive.py)
Checks: exchange energy 3e-17 relative; one wave's shear motion exact to 1e-15; round start stays round and never negative; equipartition gives no exchange. Half step: k unchanged within 0.5%.

| Net 2.5, start 0.1, visc 1/100, S t 30-40 | k | -uv/k | shares | cross-flow over no exchange |
|---|---|---|---|---|
| Log | 2.46 | 0.230 | .41 .27 .32 | 540, alive |
| Mine, form as written | 3.43 | 0.234 | .41 .27 .32 | 747, alive |
| Mine, with his fading sum and his lags | 2.44 | 0.230 | .41 .27 .32 | alive |

Test 1, seventh, 1/50: largest growth 0.4212 against his 0.4224; exact 0.5101 in both. All 24 cases agree within 0.002.

FINDINGS
1. [limits] The put-back is the main drain, and the page doesn't say so. At 1/100 it removes 64% of the energy lost and viscosity 36%. His code books it but the log doesn't print it. With NO viscosity the state still lives (k 4.7) with 100% lost there. So the level of k at 1/100 belongs to the box.
2. [limits, in the claim's favour] More viscosity separates form from box. At 1/20, start 1:
   - Net 2.5: alive, put-back 16%, k 2.5, -uv/k 0.32, shares .52 .24 .23.
   - Net 3: alive, put-back 10%, k 2.6, -uv/k 0.335, shares .54 .24 .22.
   - At 1/10 it dies.
   Life doesn't need the put-back drain. The "too even" shares are largely an effect of the poorly resolved 1/100 box.
3. [limits] The program isn't the form as written. The form says the fading sum runs over all p; `Box.fading` keeps only pairs whose third wave is in the net (`self.pair`). The test page doesn't mention it. Mine follows the form. His choice lowers k by about 27%; word, -uv/k and shares don't change.
4. [limits] The box matters. Net centred between put-backs, 1/20: alive, k 1.55 instead of 2.5. Spanwise unit 1.5 instead of 1: dead at 1/20 (start 1), alive at 1/100. Unit (1,1,1): alive at 1/100; at 1/20 k still rises at S t = 40.
5. [limits] "Alive" doesn't test the memory. At 1/100, fading times 10 gives k 31 with the same -uv/k and shares; with no pressure fading k is 0.11, held steady. The word and -uv/k say little about which memory is right.
6. [limits] Finite strength is not shown by the page, as it admits, but is true here at one viscosity. At 1/50: start 0.01 dies, 0.1 lives. At 1/20: 0.1 dies, 1 lives. At 1/100 the start 0.01 also lives by S t = 80, and 0.001 dies.
7. [limits] Streak rates: S2 looks at the peak only. Over the 14 growing cases form/exact runs from 0.26 to 6.1. "About the right rate" holds for the peak only.
8. [minor] The start in test 2b also halves the viscosity, after 1/100 had shown a rise. The page states the value but not as a change. B1's "10 times no exchange" is a low bar, since that control has collapsed. The seventh passes it by 5 to 50 times.
9. [minor] U4 can't count as a prediction: the values were known, as the page says.

ARTEFACTS ASKED ABOUT
- Exchange and spacing: it is a plain sum over the waves of a periodic box. No spacing factor is missing; box size enters as real confinement.
- k_x = 0: a quarter of k at 1/100, 0.4 at 1/20. With these waves deleted, triads included, the state dies at both viscosities. It lives by streaks and waves together, not by either alone.
- Negative averages: none in the seventh form.

ORDER AND FAIRNESS
Marks 02:21 (1021937); program, tests 1 and 2, and marks of 2b 02:46 (4b590ca); result 2b 03:20 (408b253). A 27-minute run fits. Commits can't prove that no earlier run was made. Test 2 stays reported as undecided and its wrong prediction is stated. Test 2b is a new, declared, non-blind test: fair, not a rescue. My 1/50 run from start 0.1 lives too, so the change of viscosity didn't decide it.

ADA'S QUESTION: `Kept` AND THE PART ALONG k
True, and negligible. Run on a copy of his program, net 2.5, start 0.1, to S t = 32:
- Part of T along k: 2e-6 to 3e-5 of T. Energy made: +2.4e-5 of the production in total, at most 4e-5 in any put-back period. Step 0.1 instead of 0.05 makes it 4 times larger: second order.
- With T projected after each step (to S t = 20) the energy made is 1e-17, and the lowest averages are the same to all digits printed: below -1e-3 from S t = 3.4, -0.217 by S t = 10.
- The unprojected run reaches -0.985 by S t = 32 (log -0.99). So "no word" stands; this error doesn't cause it.
- The seventh form isn't touched: it stores no T and rebuilds its memory with the projection at every step.

MAY BE CLAIMED
- "In the linear problem of one steady, lone streak, both forms feed the waves wherever the exact equation does; the largest growth is 0.83 (seventh) and 0.59 (eighth) of the exact one at viscosity 1/50."
- "In a small periodic box with uniform shear the seventh form can keep turbulence going from a strong enough start, with averages never negative. Two programs agree on the word, -uv/k and shares. The level of k depends on box, net and put-back."
- "The eighth form's averages go negative, to about the mean energy per wave; no word on life."
MAY NOT BE CLAIMED
- That k, or the shares at 1/100, are properties of the form; that the state is resolved at 1/100.
- That "alive" supports the seventh form's memory, or anything on walls, friction, a benchmark row or real turbulence.
- "About the right rate" without "at the peak"; that the eighth form is dead or alive.

NOT CHECKED: net 3 from start 1 at 1/100; eighth form with my own code, on net 3, or from start 1; test 1 at 1/200; replay of his full logs; the sources behind 0.28 to 0.33 and the measured shares; any finer net.
One error of my own: unit (1,1,1) at 1/20 blew up at step 0.05; step 0.02 is smooth, and only that is used.
