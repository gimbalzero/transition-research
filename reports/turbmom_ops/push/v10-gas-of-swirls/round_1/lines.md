# Lines (Runa, mode LINE), commit 3530c16. Committed before any computation.

## Rules for every card
- Between pass and fail, or two computations differing by more than the margin: NO DECISION. Two resolutions within 2%.
- Best verdict possible: not killed, not tested.
- Known-model check: k-epsilon and SST are wrong at first order and ignore frame rotation, yet work on many flows. Such misses kill only a form that claims history or rotation there.
- Wall slope (requirements L1, kappa 0.38-0.41, spread 0.03): pass inside; NO DECISION 0.35-0.38 and 0.41-0.44; fail outside.
- "Memory" below means recalled, not opened or checked.

## Card 1
**F1 pair ledger.** Excludes: correlation between swirls beyond reach of each other. Not closed for size, strength, number.
- Test ("correlation is made by two"): sheared point vortices, periodic in x, density gradient in y, random start. N-body pair flux against the sum of isolated two-body runs from the same start; mu=0.01 and 0.001, one meeting time, ensemble mean.
- Line: fail if they differ by more than a factor 2 (or in sign) at mu=0.001 and the gap does not shrink from 0.01. Pass within factor 2. NO DECISION if the N-body flux is under 3 standard errors.
- Known model: bare two-body kinetics of long-range forces (Landau) is right only up to a logarithm; a 30% line would kill it, hence factor 2.
- Hits: form (two-body truncation). The 2-D system cannot touch the 3-D core. The card's 3-D two-body test is not set: inputs undetermined, over budget.
- Cost: program, about a minute.

**F2 lane-swapping gas.**
- Test: cross-stream diffusivity of tagged equal vortices in uniform shear, N-body, against D = n S Y_s^4/4 with the card's z(mu), at mu=0.01 and 0.1. Second calculation of z: integrate the two-vortex equations from distance L.
- Line: fail if D differs by more than factor 3 at mu=0.01 (the unforced "next partner" factor enters as a power) or if the mu-trend has the wrong sign. Within factor 3 passes.
- Known model: published diffusion estimates for sheared point vortices (memory) carry logarithms; factor 3 spares them.
- Hits: form. Core untouched. Cost: under a minute to a few.

**F3 locked pair.** Outcome partly known: the card says it vanishes in plain shear; 1.2785 is Rayleigh's cutoff (memory).
- Test: exact rapid distortion of isotropic disturbances in uniform shear gives d(-<uv>)/dt = 0.4 S <u'^2> > 0; the form gives 0. Second test: two vorticity steps at kd=2, initial-value solve; time-mean flux of unlocked phases.
- Line: first: fail as a general momentum rule if the exact value is non-zero beyond numerics and the form's is zero. Second: fail if the time-mean unlocked flux exceeds 10% of its peak.
- Known model: the first line would not kill k-epsilon or SST (non-zero there).
- Hits: form (needs a mean vorticity gradient). Cost: by hand; second under a minute.

## Card 2
**F1 local law.** (Recognised from memory: restricted Euler; its blow-up and the Gaussian pressure Hessian are published, so I expect I know both outcomes.)
- Test A, the claim itself: in a solenoidal Gaussian isotropic field (independent swirls every way), fit <H_dev | A> = a (S^2)_dev + b (W^2)_dev. Two ways: synthetic-field sampling; Wick integrals in Fourier space.
- Line (form): claim is zero. Fail if |a| or |b| > 0.1 (local terms have weight 1). Pass below 0.05.
- Line (core): the core is hit if both exceed 0.25 by both ways: a crowd of independent swirls then steers, systematically, in a fixed sense. Below that, core untouched.
- Known model: Hessian-closure models keep this term and pass.
- Test B: energies finite. Integrate 10^4 Gaussian starts. Fail if more than 1% exceed 10^3 |A0| before t = 100/|A0|. Hits form only (viscosity and the far part both dropped).
- Not used to kill (it would kill good statistical local models too): in a rotating elliptical vortex, is strain carried unchanged, as the card's 2-D sentence says? Report only.
- Cost: under a minute.

