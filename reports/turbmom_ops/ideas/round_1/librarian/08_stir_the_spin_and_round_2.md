LIBRARIAN REPORT  commit=d99bcdb143071578c15c5c4539f7f68704c176dd  (branch claude/idea-round-1; Bea; sections A, B, C)

Paths are under /home/user/transition-research/reports/turbmom_ops/ unless they start with `turbmom_results/` (under reports/), `data/` or `validation/`. "Not found" refers to the searches listed at the end.

**Correction to my Anouk report, question 6.** The Kuroda, Kasagi & Hirata Couette-Poiseuille cases are a **DNS**, not an experiment (`data/couette_poiseuille_kkh/README_source.txt`). So "experimental uncertainty" does not apply. The sign I gave stands: the zero of total stress lies nearer the moving, low-stress wall than the velocity maximum in two cases, and the two coincide in the third. The README calls the middle case the least converged.

# A. Freya, "stir the spin"

## A1. Finite-window (integral) stress, window proportional to wall distance
**Your form (ball-averaged nu_t and strain, then spread by the same ball) was not found before your card.**

| Relative | Solved or only evaluated | Grid and outer layer |
|---|---|---|
| **S3, S4** (`lines/nonlocal/STATE.md`): window y-s to y+s, velocity = spread of U | **evaluated only**, a priori on profiles | S3 channel eddy viscosity 2 to 4.5 times DNS at y/h 0.4 to 0.8; S4: no flow scale collapsed the implied span |
| **R57** (`turbmom_results/R57.md`): nu_t from the spread of U over s = l/kappa, window cut at walls | **solved**, wall and free flows | see below |
| **I13** (`lines/wildcard/STATE.md`): length from total variation of U | evaluated only | the length overshot the outer length of channel and pipe |
| **All-round room F3** (`ideas/round_1/cards/all_round_room*.md`): ball, centre-point velocity differences | evaluated only (F1, F2, F2s of that card were solved in the pipe) | boundary layer below |

- **R57 numerics.** RMS was chosen over max minus min partly because the iteration converges with it. Grid and step checks were declared. One jet case did not converge. Results on the rows exist; the coordinator must decide.
- **R57 is not your operator.** It keeps a point stress and takes only the velocity scale from the window. Its length is capped by version 1's outer length, so the window cannot grow without limit.
- **One-wall outer layer, ball closed by geometry** (all-round room, flat plate Re_tau 1271, a priori, model length / measured at y/delta 0.1, 0.3, 0.5, 0.7, 0.9):
  - wall only: rising from 1.04 to 4.27;
  - with an edge at delta99 closing the view: 0.93, 1.14, 1.23, 1.04, 0.43.
- **Recovering S from a window-smoothed stress.** I found no record beyond your own card.

## A2. Second-derivative (von Karman) term or Rhines length

| Form | Tested how | Sign of effect |
|---|---|---|
| von Karman length kappa abs(U'/U'') (`turbmom_results/R05.md`) | a priori, five flows: did not collapse them | the length goes to zero where U' = 0 |
| **I7**, length from the mean-vorticity gradient (`ideas/backlog.md`; family with n = 0 Rhines to n = 3/2 von Karman, `ideas/scout_2026-12-11.md` I6) | wall and free flows: no exponent met both parts of its declared rule. Numbers are on branch `line/vortgrad`, which I did not open | a larger gradient gives a **shorter** length |
| Field von Karman length for a free layer (`lines/wildcard/STATE.md`, row E) | on paper: infinite at the stress peak | not used |
| **Prandtl's extended length**, tau = l^2 S sqrt(S^2 + (g l S')^2) (`b1d/v2_supply_law.md` section 11) | **not tested**; exact arguments only (`judge/v2_supply_law_audit.md` bars saying it failed) | the gradient **raises** mixing |
| SAS / KSKL (published, `prior_art.md`) | literature | the term raises omega, which lowers mixing |

- Your F1 has the structure of Prandtl's extended length, with a different length and damping.
- On paper, that form keeps zero viscosity at zero stress when its length vanishes there. It also moves the square-root slope at a stress-free wall the steeper way.

