JUDGE REPORT  mode=DERIVATION  item=v6 carrying clock  commit=b8daced5f5619146bc79e9f8c992d77f2dc72f5d
VERDICT: UNSOUND
The exact carrying term is correct but already known and is not shown to be a clock; F1c's count of unknowns is wrong, so "the constant would come out of the carrying" does not follow; the proposed t^3 "share" is not a share as worded.
(Files: carrying.md and oddlaug.md in reports/turbmom_ops/push/v6-one-particle/round_2/. My programs and logs: solrun_* in this report's folder.)

FINDINGS, most serious first. [decides / limits / minor]

1. Claim 4 (F1c) does not follow. [decides] First wrong step, carrying.md:18: "Round flow: one function mu(k), one function T_pair(k)".
 a. In a steady range the exact pair balance already sets the transfer to zero, so T_pair(k)=0 there (round flow has one scalar in T_{ij,m}(k), and it is the transfer). It is not an unknown.
 b. The coincidence condition is then Sum E/(Sum mu) = 0. It holds for mu and for c*mu (the spectrum amplitude moving with c). Who moves T_pair does not enter it.
 c. What is left is the third-average balance 0 = carrying + push. With the three-place joint part zero, the push's term is products of second averages, with no mu. Carrying holds two-place fourth averages. Their joint part is a further unknown, missing from the count; its own equation needs fifth averages and the push again, i.e. the whole of f_2. mu can reach the balance only through it. If it too is set to zero, the balance has no mu at all.
 d. Whether solving the whole of f_2 picks one c, none or many is open. Nothing on the page shows any of the three.
 e. Reversibility: the pieces named are inviscid and time-reversible (given that the push closure keeps the symmetry, as E/(sum mu) does with mu odd). (T, mu) then comes with (-T, -mu). Nothing forces mu>0 or the direction of hand-down; that is a choice not listed.
 f. Not specified enough to build: "Oddlaug's m and Q" (carrying.md:18) are not defined on Oddlaug's card; Q appears in signy.md, which says its second-degree part is given by nothing. Which root and sign of mu, and the settled (no time factor) form of T, are unlisted choices. In shear the card itself says the condition is over-determined (not checked by me).

2. Claim 5 (the t^3 question): the order is right, the comparison as worded is not meaningful. [decides for the stated next step]
 a. Inviscid, Gaussian start: T = tE(R0) + O(t^3); with viscosity there are t^2 terms. d3T/dt3 = d2C/dt2 + d2P/dt2 (C = two-place fourth averages from advection, P = pressure, three places).
 b. The whole fourth averages include the change of E as R changes, which is not forgetting. What must be compared is the second time derivative at t=0 of the JOINT parts, J_C = C - C_gauss(R(t)) and J_P = P - P_gauss(R(t)).
 c. Even then J_C and J_P are not shares of one whole. Each has a part that breaks incompressibility at the second place and they cancel exactly: at that place pressure is just minus the gradient part of advection. My computation (solrun_split.py: Galerkin Euler on the 26 waves with components -1,0,1; 1.1 million random Gaussian starts; statistical errors 1.5 to 3% of each norm; Wick code checked against samples to within 1.5%):

    wave      |J_C|/|J|  |J_P|/|J|  along total: C, P   whole averages (as worded): C, P
    (1,0,0)     0.75       0.31        0.73, 0.27          1.06, 0.09
    (1,1,0)     1.18       0.46        1.09, -0.09         1.35, 0.47
    (1,1,1)     1.16       0.26        1.14, -0.14         1.34, 0.39

 Non-divergence-free parts of J_C and J_P: 11.9/11.9, 7.4/7.4, 9.1/9.1; of the total: 0. "Carrying's share" can exceed 1 and the push's can be negative. A tiny box: it shows the ambiguity, not a physical value.
 d. J_C is itself made by pressure as well as advection (it is a time derivative along the full motion). It does not measure what carrying does by itself.
 e. A large share would not show that mu comes from carrying, that g/r is the duration, or that anything holds in a steady range. A small share would not make F1c "version 2 with a small correction": its trio form is version 2's either way. Norm, waves, spectrum and counting all have to be fixed beforehand, and nothing forces them.

3. Claim 1, "No clock is put in ... the rate is g/r". [decides the title] The formula d f_2/dt = -g.grad_r f_2 - push is right with the same averages everywhere. g.grad_r is a reversible transport. r/|g| is a crossing time, not a rate of forgetting. Counterexample: rigid rotation has r/|g| = 1/Omega, nothing is forgotten, the separation turns and keeps its length; carrying alone would send the pair apart and the push holds it. F1c contains no g/r: its mu is defined by the coincidence condition.

4. Claim 1 is a restatement. [limits] It is the transport term of the Lundgren-Monin two-place equation (page.md section 1 cites them); its third moment is the two-place fourth-average term of the ordinary third-average equation. Split: unique as the advection term of this equation at these variables. Not unique as a share of the effect: by Poisson's equation the push contains minus the gradient part of the advection, so writing du/dt = P[-u.grad u] is just as exact and has no separate push at the second place (the x' leg of T); finding 2c shows what that does to shares.

