**Yes: several simulations impose a steady, wall-distance-dependent streamwise force on a smooth pipe or channel.** I found no physical experiment with a true body force of this kind in the range searched, and only one LES. Conditions only below. Every paper states outcomes and I saw many of them; none is passed on. Abstracts give results too.

y+ values marked "about" are my conversion from the stated geometry.

**A. Pipe DNS, force aiding the flow**
He, He & Seddighi, J. Fluid Mech. 809 (2016) 31-71. [Open PDF](https://eprints.whiterose.ac.uk/id/eprint/109153/8/div-class-title-laminarisation-of-flow-at-low-reynolds-number-due-to-streamwise-body-force-div.pdf). Read pp. 35-43.
- Re 5300 on diameter and bulk velocity; base Re_tau 180. Pipe length 20R.
- Force: linear ramp a(r-r0)/(1-r0), or a step of height a, for r at or beyond r0; zero inside.
- Coverage from the wall up to about y+ 15-90 (groups A, C), or fixed at about y+ 60 (groups B, D).
- Integrated strength F+ = F/(2 tau_w0 R) from 0.35 to 4.72. Flow rate held fixed; one case (B21) holds the pressure gradient.
- Tables 1-2: mesh, Re_tau, F+, derived flow parameters. Figs 2-7: force, mean velocity (outer and wall units), turbulent shear stress, kinetic energy, three rms velocities. Later pages not read.
- No data file seen.

**B. Pipe DNS, near-wall force mainly opposing the flow**
Jackson & He, Phys. Rev. Fluids 9, 034601 (2024). [Open PDF](https://eprints.whiterose.ac.uk/id/eprint/222460/1/PhysRevFluids.9.034601.pdf). Read pp. 2-8.
- Re_b = U_b R/nu = 2650; reference Re_tau 180.
- Linear (L1-L4) and step (S1, S2) profiles with edge at y/R = 0.09, 0.17 or 0.33 (about y+ 16, 30, 60), wall amplitude 0.01-0.04. P1-P3 use buoyancy-derived shapes. A few aiding cases too.
- Table I: all case parameters. Figs 1-7: force, velocity, shear stress, kinetic energy, eddy viscosity, rms velocities, stress budgets, vorticity, streak measures.

**C. Channel DNS, near-wall force with zero net integral**
Xu, Dong, Maxey & Karniadakis, J. Fluid Mech. 582 (2007) 79-101. [Open PDF](https://www.math.purdue.edu/~sdong/PDF/ForcedFlow_JFM07.pdf). Read pp. 81-86.
- Re_tau 135, 192, 380, 633. Constant flow rate.
- F = -rho I sin(2 pi y/lambda) for y up to lambda, zero above: against the flow in the inner half, with it in the outer half.
- lambda+ from 7 to 59.4; I+ from about 0.036 to 0.73.
- Table 1: setup. Table 2 and Figs 4-7: drag histories and drag-related quantities. Profile plots in later pages not checked.

**D. Channel DNS, smooth force over the whole height, and prescribed mean profiles**
Lozano-Duran & Bae, J. Fluid Mech. 868 (2019) 698-725. [arXiv](https://arxiv.org/abs/1901.04613). Read pp. 1-14.
- Re_tau about 550; box 2 pi h x 2h x pi h.
- f1 = (u_tau^2/h)[1 + eps(2y/h - y^2/h^2) - 2 eps/3], eps = 4 and -2.
- Two further cases prescribe U(y) (sum of two power-law shapes, exponents (41,11) and (3,3)).
- Table 1: cases and resolution. Figs 2-4: total stress, velocity, rms velocities, Reynolds shear stress, 2-D spectra at y/h = 0.1.
- No data file seen.

**E. Channel LES, total stress profile prescribed on purpose**
Kwon & Jimenez, J. Fluid Mech. 916, A35 (2021). [Open PDF](https://torroja.dmt.upm.es/pubs/2021/KwonJim_JFM21.pdf). Read pp. 1-9.
- Re_tau nominal 2000; static Smagorinsky; box 2 pi h x pi h.
- Force = minus the y-derivative of a prescribed stress: linear (or constant) inside a layer, tanh decay to zero below y/h = 0.025 (about y+ 50) and above y/h = 0.35 or 0.15.
- Tables 1-2: grid and profile parameters. Figs 1-4: stress profile, velocity, mixing length, flow fields. Later figures not read.

**F. Pipe DNS with a force that flattens the profile**
- Kuhnen et al., Nature Physics 14 (2018) 386-390. [Open copy](https://eprints.whiterose.ac.uk/123483/1/KSSBRWAH17.pdf). The force slows the core and speeds the near-wall flow at fixed flow rate; Re 3000 to 100000; pipe 5D in the DNS. Its force formula and tabulated quantities are in Methods, which I did not read. Its experiments use rotors and wall injection or moving walls, not a body force.
- Marensi, Willis & Kerswell, J. Fluid Mech. (2019). [arXiv](https://arxiv.org/abs/1806.05693). Force built from a flattened laminar target profile, studied for transition at Re 1750 and 2400. Read pp. 5-9.

**Found but not read, so conditions unconfirmed**
- Tuerke & Jimenez, J. Fluid Mech. 723 (2013) 587-603: channel DNS with prescribed mean velocity profiles, natural and artificial. [Repository copy listed](https://ri.conicet.gov.ar/handle/11336/77795); my fetch did not return the PDF. Probably the closest unread item.
- Pandey, Chu, Weigand, Laurien & Schumacher, Phys. Rev. Fluids 5, 104604 (2020): channel DNS with a wall-normal-varying streamwise force. [Publisher](https://link.aps.org/doi/10.1103/PhysRevFluids.5.104604); no open copy found.
- Borrell: a volume force restricted to the viscous layer as a roughness model (conference abstract, seen only in a search summary).
- A TSFP12 (2022) [pipe paper](http://www.tsfp-conference.org/proceedings/2022/151.pdf), apparently with opposing linear forces.
- Theses: [He Kui](https://etheses.whiterose.ac.uk/id/eprint/11845/) and [S. Jackson](https://etheses.whiterose.ac.uk/id/eprint/36456/), related to A and B.
- Indirect route: vertical mixed-convection DNS and experiments, where buoyancy is the force but is coupled to heat transfer. Not searched separately.

**Search terms:** wall-normal varying streamwise body force / modified total shear stress; laminarisation by streamwise body force; flattening base profile pipe; prescribed total stress profile, artificial forcing, wall scaling; modified momentum flux channel; prescribed velocity profiles; isolated logarithmic layer; near-wall steady forcing; non-uniform body force pipe or channel; LES momentum source layer; experiment with steady streamwise body force (grid, plasma actuator).

**Against your exclusions:** two files I opened contain some excluded material. Lozano-Duran & Bae pp. 9-14 covers a permeable slip-wall boundary condition, and Kuhnen pp. 3-4 describes wall-injection experiments. I report nothing from either part.

**Files:** the fetch tool saved copies of the PDFs it retrieved in this session's tool-results folder.
