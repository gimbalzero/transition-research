EXAMINER REPORT  mode=EXAMINE (after LINE)  commit=4550e14714dfb2dd144052e441ab85c37282fc7c
# Does the memory end when the averages solve the closure's own steady energy equation? (Heilwig, 28 December 2026)
**JUDGED (Kordula, `judge/push_solved_averages_audit.md`, 28 December 2026): UPHELD WITH LIMITS.** The solved states and the held wave are real, found by a second program. These words replace the text below, which stays as written:
- Result: "The memory ends with 3 and 4 motions, and with 5 at .002. It doesn't with 5 at .005 (both nets) and 6 at .002 (N1): there h feeds a wave of pure spanwise velocity, and the cap holds it. 'A solved state surely ends its memory' is refuted for this closure. By the letter, for 3 and 4 motions, form 1 is ALIVE."
- Section 1: "In these nets at most one wave is held, and it forms no trio with itself." The state's own change at 2T and 4T wasn't measured.
- Section 3: "The cap can feed (known: `judge/memory_under_the_cap_derivation.md`; here seen between walls). Only with caps that measure change in energy; in the R-measure the same wave dies." "(L - h) x = (w R^-1 - i om) x, w > 0, om the turning of the wave." "The cap alone can hold only a wave that hands on energy in some direction; the wave as a whole may be fed."
- Section 6: row 2 "refuted; three cells, two nets, two steps; the end depends on the cap too"; row 3 "holds in every solved cell, not in general". "Nets with (1,0), (2,0), (3,0): a judge's solve with 6 motions holds all three, and the exchange still settles, since three spanwise legs exchange nothing."

**Closure on small nets, mean shear held fixed; no flow of the benchmark. Lines hashed 22:36:46 UTC (4d1323bd...), first march after that, no line changed.**

**Result.** Steady states exist, and **their exchange needs no last age**: beyond 8 lifetimes it changes by less than 1e-9, the state not at all. The memory itself ends in every cell with 3 and 4 motions, **but not surely**: with 5 motions at nu .005 (both nets) and 6 at .002 (N1) one wave, (1,0), is held up by the cap for ever. By the letter of my lines form 1 is ALIVE. **That letter must not be quoted alone**: the lines ask for 3 and 4 motions, and the failure comes with more.

## 1. Form 1: linear motion + h + cap, true pressure
T = 8 longest lifetimes, then 2T and 4T; two steps where marked *. "Larger source" = main flow gives more than the stirring in most waves and in the sum. Growth = largest real part of L - h at 4T.
| nu | motions | N1: larger source, largest survivor at 4T, growth | N2: the same |
|---|---|---|---|
| .02 (P .03) | 3*, 4* | **no** (also at P .3), 1e-28, -.10: ends | yes, 1e-31, -.11: ends |
| .005 (extra) | 3 | yes, 1e-34, -.68: ends | yes, 1e-26, -1.1: ends |
| .005 (extra) | 4 | yes, 2e-8, **-.017**: ends, just | yes, 1e-29, -.44: ends |
| .005 (extra) | **5*** | yes, **.069, +.42: DOESN'T END** | yes, **.027, +.23: DOESN'T END** |
| .002 | 3*, 4* | yes, 1e-30, -2.9 and -1.0: ends | yes, 1e-24, -3.7 and -1.5: ends |
| .002 | 5 | yes, 1e-23, -.26: ends | yes, 1e-25, -.61: ends |
| .002 | 6 (N1*) | yes, **.061, +.58: DOESN'T END** | yes, 1e-25, -.29: ends |
| .0002 | 3*, 4* | yes, 1e-29, -31 and -13: ends | yes, 1e-25, -39 and -18: ends |

- *State found* everywhere in the table: residual <= 1e-5 (line 1e-3), all averages possible. Starts I and II lead to the same state (.0013 or less; at .02 and .002 on N1, .02 on N2). Half step moves it by .014 at most.
- *Change of Y,* T to 2T: at most 9e-10, 2T to 4T less; of the state: 0 to the digits solved. In the held cells too: a trio needs three legs, and the other two are dead.
- *Real time, whole history, no last age* (start II): N1 .02, 3 motions, comes to within .0004 of the settled state; oldest survivors 1e-9. N1 .005, 5 motions: within .003, still closing; there the survivors fall to .03 at age 7 and are **back at .3 at age 55** (measured against the start).
- *The held wave, N1 .002, 6 motions, other ways:* Isentraud's program with its own cap .061; 56 heights .061; half step .061; without cap it blows up at age 20.

