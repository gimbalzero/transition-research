INVENTOR REPORT  blocker=fading operator H  commit=4dcb7c1   (Ines; candidates only, nothing judged)

SUMMARY
0. Disagreement with the framing: two exact statements say H is not one rate that adds over three swirls with viscosity inside it. And changing the clock alone does not mend the box misses.
1. Stirrer's clock: independent deformations add as squares, viscosity multiplies beside them. Two working forms and one failed form.
2. Trio clock: a measurable memory time of the three together. Needs a band width.
3. Invariant's clock: a triad forgets only as fast as others break its own conserved energy. PARKED (band width).
4. Pressure-only clock: the published parameter-free answer (Kaneda); the yardstick, not new.

TWO EXACT STATEMENTS (by hand, unjudged)
(a) Short time. For a mode under Gaussian random deformation, R(t) = 1 - nu k^2 t - (1/2)(lambda^2 + nu^2 k^4) t^2 + ..., lambda^2 = sum over stirrers of the mean-square deformation rate. Contributions add in lambda^2, not lambda; nu enters as its own factor.
(b) Second order, stationary Gaussian stirring: the response rate obeys h_k = sum int c(s) |M|^2 exp(-(V_q+h_q - V_k-h_k) s) ds. The swirl's own viscosity appears as a DIFFERENCE with the receiving swirl q. The fifth form has the SUM V_q+V_k, hence h ~ 1/k^2 at the viscous end. (DIA-type transfer does need all three in theta; this is about h only.)

SCREEN (box turbulence, size-change weight of the fifth form unchanged, only the clock changed; my copy of your program, which gives back 0.682). clocks.py, ko.py here.
| clock | -S (R_lambda) | Ko (endless range) |
| fifth form, 1/sum with viscosity | 0.682 (263) | 2.03 (page) |
| stirrer alone, 1/(h_p + nu p^2) | 0.497 (356) | 2.85 |
| cumulant (form 1A) | 0.713 (252; 0.712 with a finer time grid) | 2.09 |
Known to me beforehand: Ko 1.5-1.7; -S about 0.52-0.57 near R_lambda 260. Not blind. Two grids agree to the digits shown (Ko: one grid). None gets both. So the weight (which deformation counts, ln^2(q/k)(1-mu^2)) is as suspect as the clock.

CANDIDATE 1: the stirrer's clock
Core. A swirl forgets because of what deforms it, and that lasts as long as the deforming swirls keep their own shape. Its own dying by viscosity is loss of amplitude, not of memory.
Forms (3 tried).
 1A cumulant: g_k(t) = exp(-nu k^2 t - G_k(t)), G_k'' = c_k(t) = sum_p W(k,p) E_p g_p(t), G(0)=G'(0)=0; theta = int g_k g_p g_q dt. In the frame A_s = sqrt(g(s)) per swirl.
 1B exponential: h_k = sum_p W E_p / (h_p + nu p^2).
 1C response pole, statement (b): FAILS by argument when k >> p: the exponent is about nu p^2 + h_p + 2 nu k.p, negative for k.p<0, so the integral diverges. There is then no single decay rate at all. Repair = 1A/1B (drops the difference term).
Mechanism. In du/dt = -V u + M(t) u the averaged response loses memory only through the correlation of M, which is the stirring swirl's own correlation. At t->0 that is a variance (quadratic decay), at long times its time integral (exponential). 1A is exact for a Gaussian random phase and joins both with nothing chosen.
Exact / assumed. Exact: (a), (b) to second order. Assumed: Gaussian; operators treated as commuting; "deformation = size change" (kept from form 5).
Field form. Per wave, G_k(s) is a kernel on two heights, built from the stirrers' g_p(s); no wall distance, no label; several walls need nothing new. Cost: the fifth form's s-loop (about 16 values) but with G stored as a function of s, about 16 times the memory of one h; not measured.
Constants: none. Choices: the four above.
Demands. Uniform carrying, rigid turning about the wall normal, streaks: same C, so inherited (not rechecked). Finite for large stirrers: as form 5 without walls. Positivity and conservation: the same A_s on all three for each s keeps them, by argument, for any family A_s, exponential or not (check this; it widens the frame). Walls: unrun.
Kills. 1A: already -S 0.713 and Ko 2.09 with form 5's weight, both outside. 1B: Ko 2.85. Core: an exact-geometry weight with this clock that still cannot meet both, or a DNS response that decays with its own viscosity folded into the deformation memory.
Weakest point: 40% spread in -S and Ko between 1A and 1B, which differ only in the clock's shape.
Falsifiable prediction: in box DNS the response of a mode, divided by exp(-nu k^2 t), starts as 1 - lambda^2 t^2/2 (no linear term) after sweeping is removed.
Related: Kubo/van Kampen cumulants; our earlier inventor's candidate A (time of the stirring swirl, Ko 2.89) is 1B without viscosity.

CANDIDATE 2: the trio's clock, defined so that it can be measured
Core. Three swirls in exchange are carried together, so their memory is that of their product, not of each. That time can be read from a simulation.
Forms (2).
 2A curvature: lambda^2 = <(d Pi/dt)^2> / <(delta Pi)^2>, Pi = transfer between three bands; theta = sqrt(pi/(2 lambda^2)) (Gaussian shape assumed).
 2B joint cumulant: theta = int exp(-int_0^t (t-s) <(M1+M2+M3)(s) (M1+M2+M3)(0)> ds - nu(k^2+p^2+q^2) t) dt.
