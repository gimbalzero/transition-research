# Flow A: what is built and what it must pass (Hallveig, pushed before any run of it)
**Flow.** (v, w) flat flow in y, z, vorticity form; u carried with source -S v, S = 1, u = 0 at the start; period 2 pi; nu = .02; start Gaussian, vorticity amplitude ~ k³ exp(-k²/16), mean of v² and w² one each at the start; to t = 2, step .01. Starting waves (|k| < 21) are the same on every grid and with or without the ride.
**Read at t = 2:** flux F = -<uv> from the fields; M(s) = < v(x,t) E v(X_s,s) > on paths run back from random points with the random walk of viscosity; M0(s) = < v(x,t) v(x,s) > at fixed places. F must be the integral of M.
**Checks, in this order. A failed one stops the use of the bed until its cause is found.**
1. Edge share (rms, every 20th step) below 1% for vorticity and for u at 128². (1% is a choice.)
2. *Two writings:* F from fields and from paths, at the same points: difference within 2 of its standard errors, and that error below 1% of F.
3. *Two grids,* 96² and 128², same waves: F within 1%, M0(s) at every age within 1% of M0(t).
4. *Ride along the span,* one Gaussian speed of rms 1 a draw: F unchanged within 1%; M unchanged within 2 standard errors at ages .5, 1, 1.5, 2; **M0 lower by more than 20% at age .5.** (If M0 doesn't fall, the control can't tell paths from places, and the bed is no use.)
5. 200 draws: one standard error of F below 2.5% (so a 95% band of about 5%). (First 40 draws serve checks 1 to 4.)
**May be said if all pass:** a resolved, cheap, exact flow in which a closure's account of a passively carried velocity component's memory can be compared with draws. Nothing on shear flow, pressure or stretching.
**Not run here:** any closure. Cost about 15 core minutes.
