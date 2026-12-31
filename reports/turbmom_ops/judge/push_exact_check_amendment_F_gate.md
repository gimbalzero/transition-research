JUDGE REPORT  mode=GATE  item="exact check, amendment F"  commit=bb57f2e52fa9ac34359cf8b27ad89474e2a44ade  (Alaric)
VERDICT: **FROZEN WITH CONDITIONS** (F-a to F-e below).
Reason: using D and C is sound (F1). The cut at y+ 30 isn't needed and hides what F1 allows, so the frozen whole-gap lines stay (F2). Two frozen sentences that forbid the run are not replaced by the draft.
**Start:** S2 to S5 on D may start once F-a to F-e are pushed. No word is printed before C3 is done.

## Rulings
**1. F1: sound, with a narrower claim.** D's equations are a closed set on D's own waves and degrees; N = -(L R + R L^H) follows for a steady average, however coarse the box. Tried with the project's own sampler: Re_tau 20, dying random motion, 7 x 7 and 13 x 13 waves.
| Case | \|dR/dt\| / \|N\| | Q1: r, d without dR/dt | Q1 with it | Q3: r, d with it |
|---|---|---|---|---|
| 3 waves, energy falls only 4 and 22 times | 1.37 | -0.09, 2.37 | 1.000, 0.006 | 0.996, 0.049 |
| 6 waves, falls 84 and 2537 times | 1.68 | -0.63, 2.70 | 1.000, 0.004 | 1.002, 0.019 |
| 3 waves, more modes (bench 32, was 20; simulation degree 37, was 25) | 1.34 | -0.07, 2.39 | 1.000, 0.000 | 0.998, 0.023 |
Resolution doesn't enter; steadiness does. What else could enter:
- *Finite time:* the time derivative of R is the one real gap. It is (end minus start)/300, and E1 sees it. E1 must stay in force.
- *Time step:* halving it changed Q1 (with dR/dt) by less than 0.0001. The plan's 0.08% loss is far below the lines. *Dealiasing:* products are exact on the kept waves. *Moving frame:* drops out (frame 6 against 0: the same to 0.0001). *Mirrors:* folded alike in R, N and M.
- *Means:* both routes to the exact N use the momentary mean; the form gets the long-time mean. This difference isn't the form's fault and may be large in a small box. The program prints it; it must stand beside each word (F-e).
- *Bench modes:* 48 for v against D's degree 80. This is what is left in Q3 above (d 0.02 to 0.05 against E1's line of 0.05). S4 and E1 test it. E1 may fail on Q3 for this reason alone; then it is "no answer".
- E1 uses the simulation's own products on both routes. It tests steadiness and projection, not that the products are right. That rests on the program's checks, M2, M4, M5 and K2.
**2. F2: the cut is not needed. A word about the near-wall band of D is as sound as one about y+ above 30.** M3 at y+ 5 asks whether A and B give the same flow. By F1 that doesn't touch the identity in D, at any height; F1 and F2 can't both be argued from M3. Three points against the cut:
- It keeps the part where D is least like a channel: Bertrand's own plan calls D "honest near the wall only".
- It changes Q1. Over the whole gap the exact T sums to zero over all waves; above y+ 30 it also holds what crosses y+ 30.
- It drops the heights where the author expected most of the excess, so it makes a miss harder to see. On made-up profiles with a form shifted outwards by 1.2, r went from 1.27 to 1.13 (inside its line) and d from 0.39 to 0.29 (still over 0.25).
Both versions are valid mathematics, so both on the table would be a choice. **One is allowed: the frozen one.** The near-wall values of *a channel* stay open; the words say so.
**3. F3: agreed that A against B is not an error here; nothing replaces it.** The rule is the frozen one: r or d is past its line with noise, shift and numerics all added. C against D is no error bar: box, spacing, degree (96 and 80) and time all differ. It is useful as **the same test on a second closed flow**, its words beside D's. If they differ, that is said, without a cause.
**4. F4: the option does what the page says.** Without it, old and new program gave the same text and the same `word.json`, byte for byte, on made-up snapshots with all nine forms. With --low 30, a plain loop of my own gave the same r and d to 12 digits. All 9 tests pass. Moving from 48 to 64 modes shifts the grid beside y+ 30 (28.8/32.5 to 29.3/32.1); on smooth profiles that moved r and d by at most 0.002. Flaw: both ways write the same `word.json`, the second over the first, with no mark. Harmless if the option isn't used.
**5. Forks: five, closed by F-a to F-e.** After that I see none, and it may start.
**6. Sentences:** see F-e.

