# Version 1's friction miss at low Reynolds number, split a second time

*Nadia, 2026-12-23, for Clara and Ada. An attack on "What the missing shear costs in friction" in [direction_two_walls.md](direction_two_walls.md).* Clara's script `screens/low_re_shear_to_friction.py` is not read before my numbers are final. Version 1 unchanged, a control; no row.

> **Audited by Miriam: UPHELD WITH LIMITS for the low-Reynolds-number part, not upheld for the rest** ([report](../judge/friction_split_audit.md)). Corrected to it the same day; the audited text is 4fde12f. **What may be claimed, in the judge's words:**
> - (a) "With the cut at y+ 30 to 60, version 1's near-wall shear deficit beyond its high-Re error costs about +5 (+-1, source shift only) in C_f at channel 150, more than the whole +3; about +10 at channel 109 and +6 to +7 at pipe 181. At pipe 361 it is not resolved."
> - (b) "For those cuts the remainder is -1.4 to -2.6. It depends on the cut and on how the outer flow is matched."
> - (c) "Removing only this near-wall part, with all else unchanged, would leave friction roughly 1 to 2.5% low. Whether the remainder is a constant-stress shape error or a low-Re effect is open."
>
> **Not to be claimed:** "whatever the cut"; "exact" without the definitions; "must"; that two repairs are needed together; that S-DAMP-4 confirms it; a cause; anything about annuli or scored rows. The split describes version 1's own errors. It is a diagnostic, not a target: the remainder may not be aimed at or compensated.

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

[Script](screens/friction_split_second.py), [output](screens/friction_split_second_output.txt). Line at c6d87fc, numbers at 3e2bc9f, both before Clara's script was opened. *What git can show:* line and numbers were committed 14 seconds apart (16:29:08, 16:29:22), so it shows their order, not that the line came before the computing. Friction error of version 1, points:

| Flow | standing | **low-Re** | outer | whole |
|---|---|---|---|---|
| **channel 150** | +1.50 | **+5.32** | -3.87 | +2.95 |
| *Clara* | +1.7 | +5.0 | -3.8 | +2.9 |
| channel 109 | +1.58 | **+10.62** | -3.90 | +8.29 |
| pipe 181 | +1.90 | **+6.58** | -3.83 | +4.64 |
| pipe 361 | +1.69 | **+1.37** | -3.70 | -0.64 |

- **C1: not confirmed, by 0.02.** Her low-Re part is 0.32 below mine, the limit was 0.3. The other two parts and the whole agree.
  **The cause is a definition, not an error.** She carries the standing error over as a *ratio* of shears, I as a *difference*. With her definition and her linear factor my code gives +1.66, +5.00, -3.78: her numbers within 0.03. My line should have fixed that choice. **C1 stays recorded as missed;** the explanation came afterwards. The arithmetic is replicated, the claim isn't "confirmed".
- **C2: holds** in the channel at 109 and in both pipes, another laboratory and geometry. At pipe 361 it says little: the whole is negative there, so "larger than the whole" is no test.
- **C3: holds** for all nine combinations of cut and reference, all chosen beforehand between y⁺ 30 and 60.

## 3. What the attack leaves

**Stands, for cuts at y⁺ 30 to 60: the missing low-Re rise costs about 5% at channel 150,** 4.6 to 5.5, more than the whole miss. The judge went further out: 4.3 to 5.5 for cuts of 15 to 100, 3.5 over the full height. At channel 109 and pipe 181 the part isn't above the whole for every cut.

**Doesn't stand as a number: "-3.8 beyond y⁺ 40".** It depends on the cut, together with the standing part:

| Cut at y⁺ | standing | low-Re | outer | standing and outer together |
|---|---|---|---|---|
| 30 | +2.26 | +5.53 | -4.85 | -2.59 |
| 40 | +1.50 | +5.32 | -3.87 | -2.37 |
| 60 | +0.31 | +4.91 | -2.27 | -1.96 |

- With the references near 1000 and 2000 as well the standing part runs from +0.3 to +2.8. Between y⁺ 30 and 60 version 1's shear passes from too small to too large, so the cut decides what goes where.
- The sum of the two, "everything else", is -2.0 to -2.6 here. **It holds for these cuts only.** The judge finds -1.3 at a cut of 15, -1.5 at 100 and -0.5 over the full height.
- *Withdrawn:* that this sum is nearly the same in all four flows and therefore supports a repair of two things together. The likeness is partly built in, since one reference curve is only reweighted, and it goes away at other cuts (channel 109: +0.9 at 15, -0.1 at 100).
- **Whether the remainder is an error of shape or itself a low-Reynolds-number effect is open.** I had listed that as not checked. At its high-Re references version 1's whole error is only -0.1% (channel) and -1.0% (pipe), so much of the remainder appears only at low Reynolds number (judge).

**Uncertainty nobody had printed.** A source off by 0.017 in ln S⁺ over y⁺ 10 to 40, the scatter found between codes near 182, moves the low-Re part by **1.0 to 1.1 points.** It is one assumed shift: the reference's own error, the heights below y⁺ 10 and the definition aren't in it. With the whole fixed, it moves the remainder by as much the other way. So +5 is +5 ± 1 at channel 150, and at pipe 361 the part (+1.4) is barely larger than its error. Both low channels are one laboratory's.

**At pipe 361 version 1's friction is right to 0.6% because two errors cancel.** A small friction error is no sign of a right wall layer there.

*Not checked:* channel 182 and 550 (left alone, as asked); the simulations at their sources.
**Replay:** Iwamoto's two channel files aren't in the repository (the database's terms), so the numbers for channel 109 and 150 can't be replayed from it alone. Their checksums are in `screens/p2_lines.py`.
**Row guard, a fault of mine, found by the judge.** The first script searched up to 1.25 Re_τ. For channel 150 the end of that range, 188.1, lies 0.95% from channel row 0, and the guard was shown only start and answer. Nothing at that point was printed or used.
Now the search stays within 1% of a linear estimate, and every evaluation, the ends and the high-Re references included, goes through the guard before it is computed: 255 comparisons, none closer than 5.4% to a row. **No printed number changed.**
**Count:** version 1 as control on four flows (channel 150, 109, pipe 181, 361), and near-wall shear only at four references (channel 5186, 1100, 2200; pipe 1000).
