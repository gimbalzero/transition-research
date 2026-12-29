JUDGE REPORT  mode=AUDIT  item=push/what-is-possible  commit=fc851a43  (Tordis)

**VERDICT: UPHELD WITH LIMITS.** The numbers are right and EMPTY follows from the line. The explanation is wrong in the cell that decides, and the last sentence claims too much. **Form dead: the bracket at fixed degree up to six as a road to the equation. Core parked, not dead.**

## (a) Program: right
- Equations typed from memory of the paper match theirs to 1e-14.
- Own laws and own solver, other variables: all 24 ends at degrees 2 and 4 agree to the printed digits.
- The laws are complete: 60 at degree 4 and 514 at degree 6, of which 3 and 4 of top degree. Noise terms and sign symmetries are right.
- Degree 6, Re 400, theta 1e-4, own solver: a strictly possible list with s = -.00017, laws met to 1e-14; proved bound -.00039. Theirs, -.00025, lies between. Top: .87534 to .87556.
- EMPTY rests on the *list*, not on the dual, since only a possible list shows the end is low.
- Their dual misses exactness by about 1e-8: harmless. All five counted degree 6 cells reproduce with their solver.

## (b) Runs: settled
Re 400, theta 1e-4: .7886 to .7907 over starts and steps; my own program .7911, theirs at a quarter step .7906. Re 100, theta 1e-4 spreads 1.4%, within its noise (mine .1512).

## (c) Verdict: rightly read
1. [minor] One cell suffices ("at either speed"). In fact **every** counted cell is below 20% of the run.
2. [minor] Re 100, theta 1e-4 was dropped for its residual. The written rule (both sides within 1% of s) would have counted it. Same verdict.
3. [limits] The "most" line could not fire at Re 400: twice the run is 1.58, and degree 2 already gives .885.
4. [limits] "11% above" flatters. The mean flow left is .125 against .21, 40% too low. At Re 100 the top end is 20%, 43% and nearly 400% too high.
5. [limits] Higher degree is open. The trio closes in; at Re 100, theta 1e-2 the least end rises from -.075 to .127.

## (d) Explanation: half shown, and wrong where it counts
- **Shown:** the least end stays at s = 0 to within a few theta at Re 400 (-5, -3, -2 theta at degree 6). Without swirls the bracket closes: Re 5, theta 1e-4, degree 4 gives .00026 to .00026; at Re 40 the top falls from .73 to .098 (run .012).
- [decides, for the wording] **Smooth flow doesn't last in the deciding cell.** From rest, 2000 copies: s is .56 at t = 160, about one viscous time, and .80 at t = 320. After t = 800 no copy had a1 above .95. Agitation isn't weak there: the linear equations magnify it, s = 9000 theta to first order (checked at Re 40: .0127 against .0124). Rare kicks fit only much smaller theta: at 1e-6 half the copies are still smooth at t = 2000.
- So the least-end list isn't agitated smooth flow. Its streak wave has half of theta in energy, where linear smooth flow has 5000 theta, and a1 exceeds 1. Laws up to six fail to exclude it.

## (e) Cost
Counts right (4,598,126; 5151; 1.706e9). [limits] Symmetry along the wall was left out. For 100 waves (4 shapes, 5 x 5 wavenumbers) degree 4 falls to 84,000 unknowns with blocks up to 207: not plainly out of reach. Degree 6: 21 million, blocks 4100. At 5780 waves degree 4 needs 7e10. So "out of reach" holds for a resolved wall flow, not for degree 4 at 100 waves.

## (f) Choices and slips
Missing from the list: s as the only quantity; the residual rule (2 above). The 20% and "twice" are listed, but nothing forces them. The lines came first (79375e12) and are unchanged. Going from the energy law to all top laws departs from the lines, is declared, and makes the test stricter.

## (g) Wording
**May be said:** "In a nine-wave toy, exact steady laws for averages up to six, with possible averages, leave nearly zero swirl momentum allowed where the run carries .79."

**May not:** "exact steady laws alone can't give the equation"; "weak agitation kicks it out in the end" for this cell; anything about higher degrees, two-time laws or real wall flows.

**For the owner:** "We asked whether the exact laws by themselves pin down the turbulence in a small model. With averages of up to six swirls they don't: almost no turbulence stays allowed where the real run is strongly turbulent; this road is set aside, not disproved."

**Lab book:**
- *What broke:* "The laws up to degree six allow lists with almost no swirls. These aren't a flow that lasts: at Re 400, theta 1e-4 smooth flow is gone within about two viscous times."
- *Verdict:* "every counted cell is below the line; form dead, core parked."
- *Top end, cost:* add the 40% and symmetry.
- *What it taught:* "Up to degree six, in this toy, they don't."

**Known in print (memory, no search):** yes. Sum-of-squares bounds with noise (Fantuzzi, Goluskin, Huang, Chernyshenko), and polynomial optimisation on this very nine-wave model (Lakshmi and others).

## Not checked
Degree 8; degree 6 by my own solver beyond the one cell; "control 1 showed it"; the papers; push times.