## 2. Why the solved states behave better, and how far to trust that
- **It is mostly the energy level.** At .002 with 3 motions the solved state holds over 100 times the energy of the made-up ones and shares it almost evenly. The made-up state II, raised to that energy, dies too; the solved shape, lowered to energy 6, doesn't (survivor .5).
- **That level comes from the net being small.** Few waves, no small swirls to drain them. From .002 to .0002 lifetimes shrink tenfold: *going down in viscosity leads away from the hard case here.* More motions lead towards it: longest lifetime at .002 on N1 .37, 1.1, 2.6, 3.8 for 3, 4, 5, 6. Nothing is converged in motions.
- At N1 .005, 5 motions, where the solved energy is near the made-up one, solving does help: made-up II at the same energy still changes Y by .25.

## 3. What feeds the held answer
- *In (1,0) it is h itself*, with the wrong sign (growth > 0; without cap it blows up). The judge saw this in a made-up state; it survives solving.
- **The cap can feed too (new, outside the lines).** Memory off, cap on, N1 .002, wave (0,2): viscosity and main flow alone kill it (growth -.013), with the cap it stands at .3844 for ever, at steps .5, .125, .03. The nearest-change cap takes from the streaks and gives to the rolls; the main flow rebuilds the streaks. By hand: a held answer x obeys L x = w R^-1 x, w > 0, with level x^H x / tr R where x^H R^-1 x = 1; that gives .194 + .190 = .384, one per symmetry class.
- *By hand, exact:* L R + R L^H = -(X + F), so no such x exists unless X + F has a negative direction. **The cap alone can hold only a wave that hands on net energy**, that is, one fed by the main flow. With forgetting: if (L - h)R + its mirror is negative, the end is certain. The judge's "the cap can't feed" is right for the sum of squares, not for the end.

## 4. Controls
*Must fail:* made-up II, N1 .002: .1607, .3119 (printed .161, .312). *Must pass:* solved R, memory off, no cap: passes at its own lifetimes. Exchange against 400000 draws: .003 to .006. Energy sum <= 1e-11: the line's 1e-10 kept.

## 5. Forms 2 and 3
- **Form 2 (full kernel + cap), N1, 3 motions.** nu .02 (stirring the larger source): a state is found for *one given* last age (23.5, 1.5 lifetimes), at two steps; there survivors stand at .56 and Y changes by .063/.058 at the last doubling. With the last age doubled the march breaks off at age 30. nu .002: no steady state in 12 rounds (residual .58; only one last age, one start). **NO DECISION, leaning to a hidden last age.** Its true pressure is in h only.
- **Form 3 (extra, no verdict), in the simple closure and with the nearest-change cap, not the page's map.** Exchange settles (6e-5 or less). Where (1,0) is held above, the free outer answer grows to 1e9.

## 6. Verdicts
| Form | Verdict | What broke |
|---|---|---|
| 1, by the letter (3, 4 motions; .002 and .0002) | **ALIVE** | - |
| 1, claim "a solved state surely ends its memory" | **contradicted** by three cells, both nets, two steps, two programs; outside the lined motions and, at .005, the lined viscosity. **For a judge**, I don't call it dead by my own line | "partners forget in every direction": h has no sign |
| 1, claim "the steady exchange needs no last age" | **holds in every solved cell** | - |
| 2 | NO DECISION | - |
Core not hit. Worth another look: nets with (1,0), (2,0), (3,0) together. There a whole trio could be held, and then the exchange would depend on the last age again. Not tested.

## 7. Limits and slips
- 4T was never run beyond 32 lifetimes; "ends" there rests on growth < 0, all partners dead. N1 .0002 and all of .005, 5 and 6 motions: one start. N2 .0002 was started from the .002 state (allowed, said in `times.log`).
- N1, 8 motions, .002: time ran out, no state, no statement. Nothing with 7.
- My "memory off" control first ran with the cap on; that is how section 3 was found. Corrected before the later cells; for N1 .002 redone apart (`prog/off.py`, 3 motions). Logs of the .02 cells and of N1 .002 (3; 4 at base step) still show the capped one.
- About 3100 marches, iterations included, plus two marches in real time (the first one run twice). Never more than two processes. Row guard asked before the first march: clear (all four viscosities). Nothing refused, no closed file opened, nothing changed outside my folder.
