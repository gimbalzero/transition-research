# B1D 1-D solver: free-shear equations and definitions

For both free-shear codes. SPEC.md governs; this page writes out SPEC section 4 ("Free shear") and the similarity forms
of `rows_f7_f5t.md` sections 2 and 4. It holds no reference value. Model constants and limiters:
[`solver_equations.md`](solver_equations.md) sections 2 to 4, with no molecular viscosity and `d = infinity`.

## 1. Notation
`m = 0` plane, `m = 1` round. `D[h](phi) = eta^-m (eta^m h phi')'` (at the axis of `m = 1` its limit). A prime is
`d/deta`. `f` is the scaled velocity, `F = int_0^eta s^m f(s) ds` (jets, mixing layers), `g` the scaled eddy viscosity,
`kap`, `w`, `n` the scaled `k`, `omega` and S-A `nu~`. `S = |f'|` is both the strain rate and the vorticity magnitude.
`p = (m+1)/2`.

## 2. Equations (each is `= 0`)
| flow | momentum | advection + source added to `kap` | to `w` | to `n` (S-A) |
|---|---|---|---|---|
| jet, `eta = y/x`, `U = U_s f` | `D[g](f) + p (F/eta^m) f' + p f^2` | `p (F/eta^m) kap' + 2 p f kap` | `p (F/eta^m) w' + (1+p) f w` | `p (F/eta^m) n' - (1-p) f n` |
| wake, `eta = y/y_half`, `U = U_inf - u_s f` | `D[g](f) + S eta f' + S (m+1) f` | `S (eta kap' + 2(m+1) kap)` | `S (eta w' + (m+2) w)` | `S (eta n' + m n)` |
| mixing, `eta = y/x`, `U = U2 + (U1-U2) f*` | `D[g](f) + F f'` | `F kap'` | `F w' + f w` | `F n' - f n` |

`S` in the wake row is the unknown spreading rate (an eigenvalue), fixed by `f(1) = 1/2`.

Conditions: jets and wakes on `0 <= eta <= eta_e`, symmetry at 0 (`f' = kap' = w' = n' = 0`), `f(0) = 1`,
`f(eta_e) = 0`. Mixing layers on `-eta_e <= eta <= eta_e`, `f(-eta_e) = r/(1-r)`, `f(eta_e) = 1/(1-r)`, `F(0) = 0`,
`r = U2/U1`. At every free edge `kap, w, n` take the ambient values of section 4.

Full equations of each turbulence variable:
- S-A: `cb1 |f'| n + (1/sig) [D[n](n) + cb2 n'^2] + (column n) = 0`, `g = n`. (`f_v1 = 1`, `f_v2 = 0`, `f_t2 = 0`,
  no wall destruction.)
- k-omega 2006: `g = kap / wh`, `wh = max(w, (7/8) |f'| / sqrt(0.09))`;
  `D[0.6 kap/w](kap) + min(g f'^2, 20*0.09 w kap) - 0.09 w kap + (column kap) = 0`;
  `D[0.5 kap/w](w) + (13/25) f'^2 w/wh - beta w^2 + (1/8) max(kap' w', 0)/w + (column w) = 0`,
  `beta = 0.0708 f_beta`. `f_beta = 1` except in the **round jet**:
  `chi = | (1/4) f'^2 (f - p F/eta^2) / (0.09 w)^3 |`, `f_beta = (1 + 85 chi)/(1 + 100 chi)`
  (at the axis `F/eta^2 -> f/2`).
- SST 1994, vorticity production: `F1 = F2 = 0`, so `g = kap/w` and the outer constants;
  `D[1.0 g](kap) + min(g f'^2, 20*0.09 w kap) - 0.09 w kap + (column kap) = 0`;
  `D[0.856 g](w) + al2 f'^2 - 0.0828 w^2 + 2*0.856 kap' w'/w + (column w) = 0`,
  `al2 = 0.0828/0.09 - 0.856*0.41^2/sqrt(0.09)`.

## 3. The quantity S and the scales
Jets: `S` = the `eta` at which `f = 1/2`. Wakes: the eigenvalue `S`. Mixing layers:
`S = (1+r)/(2(1-r)) * W`, `W = |eta(U* = 0.9) - eta(U* = 0.1)|`, `U* = f - r/(1-r)`.
Scales: `U_s = 1` (axis excess, centre deficit, `U1 - U2`); `L` = the `eta` of `f = 1/2` (jets), 1 (wakes), `W` (mixing).

## 4. Procedure (SPEC section 4)
- Ambient level `j = 0, 1, 2, ...`: `w_e = 10^-(2+j) / L`, `g_e = 10^-(3+j) max g`, `kap_e = g_e w_e`; S-A:
  `n_e = 10^-(3+j) max n`. `L` and the maxima are from the current solution.
- Domain: at level 0, `eta_e` = 3 times the largest `|eta|` at which `|f - f_edge| = 0.01` (`f_edge` the edge value of
  that side).
- Raise `j` until `S` changes by less than the limit between successive levels, on one grid (`j = 8` not reached:
  "cannot run"). Then double `eta_e` at the last level; if `S` changes by more than the limit keep the doubled domain and
  repeat, at most three times (still changing: "unconverged"). Then grid doubling at the last level and domain, up to
  25600 intervals, and a tenfold tighter iteration tolerance changes `S` by less than a tenth of the limit.
- Two starts, each taken through the whole sequence. `f = exp(-ln 2 (eta/L0)^2)` (jets, wakes),
  `f = r/(1-r) + (1 + erf(1.8124 eta/L0))/2` (mixing); `L0 = 0.1`, wakes `L0 = 1`. Inside `|eta| < 2 L0`:
  `g = 0.02 L0` (second start: ten times that), `kap = 0.01`, `w = kap/g`; S-A: `n` = that `g`. Outside: the level-0
  edge values.
- Laminar: `max g / L < 1e-4`. Both starts turbulent and equal within the limit: scored; else "not unique",
  "laminar" or "unconverged" as SPEC section 4 orders them.
