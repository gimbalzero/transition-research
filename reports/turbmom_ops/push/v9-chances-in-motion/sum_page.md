# The exact trio average on paths, and version 2.2 beside it, as a sum that closes (Oddny, 30 December 2026)
**JUDGED: SOUND WITH LIMITS; my name for the remainder NOT UPHELD** (Thorunn, [report](../../judge/v9_sum_derivation.md)); corrected as asked, section 7. Ada's word, 06:19 UTC: name the pieces of 2.2's miss so that they add up exactly; no closing, no names. Program [sum.py.txt](sum.py.txt), logs at 300, 600 and 1200 time steps ([1200](sum_1200.log.txt)). Under .02 core hours. First order beyond pairs, every wave's second moments held (all of them, not only its energy, which takes tuned stirring), white stirring, no mean flow. Exploration by hand with a check; no lines were written, since the only question put to the numbers is whether a sum closes.

**In short.** It closes, to 2e-4 of the miss or better in seven of eight trios and 8e-4 in the eighth, falling fourfold with each halving of the step.

    2.2's miss  =  D in the two averages  +  remainder,      remainder = L + Y

*D* is the piece dropped in C = G R. *L* is the loop at fixed places: two of the trio's three swirls share a partner. *Y* is what each of the three lines, read on its own path, takes out by the path's shift; it is made of each swirl's own partners. On this net D is 3 to 11% of the miss with unequal losses and zero with equal ones. **Neither L nor Y is generally the small one, and the remainder isn't traced to one mechanism.** How large each piece is hangs on how swirls are read.

## 1. The exact average, by hand
Averages at one time obey a ladder. To this order, with energies held,

    trio(first)  = Gaussian source / (sum of 3 losses)
    foursome     = [energy x trio(first), all ways] / (sum of 4 losses)                (connected part)
    trio(next)   = [foursome, one swirl made of two, all ways] / (sum of 3 losses)

Nothing is assumed, and no label occurs. Each term is a drawing with four points. There are two kinds:
- **Lines:** both extra points sit on *one* swirl of the trio: it meets a partner twice.
- **Loop:** the partner is met by *two different* swirls of the trio.

Each lines-term is, at its lowest order, one swirl's answer times two averages. So a change of an average enters in the two averages, a change of an answer in the one answer. **That is where D goes,** by its definition as the average's own correction, since the path answer is exact at this order.

## 2. Reading on paths
2.2 reads each of the three lines on the fluid's path, labelled where the line starts. Let g and c be the changes of answer and average read at fixed places, g_p and c_p on paths. The path's shift alone gives the difference:

    c_p = c + shift part,      g_p = g + shift part,      and   c_p = g_p U + D

The shift parts are averages of the shift with two or three swirls and are worked out on their own (`shift`), without g_p or D. So

    exact = P + [2.2: lines with g_p and g_p U] + [D in the averages] + [Y + L]
    Y = minus the shift parts of the three lines,    L = the loop at fixed places

Bundling Y with L is a choice, and any split of the remainder would close as well: the closing tests that the exact average is lines plus loop, and the shift line by line. For very large slow waves Y and L cancel to under 1% (K = -13320 P, exact -39 P, 2.2 -7 P in the earlier check); what is left, -32 P, is still over four times 2.2's own.

## 3. The check: six energetic waves, all products allowed
Tetrahedron with six unequal energies. Exact side: the ladder of section 1. Loop: loop.py's formula. Lines, D, shift: each from its own formula. In parts of |P|:

| trio, loss q²/2 | 2.2's miss | D | remainder | of it Y | of it L | sum misses by |
|---|---|---|---|---|---|---|
| 012 | 1.600 | .067 | 1.665 | .43 | 1.24 | 2e-4 |
| 013 | .351 | .038 | .320 | .30 | .23 | 8e-4 |
| 023 | .325 | .019 | .308 | .37 | .097 | 3e-5 |
| 123 | .557 | .018 | .539 | .44 | .10 | 3e-5 |

