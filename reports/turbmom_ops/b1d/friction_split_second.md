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

## 2. Outcome

[Script](screens/friction_split_second.py), [output](screens/friction_split_second_output.txt). Line at c6d87fc, numbers at 3e2bc9f, both before Clara's script was opened. Friction error of version 1, points:

| Flow | standing | **low-Re** | outer | whole |
|---|---|---|---|---|
| **channel 150** | +1.50 | **+5.32** | -3.87 | +2.95 |
| *Clara* | +1.7 | +5.0 | -3.8 | +2.9 |
| channel 109 | +1.58 | **+10.62** | -3.90 | +8.29 |
| pipe 181 | +1.90 | **+6.58** | -3.83 | +4.64 |
| pipe 361 | +1.69 | **+1.37** | -3.70 | -0.64 |

- **C1: not confirmed, by 0.02.** Her low-Re part is 0.32 below mine, the limit was 0.3. The other two parts and the whole agree.
  **The cause is a definition, not an error.** She carries the standing error over as a *ratio* of shears, I as a *difference*. With her definition and her linear factor my code gives +1.66, +5.00, -3.78: her numbers within 0.03. My line should have fixed that choice.
- **C2: holds** in the channel at 109 and in both pipes, another laboratory and geometry. At pipe 361 it says little: the whole is negative there, so "larger than the whole" is no test.
- **C3: holds** for all nine combinations of cut and reference.

## 3. What the attack leaves

**Stands: the missing low-Re rise costs about 5% at channel 150,** 4.6 to 5.5 over cuts, references and definitions, and it is larger than the whole miss.

**Doesn't stand as a number: "-3.8 beyond y⁺ 40".** It depends on the cut, together with the standing part:

| Cut at y⁺ | standing | low-Re | outer | standing and outer together |
|---|---|---|---|---|
| 30 | +2.26 | +5.53 | -4.85 | -2.59 |
| 40 | +1.50 | +5.32 | -3.87 | -2.37 |
| 60 | +0.31 | +4.91 | -2.27 | -1.96 |

- With the references near 1000 and 2000 as well the standing part runs from +0.3 to +2.8. Between y⁺ 30 and 60 version 1's shear passes from too small to too large, so the cut decides what goes where.
- **What hides the fault is the sum of the two, about -2 to -2.6,** not -3.8. I would quote it that way: *low Reynolds number +5, everything else -2, whole +3.*
- That sum is nearly the same in all four flows: -2.4, -2.3, -1.9, -2.0 (cut 40). So a repair of the low-Re part alone leaves friction about 2% low in each. This supports Clara's second conclusion and doesn't depend on the split between wall and outer part.

**Uncertainty nobody had printed.** A source off by 0.017 in ln S⁺ over y⁺ 10 to 40, the scatter found between codes near 182, moves the low-Re part by **1.0 to 1.1 points.** So +5 is +5 ± 1 at channel 150, and at pipe 361 the part (+1.4) is barely larger than its error. Both low channels are one laboratory's.

**At pipe 361 version 1's friction is right to 0.6% because two errors cancel.** A small friction error is no sign of a right wall layer there.

*Not checked:* channel 182 and 550 (left alone, as asked); whether the part beyond y⁺ 40 is itself a low-Reynolds-number effect: it wasn't split against a reference. No judge has seen this.
**Count:** version 1 as control on four flows (channel 150, 109, pipe 181, 361), and near-wall shear only at four references (channel 5186, 1100, 2200; pipe 1000).
