DESK REPORT step b, 6a and 6c along the march (Jodis)

## The word: PASSES
p and M stayed possible to t = 10 for both trios at g = .25, .5, .75, 1, in two unlike schemes, with ends at 5, 6, 7 (and 10) widths.
Could it have failed? The SIGN half (p < 0, or M with a negative eigenvalue): no, not for a classical solution of (2); argument below.
The END-OF-MARCH half: yes, it could. Numerics show none up to the widths reached; that no solution ends for some far q is NOT proven.

## Algebra (swirl 3 held: q = u3; partners u1,u2; A3 = -(A1+A2); Q = n3 F3; G12 = A3/2)
M = [[a,c],[c,b]] given q, N = pM, v = -n3 q + A3 c.
  p_t   = Q p'' - (v p)'
  N11_t = Q N11'' - [p a (-n3 q + 3 A3 c)]' - 2 n1 N11 + 2 q A1 N12 + 2 n1 F1 p
  N22_t = Q N22'' - [p b (-n3 q + 3 A3 c)]' - 2 n2 N22 + 2 q A2 N12 + 2 n2 F2 p
  N12_t = Q N12'' - [p(-n3 q c + A3(a b + 2 c^2))]' - (n1+n2) N12 + q (A1 N22 + A2 N11)
Kept by the equations themselves: total chance (divergence form). Total energy: d/dt<q^2+a+b> = 2 sum n (F - <u^2>); the exchange
cancels since A1+A2+A3 = 0. This bounds the energies only given p >= 0 and M >= 0, and no flux out at infinity.

## Positivity (holds for classical solutions, D11, D22 > 0)
p: given a smooth c it obeys a linear Fokker-Planck equation; p > 0 stays (maximum principle).
M: suppose M first loses definiteness at (q0,t0), null vector xi (fixed), s = xi.N xi >= 0 near q0, s = 0, s' = 0, s'' >= 0.
  Flux of s = s v0 + 2 p (M xi).G (M xi), v0 = -n3 q + tr(G M). Both its terms have zero q-derivative at q0 (second is quadratic in M xi = 0).
  Source: (L+qB) terms contain xi.N = 0; what is left is 2 p xi.D xi > 0. So s_t = Q s'' + 2p xi.D xi > 0: s cannot fall to 0.
So M > 0 and p > 0 while the solution is classical and the first loss happens at a finite q (not "coming in from infinity").
It uses only the closed form N tr(GM) + 2 N G M; it holds for unstirred q (Q = 0) too. Large |q| feeding is no way to negativity.

## Large |q| (where the partners feed each other)
For |q| -> inf at fixed s = q t, leading order:  M^-1 = I/F3 + E^T (diag(1/F1,1/F2) - I/F3) E,  E = exp(-s B), B = [[0,A1],[A2,0]].
F3 < F1,F2 in both trios, so this stops being positive definite at s* (M grows without bound, it does not turn negative first):
I: s* = 1.30, .650, .434, .325 and II: .742, .371, .248, .186 for g = .25 .. 1. So for every t > 0, sup over q of |M| is unbounded.
The same leading-order formula follows from the exact motion (density change of variables), so this is not a fault of the closure.
In the march (full (2)) the far M rises steeply, then falls back and stays finite: I g=1, max 52 at 7 widths (t=.15), 316 at 10 (t=.08);
II g=1, 88 at 7, 514 at 10. Early values match the formula (t=.02, 10 widths: 1.74 vs 1.77). It needs fine grids.

