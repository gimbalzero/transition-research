EXAMINER REPORT  mode=LINE  commit=1b4b7a40cfe3e26492d0403b88f3d4ac2da87055

round.md, page.md and the papers were not opened; "(m)" means from memory, unchecked. No wall flow solved. The only number computed is the energy floor, after its line was written.

## 2B
Core: friction and mean are those of waves acting only through the x-averaged flow, all lengths free. A states it; B adds steadiness. I partly know A's outcome (m): published all-length restricted runs miss the slope.
- **A1, paper first.** In arXiv:1512.06018 check 0.77/0.53/0.40, box, resolution, averaging, any Lx test. Without a convergence test the miss reaches that box only: NO DECISION. Long Couette boxes (1501.02369) show Lx=pi h cannot stand for all lengths.
- **A2, solve** (1e3 core h or more, weak guess): Re_tau about 940, all k, Lx and resolution doubled, Lz widened, two starts. CORE and FORM DEAD if every attractor, converged within 2%, has bulk U+ off the box-matched full simulation by >5%, or 1/(mean y+ dU+/dy+), 100<y+<0.3Re_tau, outside 0.36-0.45. ALIVE if inside both; unconverged or straddling: PARKED. A 2% line risked killing k-omega/SA (m), so 5%.
- Control: wave-wave terms restored gives full simulation at Re_tau 180; one-wave mode gives the paper's 0.53.
- The card's cheap test (another length grows on a friction-matched one-wave state) reaches only that hand-picked state.
- The variance surprise needs A2 at three Re; no line yet.
- **B1, paper.** Laminar satisfies B in Couette and pipe: "non-empty" and the community are unforced. PARKED until derived.
- **B2, paper.** Does "heat falls with viscosity" hold for several resident sizes (2403.13971, lower-branch scaling)? If proven: FORM DEAD (steadiness).
- **B3, solve,** 1e2-1e3 core h. DEAD if no state with Re s<=0, two differing >5% in friction, or A2's bands fail. Control: one resident gives a published lower-branch state.
- C was dropped by its grower.
- Version 3: core dead means drop wave-only-through-mean; alive means a restricted simulation is the cost.

## 3B
Core: renewal comes at the earliest age at which some disturbance reproduces itself. A floor (theorem) and "the fluid sits there" (physics) are separate.

**Floor, second computation.** Line: own finite-difference code, max over both wavenumbers, U^2T/nu=223.85 within 0.1%; controls Couette Re_E 20.7, Poiseuille 49.6 (m). Failure kills the number, not the core.
**Result: PASS.** 223.852 (Re_delta 29.9233, streamwise wavenumber 0); controls 20.663, 49.604.

"Every disturbance, any amplitude, any spin" needs: smooth no-slip flat wall, no transpiration; exactly uniform quiet stream, no pressure gradient or curvature; disturbance periodic or finite-energy, nothing entering from above after birth; renewal only removing the x-z mean; **spanwise spin only** (otherwise erf is not the start flow). "Any spin" is too wide.
On paper: E(T)>=E(0) needs the time-integrated growth rate >=0, so this floor is not sharp. T+>=16.9 also needs m>=0, which nothing on the card proves.

- **A, deadliest.** Any converged reproducing state bounds T* from above. First fix, from a paper with its conditions and detector, the lowest published mean renewal age and its spread ("about 100" is no source). "Sits at T*" (CORE) DEAD if T_found+ lies below that by more than the spread; above: NO DECISION, a search cannot certify T*. FORM DEAD if least age drifts >2% on doubling the box. "Within 20% of 100" would kill renewal fits using other ages (m), so one-sided.
- Control: the fold code gives plane Couette's first steady pair near Re 127.7 (m). 200-600 core h (grower), judged plan.
- Nothing yet forces the least age: PARKED at least.
- **B** (renew at T_E): "can gain" is not "reproduces". No decision against ages with m unknown.
- **C:** unconverged, a ceiling only if growth saturates: no verdict.
- **D:** same trajectory, two admissible energy measures; ages differing >2% with neither forced: FORM DEAD. Not run: PARKED.
- Version 3: a failed A removes least-age selection; otherwise only a floor, no outer law.

## 4B
Core: far from walls and viscosity, the finer-motion law at D is the same at 2D.
F2 is, term for term, Germano's dynamic model with contraction on S (m; compare filter, ratio, averaging in the 1991 paper). F1 is similarity-type (Bardina; Liu-Meneveau-Katz), F3 a dynamic one-equation model (Kim-Menon; Ghosal) (m).
- **Core, published first** (Meneveau-Lund 1997, Porte-Agel 2000, m). Coefficient at D, 2D, 4D, D/eta>30, outer and shear lengths >5 times the largest: DEAD if it changes >10% per halving, twice, beyond sampling spread. Scatter covering 10%: NO DECISION. "Constant across a channel" would kill the working dynamic model, so changed. Passing is Kolmogorov similarity (assumed): nothing new for version 3. Control: coefficient falls to 0 as D/eta does.
- **F2, deadliest, published.** As D goes to 0 it tends to full simulation, so refinement proves nothing. D(y) and ratio are free. Channel friction off >5% where the model carries >20% of dissipation, moving with grid: FORM DEAD as grid-free law (scale sameness down to D~y). I know coarse runs depend on grid (m). Cost 1000-10000 core h at 5000 is no "much smaller object": owner's word.
- F1: c<0 or drain short: DEAD. F2v: c(Re_D) not flat within 2% over two doublings: DEAD. F3: c2<=0: DEAD; free diffusion: PARKED. F4: no equations: PARKED. Box solves 10-30 core h.
- **Shell toy:** nothing about 3-D. Scalar ladder, no geometry, one seed, no error bars; drain 0.84-1.13 between runs; roots over r=1..8 may be ripple at the cut. To use it: five seeds, doubled time, ratio differences above spread.
- Version 3: F2 surviving is coarse simulation, not a new equation.

## 1A
It shows that pressure continuity and sheet shape admit unequal alternate heights (toy, thin imposed sheet; 64/96 grids, wb/wa within 0.06%). It does **not** solve sheet heat or the momentum crossing each cell's mid-height, which there only side jets can carry. "r free" needs that flux independent of height (argued from g~pi V/width, not computed). Withdrawing the logarithm is right: equal heights meet every listed condition.
**Single reopening condition:** a derived balance differing between cells of height h and rh. First: jet flux at r=1 (control, equal) and r=3; difference >2% beyond grid: family falls. That fixes spacing, not a logarithm, which also needs widths growing with y, so the one-width lemma's premise (smooth thin sheets) must break.

## Wall distance and slope
Only 4B can hold y, through D(y). 2B: slope an output, if a logarithm appears. 3B: none; outward c free. 4B: output only if D/y drops out; D proportional to y puts it in; periodic box: free. 1A: free.

## Known values that could have steered
2B: yes (C dropped for lacking a logarithm; friction-matched wave; box, attractor open). 3B: yes, T+ 100 (no box, any repeat, keep all fluctuation, least age). 4B: yes, the dynamic model's success (F2, ratio 2, contraction on S). 1A: yes, wanting a logarithm led to F3; its withdrawal ran against that.

Not checked: every (m) item; the growers' toys rerun; finite height beyond H=8 to 18.

Files here: floor.py, floor2.py (floor); lines_committed_before_floor.md (longer draft; no threshold changed since).
