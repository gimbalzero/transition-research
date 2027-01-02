# Can a roll's own turning be the missing clock? (Ada, 2 January 2027; claim and lines pushed before the one small computation; UNJUDGED)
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
