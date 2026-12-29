# Does a finite list of steady laws forget its reference? (Eydis, screen; lines before any program)
**Why.** Page, 4.1 and 5. If two honest references agree with each other and with the draws after a few degrees, the likeliest state is alive. If not, it is decided by our choice.

**Systems, three variables each, with exact draws.**
- *A, unstirred, fed by a gradient:* Lorenz's x' = 10(y - x), y' = 28x - y - xz, z' = xy - (8/3)z, plus molecular-like agitation that would give each variable energy theta by itself (strengths 2 x loss x theta). Its exchange keeps energy and volume; the mean answers through z. theta = 1 and 4 (the energies there are of order 100). Known constants, chosen because the motion is chaotic and rest is unstable.
- *B, one stirred trio:* losses 5, 1, 1; exchange (-2, 1, 1); leg 1 stirred with strength 2 x 5 x 4, all legs with theta = .1.

**Solve.** Least D(p|r) under <L phi> = 0 for all monomials phi of degree <= n, n = 1 to 6, L the full generator. r: *plain* (flat in the box) and *thermal* (Gaussian, theta, at rest). Newton on the convex dual, on a grid.
**Read.** H = <xy> in A, the energy handed over; the energy leg 1 hands over in B. Also each energy.

**Checks first.** Exchange off in B: both references give the known Gaussian at n >= 2. The draws obey the laws within their error; two steps agree within 1%. Grid step reduced by 1.5: H moves under 2%. Box ends moved out by 1.3: if H moves over 2%, that cell is "no state" (the weight sits at the edge). Laws met to 1e-6 of their natural size, or the cell is "not solved" and not counted.

**Lines.**
- **REFERENCE DECIDES:** in A at n = 6, at either theta, the two H differ by more than 20% of the draws' H, or exactly one reference has a state. *Then:* no more programs on state entropy with finitely many laws; the form is closed (after a judge), and I go on with histories.
- **ALIVE:** at n = 6 both within 5% of the draws' H, in A (both theta) and B. *Then:* the next question is how n grows with the number of swirls and as theta falls.
- **Else: OPEN**, said so. If n = 6 can't be solved, the highest even n that can for both is read, and the page says so; under n = 4: no answer.
- Beside every cell: the bare guess "Gaussian with the draws' own mean and energies", H put to its mean product.

**My guess, written now:** reference decides in A, chance .6; B alive, .7.
**Free choices:** the systems, the two theta, 20% and 5%, n = 6. None comes from a flow of the benchmark.
**Not covered whatever comes out:** many swirls, walls, small theta.
