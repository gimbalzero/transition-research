# LOOPA1: what the triad interactions say the hand-over event is (derivation and frozen self-checks)

Sandbox line A, 2026-12-13. Screen-grade. Written and pushed before `la_kernel.py` / `fpA1_isotropic_checks.py`
exist. This step uses **isotropic-turbulence theory only**: no shear-flow number enters and none is scored. It tests
my reading of the borrowed closure before that closure is used on shear (LOOPA2).

Source read (pages 2387-2388, equations 14-29): Yoshida, Ishihara & Kaneda (2003), Phys. Fluids 15, 2385, open copy
at the Tsukuba repository (register row `YoshidaIshiharaKaneda2003`). Their equations (14), (18), (19) are the
single-time energy equation of Kaneda's Lagrangian renormalised approximation (LRA); (16), (23) the response
equation; (25) `Q(k,t,s) = G(k,t,s) Q(k,s,s)`; (27)-(29) the inertial range, `K_o = 1.72`.

## Derivation

**Step 1 (borrowed, exact inside the closure).** With `P_iab(k) = k_a P_ib + k_b P_ia`, `k = p + q`, eq. (19) gives
for the nonlinear part of `dQ_ij(k)/dt`

    gain  = theta_kpq * (1/2) [P_iab(k) P_jcd(k) + (i<->j)] Q_ac(p) Q_bd(q)
    loss  = theta_kpq * [P_iab(k) P_ade(p) Q_bd(q) Q_ej(k) + (i<->j)]

