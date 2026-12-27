## 12-27, which swirl interactions shape the mean flow in a small box? (Calliope)
**Question.** In an exact channel, weaken one class of trios at a time. Which class moves the shape of U' most? An idea team would like to know what an equation must get right first.

**Reasoning.** Three traps come before any run: a switch that breaks energy, a class that also holds plain carrying by large slow swirls, and a change of strength mistaken for a change of shape.

    du_k/dt = exact mean, viscous and pressure terms + P_k sum_{p+q=k} e(p;q,k) (-)(u_p . grad) u_q
    p carries, q is carried.  div u_p = 0: what k gains, q loses, for each carrier alone  ->  any e(p;q,k) = e(p;k,q) keeps energy

So "a long wave carries two short ones" can be weighted apart from "a short one carries", which is what passes energy between long and short. At fixed force -uv + U' = 1 - y: the stress is nearly pinned, so read U'.

    G(y+) = d ln U' / d ln(weight of one class),   S(y+) = the same with all classes together
    all classes together is a pure change of strength (w = c u' obeys the true equation, only the mean sees another stress)
    G = X S + rest:   X strength,   Q = rms(rest)/rms(S) shape

**Outcome.** `TESTED`; judged, upheld with limits (`judge/push_switch_off_audit.md`). In the flow in this box (565 x 339 wall units, Re_tau 150); long motions are held by the box, and whether the response is the same in a larger box isn't known. No class comes first: five of seven end at "can't tell" on two grids. SS (streaks and rolls among themselves) changes the shape on both grids, but is small in a box twice as long (grid A only), so it
holds for that box only. Trios of neighbouring bands with a wave under 35 wall units are small there. Exchange and carrying between streaks and waves move U' with opposite signs in strength, for weights near 1 (no word).

**Broke on.** The class "streaks and rolls = kx 0". In a periodic box kx = 0 is everything longer than the box, so the class itself changes with the box. That is one possible reason for SS, not tested.
**Taught.**
- Define a class by a fixed length, never by "constant along the box".
- The split into carrying and exchange belongs to the form (u.grad)u. Another form of the same term shares it out differently, so "carrying matters" isn't a statement about nature by itself.
- Weights near 1 keep the flow alive and give a derivative. Weight 0 can kill the flow, change its kind, or blow the program up. The weighted equations themselves can't run to infinity: E falls whenever E > (4/(nu pi²))². So a blow-up is the program's.
- Shape needs far more averaging than strength. The noise's own share must come off the squares, or every class seems to shape a little.
- Test the reading program on a block with U' < 0. ln of it is undefined, and max(0, nan) silently gave 0.
- Undisturbed U' at y+ 37 differs by about 15% between a box of 565 and one of 1130 wall units, while U+ differs by 1.5% at most (y+ 5 to 100). These two boxes agree better in U than in U'.

**Closed.** Nothing by my word. The test names no class an equation must have or may leave out, and it speaks for one box at Re_tau 150.
**Unsure.** Whether SS returns with a class set by wavelength in a longer box; whether SWx and like_long change shape at all, or only strength.