5. Point 2, "No sweeping". [limits] True of the carrying term with the same averages everywhere: only g enters. Missing conditions: between walls the pair also moves with its mean velocity, so the whole ride is back; it says nothing about two-time quantities or about a closure's mu. "Pair averages at fixed places get this wrong and need special repair" is false as written: f_2 is itself at fixed places, and the exact one-time pair equations are sweep-free. The known difficulty is that of two-time closures at fixed places.

6. "It mixes, it doesn't forget ... Low averages can settle all the same, or come back. Not known which." [limits] Wrong for carrying alone: the solution is explicit, f(g,r,t) = f0(g, r - g t). Reversible and ever finer in g, yes. But with a smooth density of g and independence far away, averages at a fixed r tend to those of independent places (the part from a region of size L carries t^-3, up to a log): they settle and do not come back, in an endless box. That wipes out second averages as well as third. So carrying is no forgetting of third averages in particular.

7. "Crowds pairs only from t^4 on". [limits] Follows, for smooth, homogeneous, divergence-free Gaussian starts without mean flow. Coefficient: n2 = 1 + (t^4/8) (d_k d_l M_ij)(d_i d_j M_kl) + ..., M = <g g> (checked, solrun_streaming.py). It can be zero for special fields (one wave) and has either sign, so pairs crowd in places and thin in others. But carrying alone spoils the pair averages already at t^2: the change in R_ij is not divergence-free (same program). The push is needed from the first order at which carrying acts on R. t^4 is no measure of how good carrying alone is.

8. "The part that is left is still a guess". [minor] Also guessed: all joint two-place averages' evolution (holding them means solving for f_2), and viscosity. "Forgetting" and "the push's part" are not defined (finding 2).

9. "g goes as r, r/|g| is one over the strain ... Right for fluid below the smallest swirls". [limits] g = (grad u) r holds rotation as well as strain; see finding 3. "Right" is asserted, not shown.

10. Oddlaug point 1. [minor] F1 is the settled eddy-damped form with another equation for mu: follows, by inspection. It has no time factor, so it is not the time-dependent eddy-damped closure. "F2 is direct interaction with another kernel" is loose: direct interaction has a separate response and two-time correlations; F2 is one memory kernel on the past E.

11. Oddlaug point 2. [decides claim 4] The free multiple follows for an ideal steady range in round flow, unstirred and inviscid at those sizes, E and mu power laws: Sum E/(Sum mu) = 0 is homogeneous in mu. First wrong step: "Unless something that doesn't use the duration moves the pair's third averages". In such a range T_pair = 0 whatever moves it, so the condition stays homogeneous. Anything further must come from a second equation (the third-average balance), which the card does not state. Not examined there: whether the stirred and viscous ends, where T_pair is not zero, pin c through a whole-range solve.

12. No derivation to freeze. [limits] No table of exact/assumed/constants beyond one "Not forced" line, no limits checked, no prediction. Both pages are labelled HINT, unjudged.

WHAT THE RESULT MAY CLAIM (copy as is):
- "With the same averages everywhere, the two-place chances obey df_2/dt = -g.grad_r f_2 - push (Lundgren, Monin). The first term is exact, holds no number and involves only the velocity difference g. It is reversible transport, not a loss of memory."
- "Carried alone from a smooth Gaussian divergence-free start, pairs stay evenly spread up to t^3; their second averages stop being divergence-free already at t^2, so the push is needed from there."
- "F1 is an eddy-damped closure in its settled form with another equation for the damping. In an ideal steady range in round flow its coincidence condition fixes no multiple of the damping."
- "F1c is a suggested form. Whether following two places fixes the usual constant is not known; the whole two-place distribution would have to be solved, and nothing shows that it picks one value."
- "From a Gaussian start the first departure from T = tE is at t^3 (inviscid). Its advection and pressure parts can be computed; they overlap and partly cancel, so their sizes are not shares."

WHAT IT MAY NOT CLAIM:
- that the pair's motion is a clock, a forgetting rate or a duration ("rate g/r");
- that F1c has as many equations as unknowns, or that the constant comes out of the carrying;
- that pair averages at fixed places suffer sweeping at one time, or that it is unknown whether carrying alone settles;
- that the t^3 split says how much of the forgetting the pair's own motion does, or whether F1c is version 2 with a small correction;
- anything about shear, walls or a benchmark row.
The status line and the 12:20 entry of page.md use "no clock put in" and "rate g/r" and need the same limits.

NOT CHECKED: oddlaug points 3-5 and F3 (its "checked" has no committed program); any solution of F1c; whether ends of a finite range pin c; the quasi-normal spectrum argument for F1c with every joint part zero (not needed above); prior art beyond standard knowledge (no search); lines.md and other round-2 files except joint_part.md, brief.md and the lines of signy.md naming Q. No scripts belong to this item, so verify_logs was not run. No closed file was opened. Nothing in the worktree was changed.
