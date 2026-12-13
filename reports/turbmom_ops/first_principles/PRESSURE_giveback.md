# The pressure give-back, derived from the equations (what is fixed, what is not)

Owner sandbox, 2026-12-13. Paper derivation with symbolic checks (`fp23_giveback_checks.py`). No model. The pieces are
classical (rapid-distortion theory; Crow 1968 for the isotropic value); the arrangement is for this project's use and
nothing is claimed as new.

## 1. The pressure force splits exactly in two
`laplacian(p') = -2 U' dv/dx - d_i d_j (u_i u_j - <u_i u_j>)`. The first source is the shear acting on the eddy; the
second is the eddies acting on each other. Pressure is linear in its source, so `p' = p_shear + p_eddy`, exactly.

## 2. The shear-induced part is fixed by the equations, mode by mode
For a Fourier mode in uniform shear `S`, the first source gives a streamwise pressure force of exactly
`+2 S (k_x^2/k^2) v` (check 1). Newton's law for the streamwise velocity of that mode is therefore

    du/dt = -S v (1 - 2 k_x^2/k^2) + (force from the other eddies).

The shear tries to change `u` by carrying fluid across the flow (`-S v`), and the pressure it sets up hands back,
at once, the fraction `2 k_x^2/k^2` of that. **The immediate give-back is a pure matter of eddy shape:** none for an
eddy that is infinitely long in the stream direction (`k_x = 0`), all of it for `k_x^2 = k^2/2`, and more than all of
it for eddies that are short in the stream direction.

## 3. In the shear-stress balance
The production of `-uv` is `<v^2> S`. The shear-induced pressure removes the fraction

    g = 2 <k_x^2/k^2>_vv + 2 <k_x k_y/k^2>_uv,

where the first average is weighted by the wall-normal energy of each mode and the second by its shear stress,
normalised by `<v^2>`. For eddies with no preferred direction this is `4/5 - 1/5 = 3/5` (check 2; Crow's value).
For any spectrum the three normal components of the shear-induced pressure-strain sum to zero (check 3).

## 4. In the logarithmic layer the rest is fixed too, in value
Statement F2 (`RESET_first_principles.md`, checked in `fp22`): the total pressure term cancels the production of
`-uv`, and the normal components are -4/3, +2/3, +2/3 of the dissipation. Subtracting the shear-induced parts:

    eddy-induced give-back of -uv        = (1 - g) <v^2> S
    eddy-induced pressure-strain, uu     = eps (-4/3 + 4 c),     c = <k_x^2/k^2> weighted by the shear stress
    eddy-induced pressure-strain, vv, ww = eps (2/3) - their shear-induced parts.

So in a long logarithmic layer **the nonlinear pressure terms are not free: each is fixed by the balances once the
shape of the eddies is known.** For shapeless (isotropic) eddies the other eddies would supply the remaining 2/5.

## 5. What this does to the closure problem
It moves the unknown. The four balances no longer contain unknown pressure terms; they contain shape factors
(`g`, `c` and two more), which are averages over the directional distribution of the energy. The undetermined
object is the **shape and size distribution of the stress-carrying eddies**: a function, the same amount of missing
information as before (section 4 of the reset note), in a form that can be measured directly and bounded
(`0 <= k_x^2/k^2 <= 1`).

## 6. What it does not do
It does not predict the Karman constant or any stress ratio. It does not say what shape the eddies take; that is set
by the competition between the shear tilting them (exact) and the other eddies deforming them (the nonlinear term).
The relations in section 4 need the logarithmic layer to be long; at `Re_tau` = 2000 the balances they rest on hold
to 2 to 11%.

## 7. A test that is possible with the right data
`g` can be computed from three-dimensional spectra of a simulation, with no model. The repository holds no such
spectra. If obtained, the check is: `g` from the spectra against the shear-induced part of the pressure-strain where
a simulation reports the split, and `1 - g` against the eddy-induced part.
