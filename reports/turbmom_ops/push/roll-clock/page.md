# Can a roll's own turning be the missing clock? (Ada, 2 January 2027; claim and lines pushed before the one small computation; outcome at the end: dropped)
**JUDGED (Eadburh, 2 January 2027, [report](../../judge/push_roll_clock_derivation.md)): SOUND WITH LIMITS, as a negative; "dropped" follows.** Holds without viscosity, over whole cells, in even shear, with u = 0 at birth: (1), (2), 1/6, the halves, C = .1756 (by elliptic functions; the same for every rectangular cell). Narrowed:
- With viscosity "shear times an area" fails: a steady viscous roll goes on gaining, with no limit on the total.
- (3) holds only for rolls born in unstirred fluid. Staggered cells one after another carry more. Setting u back to 0 gives back all the momentum carried, so a second carrier is needed.
- **(4) is no limit on kappa:** with U' ~ 1/y across the cell the constant changes (.184 at l = y, .238 at l = 2y).
- "Never fed" holds for straight flow without rotation or body force.
- Overlooked: when and where the next roll comes is free as well.
**Claim (could be wrong).** A roll that doesn't vary along the stream carries the mean shear for about one turn and then ends its own gain. Its turning time replaces the crowd's clock, and what is left over is geometry. Then the slope of the layer follows with no number put in.
**Lines.** DROPPED if, with the clock supplied, the slope still depends on a number that nothing here fixes (how strong the roll is, how large, or how much is handed on). HELD if only the roll's shape, as forced by the equations, is left. Ledger lines found: Ada-0102-5, Cuthburg-0102-1, Ada-0101-7.

## By hand, exact for a roll without streamwise variation and without viscosity
Mean U = S y; cross flow (v, w)(y, z, t), nothing varies with x. The pressure doesn't act on the streamwise speed, so U + u rides unchanged with the fluid:
    u = S (y0 - y) = -S Y,       Y = how far the fluid now at y has been lifted.        (1)
The cross flow's own equation holds neither S nor u. With d/dt <u^2>/2 = -<uv> S:
    momentum carried since birth:   int_0^T -<uv> dt = S <Y^2(T)> / 2                    (2)
**The roll's strength has dropped out of the total: it is the shear times an area.** Strength only says how fast it is reached.
In a closed steady cell of height l, symmetric about its middle, the fluid in the end is mixed along its streamline: <Y^2> -> 2 x <y'^2> = l^2/6 (y' from the cell's middle, <y'^2> = l^2/12). So at most about S l^2/12 is carried in a whole life, and then no more.
Of the streak's energy then, half is in ever thinner windings, which any viscosity removes, and half in the even core (u = -S y').
**For rolls that live T and are replaced** (any spread of lives):  -<uv> = S <<Y^2(T)>>/(2 <<T>>)  <=  S max_T <Y^2(T)>/(2T) = C S q l                                     (3)
q^2 = <v^2>; C is pure geometry, one number per shape. To compute: C for the square cell, psi = sin(pi y/l) sin(pi z/l), by carrying fluid points; check l^2/6.

## Outcome (one hand, UNJUDGED): DROPPED, by the line
**Computed** (c.py.txt, c.txt; two nets, two steps, same to five digits): C = .1756, reached for lives q T/l = .60; end value .1667 (by hand 1/6). A correction to the text above: on the way <Y^2> overshoots to .259 at q T/l = .88, so the most ever carried is .130 S l^2, not 1/12; after that some flows back.
**With S = u_tau/(kappa y) and -<uv> = u_tau^2, (3) gives**
    kappa <= C (q/u_tau)(l/y)          for the square cell, any spread of lives.        (4)
The clock is there: c has gone, and the lives with it, at the price of "<=". Two numbers stay, and nothing on this page fixes them:
- **the strength q/u_tau.** The roll's own equation holds neither the shear nor the streak, so this motion can't set it. A roll without streamwise variation is never fed (exact). Feeding needs motion that varies along the stream.
- **the size l/y.** The wall allows many.
So the line is met: the claim is dropped.
**What stays useful.** (2): what a roll carries in its life is shear times an area, whatever its strength. (3): an upper limit with no life in it. The missing piece is now one process: **how a streak's energy makes the next roll, how strong and how large.**
**Choices:** the square cell, steady, touching its neighbours; no viscosity; even shear across the cell; no variation along the stream; cells start with u = 0. None is forced. C is for this shape only; averages are over whole cells, not at one height.
**What would kill this page:** a slip in (2) or (3) (for instance for cells that overlap in time at one place, where u isn't 0 at birth); a viscous roll that carries more than an inviscid one.
**Not checked:** published work (mixing of a shear by a streamwise vortex is an old subject; no novelty claimed); other shapes; viscosity.
