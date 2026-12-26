# Lines for "possible averages": written before any card was seen

EXAMINER REPORT  mode=LINE  commit=3236781. Melisande, 2026-12-26. Nothing was computed. I haven't seen a card, looked for one, or spoken with its author.

**Known to me beforehand, so not blind.** Many random copies (Kraichnan): fail D3b and D3c; their endless range goes as k^(-3/2), not k^(-5/3) (from memory). White couplings: strength per trio free. Kaneda: Ko 1.72, skewness 0.61. Form 1c: 0.243 and 0.385 in weak shear, half rate after a sudden addition, -0.90 without cap in one sheared box. The old closure without damping of trios goes negative (from memory).
**Words.** *Form*: the card's equation. *Claim*: the physical statement behind it. *Pair equation*: the closed equation for R. *Process*: what is drawn at random. *Gap*: form minus reference, divided by the reference. *No answer*: not defined there; never a pass.
**Rules.** No line, seed or size moves after a number. The tester writes their own code and gets each deciding number in two ways. A control that comes out wrong makes its test *no decision*, for every card. A longer run may only be used where a line says so.

## 0. Entry: what the card must hand in (paper, minutes)
1. The pair equation in full, for a general system du_a/dt = L_ab u_b + ½ M_abc u_b u_c, with L changing in time. If it exists only for round or wall-free flow, say so: D1 is then *no answer*, and the card can't meet all demands.
2. The process, what is random, the limit in which averages are exact, the starts allowed.
3. The chosen reading for each of D1, D2, D3. All readings are tested; the choice decides what counts as a miss of its own claim.
4. A list of numbers as in `ideas/round_4/marks.md`, section 0: exact, solution, numerics or choice.
5. **It must be a closure.** N(t) must be computable from pair averages (present or past), the averages the card adds, and L, without drawing the full equations. Otherwise "the process is the Navier-Stokes equations from a bell-curve start" passes every demand and says nothing. Miss: *not an answer* (form, not claim). Control that must fail: that sentence. Must hold: random copies.

## Test beds, fixed now
| Bed | What |
|---|---|
| **S**, made up | three swirls, each a real pair (roll, streak): 6 variables. Per swirl L = [[-d, 0], [S, -d]], S = 1, d = 0.05: stable, not normal, energy gain about (S/(e d))² = 54. M joins one variable from each swirl, bell-curve numbers, then M_abc + M_bca + M_cab = 0 enforced; scaled so the rms of ½Muu is g at trace R = 1, unit round R. g = 0.1 and 1. Nets: seeds 1001 to 1020 |
| **S+** | S with a second trio sharing one swirl (10 variables), seeds 1101 to 1105 |
| **W**, between walls | swirl operator with no slip and pressure, 6 shapes per plan wave, plan waves (1,0), (0,1), (1,1), (1,-1) and mirrors, half height 1; mean flow U = sin(pi y/2), made up and *held*, nu = 1/500. Ask `tools/b1d_row_guard.py` before use; nothing is printed as friction or bulk speed |
| **B**, periodic box | integer waves with |k|² <= 6, 5 random pair averages, mirror symmetric or not, seeds 1201 to 1205 |
| **E**, endless range | the form's own integral over sizes; two grids, the finer 1.5 times denser |

**Starts** (each a possible R0, trace 1): (i) full, A A^T, random A; (ii) one direction only, v v^T, random v; (iii) rolls only, no streaks; (iv) one swirl empty; (v) as (ii) plus 1e-8 times unit. Seeds 2001 to 2005.
**L in time:** steady; S reversed every 10 units; S off for t < 5, then on. **Steps:** fourth-order, h = 0.1, 0.05, 0.025. **Times:** forms with one time to t = 400 (20 nets); forms with two times to t = 60 (nets 1001 to 1005).

# A. Tests for a construction

## D0. Possible by construction
**A1. The edge test (paper and seconds; comes first).** Where R f = 0, averages stay possible only if f^H N f >= 0. L can't do harm there. If the form carries more than R (memory, noise strength, past), test the whole carried state, and every positive operator it needs: noise pair average, trio times.
- *Compute:* starts (ii), (iii), (iv) on S, S+ and W; also states the form itself reaches at t = 1, 5, 20 under the three L(t), and 1000 random allowed states, seed 2100. Then search downhill for the worst state, 20 starts, seed 2101.
- *Line:* least value over largest: pass >= -1e-10; kill < -1e-6, confirmed with 50 digits. *No decision:* between.
- *Hits:* the form. The claim too, if the failing operator is the pair average of the process's own noise: then the process doesn't exist. *Fail control:* closure without damping of trios. *Hold control:* random copies.
- *Would it kill what works?* A state the process can't reach would do so: only allowed or reached states count.

