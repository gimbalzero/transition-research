JUDGE REPORT  mode=AUDIT  item=rings, round 2  commit=cceff66  (Corisande)

VERDICT: **UPHELD WITH LIMITS.** F4 is dead by the lines as fixed, on new nets, on two lines. One sentence is wrong for the exact nets (helicity), and several others need a condition or a corrected number.

**What I recomputed** (own programs, `calc/`; F4 written from `answer.md`, exact answers by another integrator and other random numbers, the bar by a Fourier route)
- Six swirls, 5 nets, both strengths and twins: 20 exact answers within 0.0055 in ln h (19 within 0.0036; my errors 0.0006 to 0.0021). F4 on all 53 + 53 nets: W median 0.0698; 0.0986. Signs 26/26; 33/33. Gap within half 23; 28. All as logged.
- The three larger nets that kill F4 at 1/3, W of F4 against the bar, all mine: 2106 0.044 / 0.015; 2108 0.077 / 0.067; 2204 0.073 / 0.059. Stored: 0.046 / 0.014, 0.079 / 0.066, 0.071 / 0.057.
- F4 in time, 150 own starts, all swirls fed: 88 start inside the two bounds I checked, 6 break one later (relative tolerance 1e-9). All 6 are back inside at the end.

**Findings**
1. [decides, for F4] **E1 kills at 1/3:** 3 of 6 not below the bar. It is the narrowest count that kills, but no net is a near tie (gaps 0.010 to 0.031, errors about 0.001). Report and book don't say "narrowest". Taking the bar's step to zero came after the lines and turns 5 of 6 into 4 of 6 at 1/2; declared in `round_2.md`, changes no word.
2. [decides, for F4] **B1 in time is shown despite the 171 unfinished runs.** The line needs one violation that stays; unfinished runs count as unbroken, so 485, 439 and 331 are lower counts. They do limit "none in steady state". The violations I saw pass. The four-swirl averages are the examiner's reading (z = c Theta (b/2 - W) r), fixed in `applying_round_2.md`; it leaves the completion G out.
3. [decides, for that sentence] **"The end state shares energy and helicity, E = 1/(p + q m)" holds for F4 (30 nets), not for the exact net.** Net 2064 at 1000 scales, both balances kept within 1.4%: exact E of swirls 2 and 6 = 0.62 and 0.66 (errors up to 0.012), against 0.47 and 0.81 from the formula. F4 is within 1.2% rms of the formula already at 100 scales. What stands: both quantities are conserved, the formula is an exact rest state when F has that shape, and equal energies are the wrong end state.
4. [limits] **Conditions from the ruling are missing.** Positive energies are proved only if every swirl is fed and has a loss. `status.md` ("what can't be had without choosing something") repeats what the ruling struck out.
5. [limits] **"Many rings, 8 to 9% too high" mixes two sets.** That is the mean of ln errors on six swirls (9 to 10% in per cent). On the larger nets F4 is 5 to 6% too high.
6. [limits] **Strong pushing, one swirl fed:** the medians compare different nets. The bar gave no answer on 1 and 2 of 8. On the 13 nets where it did, F3 is better on 6, with median 0.25 against 0.28; new nets alone 0.12 against 0.18; F4 is better on 2 of 6. So no clear gain, not "no gain". Misses reach 0.58 (F3), 0.55 (F4), 0.73 (F1), not 0.5. "Matters most for a fluid" isn't shown.
7. [limits] **"It takes the states of four swirls" and "the smallest closed equation"** rest on one failed smaller form (F2). "The end needs a lifetime" isn't general either: F2 ends without one.
8. [limits] **F3's repeat is fair:** 0.025; 0.047 on new nets, and "isn't firm" is right. The 90% marks are missing though the lines ask for them: 0.113; 0.139 and 0.084; 0.106. At 1/3 F3 is over 0.10 on more than a tenth of the nets.
9. [limits] **Order.** Lines (05:10) and F4 (10:37:54) were committed first. `applying_round_2.md` first appears together with the results, so "before" is a statement there. E1 doesn't depend on it. I found no sign that anything was chosen by an answer; no new seed appears in earlier work.
10. [limits] **"No harm from large slow swirls"** isn't F4's word: D1 gave no decision (one small trio average moves 3.4%).
11. [minor] **Book equations:** no mistake found; the balance, the positivity sum and F4's Theta are right. Not defined there: lam, V, N3, N4. The toy needs du/dt = 0 and starts above -u. That F4 breaks in time because averages "follow at once" is a reading: its rule also drops a term in dr/dt. F1's "23 to 33%" are ln errors; in per cent 21 to 28.

**Corrections, to copy**
- Helicity (report and book): "With spins, strong pushing doesn't lead to equal energies, since helicity is conserved too. F4 goes to E = 1/(p + q m). The exact net needn't: on one net it is up to 30% away at 1000 scales."
- Report, answer 1: "In the forms tried, it took the states of four swirls. Energies are provably positive for F1 and F4 if every swirl is fed and has a loss. Large slow swirls do no harm in F1 and F3; for F4 the test gave no decision (h moves by at most 0.04%)." Book title: "a closed equation that carries their sign".
- Answer 4: "In steady states none were found for F3 (1477) and F4 (1521); 103 and 171 runs weren't finished."
- F4's row: "many rings, no better than the bar on 3 of 6 nets at 1/3, the narrowest count that kills (5 to 6% too high there, 9 to 10% on six swirls); impossible averages in time, in passing".
- Strong pushing: "No clear gain over seeing only squares: on the 13 of 16 nets where the bar has an answer F3 is better on 6. Single nets miss by up to 0.6 in ln (F3, F4) and 0.7 (F1). No line was set. Whether a fluid looks like this isn't known." Book: "no clear gain" for "no better".
- F3: add "nine nets in ten are within 0.08 to 0.14 in ln". `status.md`: "what we didn't get without choosing something".

**May be said:** four forms are dead by lines fixed beforehand, on small made-up nets; the ring sign can be carried there; F4 has the best twin gaps and a worse level than F3. **May not be said:** that a lifetime can't come from inside, that four swirls are necessary, or anything about walls, shear, cascades or fluids.
**Not checked:** the search of 2200 rerun as such, Q bounds in my own runs, D1, A0, C, G1, larger nets 2105, 2107, 2203 against own exact answers, the one-swirl-fed exact answers, cost, uniqueness. The end state at 1000 scales was checked on two nets, and only 2064 decides. I opened no closed file; nothing was refused.
