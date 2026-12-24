JUDGE REPORT  mode=DERIVATION  item=ideas/v2_equation_8.md  commit=493f301  (Halvard)

VERDICT
(i) Equation: items 1-5, read as a closure for steady states: **SOUND WITH LIMITS**. The closing restatement "dT/dt = -M T + σ, item 3 is its steady state": **UNSOUND**.
(ii) The two tests: numbers reproduce exactly, but as evidence for the eighth form they are **UNSOUND**.
Reason: the tests use a hand-set constant loss about five times stronger than the form's own fading. With its own fading, the page's cases go badly negative, even from round starts.

FINDINGS
1. [decides i] **Two different equations.** h_s starts at zero and grows with lag, so G_s is no exponential and no M exists. dT/dt = -M T + σ equals items 3 and 4 only for one constant loss. The page says so in the second test ("with one loss rate") and drops it in the conclusion. Equivalent with memory is an age equation: (∂_t + ∂_s) T(t,s) = [(L - P h_s P) on all three] T(t,s), T(t,0) = σ(R(t)), exchange from ∫T ds. A constant rate also loses the Kaneda row.
2. [decides ii] **The hand-set loss is too strong.** I computed h_s from items 4-5 in the page's box, unit energy. The triad time equals that of a constant loss 0.18 k^(2/3) (median; 0.13 to 0.18 over four states). The tests used 1.
3. [decides ii] **With its own h_s the form fails** (age.py; checked against constant loss):

| Start, stretch/turn | Form | Lowest, page's units |
|---|---|---|
| round, 1/3 | item 3 as written | -1.8 (step halved: -2.1) at t = 5, growing; page: 0 |
| round, 1/3 | memory kept | -0.17 (halved: -0.16; longest lag 16 instead of 10: -0.17) |
| one-component, 1/3 | memory kept | -0.16; page: 0 |
| energy in the largest waves, no main flow | memory kept | -1.7 (halved: same); item 3 as written: 0 |

 So mark A (-1e-6) and mark D (-1e-3) both fail for the form itself. The last row reverses the page's diagnosis: there keeping the correlation causes the negative values.
4. [decides ii] **D depends on the constant.** The page's own kept-correlation program with loss 0.1 instead of 1, a weak main flow and decaying M: -3.7 and -13, the same at two steps.
5. [limits] **A steady state with a negative average exists**, for constant loss. Loss 0.3 k^(2/3), viscosity 0.3 k², a general velocity gradient of size 1.75, uniform drag 0.334 (a legitimate part of L): solved to 4e-17. Wave (0,1,0) has eigenvalues -0.0097 and +28.7 times the mean energy per wave: nearly one-component. Every triad correlation decays. Time marching goes there from a positive start, so steadiness is no protection. I did not construct one with the form's own h_s, nor with walls.
6. [limits] **Program.** Coefficients b exact (own convolution, 8e-16). All three source members, mirror waves, linear part, splitting and drag on T are right. But σ is **half** the exact Gaussian source (Monte Carlo: factor 2.03 ± noise): the b's are halved because pairs come twice, and σ needs both orders. With the factor restored, all page cases still hold at loss 1.
7. [limits] **Marks.** A and D were met as written, for hand-set loss. C fails its 2% at 3/10, as admitted. "Alone and together" means nine combinations; three were run, unsaid. The rest hold at loss 1, or grow without end (3/1).
8. [limits] **E is misread.** The turning-only cases have no drag, yet are 15 to 78% off. They relax to equal energy in all waves, and the exchange itself vanishes (100 times smaller by t = 160). With stretching, the lasting difference is the drag.
9. [limits] **To be stated:** k+p+q = 0 without conjugates; adjoints in the energy inner product; σ with both orders; which R enters h_s when unsteady; that ∫ds exists only if fading beats growth. Convergence over infinitely many waves is not shown. No slip and pressure are fine. The kept form carries T for every age, not R alone.

TABLE ROWS
- **Energy:** right, for any memory.
- **Exact linear motion:** right for the three-swirl correlation at given h_s. Not for the fading, where stirrers' shear, turning and wall motion are missing.
- **Uniform carrying:** right, also with mean shear and with h_s computed without the stirrers' motion: a constant velocity has no gradient, and its phases sum to zero.
- **Kaneda:** right for round, steady turbulence without main flow, with items 3-5. Wrong for the closing restatement.

THE BENCHED RELATIVE
a8's triple correlation is the same expression: G_k⊗(G_pR_p)⊗(G_qR_q) + ... = (G⊗G⊗G)σ(R). New: the fading rule, no calibrated constant. a8 was stopped by its two-time rule (R5); its screen also failed the equal-time rule (R2: -4.3e-3, then -6.8e-3). Dropping the two-time claim answers R5 formally, but removes the only known guarantee for R. R2 applies here in full. a8 was already a steady-state form, so "state taken as unchanged" does not explain its failure (its iterates were not converged).

ASSUMPTIONS, NUMBERS
No data number is in the equation. The hand-set loss decided the tests. Unlisted: Gaussian independent stirrers; memories multiply; two different memories (A_s, G_s).

READY?
- **Weak shear in a finite range of sizes:** yes on paper, once finding 1 is settled and the wave vectors move with the flow (without walls L alone doesn't contain that).
- **Wall version:** no. First settle which time form is meant, and what a negative state means for a solution.

MAY BE CLAIMED
- "Items 1-5 are one closed, unsolved steady-state closure between smooth plane walls. It conserves energy triad by triad, carries the exact linear motion in the three-swirl correlation, ignores uniform carrying, and is Kaneda's theory in round steady turbulence."
- "With a hand-set loss of 1·k^(2/3), eight small-box cases stayed non-negative when the correlation was kept."
MAY NOT BE CLAIMED
- "From round states the form is usable"; "the shortcut was at fault, not the closure"; "steady flows are safe".
- That dT/dt = -M T + σ is the eighth form, or has Ko 1.72.
- That the tests tested the eighth form; anything about walls or rows.

RAN (this directory): v/pos.py (log identical), coef.py, sweep.py, rand.py, long.py, hbox.py, age.py, steady.py, chk.py. Several took 1 to 5 minutes, over the one-minute guide.
NOT CHECKED: any wall state; moving wave vectors; Ko rerun; published papers; a steady negative state with the form's own h_s. One batch (item 3 at half step, four cases) returned nothing; 1/3 was rerun alone, the other three not.
