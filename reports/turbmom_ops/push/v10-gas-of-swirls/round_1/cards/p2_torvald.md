GROWER REPORT  idea=P2-no-parcel-has-one-path  commit=2cd8e23
Torvald. [D] derived by hand, [P] checked by program (fan.py, screen-grade), [G] guessed. No flow solved, no data compared.

**Core.** Fluid from one point goes many ways; strands cross freely; their one dealing is a shared pressure keeping the volume filled once. Nature needs (a) a lasting fan of velocities, (b) walls and drive that say which. Picture: commuters walking through each other on a floor kept evenly filled. Carried: where a strand was and what drive and pressure did to it since.
**Against the seed:** "least total action" cannot be the steady law; viscosity's fan is not the turbulent fan; a shared mean pressure gives a flat cross-stream fan, not a spiky one.

## First question: what replaces end map and time span?
**Along the stream: the last wall touch and the age since it.** [D] Follow jittered paths dX = u dt + sqrt(2 nu) dW back from (x,t) to a wall. Channel, drive G, frame rotation Omega, walls y=0,2h:
  u = E[ u_wall + 2 Omega (y - y_wall) + G tau - integral_0^tau d_x p' ds ]
Both are random and both are outputs. Mean age T: (d_t + u.grad - nu lap) T = 1, T=0 on walls. Chance pi that the last wall was the top: same operator, source 0, pi = 0 and 1.
**Cross-stream fan: I found nothing that replaces them.** [D] Least action with data linear in the crowd (even filling, bulk flux, walls): replacing each fan by its mean never raises the action (|sum m|^2/sum c <= sum |m|^2/c), so one strand per place. A fan needs end data that force crossing. "Least" must weaken to "stationary", which has many solutions (form 1).

## Form 1 (local law): mean-pressure crowd
Claim: the strands are the whole ensemble, so the shared pressure is the mean one Pi(y).
f_t + v f_y - Pi' f_v = 0, integral f dv = 1. In any potential well the steady, wall-bounded, evenly filling fan is F proportional to (E_max - E)^(-1/2), E = v^2/2 + Pi [D, Abel; P]:
  Pi + <v'v'> = const; v at height y is arcsine on (-a(y), a(y)); <v'v'> = a^2/2; flatness 3/2.
No choices, no constants; **a(y) is completely free.** Short waves of the crowd's own pressure: integral F/(c-s)^2 = c/(c^2-a^2)^(3/2) has no zero with Im c>0, only c=0. So every a(y) sits exactly on the edge of stability [D; closed form P]. Oblique and wall-sized waves not checked.
**Fails as a channel** [D]: u changes only by G on a strand, so a steady state has G=0 and <u'v'>=0; nothing feeds <v'v'>, so any nu drains it. Broken assumption: that the pressure is the mean one.
Limits: wall a=0; zero stress; no viscosity: exact; a ride does not touch v. All plain-shear terms vanish.
Kill: already fails for steady nu>0; only the nu=0 skeleton stands.

## Form 2 (carried quantity): age and last wall
Repair: pressure of each realisation, strands jittered. The identity above is then exact Navier-Stokes. Average it: U = 2 Omega (y - 2h pi) + G T + q.
**Claim (could be wrong): the fluctuating pressure does no net along-stream work on the way from the wall, q = 0.**
  Channel U = G T. Couette U = U_w pi. Rotating channel U = G T + 2 Omega (y - 2h pi).
Choices: the claim only (jitter is viscosity, wall origin is no-slip). Constants, calibration: none. Vanishes in plain shear: Coriolis term.
Exact about q: same operator, source -d_x p', zero on walls; in the plain channel <v'q'> = nu dq/dy, so the claim equals <v'q'>=0 [D].
Limits: laminar Poiseuille and Couette exact; wall -<u'v'> ~ y^3 by continuity, q ~ y^4 at least; drive off: rest (there pi = y/2h, also rotating); ride: wall speeds +V gives U+V; nu=0: strands never reach a wall, ages undefined.
**Not exact, by a known margin in one limit:** rapidly sheared isotropic fluctuations gain momentum flux at 2/5 of the rate of a dye's flux under the same shear (rapid pressure removes 3/5) [D; P 0.4001]. A steady wall flow is not that limit, so this is not its error.
**Not closed:** T and pi need the cross-stream motion. This relates profiles; it does not predict a channel. Repair tried (carry q by its own pressure): needs two-point statistics the crowd does not give.
Kill: Schmidt-1 dye or uniform-heating data, converged, with U differing from G T or U_w pi (not looked at).

## Form 3 (integral over velocity space): the fan at its edge
Claim: a fan unstable to the shared pressure grows at a rate proportional to wavenumber and is torn at once; the lasting fan is at the edge.
At each place, direction k, projected fan F: at its minima s_m, integral (F(s)-F(s_m))/(s-s_m)^2 ds = 0.
Choices: "at the edge" (stability alone gives <=); short-wave form. Constants: none.
Exact [D]: no wavenumber appears, and F(s) -> F(s/A)/A leaves it unchanged, so **it can fix a shape, never a size or time.** It does not fix shape either: arcsine (flatness 1.5) and two Gaussians at d = 1.307 widths (flatness 2.20; no root below, one above [P]) are both edge cases. Shear keeps a Gaussian fan Gaussian and stable, so shear alone never drives a crowd to the edge [D]; in plain shear the condition is idle.
Limits: wall width 0; nu>0 moves the edge (not derived); a ride shifts s only.
Kill: a lasting fan strictly inside the stable set (the equations allow the Gaussian one).

## Surprising prediction (form 2)
In plane Couette flow, put Schmidt-1 dye on the top wall and keep the bottom clean: at every height the dye fraction equals U/U_w. In a channel, mean speed = drive x mean time since the fluid there last touched a wall. A user of turbulent Schmidt number other than 1 expects otherwise. Honest size: this is the Reynolds analogy told through ages, not new to heat transfer, and the 2/5 is a reason to expect a miss.
[G] In rotating channels, where pi and T are both flat (assumed, not derived), form 2 gives dU/dy = 2 Omega with nothing added.

## Reach; 2-D, 3-D
Wall flows, as relations only (developing layers keep the mean pressure gradient in the route). Jets and wakes: "inlet" replaces "last wall", and pressure work is surely not zero [G]. 3-D: u_i = E[start value + integral (f_i - d_i p) ds] is exact; q=0 has no tensor form.

## What would kill the core
A proof that no crowd-level statement (fan, pressure, walls, drive) narrows the cross-stream fan, so that only solving Navier-Stokes does. Forms 1 and 3 lean that way (size free) but do not cover finite wavelengths between walls.

## PARKED, missing
1. A computation: linear modes of form 1's marginal crowd between walls, with jitter, as the source of the fan's size. The energy budget fixes a total, not a profile.
2. A derivation of q.
3. A measurement: U against Schmidt-1 dye and age profiles.

## Forms tried: 7
(1) least action from walls and drive: one strand per place, dropped. (2) jittered least action with mean pressure: nothing feeds <v'v'>, dropped. (3) form 1: fails as channel. (4) realisation pressure with a sub-fan at each point: is Navier-Stokes/Euler, no closure. (5) form 2: not closed, not exact. (6) form 2 carrying q: needs two-point statistics. (7) form 3: fixes neither size nor shape.

## Questions for the archive reader
- Has "U = drive x mean age" or "U/U_w = last-wall chance" (U = dye) been written or tested?
- Have marginal fans, or modes of a multi-stream crowd between walls, been tried?
- Version 6 took "a common pressure" as giving <v' dp/dy>=0: was the realisation-by-realisation reading checked?

## Sources
Read in full: v6 past.md, gudny.md, asta.md, choice.md, requirements.md, packet. From memory, not opened: Brenier; Grenier, Baradat (multi-stream ill-posedness); Penrose 1960; Constantin & Iyer 2008; Arnaudon et al. 2020; Crow 1968. No web search.
