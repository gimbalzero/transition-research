JUDGE REPORT  mode=AUDIT  item=`push/held-trios/`  commit=270bd6d3  (Ortlind, 28 December 2026)

# VERDICT: UPHELD WITH LIMITS
The central reading is real on **one** net: S5 holds an exchanging trio in a solved state, and its exchange keeps swinging. My own program finds it at two steps and with a second cap. **Three things fall:** S2 as a second, equal case; "h settles" as a flat sentence; "1B as printed: FORM DEAD". Left out: *what* swings is spanwise motion only.
[H] by hand, [K] own program, [T] from their logs. My program is written from `candidate/page.md` (4), (6), (9) and shares no code with the item.

## Rulings
**1. Voiding A: right [decides].** F1 had to read DEPENDS. It read .0034/.016, inside the line for INDEPENDENT. Mine: .0039/.018; with growth 3: .037/.17 [K]. So the reading can pass a whole held trio. Hash agrees. Sections 1 to 3 stay readings; "if the control had passed" may not be quoted as a verdict. Question B has its own line and isn't voided.

**2. S5: SOUND as a reading [decides].** Largest departure of the exchange, whole / worst wave, over ages 88 to 176 [K]:

| state, cap | residual in my program | departs | (2,0) in-plane, (1,0) spanwise at 176 |
|---|---|---|---|
| theirs, step .125 | .0009 | .0011 / .0048 | .15, .047 |
| solved anew by me at step .0625 | .0005 | .0011 / .0047 | .14, .046 |
| theirs, cap in the R-measure | .055 (not solved) | .0016 / .0053 | .14, .043 |
| **solved anew with that cap** (state moves about 10%) | .0001 | .0007 / .0032 | .15, .040 |

- *Goes on:* the size of the swing in windows of 22 stays within 3% from age 66 to 176. To age 352 the legs stay held. Phases give a mismatch of .31 (theirs .30).
- *Not the step, the height grid, the residual or the cap's ruler.* 33 or 41 height functions give the same digits. It does need a cap: growth of L - h is positive there.
- **Gap in the report [limits]:** at half step their state misses their own line of .001 (`L_S5_6h`: .0026, .0025). Only the base-step residual meets it, and the report doesn't say so. My re-solve closes the gap.
- One net, one viscosity, one start.

**3. S2, 6 motions: numbers fair, headline not [decides].** The state solved at age 29 misses their line at T, 2T and 4T (.0011, .0035, .0026; half step .0025 to .0035). Solved anew it meets the line at T (.0004), in their program at their step only: in mine that state reads .0037, at finer step .0041 [K]. At 2T none was found. In-plane legs fall to 1e-7 or less and grow back later, so details hang on step and program. My survivors for the first state match theirs up to 187, and so does the size: .016/.058 against .017/.055. So: "the exchange still moves by 1 to 2%, but no state was shown solved at two steps or two late ages". Section 6's "two nets" must be one.

**4. Three spanwise legs exchange nothing: SOUND, exact [H, K].** With u = (0,0,w) and no variation across the span, u.grad = w d/dz, and that gives zero on every such field. All coefficients are 0 in my tables. It holds for k_z = 0 only, with averages even in z.

**5. h and the height grid**
- *Along-stream partner: SOUND WITH LIMITS* [H, K]. The parts step and the tail a^-1/2 are right **if the partner doesn't turn with the centre line** (w not k_x U(0)). If it does, h grows as a^1/2 [K]. S5's (1,0) is near: .675 against .75.
- **Left out [limits]:** in S2 with 6 motions h departs by up to .56 over 2T to 4T and .18 over 4T to 8T (`L_S2_6`), all late partners along the stream. The lined answer is "no decision", so Result 4's "settles" is too flat.
- *k_x = 0: SOUND by hand* for a steady partner with wall-normal motion: h grows as a².
- *Height grid: SOUND* [K]. For k_x = .5 plain grids of 48 and 60 fail by age 50 and 100.

**6. Question B**
- *Numbers: SOUND.* Every floor row recomputed from the saved states with my own L and F agrees to the digit.
- *"No decision": right [decides].* The step moves dX by .0017 and .0025; the margins are .0004 and .0012. Towards step zero I get .047 to .048 and .046 to .048: **just under the line, not on it**, and far above .02.
- *Printed form: a reading, not a verdict [decides].* The line says "as in its floor.py", and this run came after the other numbers. N1: .066, .064 at half step, .062 to .063 towards zero. N2: .044, below. The third cell wasn't run. Result 5's bold sentence doesn't say so. "FORM DEAD" may not be booked.
- "Halved, it leaves the slowest motion of *most* waves alone": wrong; 2 of 4, 2 of 4, 2 of 5 (`B_*_.5`) [minor].

**7. What section 7 leaves unsaid**
- **What swings [decides for its meaning]:** in S5 over 99.9% of the late rate in (1,0) and (2,0) is spanwise with spanwise [K]. It mostly moves spanwise motion between heights. By hand, it feeds nothing into the plane. So S5's swing doesn't touch momentum flux directly; through h and the state it may. S2 is alike in the along-stream waves, but slanted (1,1) can come back up there.
- "More motions lead towards the bad case" is a trend on two nets. `push_solved_averages_audit.md` has a net with 6 motions that holds spanwise legs only.
- The cap acts on the held legs in over 90% of all steps; nothing shows that these states are stable in real time.

## May be said
"On one small net between walls (6 motions a wave, nu .005, main flow held) linear motion with pressure forgetting and a cap has a solved state in which a whole trio, one leg in-plane, is held. Its exchange swings with the last age by about .1% (worst wave .5%) without weakening. Two programs, two steps and two caps show it. What swings there is spanwise motion." "So 'a solved state's exchange needs no last age' is not exact for this closure." "Among waves without variation across the span, three spanwise legs exchange exactly nothing." "1B as programmed: no decision; doubling its floor moves the exchange by 3 to 5%. As printed, a reading: 4 to 7% on two nets."

## May not be said
That question A has a verdict; that two nets show it in solved states; "within 1%" as a tested claim; that the momentum flux depends on the last age; that h always settles with an along-stream partner; that 1B as printed is dead, or that 1B is free of its floor; anything on many waves, a real flow or accuracy.

**Theory book:** the blackboard line on "two small nets" carries the same fault as Result 3.

## Not checked
1B's marches (states and program read, not re-solved); S2 beyond 187; cells with 4, 5 and 7 motions, .002; the made-up (0,1) run; `own.py` line by line. Beyond age 176: survivors and residual only. `verify_logs.py` can't take .txt files.
Slips: short scripts ran beside two marches, so three processes for some seconds; `b`, `c`, `f1`, `h`, `tr` have no saved log. Nothing refused, no closed file opened, repository unchanged.
