JUDGE REPORT  mode=DERIVATION  item=reports/turbmom_ops/ideas/v2_equation_7.md  commit=689dc89  (Emil)
VERDICT: SOUND WITH LIMITS, as one closed, unsolved equation between smooth plane walls. Findings 1 to 4 need rewording.
Reason: closure, conservation, positivity and the match with Kaneda's theory in the box survive my own programs. The stated cause of the sixth form's failure and the argument about turning do not.

RULINGS
1. One defined equation: SOUND, read together with the fifth form.
 - h_s uses only A_r with r < s, so R fixes the memory step by step. The fifth form's question "which h?" is gone.
 - C[a]v = 2(1-P)(v.grad a) up to sign: bounded for smooth stirrers, zero normal gradient is right, kx = 0 needs nothing special. The infinite-lag integral converges, by viscosity.
 - To be said on the page: ^H is the adjoint, and A_s is not Hermitian (23 to 27% in my test), so the two can't be swapped; the sum runs over all p, both signs; infinitely many independent copies; uniform noise strength in s; a_p independent of the swirl; PVP is the no-slip Stokes operator.
2. Energy, positivity, averages: SOUND. Own wall program (8 waves, 12 modes each): the exchange sums to zero within 3e-14 per draw, the closed averages with drift within 1e-16 (one triad). h_s only grows. The averages close because h depends on R alone and the copies are independent.
3. Kaneda's theory: SOUND for isotropic turbulence (finding 3). Damping, coefficient, triad time, transfer and viscosity agree by algebra. Unsteady: right but incomplete; the present spectrum replaces the past one in the whole memory curve too, not only in the transfer.
4. Exact demands:
 - Uniform carrying (1e-15), large swirls, a bed of streaks (0): hold.
 - Streaks mixed with other motion: VIOLATED, small in my made-up states. A fading streak leaves up to 2% of its amplitude as cross-flow motion. Streaks then supply 0.03, 0.4 and 3.4% of the fading of x-independent waves at streak strengths 1, 10 and 100. Real states: unknown.
 - Turning: finding 2.
5. Sixth form: numbers RIGHT (own: 3.08; 0.320 at 476). Cause NOT shown (finding 1).
6. 0.609: our program is RIGHT for the equations as written (own solver: 0.6095 on two grids, 0.609 to 0.611 for R_lambda 89 to 743). I found no error in the viscous range. Not excluded: nu k^2 is only the lowest-order viscous term and ignores that carried swirls are deformed. The number is sensitive there: without viscosity in the memory it is 1.05. The gap to 0.66 stays open.
7. Choices: honest in tone, incomplete (findings 4, 5). No number comes from data, but the form was selected with box data in view.

FINDINGS
1. [decides, for that claim] "One rate per swirl" is not shown to be what broke. Keeping one rate and multiplying the sixth form's h by 0.14 or 0.17 gives Ko 1.60 or 1.70 and -S 0.58 or 0.55, inside both bands (R_lambda 141 to 310; a diagnosis with a fitted factor, not a repair). What failed is one rate *set to the late value of the pressure fading*. Full memory is sufficient, not shown necessary.
2. [limits] Turning about the wall-normal axis. In the turning frame Navier-Stokes gains the force 2 Omega x v.
 - Its solenoidal part P(2 Omega x v) acts on general 3-D motion. So turning is no symmetry, and "no fading" is NOT an exact demand on velocity in general.
 - But the page's reason is wrong. C is the other part, (1-P)(2 Omega x v), which pressure cancels and the swirl doesn't feel in that frame. Plane motion independent of y: felt 0, C 5.1. A layer u(y): felt 2.1, C 0.
 - For plane motion independent of y (no walls, or slip walls) zero effect on the exchange IS exact. The form violates it, as Kaneda's theory does. No-slip walls exclude that motion strictly.
 - C measures how a particle's velocity turns, seen from outside. Counting that as lost memory is a closure assumption.
3. [limits] "Without walls and steady" needs "isotropic, no mean flow". Otherwise h_s is a matrix, and half the memory sits on each side of the product, not all on one.
4. [limits] The main assumption is missing from the choices: swirls lose their grip on each other exactly as pressure and viscosity change a particle's velocity. The bold text's first sentence is exact, the second is this assumption.
5. [limits] Also missing: adjoint memory on the receiver; the three memories multiply; Gaussian, independent stirrers. Inherited limits not repeated: R = 0 always solves it; existence of a turbulent state; very long streaks fade swirls that vary along the flow, the same mean shear doesn't; helicity, plane enstrophy; wall-normal vorticity source as y.
6. [minor] "One rate was never needed" holds for conservation only.

MAY BE CLAIMED
- "One closed equation for flow between smooth plane walls, unsolved, no number from data, choices listed" (once completed).
- "It conserves energy in the exchange and keeps averages non-negative, for any memory curve."
- "In steady isotropic turbulence it is Kaneda's theory: Ko 1.72, -S 0.61 (own programs; published 0.66, unexplained)."
- "Uniform carrying gives no fading; streaks alone give none to motion that doesn't vary along the flow."
- "The sixth form, one rate set to the late pressure fading, fails in the box: Ko 3.08, -S 0.32."
MAY NOT BE CLAIMED
- That one rate per swirl broke it, or that memory in time is necessary.
- That turning fades a swirl because it feels a Coriolis force; that all exact demands hold.
- Kaneda's theory for every flow without walls; the box as support for this form.
- Derived from Navier-Stokes, first-principles, one assumption; anything on friction, slope, rotation, or success over version 1.

RAN (this directory): box.py, ko.py, pl.py, wall.py, leak.py; copies of the sixth-form and LRA-box scripts reproduce their logs exactly.
NOT CHECKED: lra_box_check.py not rerun; original papers behind 0.66; any real wall state; size of finding 3; cost; the benched wall work.
