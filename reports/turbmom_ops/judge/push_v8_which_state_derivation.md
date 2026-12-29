JUDGE REPORT  mode=DERIVATION  item=v8 which settled state counts  commit=0495df9  (Hildelith)

VERDICT: UNSOUND as a set. The V equation, the two-state limit and the a->0 argument are right. The section 3 finite-plan sentence and patch table, "if L can't stand small swirls, T always advances", and the general wording of "if and only if" must be fixed.

By item: 1 sound with limits. 2 sound with limits; "wrong for real flows" not earned. 3 arithmetic right, "never the molecules" too wide. 4 core sound; two statements unsound as worded. 5 unsound as written. 6 list incomplete. 7 credit partly unfair.

No check script exists. I rederived by hand and ran one small program (at end). This is not a prediction: nothing here can be frozen as a law.

FINDINGS, most serious first (which-state.md)

1. [decides] Sec. 3, "With the total flow rate or total force of a finite plan held, a share of each can settle, as with ice and water." Wrong as a general statement. A share settles only if adding T drives the front back.
 - Side by side, total flow held: more T means more drag, so the shared gradient rises and T gains more. UNSTABLE: it ends all T or all L.
 - Side by side, total force held: the gradient is fixed, nothing adjusts.
 - One behind the other, flow rate held: every section has it, nothing adjusts.
 - One behind the other, total pressure drop held: more T lowers Q and T gains less. A share CAN settle.
 So it is right in one of four cases (pressure-driven, T with more drag, T gaining at higher speed). Program part 2 shows the two signs.