## A3. Zero stress apart from maximum speed: only what I did not list for Anouk
- **All-round room F3b** (ball direction): separates, with your **opposite** sign (zero stress on the higher-stress side of the maximum). It has a size on a test profile, compared with no data.
- **Other round-1 cards**, signs only:
  - `middleman` F2c, `lock_or_tumble_v2` and `shape_answers_back`: zero stress toward the weaker or less turbulent side.
  - `lifetime_of_the_stirring` and `birthmark`: the two stay together.
- **Sizes.** The only comparison of a rule's two planes with data that I found is R89 (rules put them together). It has scored positions; the coordinator must decide.
- **D91.5** (one rough wall) carries a frozen size range, not tested.
- **On file:** the Couette-Poiseuille DNS above holds both positions for its three cases, so a size can be formed. These are scored flows.

## A4. Damping by sqrt((nu + nu_t) abs(omega))
**Yes, the same quantity has been used.**
- **Version 1 and R16** damp with 1 - exp(-y+ sqrt(tau)/A), tau the total stress. In a solved parallel flow (nu + nu_t) abs(omega) = abs(tau), so the damping argument needs no u_tau and is identical there. Version 1's length factor tau^p still needs the wall stress. In 2-D and 3-D the two need not agree.
- **All-round room F1 and F3** use u = sqrt((nu + nu_t) abs(S)) explicitly, with A = 25.9 and 28.0 fitted a priori on the channel. F1 was solved in the pipe.
- **Published:** local total stress in van Driest damping, Visbal & Knight 1984 (`prior_art.md`).
- **One consequence:** nu_t goes to zero where the local total stress does.

# B. Leila: the damping length A/(1 + B dtau/dy)
Source: `turbmom_results/R37.md`, `validation/turbmom_lowre_damping.py` and `.log`, `src/turbmom/principle.py`.

**Form.** A_eff = A/(1 + B p+) for p+ < 0 (otherwise A).

**Units.** Wall units throughout:
- y+ = y u_tau/nu;
- tau = total stress over wall stress;
- p+ = dtau/dy+ at the wall: -1/Re_tau in channel, open channel and pipe; 0 in Couette and on the plate.

**The rest of the length also reads tau:** l+ = kappa y+ (1 - exp(-y+ sqrt(tau)/A_eff)) x min(tau^p (r/R)^q, edge), with kappa 0.401, p 0.639, q 0.352.

**There are three values of B:**

| B | A | How obtained |
|---|---|---|
| **23.9** | A_inf 26.25 | a-priori fit of measured lengths; not the rule that was solved |
| **4.86** (V1) | 25.2 | one constant set on channel Re_tau 186.3 friction |
| **30.2** (V0) | 25.2 | Kays & Crawford's 7.1 x 4.25, nothing fitted |

**Data for 23.9.**
- DNS mixing length sqrt(-uv)/(dU/dy) over **y+ 5 to 30**.
- One A per profile (least squares in ln l, kappa, p, q and the tau dependence frozen), then a line fit of 1/A against p+. RMS residual in A is 0.35.
- 23 profiles: Hoyas-Jimenez channels (186 to 4179); Pirozzoli pipe (496 to 12055), open channel and plane Couette.

**For your E2** (my arithmetic, slope -2/140, length only, no solve): A_eff/A is 1.07 (B = 4.86), 1.52 (B = 23.9), 1.76 (B = 30.2). In a channel the pole is at Re_tau = B. Results on rows exist for V0 and V1; the coordinator must decide.

# C. Round 2 second versions

## C1 (Astrid). Sustained turbulence below h+ 70 to 80
- **A plain channel, pipe or plate below the bound: none held.** The lowest used are channel Re_tau 100 to 109 and plane Couette 93, all above it, and not committed.
- **Named, not held:**
  - Tsukahara et al. low-Re channel DNS, which starts below the bound (the site was not reachable).
  - Kunii et al. 2019, sliding Couette flow between cylinders (annular; plots only; the low friction Reynolds number is an estimate from memory, `ideas/v2_p2_frame.md`).