**A2. Long times, strong non-normal shear.** Beds S, S+, W, all starts, all L(t). For two times, the whole matrix R(t_i, t_j) on 60 times is tested, not only its diagonal.
- *Measure:* m(h) = least eigenvalue over trace R at that time.
- **Step error or real?** *Step error:* |m| falls at least threefold at each of the two halvings, or m(0.025) > -1e-9. *Real:* m < -1e-6 at both finer steps, the two within 20% of each other, **and** a second integrator (another method, tolerance 1e-11) gives the same sign and size within 20%. *Neither:* one further halving on that case only; then *no decision*. Form 1c's dips fell irregularly, so one halving never decides.
- *Pass:* no real negative in any case. *Kill:* one real negative. A run that ends without finishing isn't a pass.
- *Clipping:* any max, min, cap or projection in the form is counted: print the share of time it acts. If it acts, the process must contain it too (A3), else D0 is missed.
- *Hits:* form. *Fail control:* as A1. *Hold control:* random copies. If the first stays positive in all cases, the bed is blind: no decision.

**A3. The process itself against its pair equation.** The decisive test of "exact average of".
- *Compute:* step the process as described on S. Copies M = 8, 24, 72 with 2304, 768, 256 draws (18,432 samples each); seeds 3001 to 3003 for the nets 1001 to 1003 (M = 72 on 1001 only); g = 1; start (i) and (ii); h = 0.1 and 0.05; t = 2, 5, 10, 20. If copies aren't part of the claim, M is the number of draws that share the averages inside the noise law.
- *Measure:* D(M) = size of (R process - R pair equation) over size of R, noise removed by splitting the draws into two halves (product of the two differences). Error by resampling whole draws, 2000 times.
- *Line:* pass: D(72) within its 95% interval of zero and that interval's upper end below 5%. If a leading 1/M or 1/sqrt(M) error is claimed, its extrapolation must meet the same line and D must fall at least twofold from 8 to 72. Kill: lower end of D(72) above 5% and no fall by 1.5 from 8 to 72. *No decision:* else; then M = 216, once.
- *Hits:* the claim "is the exact average"; the form may survive as an ordinary closure, without D0.
- *Fail control:* one copy (M = 1, true signs) against the many-copy equation, g = 1. *Hold control:* random copies. Third control: noise law switched to twice its strength must be seen.
- *Would it kill what works?* Yes, if the start carries averages of three swirls: even random copies then miss. So starts are bell-curve and independent between copies. "Every possible start" means every possible R.
- *Also:* exact in a limit means the averages are possible in the limit. For finite M say so; it is no miss.

## D1. Linear motion exact
**A4 (reading a).** (1) M = 0: R(t) equals exp(Lt) R0 exp(Lt)^H, gap <= 1e-8, on S and W, all L(t). (2) Weak motion: scale R by 1, 1e-2, 1e-4, 1e-6. |N|/|R| must go to zero: slope of its logarithm against that of |R| >= 0.4 between the last two; kill <= 0.1; between: no decision. Slope 1 and ½ both occur in sound closures, so I don't ask for 1. *Fail control:* the exact steady rule of the no-go page (cancels L). *Hold control:* random copies. *Hits:* form.
**A5 (reading b).** From a bell-curve start the term of order g² in R(t) is exact and known: three swirls grow by L on each leg plus a source from pairs. *Compute:* that linear equation against the form's own g² term (g = 1e-3 and 2e-3, extrapolated), S and W, t = 2, 10, 40, three L(t). *Line:* gap <= 1e-3 pass; > 2% kill **of reading b only**; between: no decision. *Second way:* series in t through t³. *Fail control:* white couplings, or a loss with |L| in place of L. *Hold control:* random copies.
- *Would it kill what works?* White couplings and clipped closures are sound without reading b. A miss therefore moves the card to reading a and is no death, unless the card claims b.
**A6. Start of the loss** (theory book, section 6 point 3). The age² term of one swirl's mean response is exact and linear in R: on S, ½(L² + <A A>), A_ab = M_abc u_c, plus terms in dL/dt. *Compute:* form's age² term, R round and R lopsided. *Line:* gap <= 1% in both, and the same factor in both within 1%; kill of reading b: > 10% in either; between: no decision. For memory followed along paths use form (2) of the judged page (`judge/lopsided_memory_derivation.md`), bed B; comparing a path memory with a fixed-place response would be a wrong test. No memory in the form: *no answer*. *Fail control:* held memory. *Hold control:* random copies (S).
**A7. Sudden addition.** Settle or run to t = 10. Then R -> R + c dR, c = 1e-3, the addition independent and bell-curve: (i) dR = R; (ii) one swirl only; (iii) lopsided. The loss of trios already there may not jump: jump in dN/dt equals the change of the source alone, gap <= 2% pass, > 10% miss, between no decision. *Fail control:* any loss built from the present R, 1c included. *Hold control:* random copies with their two-time past.
- *Would it kill what works?* **Yes**: closures with a loss from present averages work in steady flow. So a miss is **no kill**: it takes reading b away and is written on the card. If the card calls its equation the exact average of a process, that process must show the same jump (A3 with the addition); if it doesn't, D0 is missed.

