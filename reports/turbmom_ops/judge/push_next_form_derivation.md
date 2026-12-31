JUDGE REPORT  mode=DERIVATION  item=`push/next-form/page.md`  commit=9e3086d7  (Eberhard)

**VERDICT: SOUND WITH LIMITS.** Equations (3) to (8) are right as printed; no formula needs a correction. The limits are on the list of choices, the strong-shear table, and what the turning numbers may be used for. With full answers put in, the form is a closure and not a consequence.

## My own road
I had the page's formulas in the task, but wrote my program before opening any of the author's (`exact.py`). One nudge n e^{ik.x} and one partner pair with complex amplitude, in dv/dt + U.grad v + v.grad U + u.grad v + v.grad u = -grad p + nu lap v. The path and its shift by the nudge are carried to second order. The reading is v(X) + (dX.grad)u(X), projected on k(t). No closure. Then the page's (3)-(8), typed in by me, linear answers inside, Gauss points.

| Case | Ages (S times age up to about 8) | Relative miss |
|---|---|---|
| no viscosity, any gradient; simple shear; no main flow | .3, 1, 2 | 1e-14 to 5e-10 |
| viscosity .02 to .3, with and without gradient, turning included | .3 to 2 | 3e-14 to 7e-8 where resolved; three cases needed finer steps (`exact_hi.py`), two others stay at 2e-9 and 1e-6 |
| partner switched on by an independent kick halfway (`kick.py`) | 1 | 1e-14 to 4e-7 |

Partner averages were lopsided and complex throughout. One run (|A| 5.9, nu .02, age 2) overflowed in my steps; at age 1.3 it agrees to 3e-9.

## Rulings
1. **(3)-(8) exact at second order, linear answers inside: SOUND**, any traceless gradient, any age, viscosity, complex averages. "Kicks don't enter" also holds. Conditions: the nudge is independent of the partners, and no trios hang together at the start.

2. **The assumption in words: INCOMPLETE** [limits]. The sentence covers averages in between. It doesn't say that (a) a partner's two-time average is taken as answer times earlier average, (b) starting trios are dropped, (c) the second-order *rate* is used at all ages, with h acting on G_k(t,s) at the present time.
   - *"Three choices remain" is wrong:* the page itself names two more below the table. I found others that are equally exact at second order. Partners moving linearly inside S and Z only: turning area .0063, .0103, .0103 instead of .0059, .0095, .0098. Bent swirl linear only inside j: .0059, .0096, .0095.
   - *"They agree through S t³" fails for the first row.* An answer read at fixed places is another quantity; it differs already without shear, through carrying. The page doesn't derive the "labelled later" form.
   - *"At second order nothing is dropped": SOUND* for the answer.

3. **Demands.**
   - *S t³:* SOUND. It follows from ruling 1; the three round shells replayed.
   - *Rapid distortion, uniform carrying:* SOUND, by hand.
   - *Slow partner:* SOUND. (q/k)² confirmed, also for fully handed averages, which the page didn't test.
   - *Equal sharing:* SOUND without viscosity and main flow, as said.
   - *Sudden addition:* SOUND, and better than "on paper": see the kick test.

4. **No main flow: SOUND WITH LIMITS.** The viscous term is real: exact at this order, not an artefact. Without it the second-order answer is wrong whenever nu is not zero.
   - *Kaneda's theory:* its published equations (Yoshida et al. 2003, 14 to 24; the copy opened for me) have only nu k² and no such term. I found no remark on it in the parts I read, so "knowingly" is open; the 1981 paper wasn't seen.
   - *1.72* is an expectation, and the page says so. Its basis is one wave with given fading. The falling shares replay.
   - *Below zero:* confirmed, -.004 in my own solve. It is no edge effect: the net carried to 64 and 128 gives the same.

5. **Two-time average: SOUND.** By hand: d/dt of P_k[u2 + i(k.eta_q)u_m] leaves exactly i P_k B_m (k.eta_q)u_m, with B as in (8). So shear times trio enters C at the same order as viscosity times trio, and (3) only two orders higher. The earlier ruling "C = G R follows, apart from viscosity" was for no main flow; with one, add "and apart from the main flow".

