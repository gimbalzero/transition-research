INVENTOR REPORT  blocker=stabilised-wall-friction  commit=d0b96cd (branch files read at 1616469)

All numbers below are screen-grade. No solver was run on a proposal. No repository file was changed. Nothing sealed or injection/suction was opened.

BOTTOM LINE
- I found no single ingredient that covers the stable rotating wall, the convex wall and the rotating pipe.
- My judgement, not a proof: no 1-D closure that carries only the Reynolds stresses and ε will cover all three with one added term.
  - The needed corrections have opposite signs at mild points. The stable rotating wall over-responds (share 1.66), the curved walls under-respond (0.56 and 0.45), and the pipe loses its stress.
  - The rapid pressure-strain is not a function of the Reynolds stresses (Kassinos-Reynolds).
- The missing information is computable rather than measured: structure dimensionality, meaning how elongated the eddies are along the rotation axis.
- The committed rotating-pipe data can name the failing term, which the S-RSM screen said could not be done.
  - True dissipation follows exactly from the stresses and the mean-square vorticity: eps = nu<|w'|^2> + 2 nu d_i d_j<u_i u_j>. At N = 0 it gives 0.0212 against production 0.0219 at y+ 100 (Re_tau 1140).
  - <u_r u_theta> follows from the azimuthal momentum balance: nu(V' - V/r).
  - Only <u_theta u_z> is missing.

SUMMARY
| | Candidate | Screen | Predicted | Result |
|---|---|---|---|---|
| D-PIPE | diagnostic: which term fails in the pipe | simulated budgets and model terms | pressure-strain and ε | rz-tz pressure-strain named; ε marginal |
| C1 | screened turning in 3-D mean flows (directionality) | S-DIM, linear theory | streamwise 0.4, spanwise 1.2 | passed: 0.54 and 1.17 |
| C2 | realisable non-linear rapid term | term on the same pipe balance | fails at N ≥ 2 | not run |
| C3 | transported dimensionality, all rotation and curvature | scalar form, from S-DIM | too weak | crude scalar form fails the stable wall (argument) |
| C4 | banded or intermittent state on the stable side | none decisive on committed data | - | not run |

DIAGNOSTIC D-PIPE (lines written before the numbers)
Data: rotating pipe, series Re_tau0 500, 1140 and 2000. None is a row Reynolds number. Medians over y/R 0.3-0.7, each divided by its N = 0 value. The plan file listed 1140 and 2000; 500 was added when the script was run.

| Re 1140 | N 0.25 | 0.5 | 1 | 2 | 4 |
|---|---|---|---|---|---|
| Ceff = -rz / (rr U' k/eps) | 0.86 | 0.71 | 0.51 | 0.26 | 0.21 |
| EB-RSM rz from its own rz-tz pair with simulated inputs / simulated rz | 0.62 | 0.36 | 0.15 | 0.05 | 0.02 |
| ε-equation coefficient Ce2 needed | 0.97 | 0.90 | 0.83 | 0.82 | 0.84 |

- **Rotation acts directly on the shear stress.** Ceff is 0.51 at N = 1 (the line for "direct" was below 0.6). The value is 0.51 at Re 2000 and 0.36 at Re 500.
- **The model's (u_z u_r, u_z u_theta) pressure-strain is named.** The line was outside 0.67-1.5 at N = 1, and the result is 0.15-0.17 at all three Re. Before normalising it is 0.29-0.33.
- **The ε equation is named only marginally.** 0.83 against a line of 0.85.
- **Turbulent transport is not what keeps the pipe alive.** P/eps is 1.03-1.13 at every N and Re.
- **The turning needed (post hoc).** Multiply all mean-rotation turning terms in that pair by χ and solve for the χ that reproduces the data. It is 0.47/0.53/0.66 at N = 0.25 (Re 500/1140/2000), 0.34-0.39 at N = 1, and 0.02-0.06 at N = 2 and 4.
  - No constant χ works.
  - χ = 0 (no turning) gives 3.3-4.9 times too much stress at N = 0.5.
- **Caveats.**
  - tz is taken from the model's algebraic equation, with no transport.
  - α is set to 1.
  - Even at N = 0 this local inversion gives rz 1.7-2.0 times the data. The normalisation assumes that error is multiplicative.

CANDIDATE 1: screened turning in three-dimensional mean flows
**Mechanism.** In the pipe, rotation turns the axial-momentum flux from radial (u_z u_r) towards azimuthal (u_z u_theta). For one Fourier mode, Coriolis plus pressure is exactly a rotation at 2(Ω·k̂)k̂. So eddies that do not vary along the rotation axis are not turned at all (Taylor-Proudman). Sheared turbulence is elongated along the stream, which in the pipe is the rotation axis. The model turns the flux at about 1.8Ω whatever the eddy shape.

**Field form.**
- Split the absolute mean rotation into the part along the null direction of the mean strain S, and the rest.
- The rest is zero in every 2-D mean flow. It is non-zero only where the mean velocity is three-dimensional.
- For the rest only, leave exact production alone and add to the pressure-strain -(1-χ) times the turning terms, with χ = 3 ω̂·D·ω̂/q² and D_ij = <k_i k_j/k² u_n u_n>.
- D needs its own transport equation or an algebraic estimate. It is computed, not measured.
- In 3-D (ducts, swept flows) the same invariant applies, with no flow label.

**What it does elsewhere.**
- Channel, pipe, Couette, Couette-Poiseuille, jets, wakes, curved channel and rotating channel are identically unchanged.
- So the destabilised side of those flows is unchanged, and it does nothing for their stable walls.
- It covers only the 5 pipe rows. This does not meet your "one ingredient" request.

**Constants.** None can be fitted, because no rotating flow is on the SPEC section 9 calibration list. A D equation or an algebraic D is not derived yet. χ = 3D/q² is a normalised proxy; the exact result involves a fourth-rank moment.

**Constraints.**
- R1 and R2 hold as an invariant construction. That construction has not been written out or checked.
- R4: it is not a flow label. Be aware that it is active on only one benchmark family, so a judge may call it a disguised switch.
- R7 and R5 are untouched.
- It is not a mixing-length factor, so it does not repeat that ledger negative.

**Screen S-DIM (run).** Linear sheared turbulence with no rotation, lifetime 0.38 k/eps, chosen beforehand.
- Lines: streamwise χ in 0.35-0.8 (data 0.47-0.66) and spanwise χ in 0.8-1.25.
- Result: 0.54 and 1.17, so it passed.
- At lifetime k/eps the streamwise value is 0.20.

**Next kill test.** Get <u_theta u_z>, or the rz budget, from any rotating-pipe simulation at N = 1-2.
- Kill line: simulated |tz/rz| ≥ 0.7 of the model-algebraic value (-2.9 at N = 1, Re 1140). Then the model's turning is right, the fault lies elsewhere, and C1 is dead.
- Support: below 0.5 of it.
- Predicted: below 0.5.

**Weakest points.**
- χ rests on a tz that has not been seen.
- At N ≥ 2 the data need χ of about 0.05. Unrotated shear gives 0.2-0.54, so rotation would have to make the eddies columnar, which is untested.

CANDIDATE 2: a realisable non-linear rapid term in place of the linear (SSG) one
**Mechanism.** The model's rapid pressure-strain is linear in the anisotropy b. Realisability in the two-component limit requires terms of higher order in b, which changes how the frame rotation enters (Fu-Launder-Tselepidakis, Craft-Launder TCL).

**Field form.** A tensor term, local in b, k, S and W, so it carries to 2-D and 3-D directly. **Constants.** Published values, "chosen"; I did not verify their source or formulas.

**What it does elsewhere.** It changes every flow, including the channel and Couette, so the channel calibration of the model (CL, A1) would have to be redone. The effect on the destabilised side is unknown.

**Screen.** Evaluate the published term, checked against its source first, in run.py.
- Line: normalised rz in 0.8-1.25 at N = 0.5 and 1, and in 0.67-1.5 at N = 2 and 4, for all three Re.
- Predicted: fails at N ≥ 2. rr/k changes only from 0.43 to 0.36 while the needed turning falls tenfold, so a function of b alone is unlikely to follow it.

**Weakest point.** That same argument.

CANDIDATE 3: transported structure dimensionality for all rotation and curvature
**Mechanism.** As in C1, applied to all mean and frame rotation. Kassinos-Reynolds structure-based closure carries D (and circulicity) beside the stresses.

**Field form.** One or two more tensor transport equations, with no flow label. **Constants.** Several published ones, "chosen". I have not checked which flows they were fitted on, and rotating flows may be among them.

**What it does elsewhere.** It changes every flow, including Couette and the channel.

**Screen (argument from S-DIM, not a run of the full model).**
- The crude scalar form gives a spanwise factor of 1.17.
- That raises the curved and destabilised response, but far less than the roughly 2 needed.
- It makes the stable rotating wall worse, since that already over-responds.
- The full tensor form is not screened.
- Kill line: in homogeneous spanwise-rotating shear, the equilibrium edge must move below Ω/S = -0.076 and the mild curved share must rise. If not, it is dead.

**Weakest point.** It is a large new model, and no allowed calibration flow constrains its rotation behaviour.

CANDIDATE 4: the stable side as a two-state (banded) flow
**Mechanism.** Brethouwer reports oblique turbulent-laminar bands on the stable side at Ro = 0.45, and strong intermittency. The 1-D mean is then a space-time average of two states. A uniform steady closure describes a state that does not exist there, which may also be why the model has a fold near Ro 0.15.

**Field form.** A transported active fraction γ with a local onset threshold. **Constants.** At least one threshold, which I cannot derive or fit from the allowed calibration flows, so it is at risk under R4.

**What it does elsewhere.** γ = 1 wherever turbulence is well above onset. Plane Couette and the channel are unchanged only if the threshold is built that way.

**Screen.** I have no decisive one on committed data: the repository holds only bulk rotating-channel values.
- Rough reading of Table I: the Re_b 30000 rows at Ro 2.4 and 2.7 lie within 2% of the laminar Re_tau = sqrt(3 Re_b) = 300. At Ro 2.1 they are 6% above it.
- So laminarising is nearly right only at the highest rotation.

**Weakest point.** It is a description of the regime more than a closure. This is the stated extra input that I cannot supply.

EXAMINED AND SET ASIDE
| Idea | Why |
|---|---|
| Linear rapid distortion alone explains the pipe (S-RDT, line written first) | **Killed.** Linear theory with streamwise rotation amplifies: ratio 0.97-1.7 against data 0.86-0.21 at lifetime 0.38 k/eps. The suppression is not linear. |
| One constant change to the Coriolis turning for all flows | Pipe needs a factor below 1, curved walls above 1. A stable-wall fix would roughly halve the unstable and curved responses (argument, not computed). |
| Transport from the other wall | Not needed in the pipe (P/eps). For the channel, Brethouwer reports small pressure diffusion on the stable side; not checked by me, and not tested at low Ro. |
| Length or time scale | ε coefficient marginal; k^1.5/(eps R) falls only from 0.70 to 0.45-0.55. |
| Dissipation anisotropy | Not testable from these data. |

FOR PLANE COUETTE, THE CONCAVE WALL AND THE CONVEX WALL
None of the four candidates addresses the Couette core or the concave-wall rolls. C1 leaves them bit-identical. The curved convex wall at mild curvature remains unexplained: S-PHI says the local closure balances there, while the full solution under-responds.

RANKING (chance of surviving × rows moved)
1. **C1**: moves 5 rows at most. It is the only one with a passed screen and a named failing term. Meeting row limits is unlikely without a derived D.
2. **C2**: cheap to test and could touch the 27 F3 rows. I expect it to die.
3. **C3**: could touch all F3 rows, with a low chance and high cost.
4. **C4**: the stable-wall rows, with a very low chance.

SCREEN TO RUN FIRST
The <u_theta u_z> / rz-budget test under C1. The candidate source is Orlandi & Ebstein (2000), Int. J. Heat Fluid Flow 21, 499: rotating-pipe budgets at low Re. I have not read it, so I do not know whether it has the needed curves.
- The Sapienza pipe site lists no u_theta u_z. Asking its authors would be an outside contact and is the owner's decision.
- In parallel, stable-side budgets or profiles for the rotating channel are the only way I see to name the stable-wall term (Grundestam et al. 2008; Brethouwer 2017, Figs. 6 and 12-13).

REGISTER AND DISCLOSURES
- **Count for M, about 26.** D-PIPE 12 (four quantities at three pipe series), post-hoc tz and χ tests 9, S-RDT 2, S-DIM 2, laminar-value arithmetic 1. The coordinator may count flows differently.
- **Row data seen.** I printed the whole rotating-channel Table I, which includes row values, and used it for the laminar comparison above.
- **Scratch files.** The scratchpad is shared and already held many files. I wrote `run.py`, `post.py`, `rdt.py`, `dim.py` and `dpipe.py` at its top level without checking for name clashes; the listing suggests older files of the same names (at least `run.py` or `post.py`) may have been overwritten.
- **My scripts, plans and outputs.** They are in `/tmp/claude-0/s/755704392552/scratchpad/inventor_stabilised/`: `lines_dpipe.md`, `lines_rdt.md`, `lines_dim.md`, `dpipe.py`, `run.py`, `post.py`, `rdt.py`, `dim.py`, `run.out`, `post.out`. Run them from that directory with `OMP_NUM_THREADS=1 python3 <script>`. The S-RDT and S-DIM outputs were not saved to files.

PAPERS
- Brethouwer 2017, J. Fluid Mech. 828, 424: https://arxiv.org/abs/1612.00254 (read in part through ar5iv).
- Xiao, Ceci, Orlandi & Pirozzoli 2024, J. Fluid Mech. 996, A24 (the data): https://newton.dma.uniroma1.it/rotating_pipe/
- Manceau 2015 (model): https://inria.hal.science/hal-01092931v1 (as recorded in the repository).
- Kassinos & Reynolds, structure-based modelling (1995 report and later); Fu, Launder & Tselepidakis 1987; Craft & Launder 1996. Cited from memory, not read.
- Orlandi & Ebstein 2000 (above): found only as a reference in search results, not read.
- Search results seen but not used for any claim: https://par.nsf.gov/servlets/purl/10317510 (Ashton et al. 2019).
