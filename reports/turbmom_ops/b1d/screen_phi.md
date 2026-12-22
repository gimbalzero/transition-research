# Screen S-PHI: result

Plan: [screen_phi_plan.md](screen_phi_plan.md). Script and output: `screens/screen_phi.py`, `screens/screen_phi_output.txt`.
Screen-grade: direction only, never evidence.

| Place (judged) | Shear balance, Q ratio | Wall-normal balance, D difference |
|---|---|---|
| curved 40.5, convex | 0.98 holds | +0.02 holds |
| curved 20, convex | 1.03 holds | +0.03 holds |
| curved 40.5, concave | 0.82 open | +0.48 fails |
| curved 20, concave | 0.78 fails | +0.98 fails |
| plane Couette 986 | 0.79 fails | +0.33 fails |

**Control.** Plane channel Re_τ 2000 against 950: Q ratio 0.944, D difference +0.048. The plan's limit, "half of the holds
width", can be read as half of the full width (0.10 and 0.07: passed) or half of the one-sided width (0.05 and 0.035: missed). The
wording was mine and is ambiguous, so the stricter reading is taken: **formally the test does not decide.** The wall-normal
misses are 7 to 20 times the control shift, the shear misses 3 to 4 times.

**Post hoc** (`screens/screen_phi_posthoc.py`, written after the numbers; it decides nothing). The weak point was ε = P.
- Couette Re_τ 1976 with the simulated dissipation (ε/P = 0.92): Q ratio 0.82, D difference +0.29. The miss stays.
- Concave wall: the ε that repairs the wall-normal balance (3.6-3.8 P at r_c/H 40.5 and 20) puts the shear balance off by a factor
  1.8-1.9. No local ε repairs both.
- Convex wall at 40.5 and 20: ε/P 1.1-1.3 repairs the first and leaves the second within 12%.

**Reading (suspected, not shown).** The published local closure balances where the wall layer is mildly stabilised. It does not
balance on the concave wall or in Couette flow, the two places here where large streamwise rolls are known to carry stress. Turbulent
transport was left out of both balances, so the miss belongs to "pressure-strain plus transport by the rolls", not to the
pressure-strain alone. The stable wall under rotation (−31% in S-RSM) is a separate problem: no simulated profiles here test it.

**What follows.** The published stress model is not adopted. A new form needs something that knows about the rolls and is computed from
the mean flow, with no flow label. That is the blocker given to the inventor next.