## Findings
1. **Two frozen sentences still forbid the run** (decides, F-a). "S2 to S6 wait until ... the marks have passed", and of C: "isn't used if they fail". M3 failed. The draft names the first only loosely and the second not at all.
2. **The cut has no reason that survives F1, and offers a second set of words** (decides, F-b). If E1 or E2 failed on the whole gap, --low 30 would be a second try.
3. **What if A fails later?** (decides, F-c) A and B are being extended; M4 is undecided. Bertrand's plan: if M1, M2 or M4 fails, no team uses any run. The draft is silent.
4. **C can be steered by D's words** (decides, F-d). S6 runs "if the clock allows"; whoever has read D's words could be quicker or slower.
5. **C3 can't be done as written** (decides, F-d). No command for the "sha256 of all in order" is on the page, Bertrand's status gives no hash of D, and C3 doesn't mention C.
6. **The label is wrong for D and incomplete for A** (limits, F-c). D has one resolution and no marks: "not known whether converged". For A it omits that M3 is also undecided at y+ 5 (rms w) and y+ 15 (rms v, -uv).
7. **"D's spacing is finer than A's and B's" is half the story** (limits). True along the walls. Across the gap D has degree 80, as B; A has 96.
8. The page is dated 15:15 UTC, its commit 14:48 UTC (minor). The coordinator's release of box A is in no committed file I found (minor; F-a records it).
**What stands:** the reason why A can't answer; F1's core; the wording "the flow in D"; F3's refusal of a substitute; lines, intervals, E1 to E6, C1, C2, C4. No sign that any average was read, and no form has met a true R in any committed file.

## Conditions (exact wording for the page)
**F-a. Put at the head of F1, and as a dated note in plan.md section 2:**
"The coordinator allows D and C although the marks did not all pass (M3 failed, M4 undecided). This replaces two frozen sentences: 'S2 to S6 wait until Bertrand's status page says that the marks have passed', and for box C 'isn't averaged or looked at before the marks have passed, and isn't used if they fail'. Nobody had read an average of D or C when this was decided."
**F-b. Replace F2 by:**
"Heights: as frozen, the whole gap for Q1 and Q3 and four bands for Q2. The words come from `tools/exact_check.py word OUT` without --low. --low is not run on D or C, also not after a failed check. The identity holds at every height of D; what is open near the wall is how close D is to a channel."
**F-c. Replace the label by, beside every number of D or C:**
"One box at one resolution, without marks of its own: not known whether its averages are converged. The program's main box A: M1, M2, M5 pass; M4 undecided at y+ 5; M3 fails at y+ 5 and is undecided there and at y+ 15; not settled at y+ 5."
**and add:** "If M1, M2 or M4 of A fails after its extension, all words here are pending until the cause is found, repaired and judged."
**F-d. Add:**
"C3 is done before a word is printed, for D and for C: the same command, written here, gives the hash of all snapshots on both machines; if the hashes differ or one is missing, U, rms u, v, w and -uv are compared as C3 says. Until then the word is pending. C's chain starts when D's last form has ended and before `word` is run on D. If it can't start by 26 December, 22:00 UTC, C isn't run, and that is said."
**F-e. Add the allowed sentences:**
- *Misses:* "Given the true averages of the flow in D (pi x pi/2, Re_tau 150, at D's own resolution), form 1c's exchange misses [by more than twice] on [question]: r = .. +- .., d = .. +- .., line crossed: .. . So D's averages aren't a steady state of form 1c on D's waves."
- *Not shown wrong:* "On [question] form 1c's exchange isn't shown wrong for the flow in D, within these intervals. This isn't support."
- *No answer:* "No answer on [question], because [check, or: too noisy]." *Not converged:* "Numbers pending, [no word / the word survives three times the change]."
- *C beside D:* "The same test on C says .. ." If they differ: "The two flows give different words; the cause isn't known."
- Beside each: the label, E6, and "the wobble of the plane average would change r by .. and d by .. ."
**May not be said:** "a channel at Re_tau 150"; "near the wall of a channel"; "converged"; "confirmed by C"; that C against D measures an error; which part of the form is guilty; that pair equations fail; that the form's own solution is near or far; anything on friction, slopes, other speeds, rows or other forms.
F3 then ends: "No substitute. A miss is a line crossed with noise, shift and numerics all added."

## Ran, and not checked
**Ran** (one process; made-up data; the program's pool set to 1 in my copy): `same.sh` (old against new, and --low), `own.py` (my loop), `ident.py` (table above), `edge.py` (grid beside y+ 30, shifted profiles), the 9 tests (168 s).
**Not checked:** the identity on D itself (E1 does that); size of the wobble in D; `_chdns.cpp` line by line; K1 to K5 again; costs and clock; the snapshots and their hashes; Bertrand's table of marks and data (closed to me, I used the words of the status page). I saw nothing closed. Repository unchanged.
