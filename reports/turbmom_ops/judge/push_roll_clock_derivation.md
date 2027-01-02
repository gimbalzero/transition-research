JUDGE REPORT  mode=DERIVATION  item=push roll-clock, a roll's own turning as the clock  commit=497afa4bff82fc68e55af753e6ad9e3ed7442311
Judge: Eadburh. [O] my own algebra or run, [R] read in committed files, [M] from memory, unconfirmed.

**VERDICT: SOUND WITH LIMITS, as a negative. Nothing to freeze; no prediction.**
"DROPPED" follows from the page's own line. Equations (1), (2) and C = .1756 are right under stated conditions. By-product 1 (shear times area) has no upper limit once there is viscosity. By-product 2 (the limit) fails for rolls born in stirred fluid at related places, and (4) is not a limit in a layer with U' ~ 1/y.

| Claim | Ruling |
|---|---|
| (1), (2) | **UPHELD WITH LIMITS**: whole-cell averages, inviscid, even shear, u = 0 at birth |
| End value l^2/6, halves | **UPHELD** for a steady cell symmetric about its middle |
| "At most S l^2/12, then no more" | **NOT UPHELD** (the page corrects it itself to .130); .130 holds only without viscosity |
| (3) for any spread of lives | **UPHELD** if each roll starts with u = 0; **NOT UPHELD** as worded for rolls in stirred fluid |
| C = .1756, overshoot .259 | **UPHELD**, by a different route |
| (4) kappa <= C (q/u_tau)(l/y) | **NOT UPHELD as a limit**; right as algebra for one idealised case |
| "Never fed by the shear (exact)" | **UPHELD WITH LIMITS**: conditions missing |
| DROPPED | **UPHELD**; the list of what is left free is incomplete |
| Lines before the computation | **UPHELD as far as git shows** |

## FINDINGS, most serious first
1. **DECIDES (by-product 1). A viscous roll carries more over its life than any area of order l^2.** The page names this as something that would kill it, and it happens.
   - Steady square cells, touching, u_t + V.grad u + S v = nu lap u, solved in Fourier modes, M = 24 and 48 [O, v.py]. Viscosity wipes out the windings and the gain goes on for ever:

   | q l/nu | 1 | 3 | 5 | 8 | 10 | 30 | 100 | 300 | 1000 |
   |---|---|---|---|---|---|---|---|---|---|
   | lasting -<uv>/(S q l) | .049 | .125 | .161 | .173 | .170 | .123 | .075 | .046 | .026 |
   | passes .130 S l^2 after about (q t/l) | 2.6 | 1.0 | .8 | .75 | .8 | 1.1 | 1.7 | 2.8 | 5.0 |

   (Last row: .1297 divided by the lasting rate. The .026 moved from .021 between nets; the others to 1% or better.)
   - So the total grows with the life and depends on q l/nu. "Shear times an area, whatever its strength" is an inviscid statement. The idea "the roll ends its own gain" is inviscid too: with viscosity the gain falls to a lower steady rate, it doesn't stop.
   - The *rate* limit survived here: no mean from birth (T <= 2) or lasting value exceeded .1756. That is a check on one shape, not a proof. The nearest is .1731.
2. **DECIDES (3). "Any spread of lives" needs "born in unstirred fluid", and the page puts that only under choices and killers.**
   - For rolls that follow one another and never reset u, -<uv> = S <Y^2>/(2t) with Y the lift since the first birth [O]. Same q, same l, cells moved by half a cell between lives (b.py):

   | mean since start, in S q l | 1 life | 2 lives | 4 | 10 |
   |---|---|---|---|---|
   | moved in y, T = .6 | .176 | **.268** | .425 | .68 |
   | moved in y and z, T = .6 | .176 | **.262** | .312 | .334 |
   | same place, T = .6 | .176 | .094 | .031 | .014 |
   | random places, T = .6 (150 draws) | .176 | .180 +- .006 | .185 +- .006 | .182 +- .004 |

   So the limit is broken by half after two lives. u != 0 at birth does not break it by itself: for random, independent places the limit holds on average, because the lifts are uncorrelated [O, argument and run].
   - The renewal step itself is right: E[Y^2(T)] <= 2 C q l E[T] for any distribution of T with finite mean [O]. With q varying in time it holds with the integral of q; with q and l varying between rolls, with their life-weighted mean product. The page states none of this.
   - Overlap in time at one place: the flow is then the sum of two cells, not a cell. Lifts don't add, closed streamlines can open, and (3) says nothing.