**F2 ball momentum.**
- Test: (i) laminar: Poiseuille and rigid rotation, all <u_i u_j> from the formula. (ii) sign and size at first order: Gaussian isotropic swirls on a shear, rate of -<A_1k A_2k>/<A_1k A_1k> part from disturbances, under F1.
- Line: (i) fail if any turbulent stress is non-zero in an exact laminar flow and the card gives no rule removing the mean part (R5). (ii) exact 0.4 S: fail on wrong sign or outside 0.2-0.8.
- Known model: the Clark subfilter model shares (i), but its length vanishes on grid refinement; here r is the wall distance. (ii) applies because the form claims history.
- Hits: form (ball reading, mean left inside). Cost: by hand plus seconds.

**F3 crowd.**
- Test: homogeneous field: <tr A^2> = 0 and <A> = mean gradient exactly, at all times. Evolve Gaussian starts to t = 1/|A0|, no shear and with shear.
- Line: fail if |<Q>|/<|Q|> > 0.1, or <A_12> differs by more than 10% from dU/dy given by the card's own mean equation with F2's current. Pass below 0.02.
- Known model: published stochastic gradient models drift slightly, hence 0.1.
- Hits: form. Cost: under a minute.

## Card 3
**F1 mean-pressure crowd.** Card concedes failure with drive and viscosity.
- Test: verify: strands with u changing only by G admit no steady state for G != 0. Excluded state: any sustained drive-fed <u'v'>.
- Line: by hand, confirmed by particle integration; if confirmed, FORM DEAD (known from the card). The nu=0 skeleton with free a(y): "what does it exclude?" every non-arcsine cross fan.
- Hits: form (pressure taken as mean), as the card says. Cost: by hand.

**F2 age and last wall, q=0.** The 2/5 miss is stated by the card; it does not count (a Reynolds analogy that works near walls fails it too).
- Test: exact Navier-Stokes motion with fluctuating pressure: neutral Tollmien-Schlichting wave of plane Poiseuille (Re about 5772), second order in amplitude. Compute the mean change dU and the age change dT; q = dU - G dT. Two ways: from mean momentum and T equation; from <v'q'> = nu dq/dy via the wave fields.
- Line: fail if max|q|/max|dU| > 0.3; pass below 0.1.
- Known model: the Reynolds analogy is good to 10-20%; 0.3 spares it. Count the eigen-solves.
- Hits: form (q=0). The exact path identity and core stand. Cost: under a minute.

**F3 edge fan.** Excludes: a lasting Gaussian fan. (Fixes no size or unique shape, by the card.)
- Test: viscous fluid under a weak random body force (linear, exact): steady, Gaussian, lasting.
- Line: fail if this is an exact lasting state whose projected fan is strictly inside the stable set (a single-humped fan has no interior minimum to sit at the edge). I expect I know the outcome. Escape only if the card restricts the claim to unforced nu=0 states and derives it there.
- Hits: form. Cost: by hand.

## Card 4
**F1 size equation.** An identity, not closed. "What does it exclude?" Name one solenoidal field it forbids; if none, PARKED as empty. Algebra check on one Fourier mode. By hand.

**F2 random stack.**
- Test: same spectrum, exact motion against random phases: decaying 3-D Navier-Stokes from Gaussian start (48^3 or 64^3, after one turnover), ball-filter turn rate dT/ds in the resolved range against a phase-randomised copy. At least 8 snapshots.
- Line: fail if they differ by more than 10% and 3 standard errors; pass within 5%. NO DECISION if the velocity-derivative skewness is above -0.3 (flow not developed).
- Second: recompute 5/sqrt(3) from the covariance quadrature; off by over 2% fails the stated number.
- No first-order line: that change may vanish by symmetry.
- Known model: random-phase surrogates are used for dispersion, not turn counts; none is wrongly hit.
- Hits: form (random phases). The core explicitly lives in the departure. Cost: a few minutes, above the one-minute budget.

