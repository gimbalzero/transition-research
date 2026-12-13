# From Newton's law for one fluid parcel to the momentum transport (exact; where it stops)

Owner sandbox, 2026-12-13. Paper only, no model. Classical in content (Taylor's momentum-transfer argument done
exactly); nothing here is claimed as new.

## Derivation
Newton's law for a parcel of unit mass, streamwise component: `d(u_total)/dt = -dP/dx - dp'/dx + viscous force`,
where `u_total = U(y) + u`, `P` is the mean pressure, `p'` its fluctuation, and `d/dt` follows the parcel.

1. Integrate along the parcel's path from time `t - T` to `t`:
   `u_total(t) = u_total(t - T) + integral of the force`.
2. Subtract the mean velocity at the parcel's present height `y`. With `D = y(t) - y(t - T)` the distance the parcel
   has moved across the flow:
   `u(t) = u(t - T) + [U(y - D) - U(y)] + integral of (-dp'/dx + viscous) dt'` (the mean pressure force is a constant
   and drops out of every average with `v`).
3. Multiply by the parcel's present cross-stream velocity `v(t)` and average. Take `T` long enough that the parcel
   has forgotten its old velocity (first term vanishes). For a mean velocity that is straight over the distance
   wandered, `U(y - D) - U(y) = -U' D`, and `D` is the time integral of `v` along the path. Then, exactly,

       -<u v> = U' * integral_0^inf <v(t) v(t - s)> ds  +  integral_0^inf <v(t) dp'/dx (t - s)> ds  (+ viscous),

   both correlations taken along parcel paths.

## Reading
- First term: how hard parcels move across the flow, times how long they keep moving the same way
  (`<v^2>` times a memory time). This is the mixing-length idea, and it is exact.
- Second term: the pressure force on the parcel while it travelled. A parcel does not keep its momentum; the
  pressure field takes some of it back.
- The local form of the same statement is the `-uv` budget of `RESET_first_principles.md`: in the logarithmic layer
  the production `<v^2> U'` is cancelled by the pressure term (checked in `fp20`: 0.84 to 0.89 of production at
  `Re_tau` 550 to 2000, rising).

## Size of the two terms, from numbers already in the record
The memory-time term alone gives `-uv/(vv)` equal to `U'` times the memory time, about 1.8 to 2.7 in the record
(Idea A, screen-grade). The measured ratio is 0.70 to 0.75 in logarithmic layers (line B). So the pressure term
removes roughly 60 to 75% of what the wandering parcels would carry. It is not a correction; it is most of the
answer, and it is why the momentum-transfer picture fails by a factor of about three.

## Where it stops
The pressure obeys `laplacian(p') = -2 U' dv/dx - d_i d_j (u_i u_j - <u_i u_j>)`: it is set by the whole velocity
field at that instant. The first source is linear in the fluctuation and exactly computable from the second
moments; the second is the nonlinear term again. So Newton's law for one parcel leads to the same single unknown
as the fixed-point view (the third-moment transfer), now appearing as the part of the pressure force that the
other eddies exert on the parcel. No step here closes it.

## What it adds
One exact decomposition with a clear meaning (carry, minus pressure give-back), and a number any theory must
produce: the give-back fraction, about two thirds.