## Schemes
A: unknowns ln p, a, b, c (M free to go negative), 2nd-order central, stiff BDF. End node: one-sided slopes, (ln p)'' = (ln p)'/q, M'' = 0.
B: conservative finite volume in p, N, central faces, BDF, ghost p = N = 0 (the form's far-out condition). Nothing limited or clipped.
Widths = sqrt(F3), the start spread of q. "Step halved" = BDF tolerance 1e-6 -> 1e-8 (adaptive steps, not literal halving).
A: ends 5,6,7 at dx .05, 7 at .025, one tight-step run a trio; ends 10 and 14 at g=1. B: ends 5,6,7 at dx .1, 6 at .05/.025/1e-8, 10.
All these reached t = 10 with no negative value. Smallest eigenvalue found anywhere in p > 1e-4 max, over the march (at the start 1.0):

| trio g | min eig A (7w,.025) | min eig B (10w,.05) | largest eig form (B) | largest <uu given q> exact |
|---|---|---|---|---|
| I .25 | .897 | .896 | 2.6 | 2.8 |
| I .5 | .830 | .829 | 10.4 | 3.9 |
| I .75 | .801 | .799 | 17.5 | 4.1 |
| I 1 | .784 | .791 | 21.8 | 4.4 (5.0 at dt/2) |
| II .25 | .865 | .864 | 14.3 | 5.5 |
| II .5 | .802 | .800 | 33 | 7.3 |
| II .75 | .776 | .779 | 41 | 7.8 |
| II 1 | .758 | .759 | 44 | 7.7 (7.3 at dt/2) |
No negative value, so none to compare with the numerical error. The largest-eig columns are taken at the region's edge, in thin tails.
p in B stayed > 0 at every node; in A by construction.

## Beside, no word: form (B, 10w, dx .05) / exact (1e6 draws, dt .02), at t = 10
| trio g | T = <q u1 u2> | E q (u3) | E u1 | E u2 |
|---|---|---|---|---|
| I .25 | -.0772 / -.0715(9) | .515/.515 | 1.481/1.479 | .992/.994 |
| I .5 | -.136 / -.116 | .554/.547 | 1.431/1.439 | .972/.978 |
| I .75 | -.165 / -.134 | .598/.582 | 1.372/1.396 | .949/.961 |
| I 1 | -.171 / -.139 | .635/.612 | 1.321/1.358 | .928/.946 |
| II .25 | -.157 / -.137(10) | .444/.439 | 1.959/1.961 | .973/.978 |
| II .5 | -.232 / -.190 | .528/.508 | 1.862/1.900 | .918/.937 |
| II .75 | -.234 / -.198 | .592/.568 | 1.784/1.847 | .876/.902 |
| II 1 | -.214 / -.189 | .633/.615 | 1.735/1.806 | .849/.875 |
dt/2 draws at g=1 (other seed): T -.142 (I), -.192 (II). Draw errors on T about .001.
p(q) at t=10, g=1, form (B) / draws: I: q=0 .51/.51, 1w .34/.34, 2w .098/.099, 3w .015/.0135, 4w .0017/.0010.
II: .53/.52, .36/.37, .127/.133, .027/.028, 4w .0048/.0038, 5w .0011/.00028. The form's tail is much fatter far out; so is its M there
(II g=1, 5w: a = 9.6 to 18 by ends and scheme; draws 2.7).
Convergence of these numbers: g <= .25 to 4 digits. At g >= .75 the tails reach the ends: A(14w) gives II g=1 T -.193, E u1 1.781,
against A(10w) -.202, 1.756 and B(10w) -.214, 1.735. So T at II g=1 is NOT converged (about 10%); no verdict rests on it.

## Controls
- Exact case (F = 1,1,1, g=1; p Gaussian, M = F for ever): A keeps it to 3e-13 at ends 5, 7, 10. B: error 2.9% (dx .1), .75% (dx .05).
- Swirl 1 held, all g, both trios, A and B, ends 7 and 10: all reach t = 10, possible; A and B agree to 3-4 digits (T, energies).
- Total chance: held-1 runs to 1e-3 or better; held-3 loses or gains through the ends where tails are fat (up to 5e-3 in B at 10w; A at
  5w up to 4e-2, B at 5w up to 9e-2). Energy budget (B, held 3): residual 2e-5 at I g=.25 but up to 1.4 (integrated to t=10) at II g=1, 10w: the same leak.

## Failures seen on the way, each traced to numerics (none counted)
1. First scheme A (4th order, free one-sided ends) blew up at the end node at t = .6-.9, ends 5-7. Replaced.
2. Second end closure (ghost extrapolation): blew up on the exact Gaussian case too and at some ends; one run (II g=1, 7w, dx .1) showed
   min eig -.0076 at the end node, t = .074, gone at dx .05. Replaced by the end rule above, which keeps the exact case.
3. A at 10w, dx .05 and 14w, dx .025 end at t = .02-.07 (far front not resolved); dx .025 and .0125 go to t = 10.
4. B with ends >= 14w: solver step failure at t = .02-.2 in the almost empty tail (p ~ 1e-45), central or upwind, to dx .025. UNRESOLVED:
   wide ends rest on scheme A alone.
5. A: BDF step failure on the exact case at tolerance 1e-7 (state still exact to 1e-13); 1e-6 used for that control.

## What the word rests on
The sentence "given the present q, all u together are Gaussian with zero mean", as used in (2): N tr(GM) + 2 N G M, with both partners
stirred (D > 0), and "p and N vanish far out". Nothing needed for the march was found undefined, apart from "widths" (my choice above).

## Not checked
Global existence on the whole line (far q beyond 14 widths); behaviour past t = 10; whether a settled state exists (not claimed by the march);
convergence of T and energies at large g beyond the figures above; an independent solver for ends >= 14w; any other start law.
No variation of the claim term or Ito/Stratonovich tried (noise is additive; no failure to break). 6b was not part of this row.

Files (in work/): schemeA2.py, schemeB.py, common.py, tail.py, mc.py, runA.py/.log, runB.py/runB2.log, wide.py/.log, ctl.py/.log, mcI.log, mcII.log.