## D2. Energy, trio by trio
**A8 (a).** One trio on at a time, S, S+, B, W, random lopsided complex R, present and reached states. |sum of the energy handed to the three| over sum of sizes <= 1e-10; kill > 1e-8; between: 50 digits decide. Cases whose sum of sizes is below 0.01 of the largest don't count. *Hits:* form. *Fail control:* noise with a rounded loss (loss times 1.01). *Hold control:* random copies. Second way: total energy against the budget of L over t = 20, gap <= 1e-6 at the finer step.
**A9 (b).** The same in each draw, summed over copies where the process has copies: 100 draws, seed 3100, white noise in the sense the card states, at two steps (error must fall with h). *Line:* <= 1e-8, or falling at least by 1.8 per halving. *Miss:* reading b is lost, D2a stands; no kill. *Fail control:* noise plus loss (balanced only on average). *Hold control:* white couplings.

## D3. Slow carrying
**A10 (a).** Steady uniform V = 10 u': L gains -i k.V, on B; on W along the walls, walls moving along. One-time R(t) to t = 10 unchanged, gap <= 1e-8; kill > 1e-6. *Fail control:* loss of k times total speed. *Hold control:* random copies. **Weak:** in round flow phases cancel, so a pass says little.
**A11 (b): the test most likely to kill.** Velocity drawn anew for each draw, bell curve, rms 3 u' and 30 u', entered the way the form enters any swirl (its pair average at wave zero), bed B. The exact one-time R doesn't change. *Line:* gap in N and in R(t = 5): <= 1e-6 pass; > 5% at 3 u' kill; between: no decision. *Second way:* step the process with that velocity.
- *A form that leaves wave zero out by a written word* passes nothing here: it goes to A12, and the word is a choice under D4 unless derived. *Fail control:* random copies (known). *Hold control:* the exact equations, by draws.
- *Hits:* the form. The claim, if the loss must come from total velocity in the process itself.
**A12 (c).** Fixed energy (equal to that of the swirls watched) in swirls 30, then 300 times larger; change of N for like-sized trios. `marks.md` 1.3 asks at least tenfold.
- *Would it kill what works?* It could: an effect through the large swirl's gradient falls exactly tenfold in the limit, and slightly less at finite ratio. **Changed, before any number:** pass >= 9; kill < 5; between: no decision, then 100 against 1000 once. *Fail control:* random copies. *Hold control:* Kaneda's theory, or 1c without cap.
- *Hits:* form. If the size ratio is cut off by hand, see A13.

## D4. Hidden numbers
**A13. Hunt.** Each is a separate search; one find is enough.
1. *Units:* lengths times 3, times times 2: results scale, 1e-8. Finds hidden sizes and rates.
2. *Strength:* M -> cM with u -> u/c is the same system: c² N(cM, R) = N(M, c²R), c = 3, 1e-8. Finds strengths and noise colours put in.
3. *Axes:* mix the shapes of one swirl by an energy-keeping turn: N turns along, 1e-8, 20 turns, seed 4001. Finds a preferred basis.
4. *Strangers:* two nets side by side without coupling each get their own N, 1e-10.
5. *Law of what is random:* couplings from phases, bell curve, or ±1; copies on a ring or free: same limit within the lines of A3. If not, the law is a choice.
6. *Every number the list calls exact is derived again by the tester.* Every number or shape that isn't exact or a solution is moved by 1.5 both ways: Ko and N on S move <= 5% pass; > 10% the number sets the answer: kill of D4; between: no decision.
- *Hits:* form. The claim only if the process has no meaning without the number. *Fail control:* white couplings with strength 1; a size ratio of 2. *Hold control:* random copies, all six.
- *Would it kill what works?* Item 6 would hit grid and step: these are numerics and must settle within 1% instead. A choice that is named is allowed by the brief, but the card then says "with one choice" and isn't free of numbers.

