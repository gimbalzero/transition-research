# Pairs between two walls: the program (Wulfhild)
**Status (28 December, 19:45 UTC):** all runs ended. **Marched in real time, the plain pair closure holds turbulence at Re_tau 60** (one small net). This replaces the "not found" of step 2 below, which was a failure of the search.

**HINT: one hand, unjudged. A tool: no physics claim, no comparison with any flow.** Branch `claude/pairs-between-walls`.

## 1. Equations
Half gap 1, friction velocity 1, nu = 1/Re_tau, push 1. Mean U(y). u = sum over waves k = (k_x, k_z) of e^{ik.x} sum_n a_kn(t) phi_kn(y).

**Basis.** For each wave, v-motions (v = psi, u_w = i k psi'/k^2) and across-motions (eta = chi, u_w = i (-k_z, k_x) eta/k^2). psi, psi' and chi vanish on the walls (the polynomials of `src/turbmom/chdns.py`), made orthonormal in the energy. So: no divergence, no slip, energy = tr R_k, mass matrix 1, pressure gone on projection. phi_-k = conj phi_k.

**Linear operator** (Galerkin, exact quadrature):

    L_nm = - int conj(phi_n) . (i k_x U phi_m + U' phi_m,y e_x) dy - nu int conj(grad phi_n) : grad phi_m dy

**Coupling,** with S_n = strain of phi_kn:

    N_kn = sum over ordered p+q=k of A_nbc(k;p,q) a_pb a_qc ,   A_nbc = int conj(S_k,n,ij) phi_p,b,i phi_q,c,j dy

The three legs of a trio sum to zero (integration by parts, no slip): no energy is made, trio by trio, in any truncated net. A trio counts only with all three waves inside. The plane average of the swirls (wave 0) isn't a swirl: the mean is U.

**Pairs** (as `many-waves`, now with d motions a wave). C_k(a) = <a_k(t+a) a_k^H(t)>, G_k(a) the answer:

    dG_k/da = L_k G_k + int_0^a Sig_k(a-s) G_k(s) ds ,   G_k(0) = 1
    Sig_k,nm = 4 sum A_nbc(k;p,q) G_p,bb' C_q,cc' A_b'c'm(p;-q,k)
    D_k,nm   = 2 sum A_nbc(k;p,q) C_p,bb' C_q,cc' conj A_mb'c'(k;p,q)
    g = (-iw - L - Sig^)^-1 ,   C^ = g (Q + D^ + D^H) g^H ,   ^ = int_0^inf e^{iwa} da

Q is a made-up stirring for checks and continuation; **0 in a flow**.

**Mean.** nu U' - <uv> = -y + c, U(+-1) = 0, <uv> = 2 Re sum over half-plane waves of phi_u C_k(0) phi_v^*. c (the two walls' stress difference) follows from U(+-1) = 0.

**The exchange by transforms** (the same numbers). With C_il(y,y') = sum_bc phi_b,i(y) C_bc conj phi_c,l(y') and Gam_i,lr(y,y') = sum phi_b,i(y) G_bb' conj S_b',lr(y'), the sum over p+q=k is a product in the plane: Pi_(ij),r = sym_ij sum_l Gam_i,lr C_jl and T_(ij),(lr) = sym C_il C_jr, then one transform (padded, so nothing folds back). Sig = 4 int int conj S_n,ij Pi_ij,r phi_m,r; D = 2 int int conj S_n,ij T_ij,lr S_m,lr.

## 2. The replaceable part
`exchange.py.txt`: any object with `sums(G, C, U=None) -> (Sig, D)`, arrays [wave, age, d, d] on half-plane waves. `Direct` (mode tensors, slow) and `Fast` (transforms) are the plain pair closure, the option-off path. A rival that changes more than Sig and D (another equation for G or C) must also replace `Pairs.turn` in `solve.py.txt`.

## 3. Choices
**Physical: none new.** What is taken over as it stands: the pair closure itself (the thing under test); steady statistics, alike at every point of a plane; no stirring in a flow. **Open:** which solution counts (laminar flow solves it too).

**Numerical, to be refined until the answer stops moving:** box lengths; which waves (a rectangle or ellipse in the plane, evenly spaced); motions per wave; age step; last age (Sig and D are zero beyond it: an assumed end, to be shown not to matter); transform length (odd, see C4); reference decay gam = 1. **Numerical, can't move a settled answer:** quadrature (exact for these polynomials); Anderson mixing over 6 turns; mean-flow mixing and an optional preconditioner nu_t; blocks of heights and ages.

**Exact savings built** (`saving=True`): even and odd motions across the layer solved apart; one of each mirror pair (k_x, +-k_z) solved; half the heights in the exchange. All need statistics even in y and z.

## 4. Checks
Lines written and pushed before the runs (section below). Logs beside this page.

| # | Result | Line |
|---|---|---|
| B1 | walls 1.5e-16, divergence 2.2e-15, Gram 1.3e-15 | holds |
| L1 | Stokes rates to 2e-13 at abs(k) = 1, 2.47, 10 | holds |
| L2 | c = 0.23752649 + 0.00373967i, miss 1.3e-9 (56 v-motions; 2e-7 with 40) | holds |
| L3 | G 7.8e-6, <uu> 1.2e-6 at step .05; each falls 8x per halving | holds |
| C1 | cyclic sum 9e-16; energy trio by trio 9e-16 | holds |
| C2 | transforms = mode tensors to 6e-16 (three nets) | holds |
| C3 | committed `pairs.py`: exchange and a turn to 4e-16; solved to 4e-10 | holds |
| C4 | **first run missed: 1.3e-9** (length 1024). Cause: an even transform has one end frequency without a partner, so real functions aren't kept exactly real. At 1023: 1.5e-15. Default now odd. The committed program has the same small asymmetry | missed, then holds |
| C5 | age step halved: energy +.12%, stress +.05%, bulk -.02%; last age doubled: 0.000% | holds |
| C6 | mean balance 1e-10 | holds |
| resume | stopped and resumed, bit-identical (`resume_check`) | holds |

C5's solve is made up: stirred, Re_tau 10, 14 waves, 7 motions, 23 turns. **It is not converged in motions:** going from 7 to 11 a wave moves energy by 10% and stress by 1.6% (not part of the line). Ran through `tools/b1d_row_guard.py`: clear.

## 5. Cost
One core of this machine. **Measured** (`cost_small`, `cost_big`): exchange per age; per wave per turn, 1.6 s for a parity block of 32 motions at 1024 ages. At 40 waves and 16 motions transforms take an eighth of the time of mode tensors (which did all waves, not only the solved ones).

| net (waves kept) | motions | heights | exchange, s per age |
|---|---|---|---|
| 40 | 32 | 29 | 0.14 |
| 144 | 32 | 29 | 0.51 |
| 220 | 64 | 53 | 4.2 |
| 364 | 64 | 53 | 8.3 |
| 544 | 64 | 53 | 12.4 |
| 544 | 96 | 77 | 25.8 |

**By counts,** not solved. Assumed, not known: box 2 pi x pi; shortest waves about 70 and 35 wall units; 800 ages (step .005, last age 4: the step is set by carrying, k_x U); 30 turns (the small solves took 18 to 23; an unstirred turbulent one has never been found by this loop).

| Re_tau | net | motions | hours a turn | **core hours a solve** | G and C in memory, full |
|---|---|---|---|---|---|
| 109 | 10 x 10, 220 | 64 | 1.0 | **31** | 23 GB |
| 150 | 13 x 13, 364 | 64 | 2.0 | **60** | 38 GB |
| 180 | 16 x 16, 544 | 64 | 3.0 | **90** | 57 GB |
| 180 | 16 x 16, 544 | 96 | 6.6 | **about 200** | 128 GB |

Line: 30. The machine has 15 GB, and Anderson keeps 12 more copies. **So it can't run these as built.**

**Exact or numerical savings not built** (counts, untested):
1. Exchange worked out at about 80 ages, spaced unevenly, and read between them: divides the exchange by about 10. At 180 (64 motions) about 16 core hours. Numerical: must be shown not to move the answer. The largest single saving.
2. Store only the parity blocks and the solved waves: memory to about a quarter. Exact. Mixing history on disk, or shorter.
3. A frame moving with the bulk (exact): perhaps a 2x longer age step.
4. Compiled kernel for the pointwise products and transforms: perhaps 2x.
5. Waves evenly spaced in logarithm: **not built**, and not simply a saving: the sum over pairs stops being a product in the plane and energy trio by trio is lost until refined.

## 6. Not done, not checked
- No solve of a real wall flow. **No unstirred turbulent solve:** with Q = 0 small C gives D of order C^2, so this loop falls to rest; it needs a continuation in Q (built) or Newton (not built). Which one, and whether a turbulent solution exists, isn't known.
- The wave net, box and motions needed at any Re_tau aren't known.
- Exchange with `saving` off uses all heights and isn't tied to any symmetry; a mean with W or uneven statistics needs `saving=False`.
- No second writer of the program; C2 and C3 are second routes by the same hand (C3's partner is another's program).

## Check lines, written before any check runs
All on made-up nets or exact linear problems. No flow data.

| # | Check | Line |
|---|---|---|
| B1 | basis: u on both walls; divergence; energy Gram = 1 | < 1e-10 each |
| L1 | no mean flow: decay rates against the analytic Stokes rates, lowest 8 | relative 1e-9 |
| L2 | plane parabola, Re 10000, k_x = 1: least stable c = 0.23752649 + 0.00373967i (Orszag 1971, the linear equation's own answer) | 1e-7 |
| L3 | solver with coupling off and made-up stirring: G(a) against exp(La); <u u> against the Lyapunov equation | 1e-3 at the working age step, and falls when the step is halved |
| C1 | coupling: cyclic sum over the three legs; energy handed over, trio by trio, for made-up G, C | 1e-12 of the largest leg |
| C2 | exchange by transforms (heights x waves) against the straightforward sum over mode tensors | 1e-10 relative |
| C3 | on a tiny wall net with 3 modes a wave: the committed `many-waves/run/pairs.py.txt` (+ `pk.c.txt`) on the same couplings: exchange and one turn; then both solved | 1e-10; solved 1e-5 |
| C4 | exact savings (parity across the layer, mirror waves) on against off | 1e-10 |
| C5 | small stirred solve: age step halved; last age doubled | stress and energies move < 2% |
| C6 | same solve: mean momentum balance | 1e-8 |

## Lab book entry (for the coordinator to enter)
- **Question.** Can the plain pair closure be solved between two no-slip walls, at what cost, with the coupling replaceable?
- **Reasoning.** A Galerkin basis without divergence and without slip makes pressure vanish and keeps trio-by-trio energy at any truncation. With G and C written at pairs of heights, the sum over partners p+q=k is a product in the plane: the same numbers as the mode tensors, by transforms.
- **Outcome. HINT.** Built and checked against exact linear answers and the committed `many-waves` program. Cost by counts: 31, 60, 90 core hours at Re_tau 109, 150, 180 and 23 to 57 GB, over the line and the machine. No solve of a flow.
- **What broke.** The mirror saving missed its line by the unpaired end frequency of an even transform; a first version took the wrong reference spectrum off the stirring (found by C3, fixed before any number was used).
- **What it taught.** The age axis, not the sum over trios, is what to cut next. Unstirred solutions need a method of their own: the turn loop can't find them.

# Second round (asked by Ada, 28 December)

## Lines for step 1 (savings), written before the runs (results after the lines)
| # | Check | Line |
|---|---|---|
| S1 | compact exchange (quarter of the waves, half the plane, parity blocks, compiled products) against `Fast`, same mirror-even G, C | 1e-11 relative |
| S2 | compact solver with every age as a node against `solve.Pairs(saving=True)` | 1e-8 after three turns |
| S3 | uneven ages: two made-up stirred solves (Re_tau 10 and 60, mean free) with fewer node ages against all ages: energy, stress, bulk speed, U | 1e-3 relative at the node count used for the cost; fewer and more shown |
| S4 | stopped and resumed | bit-identical |
| S5 | cost: measured per exchange and per wave at the 16 x 16 net | Re_tau 180 under 30 core hours (30 turns assumed) and 12 GB peak |

## Lines for step 2 (does it sustain itself?), written before the runs
Question: does the plain pair closure, unstirred, hold swirls between walls, and from which speed? Re_tau below 100 only, through the row guard. No flow data is looked at.
- **Method.** Hold the total swirl energy E and let the solve find the strength q of a fixed made-up stirring shape that holds it. A sustained state is q(E) = 0 with E > 0. Folds are passed because E is what is set.
- **Found** only if: q crosses or reaches 0 at E > 0 (|q| below 1e-3 of its value for the same E without exchange), AND a solve started there with q = 0 keeps E within 1% over 30 further turns, AND it survives one refinement (more waves, more motions, halved age step) with E within 20%. Without the refinement it is "seen on one net".
- **Not found** if q stays positive over the E tried: said with the range of E, Re_tau and the nets. A stalled or unsettled solve is "not found", never "none".
- A settled state with negative averages (an eigenvalue of some C_k(0) below -1e-6 of the largest) is not a state.

## Step 1: what was built
`compact.py.txt`, `kernel.c.txt`; the first round's programs are unchanged and are the reference. For statistics even in y and z:
- **Ages.** G, C, Sig, D are held at node ages (every index near 0, spaced like sinh further out). For the transforms Sig and D are read onto the even age grid wave by wave, with the carrying phase e^{-i k_x c a} (c: mean of U) taken out first. With every age a node it is the first solver.
- **Storage.** Parity blocks only, and only waves k_x >= 0, k_z >= 0.
- **Exchange.** Mirror symmetry in z turns the plane transforms into real cosine and sine sums on half of it; transforms are matrix products, the pointwise products compiled.
- **Mixing** history on disk in single precision (moves the path, not the fixed point). Change and mixing now weigh G, C and U each by its own size.

| # | Result | Line |
|---|---|---|
| S1 | against `Fast`: 1.3e-15 or less | holds |
| S2 | against `solve.Pairs`: 3e-16 | holds |
| S3 | Re_tau 10: 40 to 120 nodes of 801 within 6e-7. Re_tau 60, energy held at .01: 80 nodes of 4001 within 9e-4 (60 nodes: 1.4e-3); differences don't fall steadily, as at the solve's own tolerance | **holds at 80, on weak exchange only** (below) |
| S4 | resume bit-identical | holds |
| S5 | see the table | holds **on the counts' assumptions, two of which step 2 puts in doubt** |

**S3 at 60, first tries failed** (`s3_Re60_first_try`, `_short_ages`, `s3_Re60`): from linear motion with a given stirring the loop ran away with every age kept too. Cause: the start (and, in the first, ages too short). With strong exchange at Re_tau 60 S3 is **not tested**, because nothing settles there.

**Cost at Re_tau 180** (16 x 16, 288 waves, 64 motions, 80 nodes; one core; `cost2_ages.log`):

| last age (step .005) | hours a turn | core hours, 30 turns |
|---|---|---|
| 4 | .12 | 3.7 |
| 20 | .61 | 18 |
| 40 | 1.0 | 31 |

Peak memory 8.1 GB in the mixing step (`memory.log`, turn stood in for), 5 to 6 GB in a turn. At 109 and 150 (`cost2.log`, transform length 4095, so dearer per wave): 3.3 and 5.3 core hours at last age 4.
**Not to be leaned on:** (a) the last age needed at 180 isn't known; round numbers above; at Re_tau 60 near rest it was about 80. (b) **30 turns is no longer supported:** near the trouble below, Newton took hundreds of turns without arriving. (c) 80 nodes are shown only where the exchange is weak. (d) 96 motions not remeasured.

## Step 2: does it sustain itself?
Re_tau 60 only, net 8 rows (waves 0 to 2 by -2 to 2), 12 motions, stirring shape exp(-k^2/8). Every solve through the row guard. No comparison with any flow.

**Verdict of the steady search: not found** (found later by marching, last section). Not "none". Re_tau 30 and 90, other nets and boxes, and the refinement weren't tried.

| What | Seen |
|---|---|
| E = .01 held | settles; stirring needed is .90 of that without exchange (the exchange helps a little) |
| E = .012 held | no settling: turns, mixing with memory 40, q held instead, every age, 960 nodes, half age step (`stall_variants.log`) |
| Newton-Krylov, E = .012, .02, .05 | E .012, .02: no step lowers the residual. E .05: stopped after 334 turns, largest change still .4 (`newton.log`) |
| growth of a small departure per turn, about the E = .01 state (`lam.log`) | **.001, .059, 1.0** at .001, .1, 1 times the stirring; about 1.1 per turn, swinging, at 1.2 |

Where the growing departure lives: the streak wave (0, 2) and (1, 1), ages 2 to 30. It keeps the mirror symmetry. **Reading (HINT):** the steady pair equations come close to singular there: a fold, a second branch, or a state that stops being steady. Which, isn't known. A pseudo-arclength continuation would tell a fold; a march in real time (not built) would tell the last.
The energy reached, .01, is very small beside the mean: the stress is about 1e-4 of the push and U is laminar to 1e-4. **So nothing here is near a self-sustained state.**

## Lab book entry, second round
- **Question.** Can the wall solve be brought under 30 core hours and 12 GB, and does the plain pair closure hold swirls without stirring?
- **Reasoning.** Mirror symmetry makes the plane transforms real and quarter-sized; the sums are smooth enough in age to be taken at few ages; energy held with q free passes folds in q.
- **Outcome. HINT.** Savings reproduce the first program to rounding; by counts 3.7 to 31 core hours at Re_tau 180 by last age, 8 GB. Unstirred state not found: no settled stirred state above E = .01 at Re_tau 60.
- **What broke.** The turn-by-turn solution: its gain passes 1 at very small swirl energy. The assumption "30 turns a solve" goes with it.
- **What it taught.** The solver's method, not its cost per turn, is now the block. Long-lived streak waves decide both the age range and the gain.

## Lines for the march in real time (step 2, second route), written before the program
Same pair closure, same waves and exchange; both times kept; no steady state assumed; no stirring; the mean answers: dU/dt = 1 + nu U'' - d<uv>/dy. Start: Gaussian swirls of energy E0 (two-time past empty), mean given. The memory is cut at an age T_m: numerical, refined, not physical.

| # | Check | Line |
|---|---|---|
| M1 | exchange off: C(t,t), G(t,s) and U against exact linear answers | 1e-6 with a held mean; second order in dt with a free one |
| M2 | with a stirring and a held mean, the march settles to the steady solve (`compact.Wall`) on the same net | energies within 1% |
| M3 | averages possible: smallest eigenvalue of C_k(t,t) over the largest | above -1e-6 at every step |
| M4 | stopped and resumed | bit-identical |
| M5 | a verdict stands only if dt halved and T_m doubled give the same word, and energy at the end within 20% | |

**Words.** *Lives:* swirl energy at the end above 10% of its value at a quarter of the run, not falling over the last third, and U_bulk below laminar by more than 1%. *Dies:* energy below 1e-3 of E0 and falling. Anything else: *open*.
**Control:** a death says something about the closure only if the exact equations **on the same net** live from the same starts. So they are marched too (random starts, no closure, same waves and motions). If they die as well, the word is "net too small".

## The march: results
`march.py`, `march_run.py`; control `exact_march.py`; logs `march_checks`, `march_runs`, `exact_march`, `exact_march_starts`, `steady_from_march`. **HINT: one hand, unjudged.** One Reynolds number for the closure, one box (2 pi x pi), one small set of waves. No comparison with any flow.

| # | Result | Line |
|---|---|---|
| M1 | exchange off, held mean: 8e-16; free mean: second order (error ratios 4.0, 4.0) | holds; my line named 1e-6 for the held mean only |
| M2 | stirred: march settles on the steady solver's answer, +1.7% at step .1, +.5% at .05 | holds at .05 |
| M3 | smallest eigenvalue of C_k(t,t) stayed positive in every run (lowest 1.6e-5) | holds |
| M4 | resume bit-identical | holds |
| M5 | memory 8 against 16: the same to five digits to t = 23. Step .1, .05, .025 at t = 30: E 6.828, 6.736, 6.716 | same word; holds |

**Re_tau 60, no stirring, the mean answering** (laminar U_bulk 20):

| Starts | motions a wave | watched to | E at the end | U_bulk | word |
|---|---|---|---|---|---|
| four of mine (E 1, 6, 30 from a laminar mean; 6 from a flat one) | 12 | 60 | 6.709 (all four to 1e-4) | 10.71 | **lives** |
| A, B, C of `walls-by-copies` (as averages) | 16 | 60 | 6.426, 6.427, 6.424 | 11.22 | **lives** |
| exact equations, same waves: mine, two draws (12 and 16 motions, 17 waves too) | 12, 16 | 300 to 600 | 5.5 to 6.7 (mean over last third) | 11.0 to 11.4 | live |
| exact equations, starts A, B, C, one draw each | 16 | 300 | 5.8 to 6.3 (mean), never below 2.3 | 11.3 to 11.5 | live |

The closure settles to a steady state; the exact equations keep fluctuating. At Re_tau 40 the exact equations on the smallest net die from my starts, so 60 was used; **the closure wasn't marched at 40 or 90.**

**Against the other route's page** (`walls-by-copies/lines.md`; I read the lines only, no program): same box, same "5 x 5" waves, its starts and energies. Different: 8+8 motions there and here but no 12+12 here; **watched to 60, not 300**; no 7 x 7; Re_tau 60 only; my start B puts 1% of its energy outside the rolls (my number). The closure's start is the average of theirs, not one field.

**The state also solves the steady equations.** Put into the steady solver (no stirring), one turn moves G and C by under 1% and later turns by about .1%; with the mean held, E then drifts by .06% a turn (`steady_from_march`, eight turns). So the steady search stalled because it stayed beside laminar (energy .01) and never reached this state; whether plain turns hold it for good isn't shown.

**Not shown:** that 5 x 5 waves and 8 + 8 motions are enough (6+6 to 8+8 moves E by 4% and U_bulk by 5%); any larger box; any other Re_tau; anything about how good the closure is.
**Cost of a march** (one core): t = 60 took 20 min at 12 motions, 52 min at 16, with memory 8 (160 steps). Memory 4 was used once (step .025) and agreed at second order. **A march on the cost table's nets hasn't been counted.**

## Lab book entry, the march
- **Question.** Marched in time from possible starts, does the plain pair closure keep swirls between walls?
- **Reasoning.** Both times kept, no steady state assumed, so no guess about which solution counts. The exact equations on the same waves say whether the net could hold turbulence at all.
- **Outcome. HINT.** At Re_tau 60, 5 x 5 waves: it does, from every start, and all starts reach one state. A shorter memory than 8 wasn't needed to be ruled out: 8 and 16 agree.
- **What broke.** The reading of the steady search ("nothing near a self-sustained state"): it was true of where it looked. The mean flow's basis first had more polynomials than quadrature points (singular); found by M1.
- **What it taught.** Find the state by marching, then use the steady solver from it. A steady solve started beside rest says nothing about turbulence.
