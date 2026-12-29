JUDGE REPORT  mode=AUDIT  item=v6 S1 screen  commit=cfe5273610f79067a356ef46f0e9feb8f715d0f7
VERDICT: NOT UPHELD
The program reproduces, but the hand derivation is wrong: S1 is first tested at order t, not t^2, and N is not the quadratic part of the push, so claims 1, 2 and 5 do not stand as worded.

Paths below are under reports/turbmom_ops/push/v6-one-particle/round_2/. My programs and logs are in ragnfrid_out/. "Share" means share of mean square, Gaussian weight, that is no sum.

FINDINGS

1. [decides] The order-t push has a cubic part that is no sum. lines_s1_t2.md:2 says the odd part is "linear in the velocities", so "S1 is first tested at t^2". False. The conditional mean at a third place is BV plus t times a quadratic in V, so m_k m_l holds t times a cubic, with v-times-v' terms, and so does the pressure push. My draws (own_hermite.py, c3 against c1):
   spectrum 1: share 0.796 +- 0.010; spectrum 2: 0.721 +- 0.011 (cut 10, separations 1,2,3,4,6,8, weight r^2).
   Uncut (48^3, cut 21, separations 2,4,6 in 32-grid steps): 0.877 +- 0.019 and 0.761 +- 0.013.
   The linear part gives 0.000, and the projector passes a direct check (own_projcheck.py).
   Parity does make <a v v'> start at t^2. It does not make the push, or <a vvv>, start there.

2. [decides] N is not "the quadratic part of E[X|V]" (lines_s1_t2.md, "By hand"). The order-t cubic part, weighted by the order-t third cumulant, also enters <X VV> at t^2. N subtracts only the linear leakage, l.<VVV>. The true degree-2 coefficient is c2 = N - (cubic part contracted with <He3 He2> under the third cumulant).
   Shares of N: 0.811 and 0.815 (mine; the author has 0.818 and 0.829 over 1..12).
   Shares of the true quadratic part: 0.766 +- 0.003 and 0.777 +- 0.007; uncut 0.764 and 0.791.
   At the smallest separation the true quadratic share is 0.38 and 0.48, below the 0.5 line.

3. [limits] The t^2 push also has a degree-four part that was never mentioned or computed. It is nearly as large as the quadratic one (mean square 21.6 against 25.7; 27.0 against 38.2), with share 0.976 and 0.974. It adds to the case against additivity, but "four fifths of what the rest knows" (result_s1.md:15, page.md "For Ada") is not what s measures.

4. [limits] "S1 keeps of N exactly its projection" is not exact. S1 projects under the pair's own non-Gaussian chances, so the additive part of the order-t cubic also enters S1's <a v v'> at t^2. The effect is small: f^2 goes 1.18 to 1.15 and 1.14 to 1.11. For f, N is the right measured ingredient; this term is what is missing.

5. [decides claim 5] f > 1 depends on the weight r^2, which nothing forces. The author's own program and draws, weight changed only (author_read_other_weights.log):
   weight        s (sp.1, sp.2)    f (sp.1, sp.2)
   r^2           0.818, 0.829      1.131, 1.096
   equal         0.731, 0.766      1.040, 0.985
   1/r           0.671, 0.730      0.967, 0.909
   1/r^2         0.626, 0.704      0.890, 0.841
   The author's per-separation f^2 is already below 1 at steps 1 to 3 (0.60, 0.76, 0.99; 0.55, 0.77). s stays above 0.5 under all four weights. "About four fifths" does not.
   f also concerns only the cross moment <a v v'>. S1 returns <a vv> and <a v'v'> exactly, which the Gaussian rest does not, and in the push norm it is strictly nearer than the Gaussian rest (it removes the additive share).

6. [upholds claim 3] Both misses are faults of the controls.
   d2R/dt2: my uncut draws (64 per spectrum, other seeds) match the author's uncut formula within 2.5% and 2.2% (line 3%), with sizes 6 and 7 within 1 standard error (own_controls.py).
   <aV>: my draws give max 3.56 and 3.27, mean square of the ratios 1.90 and 0.91 (about 1.4 expected), so nothing systematic.
   The counts 85% and 58% in result_s1.md assume 72 independent entries. Only 48 are distinct (about 72% and 44%), and they are correlated between separations. The author's ratios have mean square 3.9 and 3.6, with many above 2, in correlated blocks.

