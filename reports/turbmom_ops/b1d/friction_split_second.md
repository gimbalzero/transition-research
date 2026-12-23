# Version 1's friction miss at low Reynolds number, split a second time

*Nadia, 2026-12-23, for Clara and Ada. An attack on "What the missing shear costs in friction" in [direction_two_walls.md](direction_two_walls.md).* Clara's script `screens/low_re_shear_to_friction.py` is not read before my numbers are final. Version 1 unchanged, a control; no row.

## 1. Definitions and line, written before anything was computed

- **Bulk velocity from the shear:** channel `U_b⁺ = ∫ S⁺ (1 - y/h) dy⁺`; pipe `U_b⁺ = ∫ S⁺ (1 - y/R)² dy⁺` (from `2∫U r dr/R²`).
- **Version 1's shear:** from `S + l²S² = 1 - y/h`, `l = κ y τ̂^p (r/R)^q (1 - exp(-y⁺√τ̂/A))`, its six constants, written afresh.
- **Total miss:** friction at the simulation's Re_b, `(Re_τ'/Re_τ)² - 1`, by solving for the Re_τ' at which version 1 has that Re_b.
- **Split,** at equal Re_τ, with `e = S(version 1) - S(simulation)`, the flow's own weight, and the cut at y⁺ 40:
  1. *standing:* e of the high-Re reference, y⁺ 0 to 40;
  2. *low-Re:* e of the flow less e of the reference, y⁺ 0 to 40;
  3. *outer:* e of the flow beyond 40.
  Each is turned into friction by the same factor, total miss over the summed velocity error. The three add up exactly; the factor is printed beside its linear value -2/[(1 + n) U_b⁺], n = d ln U_b⁺/d ln Re_τ.
- **References:** channel: Lee & Moser 5186. **Pipe: El Khoury's pipe at 1000,** the highest of the same source; channel 5186 printed beside it. Version 1 always in the reference's own geometry.

| Confirmed if | |
|---|---|
| **C1** channel 150 | each part within 0.3 points of Clara's +1.7, +5.0, -3.8, and the total within 0.3 of +2.9 |
| **C2** channel 109, pipe 181 and 361 | signs +, +, - for standing, low-Re, outer; and the low-Re part larger than the whole miss |
| **C3** robustness, on channel 150 | with the cut at 30 or 60 and with a reference near 1000 or 2000: the low-Re part stays positive and larger than the whole miss, and the outer part stays negative |

- C1 failing: Clara's numbers are wrong, or mine. C2 failing on the pipe: true of the plane channel only. C3 failing: "hidden, not small" depends on the choice, and is withdrawn.
- *Rows:* version 1 at Re_τ 1000 and 2000 would sit on the open-channel row at Re_b 20000 and on the channel row at 2004. For C3 it is therefore evaluated at 1100 and 2200 against the simulations at 1000 and 2003. Over y⁺ 0 to 40 that changes the stress by at most 0.4%.

**Known before:** the totals, from the F-omega output: +2.95% (channel 150), +8.29% (channel 109); I don't remember the pipe's. Clara's three numbers. *My guess:* C1 holds, C2 holds in the channel, the pipe is open; the cut matters most for the outer part.