- **Held, one side of an unequal-wall flow:** the Kuroda-Kasagi-Hirata Couette-Poiseuille DNS. The moving wall's own friction Reynolds number is near or below your bound in all three cases. That layer is fed from the other wall, so it is not a layer on its own.
- **Held, checked:** in the Brethouwer rotating channel table, every stabilised wall's friction Reynolds number (on the half gap) is above the bound.
- **Plate under acceleration:** Spalart's sink flows come close to relaminarisation (turbulent at K = 2.75e-6, R_theta 393). A height in wall units is not recorded in the README.

## C2 (Kwame). Window-sorted or conditional near-wall data at two Re
**Not found.** Nearest raw material, linked but not downloaded (`data/pipe_dns/README_source.txt`): single snapshots of streamwise velocity only, on one shell at y+ about 8 to 9, for pipe Re_tau 500 to 12000. Nothing near 180.

## C3 (Kwame). Age or reach equation, diffusion from the wall with a sink
| Form | Status |
|---|---|
| Ideal-age tracer as the source of the scale (`ideas/scout_2026-12-12d.md`) | paper: pure age with eddy diffusion does not give tau proportional to y in the log layer |
| `rest_places` F5, D phi/Dt = div(nu grad phi) - nu* phi/t | same round; in a steady duct it equals that card's algebraic law |
| Elliptic blending (diffusion with a sink, from a wall value) | solved on low-Re channel and pipe (`ideas/v2_p2_frame.md`), as part of a stress model |
| Screened Poisson velocity scale (`ideas/inventor_low_re_density_2026-12-23.md`) | paper only |
| R35 stress-like intensity with diffusion and a sink | solved; unchanged by construction on channel and pipe |

## C4 (Kwame). Lifetimes of quiet wall patches in wall units
**Not found.** The nearest number is a near-wall renewal period of "about 100" wall units in `ideas/scout_2026-12-16_wall_offset.md`, with no source given there. It is not a quiet-patch lifetime.

## C5 (Mateo). Pipe against channel near 181 traced to one budget term
**Not found.**
- D37 E5 looked at Re_tau about 1000: the difference in dissipation length splits mostly into shear, and the two pipe DNS differ too much to rule out P/epsilon.
- `ideas/v2_wall_layer_shape.md` section 8 is a paper argument about transport, not a budget.
- **On file at about 181:**
  - channel component budgets (Hoyas-Jimenez 186);
  - the rapid, slow and wall-echo split of pressure-strain for a **channel only** (Gerolymos 179);
  - for the pipe (El Khoury 180), only the reduced dissipation. The README cites the original RR, TT, ZZ budget tables; I did not check their columns.
- No wall-echo split for a pipe is on file.

## C6 (Viktor). Snapshots or two-point correlations of u at y+ 10 and 40 below Re_tau 200
**Not found.**
- Spectra on file are plane channel at Re_tau 550 and up, at y+ about 100 and higher.
- The pipe release links snapshots at Re_tau 495 and up, and a movie (not a data file) near 180.

# Searches and limits
**Terms:**
- window, ball, radius proportional to, filtered strain, grid convergence
- von Karman length, Rhines, mean-vorticity gradient, second derivative, Prandtl extended
- (nu + nu_t) with omega, total viscosity, friction velocity
- zero stress with velocity maximum
- conditional, quadrant, quiet patch, lifetime, burst, renewal
- age or reach equation, diffusion with sink, residence time
- minimal channel, transitional, relaminarisation, low Re_tau
- pipe with channel and budget, pressure-strain, wall echo
- snapshot, two-point correlation, spectra

**Not searched or not read:** the round-2 second-version cards other than `passengers_and_residents_v2.md`; most of `turbmom_derivations.md`; original papers; the web.

**Not opened:** score and run files, sealed or injection material, `b1d/*hst_*` pages (nothing from them is used here), `ideas/wall_layer*`, `direction_two_walls.md`.

**Exposures:** search output from R57 and one scout page showed model errors on benchmark flows. None is repeated here.