6. **Energy and possible averages: SOUND WITH LIMITS.** One T for three legs sums to zero, whatever G is. The trio run replays (-.043). But that trio has neither viscosity nor main flow, so S and Z vanish: it tests only the partners' past, not the scattered part. The cap can act on G R G^H, step by step; it isn't shown that averages then stay possible. It wasn't run here.

7. **Strong shear: the mechanism is real, the size is NOT SOUND as evidence** [limits]. The page doesn't say that its partners' own energy grows without any loss: 16 times at S = 4 and 27 times at S = 8 by age 3. Same program, wave and S = 8, age 3 (`sv.py`; largest value at the ages printed in brackets):

   | Partners | h only | full form |
   |---|---|---|
   | as on the page | .00 | 14.8 |
   | same, total energy held | .00 | .20 (1.41) |
   | round, energy held | .00 | .64 (1.38) |
   | as on the page, fade time .5 / .25 | .00 | .53 (1.49) / .01 (1.32) |

   So 14.7 belongs mostly to the set-up. What stays is that the scattered part outlives the h-only answer. Whether that is wrong isn't known: linear motion alone reaches 22.6 for another wave in the same log, so linear motion is no bound. The table shows one of three waves run, the worst one.
   *"Nothing bounds it"* is right for (3) alone and wrong for the form with its cap: G R(s) G^H <= R(t) bounds G by the averages. The page should say "without the cap".

8. **Turning part: SOUND WITH LIMITS.** It follows from (3)-(8) on the stated spectrum. My own solve (`turn.py`; only the rotating half of the gradient matters, so round partners stay round) gives .0059, .0095, .0097 and the same ages within .0001, except the last value at k = 10 (.0058, inside the page's range). Start sigma t³/18: right. The formula for turning(t): right.
   - *Not stated:* partners' viscous loss is taken as balanced, and negative answers are cut to zero (harmless here).
   - *Not a number for the box:* other spectrum, exchange left out, and the untouched choices alone move it by 5 to 42%. Only the sign, the start and the rough shape can be held against a reading.
   - *Order of events:* the commits agree with the page's last line (reading 02:36:36, page 02:36:58). It isn't provably blind. "Finished at 02:35" rests on a statement. The positive sign was already in shear-exact.

9. **Known readings, tuning: nothing tuned, no fitted number** in (1)-(8). The spectrum, fadings and energies of the tests are made up and called so. The seen readings are declared. That none steered a choice can't be shown by a commit. The page gives only the turning part for the rejected choice; the log also holds the two seen kinds (k = 10: xy +.0013 against -.0039), and the page should say so.

## May be said
- "Keeping everything of second order in the partners, with main flow and viscosity inside, gives one closed kernel that is exact at that order at all ages; two hands agree."
- "Both parts missing in 1c come out of it; it meets the S t³ demand."
- "Putting full answers in is a choice. On a made-up spectrum the turning area at k = 6.3 is .0095 to .012, by the choices tried."
- "Viscosity adds a real term to Kaneda's equation at this order. It takes the smallest swirls' answer slightly below zero."

## May not be said
- That the form with full answers is exact, derived without assumption, or unique; or that three choices are all.
- That it gives 1.72; that averages stay possible, with or without cap.
- That 14.7 is a property of the equations; that the form fails, or works, at strong shear or walls.
- That the turning numbers are a blind prediction, or a prediction for the box.
- That the trio run tests the scattered part.

## Not checked
Cost and times; everything on walls; the cap inside this form; the solved constant; strong shear against a true average; "S times lifetime is of this size at walls" (no source given); the "answer carried back" blow-up (log read; my own variant with linear carry-back also broke down, cause not traced); xy and direction columns (log read only); T beyond its energy sum; the 1981 paper; novelty. `verify_logs.py` can't take .txt programs. I replayed check_core, printed, fades, falls, gap and one step size of triad: the same numbers as the logs. No closed file, set or stored turning value was opened. Nothing was refused. Repository unchanged.
