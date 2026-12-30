# The exact trio average on paths, and version 2.2 beside it, as a sum that closes (Oddny, 30 December 2026)
**UNJUDGED.** Ada's word, 06:19 UTC: name the pieces of 2.2's miss so that they add up exactly; no closing, no names. Program [sum.py.txt](sum.py.txt), logs at 300, 600 and 1200 time steps ([1200](sum_1200.log.txt)). Under .02 core hours. First order beyond pairs, energies given, white stirring, no mean flow. Exploration by hand with a check; no lines were written, since the only question put to the numbers is whether a sum closes.

**In short.** It closes, to 2e-4 of the miss or better in seven of eight trios and 8e-4 in the eighth, falling fourfold with each halving of the step.

    2.2's miss  =  D in the two averages  +  joint term

*D* is the piece dropped in C = G R; it belongs in the averages and nowhere else. *The joint term* is one thing: **two of the trio's three swirls share a partner.** 2.2 has no such term. On this net D is 3 to 11% of the miss with unequal losses and zero with equal ones; the joint term is nearly all. **What D is, and what the joint term is, hangs on how swirls are read;** only their sum with 2.2's own terms is a property of the flow.

## 1. The exact average, by hand
Averages at one time obey a ladder. To this order, with energies held,

    trio(first)  = Gaussian source / (sum of 3 losses)
    foursome     = [energy x trio(first), all ways] / (sum of 4 losses)                (connected part)
    trio(next)   = [foursome, one swirl made of two, all ways] / (sum of 3 losses)

Nothing is assumed, and no label occurs. Each term is a drawing with four points. There are two kinds:
- **Lines:** both extra points sit on *one* swirl of the trio: it meets a partner twice.
- **Loop:** the partner is met by *two different* swirls of the trio.

Each lines-term is, at its lowest order, one swirl's answer times two averages. So a change of an average enters in the two averages, a change of an answer in the one answer. **That is where D goes.** It follows from the expansion; it isn't a choice once each line is read as 2.2 reads it.

## 2. Reading on paths
2.2 reads each of the three lines on the fluid's path, labelled where the line starts. Let g and c be the changes of answer and average read at fixed places, g_p and c_p on paths. The path's shift alone gives the difference:

    c_p = c + shift part,      g_p = g + shift part,      and   c_p = g_p U + D

The shift parts are averages of the shift with two or three swirls and are worked out on their own (`shift`), without g_p or D. So

    exact = P + [2.2: lines with g_p and g_p U] + [D in the averages] + [Y + L]
    Y = minus the shift parts of the three lines,    L = the loop at fixed places

**Y + L is the loop read on paths.** Y is what three lines, each on its own path, take out by themselves; the trio as a whole must get it back, since carrying cancels only when all three are carried together. For very large slow waves Y and L cancel (K = -13320 P, exact -39 P, 2.2 -7 P in the earlier check).

## 3. The check: six energetic waves, all products allowed
Tetrahedron with six unequal energies. Exact side: the ladder of section 1. Loop: loop.py's formula. Lines, D, shift: each from its own formula. In parts of |P|:

| trio, loss q²/2 | 2.2's miss | D | joint (Y + L) | sum misses by |
|---|---|---|---|---|
| 012 | 1.600 | .067 | 1.665 | 2e-4 |
| 013 | .351 | .038 | .320 | 8e-4 |
| 023 | .325 | .019 | .308 | 3e-5 |
| 123 | .557 | .018 | .539 | 3e-5 |

*(Lengths of vectors, so they needn't add; the vectors do.)* With a loss alike for all D is zero, the miss is the joint term alone (.34 to 1.28), and the sum closes to 1e-4 or better.
- **D in all three memories doesn't close:** the sum then misses by 3 to 12% of the miss. So of the two ways tried in [loss_result.md](loss_result.md) the first is the right one *for this reading*, and the second isn't a piece of the exact sum.
- *Line by line, at all ages:* fixed + shift equals 2.2's answers (2e-4) and G R + D (2e-4).
- *two-curves comes back:* D starts with slope zero, and the second slope of its trace is the sum over partners of (loss of m - loss of k) x energy received, their (3), to within .2% at age .0002 ([log](sum_slope.log.txt)). Their second part, pressure stronger than Gaussian, is of higher order here, as they say.

## 4. Ada's first caution: the pieces hang on the reading
The same 2.2-like form (C = G R) read at *fixed places* also has a closing sum, miss = D there + L:

| trio, loss q²/2 | D, fixed places | D, paths | loop, fixed places | joint, paths |
|---|---|---|---|---|
| 012 | 0.527 | 0.067 | 1.242 | 1.665 |
| 013 | 0.240 | 0.038 | 0.226 | 0.320 |
| 023 | 0.206 | 0.019 | 0.097 | 0.308 |
| 123 | 0.283 | 0.018 | 0.104 | 0.539 |
So "the piece dropped in C = G R" isn't one thing. Names hang on it too: at fixed places no loop term ever contains the trio before its last event, so L reads as "the trio is born from a foursome, not from Gaussian pairs"; on paths the same term shows as "two swirls share a partner while the trio lasts". **My earlier list of four other assumptions (answers multiplied, Gaussian source, foursomes at the start, viscous terms on paths) named one term four times.** The label at the *later* time, the third choice, isn't computed.

## 5. What this says about 2.2
1. At this order 2.2 leaves out exactly two things: D, and the joint term.
2. With where D goes settled, the judged numbers for the eight crowds read: D is 6 to 26% of 2.2's miss, and what is left, 90 to 114% of it, is the joint term.
3. So the assumption that breaks, at this order, is **that the three swirls of a trio have no partner in common.** The loss doesn't break something else in 2.2: unequal losses add D, which is small there, and change the size of the joint term.

**Not:** a repair (the joint term is the corrected coupling, whose cost and safety are the old trouble, [labelled_copies.md](labelled_copies.md)); real strength, shear, walls; that a closure with the joint term would be better at real strength.

## 6. Choices
The reading (paths labelled at the earlier time, 2.2's own); energies held; the net. Nothing else is chosen: the exact side has no reading in it.
