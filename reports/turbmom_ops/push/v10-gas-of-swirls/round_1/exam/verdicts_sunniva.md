EXAMINER REPORT  mode=EXAMINE  commit=6cd8e3ba95e6d174481825d50b4d812ab678594b (lines file states 3530c16)
Sunniva. Programs and logs beside this file.

| Card / form | Verdict | Line -> numbers | Core |
|---|---|---|---|
| 1 F1 pair ledger | NO DECISION | N-body flux never reaches 3 SE (at most about 1.7) | untouched |
| 1 F2 lane-swapping | not killed | D(0.01)=0.124-0.154 (+-0.007) vs card 0.119: ratio 1.0-1.3 (line 3). Trend with mu right | untouched |
| 1 F3 locked pair | FORM DEAD (line 1); line 2 passed | RDT d(-uv)/dt = 0.4000 S<u^2> (two ways), form gives 0. Time-mean/peak flux <=7e-4 (line 10%) | untouched |
| 2 F1 local law | FORM DEAD | a=-0.285, b=-0.40 (fail >0.1); 100% of 1e4 starts blow up (fail >1%) | HIT: both >0.25 |
| 2 F2 ball momentum | FORM DEAD (i); (ii) passed | laminar <uu>=r^2U'^2/5, not 0; (ii) 0.60 S (0.2-0.8) | untouched |
| 2 F3 crowd | FORM DEAD | |<Q>|/<|Q|> = 0.29 no shear, 0.35 shear (fail >0.1) | untouched by this line |
| 3 F1 mean-pressure | FORM DEAD | <u>=Gt, no steady state (card concedes) | untouched |
| 3 F2 age, q=0 | FORM DEAD | max|q|/max|dU| = 19.1 (fail >0.3) | untouched |
| 3 F3 edge fan | FORM DEAD | forced viscous state is lasting, Gaussian, strictly stable | untouched |
| 4 F1 size equation | PARKED, empty | identity holds (4e-5), forbids no field | untouched |
| 4 F2 random stack | not killed | DNS vs random phase -3.9% +-0.1% (pass 5%, fail 10%) | untouched |
| 4 F3 count | PARKED, empty; Gaussian reading not killed | |f - arccos(c)/pi| <=0.005 (fail >0.05) | untouched |
| 5 F1 instant break-even | FORM DEAD | kappa=0.624 (pass 0.38-0.41, fail >0.44); laminar Couette forbidden above 20.66 | untouched |
| 5 F2 no growth | FORM DEAD | max rate -0.056 to -0.065 u_tau/h, not 0 | untouched |
| 5 F3 self-made drain | FORM DEAD | kappa_self=0.592 (L1); 5.2% from F1 (line 2%) | untouched |
| 6 F1 moving table | FORM DEAD | swirls die where full ones live; mean off by 65-82% (R1), 34-37% and still drifting (R2); line 30% | HIT, numerical, not exact |
| 6 F2 resting state | FORM DEAD | heads to laminar, misses F1's full-run line. Box-length prediction not run | (with F1) |
| 6 F3 stress account | FORM DEAD | omitted push/production >0.5 over 0.60-0.88 of the gap (fail: over half) | counts toward F1 |

## Card by card