integrated over `p`, where, by (25) and slow variation of the single-time spectra over a response time
(**closure assumption C1**, the paper's A-3), the three time integrals in (19) all become
`theta_kpq = integral_0^inf G(k,tau) G(p,tau) G(q,tau) d tau`. This is the form of the eddy-damped quasi-normal
closure (EDQNM); only `theta` differs between the closures.

**Step 2 (isotropic reduction, to be machine-checked).** For `Q_ij = Qhat P_ij`, `E = 4 pi k^2 Qhat`, the traces are
`gain_ii = theta G_geo Qhat(p) Qhat(q)`, `loss_ii = 2 theta L_geo Qhat(q) Qhat(k)` with
`L_geo(k;p,q) = P_iab(k) P_ade(p) P_bd(q) P_ie(k) = 2 k p (x y + z^3)` and `G_geo = L_geo(k;p,q) + L_geo(k;q,p)`,
where `x, y, z` are the cosines of the interior angles opposite `k, p, q`. Hence the textbook transfer

    T(k) = double integral over triangles dp dq  theta_kpq (a_kpq / q) E(q) [k^2 E(p) - p^2 E(k)],   a_kpq = x y + z^3.

**Step 3 (exact consequence of Step 2: the pair-exchange form).** `a_kpq` and `theta_kpq` are symmetric under
`k <-> p` at fixed `q`. So the transfer is, term by term, a sum of two-body exchanges: with the third leg `q` acting
only as a **catalyst** (its energy sets the rate, and is not changed by this term), energy passes from `p` to `k` at
the rate `theta a E(q) k^2 / q` per unit `E(p)`, and from `k` to `p` at `theta a E(q) p^2 / q` per unit `E(k)`. Summing
`T` over the three legs of every triangle, every such flow appears once as a loss and once as a gain: detailed energy
conservation. Three consequences, none of them an assumption:
- (3a) The loss term of the closure, read as a "replacement", is **not forward-only**: for every catalyst the same
  coefficient moves energy from `p` to `k` and from `k` to `p`. The net flow is proportional to the difference of
  the modal energy densities `E/k^2` (a diffusion in mode space), so net transfer is to smaller sizes only because
  the modal density falls with `k`.
- (3b) The rate is **signed**: `a < 0` for some triangles (expected from the two-dimensional triad: when the
  catalyst is the middle-sized leg). Where `a < 0` the exchange is anti-diffusive and cannot be read as a
  replacement event with a probability.
- (3c) The daughter's direction is **not isotropic**: the daughter wave vector is `k = p + q`, at the angle
  `cos(beta) = z` to the parent. Catalysts much larger in size than the parent (`q << p`) move it by a small step in
  size and direction.

**Step 4 (the event kernel; closure assumption C2).** Take the catalyst spectrum to be the inertial-range one at
every size, `E(q) = K_o eps^(2/3) q^(-5/3)` (C2; the same kind of assumption as LOOP13's rate applied at the energy
peak), and `theta = eps^(-1/3) p^(-2/3) Theta(rho, 1, s)` with `rho = k/p`, `s = q/p`,
`Theta = integral_0^inf g(rho^(2/3) t) g(t) g(s^(2/3) t) dt`, `g` the LRA response function. Then energy at size `p`
moves to `k = rho p` at the signed rate

    eps^(1/3) p^(2/3) W d(ln rho) dz,    W(rho, z) = K_o Theta a rho^4 s^(-11/3),   s^2 = 1 + rho^2 - 2 rho z,

equivalently, per catalyst vector `s = q/p` (polar angle `gamma` from the parent, `rho^2 = 1 + s^2 + 2 s cos gamma`):
`K_o Theta a rho s^(-2/3) d(ln s) d(cos gamma)`. With energy per `ln k` equal to `K_o k^(-2/3)` the gross upward and
downward fluxes through any size are `F+ = K_o * integral_{rho>1} W ln(rho)` and `F- = K_o * integral_{rho<1} W |ln rho|`.

**Step 5 (constants).** `g` solves the response equation (23) reduced as in LOOP9: `g' = -h g`,
`h(xi) = c (K_o/4) integral x^(-1/3) A(x) I(xi x^(2/3)) dx`. LOOP9 found that its reduction (`c = 1`) did not match
the paper's figure 1 and `c = 2` did, with the factor untraced. My own reduction of (23) again gives `c = 1`. The
flux condition is an independent test: since `g` depends on `c K_o` only through `g(xi) = ghat(sqrt(c K_o) xi)`, the
condition `F+ - F- = eps` gives `K_o` proportional to `c^(1/3)`, so exactly one of `c = 1, 2` can return the paper's 1.72.

## Frozen self-checks (all computed in `fpA1_isotropic_checks.py`)

- S1. Step 2 identities at 200 random triangles (tensor contraction against `2kp(xy + z^3)`): relative error < 1e-10.
- S2. Integrator test on EDQNM, where `Theta = 1/(mu (rho^(2/3) + 1 + s^(2/3)))`, `mu = lam sqrt(3 K_o/4)`: with
  `K_o = 1.4` and `lam = 0.218 K_o^(3/2)` (Andre & Lesieur 1977, quoted from memory, not re-read) the net flux
  must be `eps` within 3%. If this fails the integrator or my memory of the number is wrong; it is reported and S3
  is then the only check of the integrator.
- S3. LRA: solve `F+ - F- = eps` for `K_o` with `c = 1` and with `c = 2`. PASS if exactly one lies within 2% of 1.72.
  That `c` is used from here on. If neither does, my reading of the LRA energy equation is unverified; LOOPA2 then
  uses EDQNM's `Theta` with `mu` fixed by `K_o = 1.72` through S2, and says so.
- S4. The `g` for the selected `c` against the values read from the paper's figure in LOOP9 (0.817, 0.513, 0.273,
  0.132 at `xi = 0.52, 1.02, 1.52, 2.02`): each within 0.02.
- S5. Convergence: doubling every grid changes `K_o` by less than 0.5%.

## Reported, not scored (these are the derivation's numbers, there is no target for them)

`F+` and `F-` in units of `eps`, split by the sign of `a`; the share of the gross exchange that is backward; the net
loss rate `eta0 = integral W` as a function of a lower cut `chi` on the catalyst size `s` (it must diverge as
`chi^(-2/3)` while the fluxes converge: small steps are a diffusion, not a replacement); the mean and spread of the
jump `ln rho` and of the turning angle; the eddy-viscosity limit; the region of negative `a`.

Already seen: `K_o = 1.72`, the figure-1 readings, LOOP9's two `I` values, LOOP13's failure numbers (replayed today
from the committed script: growth 0.0384, `P/eps` 1.254, shear-stress share 0.095; log `fp18_replay.log`).