3. **DECIDES (3)-(4). Setting u back to 0 undoes the transport.** From (1), the cell average <u y'> = -S <Y y'> = -S <Y^2>/2 exactly [O; run: both give .1756]. So the momentum moved is stored inside the cell as u. Putting u to 0 gives exactly that amount back.
   - Between touching cells v = 0 at the common edge, so -<uv> there is zero at all times. A fixed stack cannot carry u_tau^2 through those heights. Viscosity or other motion must carry all of it there and do the resetting.
   - "Rolls that live T and are replaced", each with u = 0, therefore has a second carrier that the page doesn't name.
4. **DECIDES (5). (4) is not a limit in a layer with U' ~ 1/y.** It needs:
   - the rolls carry the *whole* stress;
   - even shear across a height l, while U' ~ 1/y varies by (y+l/2)/(y-l/2): a factor 3 at l = y, without bound at l = 2y;
   - one height equal to the cell average: false for a fixed stack (at mid-height the largest mean is **.291** S q l, at the edges 0), true for random heights in even shear;
   - finding 2's condition; square or rectangular cells; no viscosity; no x-variation.
   With U = ln y over the cell and S taken at the middle, the largest mean is .178, .184, .198, .224, .238 S q l at l/y = .5, 1, 1.5, 1.9, 2 [O, two nets]. All exceed .1756, so "<=" is wrong there, by 5% at l = y and 35% at l = 2y.
   It may not be called a limit on kappa, on a real layer, or on "rolls".