7. [decides claim 4] The frozen line says "Controls (a miss: no answer)" and has no excuse clause. "No answer yet" is the right reading and should not be lifted: excusing the controls after s was seen is an amendment. The table's consequence, "wrong at the first place it speaks", would also be false (finding 1).

8. [limits] Convergence. Draws: fine (se 0.002 to 0.004, and mine agree). Net: 32^3 is free of aliasing for these products by my count; it was not varied. Wave cut: not varied by the author. Mine at matched separations moves the shares by up to 0.03 and f by up to 0.05 (different seeds), so agreement within 2% in the cut is not shown. No qualitative result changes.

9. [minor] Choices not on the list in lines_s1_t2.md: the Gaussian norm, stopping at degree 2, the wave cut.
10. [minor] The made-up-sum control is built from the same basis it tests, so it cannot catch an index or swap error. No control touches the t^2 <aVV> path (my reproduction of N's share covers it).
11. [minor] The divergence number is described as S1's tensor, but the program computes the missed part, over the missed part's terms. There is no control on it.
12. [minor] The 32-draw trial (s = 0.807) has no committed log. The programs are .py.txt, so tools/verify_logs.py does not cover them.
13. [limits] This is a screen (rule 5): it is not evidence for a result or the README. The inputs are true statistics, not a time march of S1. S1 itself would already differ from the truth at t^2 in its own chances.

WHAT CHECKED OUT
- s1_t2.log.txt and the control log reproduce exactly from the author's draws; draw a1 is bit-identical when regenerated.
- The Gaussian rule's change at t^2 (2 M(R0,R2)) and the Gaussian fourth moment are right.
- The swap of places with a uniform minus sign is right for every entry that survives sym() (all have an odd number of n indices).
- Index order, symmetrisation and cross-group products show no fault; an independent estimator agrees on N's share and on f.
- With m dropping out without viscosity, the two containment equations are the additive projection, so the pressure part of S1 is tested fairly, on a start its card names (test 3, "Gaussian start"). The card's "pass" on that test does not cover what is found here.

WHAT THE RESULT MAY CLAIM (screen-grade; round flow, no viscosity, Gaussian start, two spectra, waves cut as stated)
- "The committed screen gives no answer by its own lines: two controls missed for spectrum 2. An audit traced both to the controls."
- "N, the second moment of the non-Gaussian push at t^2 less its linear leakage, is about 0.8 no sum (r^2 weight; 0.6 to 0.8 under other weights). N is not the quadratic part of the push."
Found in this audit, after the fact, not under the author's lines and not replayed by anyone else:
- "From a Gaussian start, S1's pressure push is already wrong at order t: the cubic part of the true push is 0.72 to 0.88 no sum. S1 as written is not exact there."

WHAT IT MAY NOT CLAIM
- "S1 is out by the lines."
- "S1 is first tested at t^2", or "the odd push at order t is linear".
- "Four fifths of what the rest knows of a pair is joint."
- "S1 is no better than the Gaussian rest alone", beyond <a v v'> at t^2 under r^2 weight.
- Anything about later times, settled or developed turbulence, shear, viscosity, walls, the physical claim "only a sum" in states turbulence visits, or a joint form with a derived part.

NOT CHECKED
- Degree-four and cubic numbers by a second method (only draws, on two nets).
- The effect of the draws' own shell spectrum on the t^2 Gaussian rule beyond what independent draws show.
- The divergence figure 0.19.
- Signy's tests other than the Gaussian start; lines_gauss_rest.md and c1.py.txt beyond the formula the control uses.
- No closed, scores or sealed file was opened. Nothing in the worktree was changed.

To rerun mine: own_hermite.py draw <spec> <group> 20 own_<spec>_<group>.npz (8 groups a spectrum, about 80 s each), then own_hermite.py read <files>. Uncut: NET=48 CUT=21 SEP=3,6,9 with 8 draws a group.
