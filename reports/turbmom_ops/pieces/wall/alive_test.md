# Does it stay alive? A test without walls for any exchange (Emeka, 2026-12-25)

> **Judge, with a program of the judge's own: test 1 and "the seventh form lives" UPHELD WITH LIMITS; "no word" for the eighth UPHELD** ([report](../../judge/alive_test_audit.md)). What my text below gets wrong or leaves out:
> - **The program isn't the form as written.** The form's fading sums over all stirrers p. My sum kept only those whose third wave lies in the net. As written, k at viscosity 1/100 is 3.43, not 2.46; the word, -uv/k and shares stay.
> - **At 1/100 the put-back of the net takes 64% of the energy lost,** viscosity 36%. I booked it and didn't say so here. The level of k and the shares there belong to the box.
> - **"Alive" doesn't test the memory.** Fading times 10 lives too (k 31, same -uv/k), and with no pressure fading it holds at k 0.11. The test can stop a form that blows up or goes negative; it can't choose between memories.
> - **"At about the right rate" holds for the peak only.** Over the growing cases of test 1 form over exact runs from 0.26 to 6.1.
> - Viscosity 1/20 from start energy 1 is the cleaner case: put-back 16% (net 2.5) and 10% (net 3), alive, -uv/k 0.32 and 0.335. At 1/10 it dies.
> - Finite strength is needed at 1/50 and 1/20 (judge's runs), which my page only suspected.

**Pushed before the program is written.** Paper level, screen-grade, no simulation of the Navier-Stokes equations, no benchmark flow, no fitted number. Asked for by Ada; for Astrid and Celeste. `data/homogeneous_shear_stationary` stays shut: test 2 ends in a flow of that kind.

**What a form has to bring:** the three-swirl correlation T for given averages R, through the memory of each swirl (its own motion and its fading). The program brings waves, triads, exact coefficients, exact shear and viscosity. A form that is not of this kind may bring its own exchange dR/dt.

## Test 1. One streak and its waves
- **Streak** A sin(βz) along x, held fixed; units A = β = 1; viscosity 1/50 (1/200 reported). **Waves** (k_x, k_y, γ + nβ), n = -4 to 4, weak. k_x = 0.2, 0.4, 0.6, 0.8, 1.2, 1.5; k_y = 0, 0.5; γ = 0 and 0.5: 24 cases.
- **Exact:** the waves obey a linear equation on this streak. Growth rate of their energy: twice the largest real part of its eigenvalues.
- **Form:** the same waves and triads, streak's average held fixed; growth rate of the waves' energy once it has settled.
- *Known difference:* the exact answer is for one streak of this strength with any phase, an average over streaks of different strength would grow faster. And a closure can't know which phases a growing wave has picked.

| Mark | Demand |
|---|---|
| S1 | In every case where the exact growth is above 0.1 of the largest exact one, the waves' energy grows in the form too |
| S2 | Largest growth over the net within a factor 2 of the exact one, either side |
| S3 | Where the exact waves don't grow, the form's growth stays below a quarter of the largest exact growth |

S1 is what need 8 asks for. A form that fails S3 feeds waves which the streak doesn't feed.

## Test 2. Weak turbulence in uniform shear
- Shear S = 1, box waves in steps of 0.5 (x), 1 (y), 1 (z), |k| <= 2.5 and 3; every wave vector moves with the shear and the net is put back at every S t = 2 (waves then outside are dropped, their energy booked). Viscosity 1/50; 1/100 reported.
- Start: round, energy evenly over all waves with |k| <= 2, total kinetic energy 0.01 (velocity about a tenth of S/k). To S t = 30.
- *Why cross-flow energy v² + w²:* shear alone raises u² without any exchange. For swirls that don't vary along the stream nothing but the exchange feeds v and w.

| Mark | Demand |
|---|---|
| U1 | **Alive:** cross-flow energy averaged over S t 20 to 30 is at least 0.9 of that over 10 to 20, and above its start. **Dead:** below half of that over 10 to 20 and below its start. Else undecided |
| U2 | The same word at both sizes of the net |
| U3 | Lowest eigenvalue of any R_k above -1e-3 of the mean energy per wave |
| U4 | If alive, -uv/k over S t 20 to 30 between 0.20 and 0.40. Open sources give 0.28 to 0.33 (R4 of the requirements: HOM21, 22, 24, Rogers & Moin); widened because the box is tiny. A choice |

**Limits said beforehand:** the box holds the largest swirls back, so growth ends; few waves, one speed. Whether real turbulence lives at this viscosity in this box isn't known to me, so **"dead" here is a warning, not a refutation; "alive" shows only that the exchange can do it.**

## Checks of the program itself, each must hold before any form is looked at
- P1. Energy of the exchange zero, relative 1e-12, in both forms. P2. Without exchange: shear motion of one wave against the exact solution, 1e-3. P3. At short times the energy the waves gain on the streak agrees with the exact equation averaged over phases, 2%, both forms.
- P4. The fading rate of round turbulence agrees with the program behind the sixth form, 2%. P5. Half the time step changes growth rates by less than 5% of the largest exact one, and the cross-flow energy of test 2 by less than 10%.
- P6. Controls: no exchange must be called dead in test 2 or undecided, never alive, and gives no growth in test 1.

## The two forms, as they are run
- **Seventh:** as written, present state, memory without shear. **Eighth:** exact linear motion in the memory, fading of the seventh form. Its page says "state steady over the memory"; the judge's ruling asks for the correlation kept at every age, and with moving wave vectors only that is defined. So it is kept, with the averages of its own past.

## My predictions (nobody knows the answers)
| | Seventh | Eighth |
|---|---|---|
| S1 waves fed | yes | yes |
| S2 size | too large by up to 2, uncertain: passes | smaller than the seventh, passes |
| S3 no false feeding | **fails:** random phases feed waves at every k_x | **fails**, less |
| U1 | alive | alive |
| U3 | holds by construction | **fails** |
| U4 | above 0.2, no view on the upper end | the same |

*Reason for S1:* for waves pushed by a streak with random phase the energy gain is, to second order, twice the square of the stretching plus a part without fixed sign; so some mix of waves always gains.
*Danger seen now:* the fading in both forms leaves velocity parts across the streak's gradient untouched, so on a lone streak only viscosity ends their memory. The answer may then depend strongly on viscosity.

---
## Result of test 1 (after the push of everything above)
Unjudged, screen-grade. Program `src/turbmom/v2_alive.py`; scripts and logs `validation/turbmom_v2_alive_checks.*`, `validation/turbmom_v2_alive_streak.*`.

**Three faults of my own program came first, all corrected before the table below:**
- P3 failed for the eighth form by exactly 4/3: the lag integral counted its oldest point fully at the start.
- The first program for test 1 marched the averages in time. For the seventh form that was unstable (growth 24 to 52 times the exact one, averages negative that can't be); P5 showed it. Replaced by an eigenvalue solve.
- Its exact matrix kept a motion along k that doesn't exist, so S3 had no case at all and "held". Now 9 cases of 24 have no exact growth.

**Checks:** P1 to P4 hold. **P5 fails in part:** half the step or more lags change nothing (0.5% at most), but the eighth form's *decaying* cases still change by 0.15 of the largest growth when its memory is kept longer. In the cases that grow: 0.000.

| Viscosity 1/50 (1/200) | Seventh | Eighth |
|---|---|---|
| S1 waves fed where the exact ones grow | **holds**, 14 of 14 (15 of 15) | **holds**, 14 of 14 (15 of 15) |
| S2 largest growth over the exact one | **holds**, 0.83 (0.94) | **holds**, 0.59 (0.61) |
| S3 no feeding where the exact ones don't grow | **holds**, all decay | **holds**, largest 0.01 of the exact peak |
| Averages | never negative | **negative energy wherever the exact waves decay**, 8 of 9 (9 of 9) cases |

**My prediction on S3 was wrong for both forms.** The reason I gave shows only that some mix gains at first; here the settled mix loses.
**Weak spot:** for waves half a spacing off the streak (γ = 0.5) at k_x = 0.2 both feed far too much, 6 and 3 times the exact rate, at viscosity 1/50. S2 asks only for the peak and doesn't see it.

**In words.** *Both forms can do what keeps wall turbulence going: a streak feeds the waves that vary along the stream, at about the right rate and at the right lengths.* That holds for one steady, lone streak. In real turbulence other swirls also end the memory; then less is fed.

## Result of test 2: undecided, and badly posed by me
Script and log `validation/turbmom_v2_alive_shear.*`.

| Viscosity 1/50, both nets | No exchange | Seventh | Eighth |
|---|---|---|---|
| U1, U2 | undecided | **undecided** | **undecided** |
| Cross-flow energy at S t 20 to 30, over its start | 0.026 | 0.031 | 0.027 |
| U3, lowest eigenvalue over mean energy | 0 | 0 | -7e-5 and **-1.0e-3 (at the line)** |
| Budget miss; half the step | 0.1% | 0.1%; 5% change | 0.1%; under 1% change |

- P5 and P6 hold (the control is never called alive). U4 doesn't apply.
- With this start the exchange hardly acts: all three columns are nearly the same. **I predicted "alive" for both: wrong for this start.** I should have seen it: G4 on my own first page says that weak disturbances die and that turbulence begins at a finite strength.
- At viscosity 1/100 (reported only, one net): the seventh form's cross-flow energy *rises*, 0.14 to 0.22 of its start (the case without exchange wasn't run there); the eighth's falls, 0.08 to 0.06, and its lowest eigenvalue is -1.2e-3.

## Test 2b: a stronger start (marks pushed before it is computed)
Not blind to the above. Same box and program; **start energy 0.1 and 1** (velocity about 0.3 and 0.8 of S/k), viscosity 1/100, step 0.05, nets 2.5 and 3, to S t = 40.
- **B1. Alive:** cross-flow energy averaged over S t 30 to 40 at least 0.9 of that over 20 to 30, and at least 10 times that without exchange over the same time. **Dead:** below half of that over 20 to 30, or less than 3 times that without exchange. Else undecided. The new comparison replaces "above its start",
  which punishes a strong start.
- B2. The same word on both nets. B3. U3 and U4 as before.
- A form counts as able to live if it is alive from at least one start on both nets. If the averages blow up or go below -1e-3, no word is given.
- **Prediction:** seventh alive from both starts, -uv/k 0.2 to 0.4. Eighth: averages below -1e-3 from the start with energy 1; no word.

## Result of test 2b: the seventh form lives in this box
Script and log `validation/turbmom_v2_alive_shear_strong.*`. Unjudged, screen-grade. Averages over S t 30 to 40; k in units (S/k_z)².

| Form, net | Start energy | Word | Cross-flow energy over that without exchange | k | -uv/k | uu, vv, ww | Lowest eigenvalue |
|---|---|---|---|---|---|---|---|
| Seventh, 3 | 0.1; 1 | **alive; alive** | 530; 49 | 2.47; 2.28 | 0.239; 0.241 | 0.42, 0.27, 0.31 | 0 |
| Seventh, 2.5 | 0.1; 1 | **alive; alive** | 540; 51 | 2.46; 2.34 | 0.230; 0.231 | 0.41, 0.27, 0.32 | 0 |
| Eighth, 3 and 2.5 | 0.1; 1 | **no word**, four times | - | - | - | - | **-0.6 to -1.4** |
| No exchange | 0.1; 1 | dead | 1 | - | 0.057 | 1.00, 0, 0 | 0 |

- B1, B2 and B3 hold for the seventh form. **By the rule fixed above, it can live.** The same exchange lets a weak start (energy 0.01, viscosity 1/50) fade: a finite strength is needed, as G4 says. Speed and start differ between those two runs, so this isn't shown cleanly.
- From starts ten times apart in energy it ends at nearly the same k (8% and 5% apart, averages over 10 time units, not shown steady).
- **The eighth form fails U3 by far,** energies more negative than the mean per wave. That agrees with the earlier ruling on its averages. No statement on life follows.
- My predictions held this time, all of them; -uv/k was known from open sources when the band was set.

**What this doesn't show**
- **The box is far too coarse for its viscosity.** Waves stop at 3, where viscosity is still weak; the largest swirls are held back by the box. The state may owe its life or its level to that. The two nets differ little, but both are coarse. A finer net costs about 5 times more per doubling of the waves and wasn't run.
- **The energy is spread too evenly:** 0.42, 0.27, 0.31 against 0.52, 0.19, 0.29 measured in uniform shear (R5). Waves near the edge of a cut-off set tend to even out, so this may be the box or the form; not separated.
- Step 0.05 only; for the strong starts the half step wasn't run. The run took about 27 minutes in all without saving its progress, longer than our rule allows; its log hasn't been replayed.
- Nothing about walls, friction or a benchmark row. It takes away one reason why the seventh form could have been hopeless. Its known faults stay: shear is outside its memory, and its vorticity source at a wall is wrong (W6).
