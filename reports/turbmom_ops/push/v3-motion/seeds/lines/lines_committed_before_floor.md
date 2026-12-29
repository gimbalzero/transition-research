EXAMINER REPORT  mode=LINE  commit=1b4b7a40cfe3e26492d0403b88f3d4ac2da87055

round.md and page.md not opened. No paper opened; "memory" means unchecked. No wall flow solved.

## 2B (uninvadable community)
Core: friction and mean are those of waves acting only through the x-averaged flow, all lengths free to enter. A is that claim as equations; B adds steadiness.
I partly know the outcome (memory): published all-length restricted runs miss the measured slope.

**A1, paper check, first.** In arXiv:1512.06018 confirm 0.77 / 0.53 / 0.40, the box (Lx, Lz), resolution, averaging time and any Lx/resolution test. A miss on one box without that test reaches "this box" only: NO DECISION on form and core. 1501.02369 (long Couette boxes live) is why Lx=pi h cannot stand for all lengths.
**A2, larger solve.** Re_tau about 940, all k, Lx and resolution doubled (Lz widened), two starts. DEAD (form and core, A being the core) if for every attractor found, converged within 2%, bulk U+ is off the box-matched full simulation by >5%, or 1/(mean y+ dU+/dy+) over 100<y+<0.3Re_tau lies outside 0.36-0.45. ALIVE if inside both. Unconverged in Lx, or attractors straddling: PARKED. Cost 1e3 core h or more (my estimate, weak).
Tried on k-omega/SA (memory): a 2% line risked killing them; set to 5%.
Control: same code with wave-wave terms restored gives the full simulation at Re_tau 180; one-wave mode gives the paper's 0.53.
The card's cheap test (another length grows on a friction-matched one-wave state) reaches that hand-picked state, not the core. Don't run it for a verdict.
Variance surprise: needs A2 at three Re; no line before A2.
Version 3: dead means drop wave-only-through-mean; alive means it costs a restricted simulation.

**B1, paper.** Laminar satisfies B in Couette and pipe at every Re: "non-empty" and the community are unforced. PARKED unless a derivation forces them.
**B2, paper.** Does "no logarithm" (heat falls with viscosity) hold for several residents of different sizes? Read Ferraro et al. 2403.13971 and the lower-branch scaling. If steady residents provably cannot give viscosity-free heat: FORM DEAD (assumption broken: steadiness).
**B3, solve, 1e2-1e3 core h.** DEAD if no state with Re s<=0 exists, or two differ >5% in friction, or A2's bands fail.
Control: one resident reproduces a published lower-branch state.
C was dropped by its grower; no line.

## 3B (renewal)
Core: the wall layer is renewed at the earliest age at which some disturbance can reproduce itself. Two claims: a floor (theorem) and "the fluid sits at it" (physical).

**Floor, second computation (commit before running).** Own code, Euler-Lagrange equations, finite differences, max over (alpha,beta): pass if U^2T/nu = 223.85 within 0.1%; controls Couette Re_E 20.7, Poiseuille 49.6 (memory). Failure kills B's number, not the core.
"Every disturbance, any amplitude, any spin" needs: smooth no-slip flat wall, no transpiration; exactly uniform quiet stream, no pressure gradient or curvature; disturbance periodic or finite-energy, nothing entering from above after birth; renewal only removes x-z mean; maximum over all wavenumbers; **spanwise spin only** (other axes turn the start flow; erf is then not the base). "Any spin" as written is too wide.
Two further paper checks: E(T)>=E(0) demands the time integral of the growth rate be >=0, so the floor is not sharp; and T+>=16.9 needs m>=0, which nothing on the card proves. Without it only U^2T/nu is bounded.