## D5. Round steady turbulence
**A14. Constant** (`marks.md` 2.1), bed E. *First:* does it have one? Local slope of E(k) over two decades, far from both ends: within 0.05 of -5/3 pass; off by more than 0.1 kill of D5 (no constant exists); between: no decision. *Then* Ko: pass 1.45 to 1.79; kill outside 1.28 to 1.96; between: no decision. Two grids within 1%. Second way: flux integral against a stepped, stirred run read in its flat part. *Fail control:* loss by total speed (no constant). *Hold control:* Kaneda 1.72 within 1%. *Hits:* form. A form for finite nets only: *no answer*, not a miss.
**A15. Skewness: asked, never a kill.** It has no line in `marks.md`, no source or spread in the brief, and measured values rise with Reynolds number (from memory). A kill line at 0.5 to 0.57 would hit Kaneda's theory (0.61), and the marks don't. So: print it with R_lambda (at 100 and 284); remark if outside 0.4 to 0.7 (my own round numbers, no evidence); it lifts no miss of A14 and adds none. What **is** exact: its sign. Stretching must feed gradients in steady flow stirred at large sizes; a wrong sign kills. The formula S = -(3 sqrt(30)/14) (∫k²T dk)/(∫k²E dk)^(3/2) is worked out twice, from T and from viscous loss less stirring: within 2%, else the program is wrong. A sourced line may be added later, for later cards only.
**A16. Weak shear** (`marks.md` 2.2, 2.3), after S t = 2, at R_lambda 284, sizes read as on the memory page, stirring kept **and** stopped, no settled value quoted in its place.
- -E12/xi: pass 0.44 to 0.76; kill outside 0.28 to 0.92 or wrong sign. By direction: pass 0.12 to 0.28; kill outside 0.04 to 0.36. A pass needs both settings in the pass zone; a kill needs both beyond the same kill line, because the source doesn't say which setting it had. Else no decision. S and S/2 within 10% per unit S. (This two-setting reading was made earlier with 1c's values known; not blind.)
- *Fail control:* the form with N = 0 (if it lands in the pass zone, the test is blind: no decision). *Hold control:* Kaneda's theory not killed. *Hits:* form. Box forms: line 2.5, only once a judged exact partner exists; until then *no answer*.

## Cost between walls
**A17. Count, no solve.** Re_tau 180: 64 heights, 2 components, 32 x 32 plan waves, 32 ages if there is a past, copies if the solve needs them; numbers kept x operations per number x steps or rounds, at 1e9 per second and core. Trio sum by the best method the card writes out. Give the growth power p. *Line* (`marks.md` 4): at or below 30, 13, 2.4, 0.01 core hours for p = 0, 0.5, 1, 2; stop above 30. Within three times of a line: time ten steps on made-up data. *A stop is "parked: too dear", never wrong, and hits no claim.* Memory above 16 GB is reported. *Fail control:* exact simulation. *Hold control:* k-omega.

# B. Tests for a clash proof

**B0. Known before I start:** D0 to D5 as worded **can't** clash for unrestricted closures. Take the fluid itself from a bell-curve start: where averages exist and are unique, N(t) is fixed by R(0), L and the forcing. It is possible, linear motion is exact, energy and carrying are right, no number is free. So a sound proof must use one more premise about the *kind* of N (finite order, present R only, written with one memory per swirl, ...). *A proof that doesn't name it is broken: kill.* This is logic, not a result of a run.

**B1. Systems the proof must not exclude.** Walk each through every step; name the first step it fails and check that it truly lacks that premise. If a system has all premises, the proof is dead.
| # | System | What it lacks, as far as known |
|---|---|---|
| 1 | the exact equations, bell-curve start | an N written out from pairs |
| 2 | many random copies, two-time | D3b, D3c, and D5 by its slope |
| 3 | couplings white in time | D1b, D4 (strength) |
| 4 | a substance carried by a velocity white in time | nothing linear is lacking; swirls don't act back, so D2 is per substance |
| 5 | weak bell-curve stirring of a stable flow, leading order | strong motion |
| 6 | M = 0: linear motion with noise from outside | swirls on swirls |
| 7 | noise plus loss, law set by the averages | D2b, mostly D1b |
| 8 | the exact steady rule of the no-go page | linear response |
| 9 | Kaneda's theory | a proof of D0 only; so the proof may imply it can go negative, and that must then be shown on a case |