5. **LIMITS (7). What stays free is miscounted.**
   - In (4) only the product q l/(u_tau y) appears: one combination, not two numbers.
   - For the slope itself (an equality) q T/l is also free. "The clock is there" is too strong: turning gives the gain's own time scale, but nothing says when a roll is replaced. The "<=" hides the life, it doesn't supply it. Shape, placing and resetting are free too.
   - So "the missing piece is now **one** process" isn't shown.
   - **Overlooked: an energy tie for the strength.** Steady passing-on with lost share m, all lost energy counted, gives q^2 = (S^2 <Y^2>/2)(1-m)/m for square cells [O]. Strength is then S l times a function of m. This does not rescue the claim: it swaps q/u_tau for m, and l/y stays. But "nothing on this page fixes them" leaves out that energy conservation links strength to the lost share ("how much is handed on", named in the page's line and then not discussed).
   - Size: a cell centred at y needs l <= 2y. One-sided, so it fixes nothing; the page says only "the wall allows many".
   - I found no way in which strength or size is fixed within the page's assumptions.
6. **LIMITS (6). "Never fed (exact)".** d_t om + V.grad om = nu lap om holds neither U nor u, for any U(y), viscous or not [O; R: Cuthburg, section 1]. Exact for a straight, constant-density flow without rotation, curvature or body force. With rotation or curvature u does feed the roll (Coriolis, Görtler, Taylor-Couette), and these are ruled out nowhere on the page. "Never fed" means not by the shear: forcing by x-varying motion can feed it.
7. **LIMITS (1)-(2), conditions.** Signs and factors right. The boundary term is zero because v.n = 0 on the edge (or by periodicity). At one height (2) has the extra term d/dy <v u^2/2>, so it fails there. "U" is the mean only after averaging over places: inside a fixed cell the average over z of u isn't zero, and the mean shear there flattens. For a curved U the gain is -<uv U'>, not S times the average. The page lists even shear and cell averages only at the end, as choices.
8. **End value and halves: right [O].** y and y0 become independent along each streamline with mean at the cell's middle, so <Y^2> = 2 l^2/12. u -> -S y' + S y0', the cross term vanishes, each half is S^2 l^2/24. Needs symmetry of every streamline about mid-height and steadiness.
9. **C by my own route [O, a.py].** psi = (2/pi) sin sin; on a streamline y' = (1/pi) asin(k sn(2 pi t, k)), k^2 = 1 - c^2. Its Fourier series, weighted by area (4/pi^2) K dc, gives:
   C = **.1756160** at q T/l = **.5972**; <Y^2> largest **.259363** at .8796; end value .1666667; area 1.000000. Three quadratures agree to seven digits. Agrees with the page (.60 is its time step). c.py.txt reproduces c.txt exactly.
   - "Same to five digits" is true of C only: the overshoot is .25966 and .25938, the late mean .16628 and .16666. Net and step were changed together, so neither was tested alone.
   - **"C is for this shape only" is too narrow:** every rectangular cell (any width) has the same C with q^2 = <v^2> and l the height, since stretching z drops out [O].
   - For scale: any inviscid x-uniform motion kept inside a height l and started at u = 0 has <Y^2> <= min(q^2 T^2, l^2/3), hence a rate at most S q l/(2 sqrt3) = .289 S q l [O]. So the form of (3) is right for other shapes, with another C.
10. **Git (8).** Claim and lines: 945cc83a, 04:04:41 UTC. Outcome, program, log: 497afa4b, 04:06:58, 137 seconds later. Only the title line of the earlier text was changed; the ledger line then said "not tested". The order holds in git. A computation before the first commit can't be excluded from git. Since (2), (3) and l^2/6 stood in the first commit, q and l were already visibly free: the line was met before the computation, which could not have changed the outcome.
11. **MINOR.** The wrong "at most S l^2/12 ... and then no more" still stands in the main text, corrected only below. "How large, how strong" is left, yet the headline of (4) reads like a result on kappa. Ledger line Ada-0102-6 repeats the limit without "u = 0 at birth", "whole cells", "no viscosity".

## Constants and free choices
Fitted: none. From equations: 1/6, 1/12, and C given the cell. Free: q/u_tau, l/y, q T/l, shape, placing, resetting. The page admits most of them; not placing, and not the second carrier. No choice made because of a result was found.

## Known already [M, none confirmed]
Lift-up (Ellingsen and Palm 1975; Landahl 1980). A streamwise vortex in a shear winding up the streak, with viscous cut-off (Pearson and Abernathy 1984; Moore 1985). Lasting transport by steady cells falling as Pe^(-1/2) (Childress 1979; Shraiman 1987; Rosenbluth and others 1987). Flattening of a gradient inside an eddy (Batchelor 1956; Rhines and Young 1983). That x-uniform rolls decay without feeding is textbook. No novelty may be claimed for (1), (2) or the finding of finding 1. I don't know whether .1756 is published.

## MAY BE SAID
- "Without viscosity and without variation along the stream, a roll started in unstirred even shear moves, averaged over its cell, shear times half the mean square lift, whatever its strength."
- "For square or rectangular cells that each start in unstirred fluid, the cell-averaged stress is at most .1756 S q l, for any spread of lives."
- "A roll that doesn't vary along the stream, in a straight flow without rotation or body force, gets nothing from the shear."
- "The claim is dropped by its line: strength and size stay free."

## MAY NOT BE SAID
- "What a roll carries in its life is shear times an area", or "at most .130 S l^2", without "no viscosity".
- "(3) holds for any rolls that are replaced", or "an upper limit" without its conditions.
- "kappa <= .1756 (q/u_tau)(l/y)" as a limit on kappa, on a log layer or on any real flow.
- "The clock is there"; "only one process is missing"; "two numbers are left".
- "Exact" for "never fed" without straight, non-rotating, no body force.
- That this closes rolls, or turning as a clock, in general.

NOT CHECKED: published work; cells other than rectangular (beyond the ceiling in 9); unsteady or x-varying rolls; viscous decay of the roll itself; viscous runs for other starts; log-profile cells with viscosity; the energy tie beyond the algebra; whether pushes preceded the computation. tools/verify_logs.py was not used (the program is a .txt); I ran it directly and compared.
Programs here: a.py, b.py, r.py, s.py, v.py with .txt. My first a.py lost all digits near the cell edge (K infinite) and was corrected; b.py was stopped at its time limit before its last line, which r.py gives instead. The first programs ran past a minute (b.py three minutes).

Ledger: change to Ada-0102-6. Judged: with limits (Eadburh, 2 January 2027). Outcome failed, this form only: stands, shown by two hands. Happened, corrected: inviscid, u = 0 at birth, cell average: C = .17562 confirmed by elliptic functions, same for every rectangular cell. Not a limit for rolls born in stirred fluid at related places (.27 after two lives; random places keep it on average), nor with U' ~ 1/y (.184 at l = y, .238 at l = 2y). A viscous roll goes on gaining (lasting .173 S q l at q l/nu = 8, .026 at 1000), so its total has no limit l^2. Taught: the turning gives the gain's time scale, not when a roll is replaced; u put back to 0 returns all momentum carried, so a second carrier is needed between cells. Open, added: the lost share (it ties strength to S l), replacement time, placing. Proof: this report.
