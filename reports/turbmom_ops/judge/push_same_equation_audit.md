# Is the programmed form 1c the derived one? (Kunigunde, 26 December 2026; AUDIT, one point)
**Verdict: SAME WITH DECLARED CHOICES.** Neither the fading nor the cap is programmed stronger or weaker than derived. No factor or sign differs.
The one difference with a definite sign in the fading is an approximation of the net (too few pressure polynomials): fading slightly weaker, vanishing with the net.

**How.** Form 1c between walls was written down from the source first (`paper.txt`, 22:01:11 UTC), before pages or programs were opened. Then an own program from that sheet (`own.py`: own basis, literal triple correlation T, fading as the square of a pressure gradient).
Compared on made-up averages, 8 waves, 4 or 6 modes, viscosity 1/20, at both commits. No flow was solved.

| Term | Source | Pages | Programs | Judgement |
|---|---|---|---|---|
| Linear motion L | full viscosity, carrying, lifting | same | 6e-15 | same |
| Exchange F, S from births | (1)-(3): factors 2, b with 1/2 | F: 2, S: 4 | 2e-14 for T written out; also with another R at birth | same |
| Birth with its own R(t'), one G on all three legs | yes | yes (first real-time version had the present R; corrected before the runs) | 2e-14 | same |
| Fading h: 1/2 of the square, pressure source with 2; so 2 | walls.md, a square | 2 | 1e-14, trace ratio 1.0000000000 | same |
| Which wave the pressure has | k+p for the motions a_p, v_k | k-p beside R_p(y,y'), the same thing; k+p as first printed was a **misreading on the page only** | k-p | same |
| Projection, wall condition of the pressure | P h P; zero normal gradient | same | same | same |
| Partners' motion in h | rate (h + viscosity)/2, no shear, no cap, present R | same | converges as step squared | same |
| Memory: full h, full viscosity, shear | yes | yes | N: 5e-4, 1.3e-4 for steps 0.02, 0.01 | same |
| Cap: least tr(SM) + tr(RM^-1), 0 < M <= 1, S with R(t'), kept for good | yes | yes | MG to 1e-8, S over R up to 3.6 before the cap; N with cap 6e-5, 1.6e-5 | same |
| When the cap acts | every moment, birth included | every age step | after each step | same as the step shrinks |
| Mirror images | conj; middle; left-right not named | both symmetries assumed, said | same | declared; form 1c keeps them, but a state that breaks them isn't seen |
| Plane average (wave 0,0) as a swirl | **not said**; only the mean U | left out as swirl and stirrer; as pressure wave kept | same | open, declared; size printed for D and C |
| Finite set of waves | not said | trios inside the set; pressure wave free | same | declared |
| Nearly empty motions | border allowed "from R, S and T alike" if shown not to matter | share 1e-6; cut from G only (so from S and T), R itself and A not cut | same | declared; "R alike" isn't followed to the letter |
| Birth of a motion below the border | (4): G = P, that is whole; walls.md can be read as cut | as projector; "whole" since added | projector in D, C, RT1, 2, 4, 5 | the source leans to whole; declared as a rule of arithmetic |
| Pressure polynomials | none | degree <= modes + 3 | same | declared (definitions.md), its direction isn't |
| h in time; last age | every moment; all births | start of step; births over 1.5 (RT4: 3) dropped | same | declared approximations |

"Same" for fading and cap was tested against rivals in the capped case: no cap changes N by 41 to 48%, h doubled by 1.1%, h halved by 0.5%, partners fading at full rate by 0.06%. Without the cap and with stronger swirls: 19%, 14%, 1.7%. Agreement is at least ten times inside all of them.

## Findings
1. **[limits] The fading is weaker by the cut of the pressure.** Products of two swirls have about twice the degree the pressure may have. The rest is lost, and a square loses only downwards. Program over full pressure, on the bench's made-up start at viscosity 1/150 (waves up to index 1 only):
   | Modes | 12 | 20 | 28 |
   |---|---|---|---|
   | trace of h (all motions alike) | 0.939 | 0.960 | 0.968 |
   | tr(h R), what the swirls present lose | 0.980 | 0.9986 | 0.99995 |

   So only motions near the end of the net feel it. In D the run with 64 instead of 48 modes covers it (r, d change by at most 0.008). **In RT1, 2, 4, 5 (28 modes) no run with more modes exists in what I read**; for the start the loss is 5e-5, for later states not known. The second program has more pressure polynomials and agrees on the big case (Re_tau 150, 8 x 8 waves) up to t = 1 only.
2. **[limits] Births as projector.** A motion below the border gets nothing at birth of what the exchange gives (seen in the program with the border raised to 0.1 to 0.4, `sens.txt`). Direction: towards small negative averages, not towards other energies of note. D: borders 1e-5 and 1e-7 change r, d by at most 0.001. RT5 (1e-8) within 0.05% of RT1 to t = 5; after that RT1's border is untested. By the project's own ruling "negative" may not be said of form 1c from these runs.
3. **[limits] The plane average.** The source has no such swirl, so leaving it out isn't a misreading. It is a choice about finite boxes. D's size of it (r 1.09 to 1.11, d 0.06 to 0.09 on the exact side) is on the project's page.
4. **[minor] k+p on two pages** (`second_code.md` item 2, `bench.md` as first printed). My square, which needs no such index, agrees with the program to 1e-14. No result touched. `plan.md` of the exact check still says "pressure waves k+p"; true for the motions, wrong if put beside R_p.
5. **[minor]** The source writes no wall formula for A; the older forms it builds on (`v2_equation_7.md`, item 3, opened after the comparison) give the same 1/2 for both fading and viscosity.

## What it means for today's results
| Result | Touched by a misreading? | Left over |
|---|---|---|
| Exact check, box D | no | choices above, varied there and small |
| Exact check, box C | no | the same choices; its own variations not read by me beyond the report's line |
| RT1, RT2, RT4, RT5 | no | 28 modes: fading a little weak for fine motions; window: RT4 differs by up to 2.2% (t = 4); step: RT2 by up to 1.7%; births as projector |

**May be said:** "The programs solve form 1c as derived and judged, on a finite net with declared choices." **May not be said:** that the derivation is right; that the runs are free of the net; that births cut at the border are part of form 1c.

## Not checked
The programs at 48 or 28 modes and full wave sets against mine (8 waves, 4 or 6 modes only; code paths are the same, single precision of the exact check wasn't tried). The averaging of D and C and the exact exchange. The mean-flow step and the time loop as a whole (its exchange, h and cap were checked at one moment on made-up births; the loop was read). The second program's code. RT1 after t = 5 at another window or border. `verify_logs.py` wasn't run.
Files: `paper.txt`, `own.py`, `test.py`, `trunc.py`, `rt.py`, `out2.txt`, `out_ff744859.txt` (its "Y" lines compare Y with its mirror, a slip in my comparison, mended), `out_ff_shear.txt`, `rt.txt`, `trunc.txt`.
