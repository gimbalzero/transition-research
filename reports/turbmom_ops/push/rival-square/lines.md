# Lines for rival 12 (Thyra), written before any program ran
Subject: F1 as the only written form with a square; statements A, B, C of [page.md](page.md). Made-up nets only. Reused unchanged: `rings/inventor/forms`, `forms2`; `rival-two-accounts/acc`, `exact`, `nets`, `c3b2`.
Order as in the brief. F1 stops at the first check it fails; checks 5 and 6 test the statements, not a form.

| Check | What | Passes if | Control that must fail |
|---|---|---|---|
| 1. Weak exchange | F1 on the three "zero push" nets: T minus the exact series through c³, at c = .02, .04, .08 | the rest falls with power 4.8 or more, trio 0 included | F1 without G: power below 3.5 |
| 2. Strong exchange | 100 nets of six, starting feed spread by ln 1 (50) and ln 1.5 (50), half of each with three swirls unstirred (feed 1e-9), settled at c = 1, 3, 10; two solver tolerances. Marched: 20 of them by dr/dt = c beta - Lam^-1 r, two steps, t = 12, c = 3 | no energy below 0. "No answer" and energies under 1% of the largest among unstirred swirls are counted and reported | plain set on the same nets: some negative |
| 3. Slaved swirl | (a) one trio, n_p = n_q, z = .1, .5, 1, 2, 2.3, 2.5, 5: energy over exact. (b) nets 0 to 2, loss 5 and 25, others .1, c = .3, as rival 10 | within 5% of exact (rival 9's line). **I expect a failure:** program and (7) agree to 1e-3 and no live answer at z = 2.5 and 5 (energy following the feed 1e-9 to zero) | plain set within 5% in (a) |
| 4. Draws for 3a | z = 1 and 5, error below 1% | exact formula within 3 errors or 2% | - |
| 5. Statement on (8) | exact Gaussian averages, whole numbers: k_5 of six slaved laws (one to three slaved swirls, shared pushers), least squares for a, b | statement stands if the two-value swirl and the slaved trio give different (a, b) and no single pair fits all | gamma law (one swirl) must fit 4, -3 |
| 6. Statement C | net of six, equal energies. (a) largest real part of the rates of the cut at M = 4, 5, 6. (b) x.(eN+K)^-1 x for trios at held energies, e from .1 to 1e-4: power over the last decade. (c) departure of energies off the kept quantities: root mean square over ages 50 to 100 and 100 to 200 over its start, M = 4; the same from draws, 2e5, two steps | (a) below 1e-10; (b) power within .05 of +1 or -1; (c) M = 4 above .1 in both windows, draws below .02 | draws are the control: they must die |

If 6c's draws don't die, statement C is still right but says nothing useful, and the page will say so.
