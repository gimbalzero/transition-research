# Two tests of Waldrada's ride argument (Frauke, 28 December 2026)
**Status: both tests run and finished. A: p = .96 (stress), .95 to .96 (energy): "as scaled" by the frozen line. 0: no net force, but a false local force. Unjudged, one hand, PROVISIONAL.**
Test B not run. No amendment from the judge had reached me when the results came in.

## Lines
Waldrada's, copied from `pairs-high-speed/page.md` (262336f):
> **0. Drag** (minutes): made-up sheared state, pairs' own C and G, force on a uniform slip. Not dragging: section 1 stands.
> **A. Given ride** (under an hour): `many-waves` size 4, loop closed, gradient and viscosity fixed, uniform ride in x and z, V = 0, 1, 2, 4, 8 of the swirls' rms without ride. p = d ln(stress)/d ln V from 4 to 8. Exact: 0. *Line:* p >= .7 as scaled; p <= .3 my balance is dead; between, no decision.

**Fault:** I did not write a line of my own for test 0 into this page before running. So 0 is reported as measurements, against no line of mine.

## A. Given ride
By hand: a zero-wavenumber wave of constant amplitude V_i couples to wave k as -i(k.V)u_k, so Sig_k gains -k_i k_j V_ij G_k and D_k gains +k_i k_j V_ij C_k. Chosen: rms of the ride vector in units of sqrt(<|u|^2>) of pairs at V = 0, V_x^2 = V_z^2; another convention rescales V, not the large-V power.

| V | 0 | 1 | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|---|
| S, stirred: -<uv> | .877 | 2.250 | 3.988 | 7.515 | 14.60 | 28.77 |
| S: energy <\|u\|^2> | 16.12 | 39.48 | 69.22 | 129.5 | 250.6 | 493.0 |
| S: fed / held | .0581 | .0585 | .0585 | .0585 | .0585 | .0585 |
| U, stirring .00005: -<uv> | .779 | 2.039 | 3.627 | 6.848 | 13.32 | – |
| U, unstirred: -<uv> | .778 | 2.036 | 3.622 | 6.839 | 13.30 | – |

- **p (4 to 8):** stress .958 (S), .959 (both U); energy .952 (S), .959 (U). Fed/held: 0.000. Step halved or last age doubled: p moves by .0002 at most.
- Local p keeps rising: .83, .91, .96, then .98 (8 to 16, S, step not checked). As it must if the large-V equation L R + R L^H + T(R)/V = 0 (stirring dropped) has a solution R ∝ V. In this model it appears to.
- **Exact answer: no change.** At a ride equal to the swirls' own rms, pairs already give 2.6 times the stress.
- **Two answers.** U at .00005 also has a near-linear state (-<uv> = .0038 at V = 1, 4, 8; p = .000): all positive, so admissible. The p above is the branch continued from V = 0. In S a start from the linear state gave no admissible answer (V = 1, 8 unsettled; V = 4 negative energies).

**Checks.** V = 0 gives the committed pair stresses (S .87744, U .77894, unstirred .7775). Exchange sums to zero (1e-15), balance within .3%, continued answers positive.
**Must-fail control** (exact flow, draws, S, a fixed random ride in each of 16 copies): -<uv> = .807, .809, .809, .817 (2s .011) at V = 0, 1, 4, 8. No change.
**One-trio check: only near.** Equal legs keep .931, .806, .601 at V = .5, 1, 2, not the recorded .913, .767, .550; legs with ride variances (1, 1, 2)V^2 give .912, .767, .553. I did not find the record's geometry.

## 0. Drag
**By hand.** A slip reaches the long wave only as the divergence of a flux (factor kappa), and v = 0 at the walls: the force summed over the height is exactly zero, in pairs too. A uniform slip a shifts wave p by -i(p.a), and pairs then give
  d<u_p u_p^H> = i(p.a) M_p,  M_p = int (C G^H - G C^H) da.
Exact: 0. M = 0 if C = G R. In homogeneous shear p and -p cancel. Between walls they need not: a local force -d/dy d<u v>.

**By program** (`test0.py`; pairs' own settled C and G, size 4, S):
- Slip along x: force per unit slip **-.103 cos(2y)**: against the slip at the walls, along it at mid-height. Along z: **+.103 cos(2y)**, the opposite. Mean over height: 1e-17.
- A slip of one rms speed changes the local <uv> by up to 24% of the mean stress. Largest flux changes per unit slip: ww .46, uu .21 (x); uw .11 (z).
- Through Sig of a very long wave (|kappa| = .02, .01, .005): into the uniform mode -.0019, -.0005, -.0001 (falls as kappa^2, as eddy viscosity must); into cos 2y it stays at ∓.0728 (formula .07282). Step halved: .07289.
- **Unsheared** (S = 0): nothing, as expected.

**What this does to section 1.** "Not dragging" is true of the total only. There is a false local force, a drag for streamwise slips near the walls and a *push* for spanwise ones. One made-up state, 20 waves: it gives no power law of slip against wall distance, so it neither saves nor sinks section 1.

## Not checked
A second code or hand; sizes above 4; other V = 0 starts; V = 16 step; a wall; more waves. The ride here is one velocity for the whole box; near a wall it isn't.

## Files
`*.py.txt`, `*.log.txt`. Put `many-waves/programs/build.py.txt` and `many-waves/run/{mw,pairs,exact,pk.c,ex.c}` beside them without `.txt`; build `libpk.so` from `pk.c`. `testA.py S 0 base 1 1` (also U5, U0), then `ladder.py`, `checks.py`. `checks.log` ends in a crash: unstirred U's linear start is the zero state.

---
## Lab book entry
### A given ride and a uniform slip in the pair closure (Frauke, 28 December 2026)
**Question.** Does the pair closure change its answer under a ride that changes nothing, and does it push on a uniform slip?
**Reasoning.** A ride k_i k_j V_ij drops out of the linear balance identically, so it acts only by cutting the exchange; if the stress is then held by exchange of size R^2/V, R ∝ V. A slip: d<u u^H> = i(p.a) int(C G^H - G C^H).
**Outcome.** Stress and energy grow as V^.96 (exact: V^0); exact flow unchanged. No net force on a slip; a local false force ∝ cos 2y, zero unsheared.
**Label.** PROVISIONAL, one hand, size 4, made-up stirring.
**What broke.** "A given ride may leave this model's answers nearly alone."
**What it taught.** (1) The balance's stress ∝ V holds, with fixed viscosity. (2) The closure has a second, near-linear answer in stirred flow, so "which solution" is a live choice. (3) Momentum protects the total force, not the local one.