**1.** F1: mu=0.01 (68k starts, t=14.5): N-body -4e-6 +- 2.9e-5, pair sum 3.2e-5. mu=0.001 (6k, t=90.7): -2.2e-5 +- 1.3e-5. N-body and pair sum differ far less than either SE, which is not a pass. My choices, which the line left open: two strengths (1.5, 0.5) with opposite number gradients (equal strengths give no flux by the card's own account), meeting time 1/(nS Ys^2), label-swapped pairing to cut noise, starts closer than 0.1 Y* rejected. No tolerance pair for F1. F2: shear-periodic box. Smaller boxes (first tries) suppressed D through repeat meetings. mu=0.1 gives 0.45-0.86 vs 0.24 (no line there). z(mu) from orbits: 3.32, 2.63, 1.84 vs card 3.32, 2.63, 1.76. F3: dead only as a general momentum rule; the card itself says it vanishes in plain shear. Its use where the mean vorticity has a gradient was not tested.

**2.** a, b: synthetic fields (-0.284,-0.409; -0.286,-0.403) and Wick integrals (-0.285,-0.399; -0.287,-0.401). These are the known -2/7, -2/5 (I knew them beforehand). The core hit is for a Gaussian field of independent swirls, as the line defines it, not for computed turbulence. Worth another look if the steady part of the far pressure is shown to cancel in real turbulence's non-Gaussian statistics; F2 if a rule removes the mean from A. F3: |A0| = rms of the random part; no start blew up by t=1/|A0|; <A12> within 0.4% of dU/dy; at t=0.5 the ratio was still 0.08-0.09. Report only: in a rotating elliptical vortex the strain axes turn, so strain is not carried unchanged (by hand).

**3.** F1: broke the mean-pressure assumption. F2: broke "fluctuating pressure does no net along-stream work". Neutral TS wave, Re 5772.22: c=0.264002, N=80/120 give 19.12/19.16; momentum-minus-age route and <v q'> route (pressure solved separately) agree. The age change is 20 times the speed change. Orszag eigenvalue reproduced. 3 eigen-solves. F3: broke "the lasting fan sits at the edge". The card does not restrict the claim to unforced nu=0 states ("nu>0 moves the edge (not derived)"), so no escape. A Gaussian has no interior minimum, so the card's equation is vacuous there, not satisfied at an edge. The three broke for different reasons: no core death.

**4.** F2: 64^3, nu=0.01, 8 independent starts, t=1.2, skewness -0.40. Radii 0.25-1.0 (chosen before): rel. differences -6.9, -6.7, -4.8, -2.7, -1.8%. The mean passes; the two smallest radii alone sit in the no-decision band. 48^3 (4 starts, skew -0.34): -2.8%. Low Reynolds number, no inertial range, so weak. 5/sqrt3: quadrature 2.8868, holds. F3 shear: homogeneous shear St=2, S=2, c from -0.28 to -0.61.

**5.** F1: broke scalar, instant drain in the energy norm. FD in ln y with no slip at -8,-16,-32: 0.5265, 0.5770, 0.6012, extrapolating to 0.624; Laguerre with slip 0.6243. My cut-off values differ from the card's (0.5735 at -8); the limit agrees. Rotation: threshold ignores it (report). Worth another look if the drain is derived and is tensor or has memory. F2: broke "the mean sits where growth is zero". Cess profile, kappa 0.38/0.40/0.41, A=26 (my blend), Re_tau 1000, and 0.40 at 5000; Chebyshev 160/220 agree to 5 figures; scan of 35 wavenumber pairs, not continuous. 520 eigen-solves. F3: broke tracer mixing (Taylor). Not one reason with F2, and F1/F3 share a shape: core untouched.

**6.** Waleffe flow, Re 500, box 1.75pi x 2 x 1.2pi, full vs x-z-mean quasilinear, same code (dealiased 32x48x32 and 48x64x48). Full turbulence lasts (to t=600 and 240); the two full means differ by 6% of (laminar - full), averaging halves by 7-8%: above the 2% rule, far below the margins at R1. QL at R1 from random and from turbulent starts: stress falls 100-fold, mean goes to laminar. R2 was stopped at t=200, on the same path as R1 (mean energy 0.0666 vs 0.0662) but not run to death. Checks: laminar steady (3e-6), nonlinear term does no work (1e-9) full and QL, so fact 1 holds. F3: two ways (projection; slow pressure plus triple transport) agree. Fraction: 0.64 (13 snapshots, R1; halves 0.60, 0.72), 0.88 (3 snapshots, R2). These differ by more than R1's margin of 0.14 (sampling), but every estimate crosses. Broken assumption: swirl-on-swirl push does not decide the current. Worth another look if the quasilinear system sustains itself in a long box or at higher Re with the same averaging, both untried.

## Not checked, and departures
- About 63 core minutes by my tally, slightly over the 60 cap; 26 of them went on a first card-1 program that stalled on close pairs. At most 2 heavy processes at once.
- Solves: card 3, 3 eigen; card 5 F2, 520 eigen on a prescribed trial mean; card 5 F1 variational eigenproblems (not wall-mean solves); card 6, 5 Waleffe time integrations plus a 20-unit timing run. No benchmark row, score or target opened or compared. The row guard was only asked check() (it could not tell for Re_tau 1000/5000, announced no solve); my eigen-solves did not run inside it.
- Card 6: one box, one Re; 2Lx and 4Lx not run; no other QL averaging.
- "Two resolutions within 2%" is not met by the turbulence statistics (cards 4, 6) or card 1; stated beside each.
- I ran `git log -1 --format=%H` for the commit id (hash only). Read tools/b1d_row_guard.py (head) and requirements.md. No forbidden folder opened. Nothing in the repository changed.
- No process of mine is left running. run_a is kept, not deleted, because the brief asks for programs and logs there.