**A, deadliest.** Any converged reproducing state is an upper bound on T*. Fix, before solving, the lowest published mean renewal age with its spread, from the paper (conditions and detector; "about 100" is not a source; memory says published values span severalfold). Core "sits at T*" DEAD if T_found+ lies below that by more than the spread. Above it: NO DECISION (a search cannot certify T*). FORM DEAD if least age still drifts >2% on doubling box. Tried: "T+ within 20% of 100" would kill renewal fits using other ages (memory); made one-sided.
Control: same fold machinery gives plane Couette's first steady pair near Re 127.7 (memory).
Cost 200-600 core h (grower's), needs a judged plan.
Paper alone: nothing forces the least age; the card says so. PARKED at least, until something does.
**B** (renew at T_E). Says "can gain", not "reproduces": a floor, not a law. No decision against ages while m is unknown.
**C.** Linearised ceiling, unconverged, a ceiling only if growth saturates: no verdict possible.
**D.** Same trajectory, two admissible energy measures: mean ages differing >2% with nothing forcing one = FORM DEAD (measure). Not run yet; PARKED.
Version 3: low T_found removes least-age selection; otherwise only a floor and no outer law.

## 4B (own copy)
Core: far from walls and viscosity, the finer-motion law at D is the same at 2D.
Form: F2 is, term for term, Germano's dynamic model with contraction on S (memory; open the 1991 paper and compare filter, ratio, |S|, averaging). F1 is similarity-type (Bardina; Liu-Meneveau-Katz), F3 a dynamic one-equation model (Kim-Menon; Ghosal), both memory.
**Core line, published first.** Coefficient at D and 2D, with D/eta>30 and every outer or shear length >5D: DEAD if it changes >10% per halving over two halvings, beyond sampling spread. Scatter covering 10%: NO DECISION. Tried: "constant across a channel" would kill the dynamic model, which works while c varies near the wall; changed. Passing is Kolmogorov similarity (an assumption under rule 3), so it gains version 3 nothing new. Sources: Meneveau-Lund 1997, Porte-Agel 2000 (memory).
**F2, deadliest, paper.** As D goes to 0 any such closure tends to full simulation, so refinement convergence is no evidence. It must be right at D where the model still carries stress; D(y) and ratio are free. Published dynamic-model channel runs: friction off by >5% from full simulation on grids where the model carries >20% of dissipation, changing with grid: FORM DEAD as a grid-free law (assumption: scale sameness down to D~y). I know coarse runs depend on grid (memory). Cost 1000-10000 core h at 5000: not the "much smaller object" asked for; owner's word.
F1: c<0 or drain short in the box: DEAD. F2v: c(Re_D) not flat within 2% over two doublings: DEAD; control c to 0 as D/eta to 0. F3: c2<=0: DEAD; diffusion free, PARKED. F4: no equations: PARKED. Box solves 10-30 core h.
**Shell toy:** says nothing about 3-D. A scalar ladder with no geometry or neighbourhood, one seed, no error bars; drain differs 0.84-1.13 between runs. Its roots at r=1..8 may be ripple at the cut. Line to use it at all: five seeds and doubled time; ratio differences must exceed spread. Even then it kills only the toy's "any ratio" existence.

## 1A (parked)
The family shows that pressure continuity and sheet shape admit unequal alternate heights (toy, thin imposed sheet; 64/96 grids, wb/wa within 0.06%). It does **not** solve sheet heat or the momentum crossing each zone's mid-height, which there only the side jets can carry. "r free" holds if that jet flux is independent of height (argued through g ~ pi V/width; not computed). The withdrawal of the logarithm is right: equal heights meet every listed condition.
**Single reopening condition:** a balance derived from the equations that differs between cells of height h and rh. First place: mid-height jet flux at r=1 and r=3; differ >2% beyond grid = family falls. That would fix a spacing, not give a logarithm; a logarithm also needs widths growing with y, so the one-width lemma's premise (smooth thin sheets) must break.

## Wall distance and the slope
None of the four equations contains y except 4B through D(y). 2B: slope an output, if a logarithm appears. 3B: no logarithm; outward c free. 4B: output of the resolved run only if D/y drops out; D proportional to y puts it in; periodic box: free. 1A: free (r).

## Could a known value have steered?
2B: yes; C dropped for lacking a logarithm, friction-matched wave, box and attractor open. 3B: yes, T+ 100 (no box, any repeat, keep all fluctuation, least age). 4B: yes, the known success of the dynamic model favours F2, ratio 2 and contraction on S. 1A: yes, wanting a logarithm led to F3; its withdrawal ran against that.
