# Does a finite list of steady laws forget its reference? Report (Eydis, 29 December 2026)
Lines: [lines.md](lines.md), pushed at fdf8265e before any program. Program and log: `programs/likeliest`. **SCREEN, one hand, unjudged.**

**By the line: REFERENCE DECIDES.** In the unstirred system A, with all laws for products of up to six variables, H = <xy> (energy handed over):

| cell | draws | plain, n = 4 / 5 / 6 | plain, wider box, n = 6 | thermal, n = 4 / 5 / 6 | thermal, wider box, n = 4 / 5 / 6 |
|---|---|---|---|---|---|
| A, theta 1 | 64.3 | 55.4 / 56.5 / 57.5 | 57.4 | .95 / 2.3 / 6.9 | .85 / 1.8 / not solved |
| A, theta 4 | 65.2 | 56.0 / 57.1 / 58.1 | 58.0 | 3.6 / 8.2 / 19.0 | 3.2 / 6.8 / 17.2 |
| B, stirred trio | .527 | 2.03 / 1.72 / 1.56 | 1.60 | .048 / .076 / .133 | - / .065 / .114 |

- The two answers differ by a factor of three at n = 6 in A, theta 4 (of eight on the base box at theta 1); the line was 20%.
- **The count rests on theta 4,** where every solve closed. At theta 1 the thermal answer at n = 6 on the wider box wasn't solved (laws met only to 2%), so by the lines that cell isn't counted; at n = 4 it differs from plain by a factor of 58. The line asks for either theta.
- **"No state" by the 2% rule:** thermal in every counted cell (its answer sinks when the box is widened: rare events far out pay for the laws), and plain in B (1.56 to 1.60). So in A exactly one reference has a state, and the line is crossed by that clause too.
- **Even the stirred trio fails:** plain hands over three times too much, thermal a quarter. My guess (B alive, .7) was wrong; the guess for A was right.
- Checks: exchange off gives the known Gaussian for both references. Finer grid: H moves by .001 (plain) and by up to 1% (thermal, theta 1, n = 4); at n = 6, theta 1, thermal, 6.930 against 6.929 (finished after the first push). Laws met to 1e-8 or better in all counted cells. Two steps of the draws agree within .2% (A) and 1% (B).
- The bare guess asked for in the lines (H from the product of the means) is 0 in A and in B by symmetry, so it says nothing.

**What it doesn't say.** Not that the ladder never arrives: both answers in A move towards the draws with n, as 4.1 of the page says they must if states exist. Not that plain disorder is "nearly right": 11% low in A, three times too high in B, and by hand it depends on the number of swirls. Choosing it because of A would be tuning. Nothing on many swirls or walls.

**Consequence, as written beforehand.** No more programs on state entropy with finitely many laws. The form goes to a judge as closed at up to six; the claim "turbulence is as disordered as all its laws allow" isn't touched, but with all laws it is idle.

**Slips.** The first launch had a limit of two minutes and was cut; all cells were run again. Larger grids start from the base grid's solution; the problem is convex, so the start can't choose the answer. "Grid finer" was run for both references, "box wider" likewise.