**F3 count.** Stress double sum is an identity; no law for f: "what does it exclude?" nothing, so PARKED as empty. Its one claim, the Gaussian reading: on the F2 run with shear, compare f with arccos(c)/pi. Fail the reading if they differ by over 0.05 and 3 standard errors.

## Card 5
**F1 instant break-even.** kappa is on the card (0.6243), so the outcome is known if it reproduces.
- Test: recompute the supremum by a second discretisation (finite differences in ln y, no-slip pushed down, extrapolated). Line: L1 above. Known models give 0.41 and pass.
- Laminar: plane Couette laminar flow is stable to small disturbances at every Re (Romanov, memory). Fail if the form forbids it above its energy Reynolds number (check 20.7). Also known from the card. SST and S-A keep laminar as a solution.
- Rotating shear: threshold ignores rotation; report it, do not kill on it (SST does too).
- Hits: form (scalar nu_e, instant, energy norm). Core untouched unless the other drains fail for the same reason.
- Cost: under a minute.

**F2 no growth.** Claims largest growth rate = 0.
- Test: trial mean with L1's kappa and constant (any smooth inner blend, labelled), nu_e = tau/U', channel Re_tau 1000 and 5000, Orr-Sommerfeld with that nu_e, oblique modes; second method or resolution.
- Line: fail if all modes decay by more than the numerical spread (mean not on the limit, so it is not selected). Pass if |max rate| is zero within it. Known result (Reynolds-Tiederman, memory): stable. No known working model rests on neutrality. Log-layer-only result: converged or NO DECISION. Wall eigen-solves counted.
- Hits: form. Cost: under a minute.

**F3 self-made drain.**
- Test: recompute kappa_self independently (different basis, same shape), and check M dv/dt. Line: L1 above; outcome known (0.592) if it reproduces. Also require it to equal F1's value within 2%, since both claim the same layer; card says it does not.
- Hits: form (tracer mixing, Taylor). Three card-5 forms failing count against the core only if for one reason; F1 and F3 share a shape, so they are not independent.

## Card 6
(Recognised from memory as the quasilinear, second-cumulant system; published runs exist with differing success.)
Average over every unchanging direction, as the card says, not x only.

**Shared run.** Waleffe flow (sinusoidal forcing, free-slip walls, 3-D) in a minimal box at a Re where full simulation stays turbulent; same code with and without swirl-on-swirl. (A 2-D test would fail working models too.)

**F1 moving table.** Exact demands hold by construction (check fact 1 numerically by a second code).
- Line: fail if the time-mean profile differs from full by more than 30% of (laminar - full), at two resolutions, or the swirls die where full ones live. Pass within 15%. NO DECISION if full turbulence does not last or averaging spread exceeds 10%.
- Known model: tuned closures usually land inside 30% on simple shear; none published for this flow that I know.
- Hits: form and, as the claim is the card's core ("direct push does not decide the current"), an order-one miss here is evidence against the core, though numerical, not exact: report as such; a wall flow is untested.
- Cost: minutes, above budget.

**F2 resting state.**
- Test: in the shared flow, does the state settle to neutral modes, and does the carrying set stay the same at box length Lx, 2Lx, 4Lx (higher Re too)?
- Line: fail the prediction if carrying streamwise wavenumbers (over 5% of -<uv>) grow in number at least half as fast as the box. Fail the form if no resting or statistically steady state is reached, or its mean misses F1's full-run line.
- Hits: form; prediction is [G]. Cost: minutes.

**F3 stress account.**
- Test: in the full run, size of slow pressure plus triple transport in the <uv> budget against production.
- Line: fail if > 0.5 of production over half the gap; pass < 0.25. Not closed at one height: "excludes" only that. Known model: full second-moment closures keep these terms and pass; those without slow return do not work.
- Hits: form, and counts toward F1's core evidence. Same run.