**B2. Attack on each premise.** For each premise P: (1) rewrite it with all quantifiers: every start? every L, also L(t)? every net? (2) drop P and show a system that keeps all the others, run through set A. None found: P isn't shown to be needed. (3) weaken P: "for all" to "for those reached"; exact to "to order g²"; present R to past R; every draw to on average; 3b to 3c. If the proof still runs, state the weaker premise; if a weaker and still acceptable P stops it, the clash belongs to the wording. (4) evaluate each step on S, nets 1001 to 1005, starts (i) and (ii), and B: identities <= 1e-10, inequalities never crossed by more than 1e-10. One confirmed miss breaks the *step*; the clash is then unproved, not false.
- *Fail control:* the same proof with one premise removed must stop somewhere. If it runs through, that premise is idle. *Hold control:* the steps with system 2 in place of the class.

**B3. "This class can't" or "no closure can".** Allowed wording is the class that the proof quantifies over, no more. "No closure" would need all N that depend on R and its past, and B0 shows that false. A clash for present R says nothing on two times; for squares nothing on fourth averages; for one copy nothing on many; for box nets nothing on walls; at weak shear nothing on strong. If the proof tests one written form, it's a failed form, not a clash.

**B4. An empty proof.** Any one of these makes it "true, but empty": no nontrivial member meets even D0, D1a, D2a together (show one with N not zero); two premises already contradict each other for a trivial reason; a premise restates the conclusion; it rests only on states no process reaches; it needs an exact value of Ko or skewness (a band can't clash with an exact statement unless the whole band is excluded); D4 is used as "no number is known" rather than "none can follow"; the clash vanishes for every finite net or every finite time and the limit isn't controlled. *Fail control:* "N = 0 can't sustain turbulence". *Hold control:* the round-state result on one memory per size (`judge/memory_under_shear_derivation.md`, claim 1).

**B5. The cheapest premise.** The card gives a table: every premise, what is lost, a system that keeps the rest, cost by A17.
- *Line:* "cheapest" stands only if (1) giving it up really frees the rest: a **witness** passes A1 to A3 and every line of set A for the demands kept; (2) the same is tried for each other premise; (3) the loss is measured, not described: gap in A5, A7, A11 or A12 on the same beds; (4) what is given up isn't among the judged exact demands of the theory book, section 2 (no energy made, possible averages, uniform speed). A premise that breaks one of those can be named, but not called cheap.
- No witness: "clash proved, price open". Two premises whose losses differ by less than twofold on a common measure: "no order between them". Losses of different kinds are listed, not weighed: the choice is the team's or the coordinator's.
- *Fail control:* calling D3 cheap because random copies exist (they lose the carrying demand and D5). *Hold control:* giving up D2b for D2a (noise plus loss keeps the average).

# Order, stops, verdicts
**A construction:** entry (0) -> A1 -> A8, A10, A13.1 to 4 (seconds) -> A11, A12 -> A4, A5 -> A3 -> A2 -> A6, A7 -> rest of A13 -> A14, A15 -> A17 -> A16.
- *Ends early:* not a closure (0.5); a confirmed kill in A1, A8 or A2; "not the average of its process" in A3 (D0 gone: the card's point is gone, remaining tests only on request). A kill in A11 or A12 ends "meets D0 to D5"; A3 and A2 are still run, since a possible closure without D3 is what a clash would point to.
- *Doesn't end:* A5, A6, A7, A9 (reading lost), A15, A17 (parked).
**A clash proof:** B0 -> B1 (systems 1, 2, 3 first) -> B4 -> B2 -> B3 -> B5. *Ends early:* no premise on the kind of N; a system in B1 that has all premises; empty by B4.
**Verdict words.** Form: ALIVE needs no kill, a pass in A1, A2, A3, A8, A11, A12 and an entry pass; "no decision" is carried along by name. Idea: CORE DEAD only by an exact result against the claim, or three forms built differently that fail for one reason; else PARKED, with what is missing. Every death gets "worth another look if ...". All cards, forms and solves are counted.

# Not checked, and doubts
- Whether each run fits in a minute: A3 at M = 72 and A2 with two times are the tight ones. If not, save progress; don't shrink sizes.
- Whether bed S makes the closure without damping go negative; the control will show it. Bed S has no true carrying: D3 rests on B alone.
- From memory: the slope of random copies, the rise of skewness with Reynolds number, the negative averages of the undamped closure. The 5%, 10% and twofold lines are my choices, without a source.
- The stored prior-art pages and the counterexamples page behind the brief weren't opened. No closed file or branch was opened; no solve was made.
