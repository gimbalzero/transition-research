# Backward-facing step, DNS at Re_h 5100 (Le, Moin & Kim 1997): mean and Reynolds-stress profiles, budgets

**Source.** H. Le, P. Moin & J. Kim, "Direct numerical simulation of turbulent flow over a backward-facing step",
J. Fluid Mech. 330, 349-374 (1997), doi:10.1017/S0022112096003941 (not read here, not redistributed). Data: ERCOFTAC
Classic Collection, case 031 "Backward-Facing Step, DNS by Le and Moin",
http://cfd.mace.manchester.ac.uk/ercoftac/doku.php?id=cases:case031. Terms (database home page): "The database is
open to all fluid dynamicists worldwide. Obviously if you use the data from any case in publications you should
reference the original authors' work." No other licence is stated.

**Provenance.** Downloaded 2026-12-12 UTC by an unauthenticated HTTP GET of
`.../lib/exe/fetch.php?media=cdata:case031:bwst-allfiles.zip`: 215,860 bytes, sha256
766a439ac6058470931cf61023ed306a3a5d85c095e7eb6792101891b0ca5a2a. The `.dat` files are the zip members,
byte-identical. The zip's `readme.txt` is kept as `README_source.txt`.

**Flow.**
- Inlet: Spalart's boundary layer at Re_θ 667 with random fluctuations.
- Step height h; heights 5h before and 6h after the step (expansion ratio 1.20).
- Re_h = U0 h/ν = 5100, with U0 the mean inlet free-stream velocity.
- Domain: 10h of entry and 20h after the step, span 4h, 770 × 194 × 66 points.
- Reattachment x_R ≈ 6.28 h (Le et al. 1997; the case page gives 6h).

**Files.**

| File | Content |
|---|---|
| `x-nnn.dat` | y/h, U, V, u′, v′, w′ (rms), u′v′, all over U0 and U0². nnn = 181, 360, 411, 513, 641, 744 is x/h = −3, 4, 6, 10, 15, 19. y/h is measured from the bottom wall at that station; cell centres, so the last row is 0.06h below the top wall |
| `rs11-, rs22-, rs33-, rs12-, rskk-nnn.dat` | budgets of u′u′, v′v′, w′w′, u′v′ and k (over U0³/h); the column meanings are in each header |
| `stat-inf.dat` | per station: δ_99.9, δ*, θ, H, G; U_e, u_τ, C_f, C_p (reference at x/h −5); Re_δ*, Re_θ, Re_τ |
| `read_lmk.py` | reader: `profile(nnn)`, `stat_info()` |
| `check_lmk.py` / `.log` | checks (below) |

**Checks** (`check_lmk.log`):
- ∫U dy = 4.741-4.748 at all six stations (0.15%), so the flow rate is conserved.
- θ and δ* recomputed up to the U-maximum point agree with `stat-inf.dat` to within 2-6%. The file's edge definition
  is δ_99.9, which differs a little.
- C_f < 0 at x/h 4 and 6 (inside the bubble) and > 0 elsewhere.
- In the separated layer the stress peak is resolved: −u′v′_pk/U0² is 0.0115 at x/h 4 (y/h 0.74) and 0.0110 at
  x/h 6 (y/h 0.61), with 86 and 81 points above the half level. The Driver & Seegmiller LDV has 3-10.

**Uses and limits.**
- A resolved step stress field, at low Re (Re_θ 667 at the inlet).
- Only **two stations lie inside the separated layer** (x/h 4 and 6, the latter near reattachment).
- It is a resolution check for the step layer in D53 and auditions 12-13. Any use needs the choice declared first.

**Consequence for scoring.** None. The step row's targets stay with Driver & Seegmiller.