2. [decides] Sec. 3 table. It gives one verdict to a "patch" from two front speeds.
 (a) "Same pressure gradient" is exact for x-uniform fronts (mean momentum). "Same flow rate" is exact for fronts spanning the whole width between rigid walls (continuity). A finite patch in an endless plan has neither: flow and pressure go round it. Neither constraint is a consequence for a patch or spot, and oblique fronts (real stripes) are not considered.
 (b) "Across" and "along" compare different pairs of states. With L around, the across rival has L's gradient and the along rival has L's flow rate, two different T states. With T around it is different again. So the rows "patch of T in L" and "patch of L in T" are not one operating point, and the columns don't say at which the edge "gains".
 (c) "Grows" needs a large enough patch. In a bistable front equation a small patch dies although the plane front advances. No size is mentioned.
 (d) "Shrinks in either direction, so dies" needs a comparison principle, which is not available for several unknowns (the page's own gap b) or with a pressure field.
 (e) A pipe has no endless "across" direction, so the table does not apply to it as drawn. Boundary layers (growing along, not alike along the plan) are not treated at all. Plates: "speed difference is shared" leaves out that along the plan the net flow must also be shared, hence in general a different gradient on each side.

3. [decides for the sentence] Sec. 2, "If L can't stand small swirls, T always advances and no test is needed." False in general. L can be unstable and give way only to a weak intermediate stable state M; T then need not advance into M (f with zeros L unstable, M stable, unstable, T stable: the M-T front can go either way). It needs "no other settled state lies between". With drift along the flow, an edge can also be carried downstream (convective instability); only the separation of the two edges counts, which the page does not restate here.

4. [limits] Sec. 2, "positive if and only if T can live on by spreading".
 - The a->0 argument is right. Upper state with a>0 lies above the full-start state at a=0; its limit is invariant at a=0, so it is not above the fullest one. It needs monotone, local rules.
 - "Fullest state positive iff spreading" holds for the process as described (additive contact process, by self-duality). It does NOT follow for "such a process, in which more T never makes less T". Counter-example, monotone: light a cell at rate l only if its north AND east neighbours are T; T dies at rate 1. Full start: share .96 (l=30) and .99 (l=100) at t=100. A 30x30 seed: 0. A finite patch can never leave its bounding box.
 - So gap (c) makes monotonicity look like the only missing property; it is not.
 - "Positive edge speed" for nearest neighbours on a line: agrees with what I know (from memory).
 - "Shape and strength no longer matter" is shown only where noise enters as the single rate a, with d and l having noise-free limits. Where the edge speed is zero, or a front locks, the noise can matter again. Lucasta wrote "assumed, not proved" and "at a speed where spreading just balances dying it may fail"; both are gone.

5. [limits] Carry-over to closures. Nothing of the theorem carries: a closure has no births, no a->0 and no monotonicity. The front test is a new assumption by analogy, not a result. Averages of the noisy endless plan are uniform; a front in a closure describes a prepared half-and-half start. Also the integral-of-f sign is for constant D. With transport by swirls D depends on q and the sign is that of the integral of D f; with several intermediate states there may be no single front. The headline "Then the agitation drops out" is stated flatly and holds for the cell model only.

6. [limits] Sec. 1 and 2, "wrong for real flows". The mathematics is right: finite net, L the only attractor, T leaking at a rate that does not depend on theta, so the theta->0 share of T is 0. What is not earned:
 - It is the limit theta->0, not the molecules' real theta. With real theta, a = exp(-1e10) can be far smaller than d0, and then T holds the larger share. With the published double-exponential pipe lifetimes (from memory, extrapolated, a short pipe) this happens at Re of several thousand.
 - "Real pipes are turbulent" concerns long pipes and observation times far below exp(1e10). The page's own line that the start decides says observation does not test this ranking. Careful pipes also stay laminar to very high Re.
 So: "in a fixed box the zero-agitation limit names laminar flow" is earned; "wrong for real flows" is not.

7. [limits] Sec. 1, waiting time. 1e-10 J and W/theta ~ 1e10 multiply out (3e10). But W is the least cost of a noise-driven way out, not the kinetic energy of one chosen swirl. Shear flows amplify noise, so W can be far below a seed's energy; no bound is given either way. Molecules being negligible is very likely for linearly stable flow well away from critical points, since theta is so small. "In a laboratory the start and outside disturbances decide, never the molecules" is too wide: with linear or convective instability thermal noise can be the seed (from memory: thermal fluctuations near convection onset; thermal receptivity in very quiet boundary layers).

8. [limits] Sec. 1, "no choice is left". The HJ equation is right (I rederived it from du = b dt + noise 2 theta N). Limits: it also has other solutions (V = const), so V must be the least-cost one; it needs a finite net with every mode damped. The choices left or assumptions made: the cut-off (the uncut fluctuating equations are not defined, already judged, push_v8 item 9); equilibrium-strength noise in a driven fluid (local equilibrium, constant temperature) with no wall or outside noise; with a mean flow, noise on the mean modes and whether flow rate or gradient is held, which changes the noise's projection and the states. "Another shape of noise ranks otherwise" should be "can rank otherwise".

9. [limits] Sec. 4, choices missing: which directions are endless (a pipe has one); what is held at infinity; orientation of the edge (only two axes taken); patch size and shape; how a front is prepared; what counts as T and L and which pair is compared when more states live; finite net and noise model; the step from the noisy endless plan to a front in averages. "Slow variation along the plan" is owned but not flagged as doubtful (observed edges are sharp). The order endless-first is offered right after "the ranking is wrong"; the physical reason given (a 1-D row is alike along the plan) does not by itself force an endless flow: many reference data for such rows come from finite periodic boxes (my knowledge, not checked in SPEC), where by sec. 2 the process dies. Under rule 11 the reason must stand without the outcome. Also the endless-first limit is reached by molecules only in plans of area of order exp(1e10); for real flows the front rule rests on patches being seeded by the start or disturbances, which should be stated as the assumption.
 "It costs a direction more": right for one front test (plus time). The table needs two different front problems, and the along one has wall-normal mean motion and a pressure solve. "Kills it": a fair test of whether the rule is decisive inside ONE closure; it kills that pairing, not the physical claim, and no observation could fail it.

10. [limits] Credit. The header names F5 and Lucasta. But F5 already held the equation (closure slow along z, sign of the front speed), "laminar wins where s<0", "one more direction", the toy kill on how the front starts, and the need for a turbulent state; sec. 4 repeats cost and kill line without saying so. Lucasta already held the order of limits, noise and its colour dropping out, and "which state lasts". "Why the box ranking fails" is new for molecular noise, but transient turbulence losing outright was already judged for histories (push_v8 item 6; page.md 4.6). New here: the monotonicity argument (standard for contact processes), the one-field integral sign (textbook), and the gradient/flow-rate split. Outside prior art: fronts between laminar and turbulent flow and the directed-percolation picture go back to Pomeau 1986 (from memory); not cited.

SAFE WORDINGS
- "On a finite net with cut-off and equilibrium-strength noise, the zero-noise weights are given by the least-cost V."
- "In a fixed box where L is stable and T dies at a noise-free rate, the zero-noise limit puts everything on L."
- "Thermal noise is very unlikely to start turbulence in a linearly stable laboratory flow well away from critical points."
- "In the two-state contact process, endless first then a->0, T keeps a share iff it survives by spreading."
- "For one unknown with constant diffusion and two stable states, the front's sign is that of the integral of f."
- "For fronts spanning the other direction: side by side share the pressure gradient, one behind the other share the flow rate."
- "Using the front test in a closure is an assumption."

MAY NOT BE SAID: that the molecular ranking is wrong for real flows; that molecules never decide; that nothing at all is chosen; that noise drops out for a fluid or a closure; that any monotone system has the "iff"; that an unstable laminar state always gives way to T; that a finite plan settles to a share at fixed total flow or force; that the table settles spots, stripes, pipes' spanwise direction or boundary layers; that this is a law, a prediction or a likeliest state.

WHAT THE RESULT MAY CLAIM: a HINT that a 1-D closure with two living states could be decided by edge motion, under stated assumptions, with the gradient/flow-rate distinction for plane fronts.
WHAT IT MAY NOT CLAIM: the items above; any equation or number.
NOT CHECKED: Freidlin-Wentzell, contact-process edge-speed theorems, arXiv 1401.2570, the Hof paper, pipe lifetime fits, Pomeau 1986 (all from memory or not read); the 2026-12-11 scout remark (my word search did not find it); b1d/SPEC beyond a word search; push_walls_by_copies bears on none of these statements beyond context. No closed file opened. Repository not edited.

PROGRAM (one thread, under two minutes; scratch directory removed afterwards)
 (1) rate l iff x[north] and x[east], death rate 1, 100x100 periodic, dt=min(.02,.5/l), t=100, seed 1:
     l=10: full 0.000, seed 0; l=30: full 0.963, seed 0; l=100: full 0.991, seed 0.
 (2) illustrative q_L=G, q_T=G^(4/7), sign(front)=sign(G-20), phi T around 0.5:
     side by side, fixed total flow: phi .45 -> -1, .55 -> +1 (runs away).
     one behind the other, g_L=Q, g_T=Q^(7/4), fixed total drop: .45 -> +1, .55 -> -1 (restores).
 (3) E = 1.25e-10 J, E/kT = 3.0e10; E/1e4 gives 3.0e6.
