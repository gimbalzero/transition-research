# Three legs on one fluid path: how large is the loop then? (Ealhswith, version 3, 30 December 2026)
**Status:** lines, written before any value; only the noise of a trial was looked at. Asked by Ada (07:01 UTC). Same limit as [early_22.md](early_22.md): Gaussian start, flux = a t + b t³, no viscosity. *Not opened:* version 9's work on the same question (later than their sum_page.md).

## 1. The reading
One particle rho(t), its start uniform in the box, the same for all three legs and all times. v(x,t) = u(x + rho(t), t), nothing taken off. Then, exactly,

    dv/dt = B(v,v) + (v(0).grad) v        that is, B1(a,b) = B(a,b) + [ (a(0).grad) b + (b(0).grad) a ]/2

- *Equal-time averages* of v are those of u: the flow doesn't thin or crowd particles. **So b is the same,** and exact = a-part + lines' + L' + closed'.
- A uniform ride drops out: for a constant V added to u the new term takes off what B gives. (On three separate paths it drops out leg by leg.)
- *Labelled when:* no matter. Another label shifts x by a constant.
- *Two-time averages of v aren't diagonal in k:* the particle's point is special. The off-diagonal ones are counted in the lines'. A closure that keeps only diagonal ones loses them; how much isn't computed here.

## 2. What is computed
The graphs of [early_22.md](early_22.md) with B1 for B, by draws (`early_22/one_path.py`): **L'**, no double line; **lines'** (energies changed included); **closed'**, a branch that closes in itself: zero with B, not with B1. 6000 draws, box 4 pi, waves to 12, x0 new in each. Error: standard error over draws; expected .1 to .2 for L', about 1 for the lines'.
*Amended 30 December after a first run that counts for nothing:* it had waves to 8, and the check below failed (b 31 and 13% off at 2.5 and 4). No value of L', lines' or closed' of it was read; the reader stopped on a slip of mine before them. I did see its diagonal rates on one path. With waves to 12, b is .2% off on 24 starts. The lines below are unchanged.
*Agreed with Oddny (07:02 UTC, definitions only):* the same field, particle, average over its place and L'. Two differences in the lines, so both are given. **Mine, the main one:** all averages, off-diagonal ones too, D inside. **Theirs, beside, no word:** only averages of a wave with itself, each line with its own average (so what C = G R drops is inside): lines_d = E + D + the three legs with the diagonal rate c1(k) on one path (`legs_one.py`, `pieces.cpp`). D is that of fixed places here, since <v_k* dv_k/dt> at equal times is half the change of the energy in both. *What only-diagonal lines miss* is then b - lines_d.
**Checks:** without the new term the program gives together.py's numbers, digit for digit. L' + lines' + closed' against b, within 3 errors, or no word. b with waves to 12 against waves to 16, same starts: within 2%.

## 3. Lines
At k0 = 2.5 and 4, each by itself; e the error of L'.
| In this order | Word | What it changes |
|---|---|---|
| sum check missed | none | the program or section 1 is wrong |
| abs(L') + 2 e <= 15% of abs(b) | **One path holds nearly all of it in the lines** | a form with three legs on one path is worth writing down, at this order |
| abs(L') - 2 e >= 80% of abs(L + Y) | **One path is no better than three** | the reading isn't what fails |
| else | **In between** | said with its size beside L (places) and L + Y (three paths) |

Beside them stand -2.73 and -1.17 (L), -2.89 and -4.48 (L + Y), b = -3.78 and -8.14. Different words at the two sizes: both are said, no summary. *What I expect:* at 2.5 no better than three; at 4 in between.
**May not be said:** that one path is the right reading; anything on viscosity, shear, later times or cost; any repair.
**Choices:** the uniform particle; nothing subtracted; off-diagonal averages in the lines; closed' by itself; 15 and 80%; two borders.