Mechanism. Under a uniform velocity, u_k u_p u_q with k+p+q=0 is exactly unchanged: the phases cancel. Near equal sharing, fluctuation-dissipation makes int <Pi(t)Pi(0)>/<Pi^2> the transfer's Green-Kubo time, so theta is an observable there, not a parameter.
A catch I found (Wick count): for exact Fourier modes and a stirrer of small but nonzero wave number, the cross terms between the three legs vanish, so the sum of three rates comes back, sweeping included, and depends on box size. The cancellation needs bands (wave packets) wider than the stirrer's wave number. "Rates add" therefore breaks only for packets.
Exact / assumed. Exact: translation invariance, short-time variance, FDT for truncated Euler at equipartition. Assumed: time shape; band width; that equal sharing speaks for the cascade.
Field form. Three heights and iterative triad solves; not one H per wave. Several walls: unchanged. Expensive (guess 10^2 to 10^3 times form 5; not measured).
Constants: none measured; band width is chosen unless the statistics set it (unsolved: this is the gap).
Demands. Uniform carrying exact; rigid turning for packets; streaks by the Navier-Stokes operator itself; large swirls finite in packets, unproven. Positivity of the joint operator is in doubt for rough stirring fields.
Kills. 2A/2B: its smallest eigenvalue negative on a small triad set. Core: in a 32^3 truncated Euler run at equipartition, 1/tau(band transfer) equals the sum of the three single-mode rates for triads with one long leg (I predict at most half of it). This run is minutes, needs no experiment; I did not run it.
Overlap: our earlier inventor's candidate 3 (D3). New here: the observable, the FDT route, the packet catch.
Published nearby: single-mode correlation time at equipartition, tau ~ 1.43/(k sqrt(E_th)) (Cichowlas et al. 2005, PRL 95, 264502, https://www.phys.ens.fr/~brachet/files/Publications_&_Reprints_files/PhysRevLett_95_264502.pdf ; from a search summary) is the swept time and must not be taken for H.

CANDIDATE 3: the invariant's clock (conserved first)   PARKED
Core. A closed triad conserves its energy and its helicity exactly and never forgets by itself. It forgets only as fast as other swirls break those sums.
Forms (2). 3A: lambda_I^2 = <(dI/dt)^2>/<(delta I)^2>, I = energy of the three bands. 3B: tau = int <delta I(t) delta I(0)> dt / <(delta I)^2>. (Helicity gives a second I; which of the two, or the faster, is open.)
Mechanism. In dI/dt the triad's own exchange cancels identically and uniform carrying drops out; what remains is exactly the outside world.
Exact / assumed: cancellation exact; that this time is the memory of the third moment is assumed.
Field form: as candidate 2. Constants: none, except the band width.
Demands: uniform carrying exact; rigid turning holds for shells only; finite large swirls likely; walls unknown (which is the band there?).
Missing: a band width fixed by the statistics. Kill: if tau depends on band width by more than the 2% rule it dies; I expect that, since a narrow band loses energy to its neighbours through any large eddy.

CANDIDATE 4: only pressure and viscosity change a fluid particle's velocity (published, not ours)
Core. Follow the fluid and ask how long it remembers its velocity; only pressure and viscosity can change it.
Forms (2 published, 1 ours earlier): Kaneda's Lagrangian renormalized approximation (= LDIA, Kida & Goto 1997): dG_k/dt = -nu k^2 G - int eta G, eta from int J(p/k) E_p G_p; Okamura's Lagrangian position-function closure; our test-field rate (Ko 1.34).
Mechanism: Lagrangian frame removes sweeping exactly; the memory is the pressure-gradient history; viscosity sits beside it, as in candidate 1.
Values, no constants: LRA Ko 1.72, -S 0.66; Okamura Ko 1.78, -S 0.49 (Okamura 2018, https://catalog.lib.kyushu-u.ac.jp/opac_download_md/1909870/okamura2018.pdf , from search summaries; the fetch of the PDF came back empty, so check before use). Known values, noted only.
Worth telling the owner: the best-founded published closure also has -S above 0.52-0.57.
Field form: needs the two-point position function, not a kernel per wave; far costlier; no wall version found.
Demands: uniform carrying holds; rigid turning not met as written (a velocity in fixed axes turns); streaks fail if shear enters the memory (our own finding); walls open.
Constants: none. Kill: form it between walls and test the streak demand first.

OUR EARLIER WORK IN OTHER WORDS
grep: Kaneda, LHDIA, LRA, LDIA, local energy transfer, McComb, Green-Kubo, van Kampen, cumulant, equipartition, fluctuation-dissipation, Edwards, fading, sweeping, triad.
Hits: first_principles/lineD_theory/ (we reproduced LRA's kernel, Ko 1.72; kernel needs a factor 2 printed wrongly in one paper); first_principles/NOTES.md LOOP9 (LRA rate as a check); EDQNM_SHEAR_FREEZE.md; prior_art_B (LRA judged too non-Markovian for a sheared eta). Saw no earlier use of statement (b), of a measurable trio time, or of an invariant's clock.

WHAT I WOULD DO NEXT, cheapest first: (i) a judge or examiner on statements (a), (b) and on "any A_s family conserves"; (ii) solve for which weight W an exact second-order deformation gives (the full operator average, not ln size), then rerun the three clocks; (iii) the 32^3 equipartition observable of candidate 2.
NOT CHECKED: anything between walls; cost; -S of 1C; literature beyond search summaries. Shared files untouched; my directory is kept because it holds this report and the scripts.