*(Lengths of vectors, so they needn't add; the vectors do.)* With a loss alike for all D is zero, the miss is the remainder alone (.34 to 1.28), and the sum closes to 1e-4 or better.
- **D in all three memories doesn't close:** the sum then misses by 3 to 12% of the miss. That is only what adding a term too many does; the place follows from the definition, not from this number.
- *The judge's own exact side,* from the equations of motion, agrees with the ladder to 1e-15 on two other nets, and the sum closes there too. **There D isn't always small:** 80% of the miss in one trio (screen-grade), .1 to 6% on the other net.
- *Line by line, at all ages:* fixed + shift equals 2.2's answers (2e-4) and G R + D (2e-4).
- *two-curves comes back:* D starts with slope zero, and the second slope of its trace is the sum over partners of (loss of m - loss of k) x energy received, their (3), to within .2% at age .0002; the figures sum.py itself prints for this are up to 25% off, at too large an age ([log](sum_slope.log.txt)). Their second part, pressure stronger than Gaussian, is of higher order here, as they say.

## 4. Ada's first caution: the pieces hang on the reading
The same 2.2-like form (C = G R) read at *fixed places* also has a closing sum, miss = D there + L:

| trio, loss q²/2 | D, fixed places | D, paths | L, all that is left at fixed places | L + Y, left on paths |
|---|---|---|---|---|
| 012 | 0.527 | 0.067 | 1.242 | 1.665 |
| 013 | 0.240 | 0.038 | 0.226 | 0.320 |
| 023 | 0.206 | 0.019 | 0.097 | 0.308 |
| 123 | 0.283 | 0.018 | 0.104 | 0.539 |
So "the piece dropped in C = G R" isn't one thing: with unequal losses it is 6 to 16 times larger at fixed places on this net. The label at the *later* time, the third choice, isn't computed; the sum would close there too, with other D and Y.

## 5. What may be said (the judge's wording)
1. With every wave's second moments held, white stirring, no mean flow, at first order beyond pairs, the exact trio average is fixed-place lines plus the loop.
2. Read with 2.2's paths, 2.2's miss is exactly D in the two averages plus a remainder: the loop minus the shift parts of the three lines.
3. D is one piece of the miss. The rest is one remainder, made of the fixed-place loop (two swirls share a partner) and, taken out, what each line's own path shift does. Neither part is generally the small one. Which mechanism it is, is not shown.
4. In the eight crowds of [loss_result.md](loss_result.md), with D in the two averages, D is 6 to 26% of 2.2's miss and the remainder 90 to 114%; |Y| is larger than |L| in four of the eight.
5. The second slope of D's trace at small age equals the viscous part of two-curves' (3), to .12% on this net.

**Safe to pass on:** *On paper only, at first order beyond pairs with second moments held and no mean flow, version 2.2's miss in a trio average splits exactly into the piece D of the two-time average that it drops and a remainder (the loop minus the three lines' own path-shift parts); on the net and crowds tried with unequal losses D is mostly small but not always elsewhere, and the remainder has not been traced to any one mechanism.*

**Not:** a broken assumption named; a repair; real strength, shear, walls; that D is small in general.

## 6. Choices
The reading (paths labelled at the earlier time, 2.2's own); all second moments held; bundling Y with L; the net. The exact side has no reading in it.

## 7. What was too wide before the judge
*Not upheld:* "the joint term is one thing: two swirls share a partner" (that is L alone; Y is made of each swirl's own partners); "the assumption that breaks is that the three have no partner in common"; "my four other assumptions named one term four times". *Missing:* that all second moments are held; that D isn't small everywhere.

## 8. Entry for the lab book (Ada enters it)
*Question.* What exactly does version 2.2 leave out in a trio, at the first order beyond pairs? *Reasoning.* Averages at one time obey a ladder that is exact at this order: lines plus a loop. Reading lines on paths moves a shift part out of them. *Outcome.* Judged, sound with limits: miss = D + (L + Y), closing to 1e-4; D goes into the averages. *What broke:* my hope to give the remainder one name. *What it taught:* a sum that closes proves the total, not the names; and how big a dropped piece is depends on how swirls are read. *Left open:* the loop worked out directly on common paths; the later label.
