JUDGE REPORT  mode=DERIVATION  item=reports/turbmom_ops/ideas/v2_equation_4.md  commit=80c334c3ffbe
VERDICT: UNSOUND as a derivation ready to freeze or to solve. Usable as a labelled, unsolved candidate, now nearly fully defined for plane walls.
Reason: the change that repairs the streaks breaks another exact demand, which the third form met. Between walls, turning a swirl rigidly about the wall-normal axis now makes it fade. The page reports turning as "holds", from a test without walls.

RULINGS
1. One defined equation: SOUND for plane smooth walls, with small gaps (finding 4).
2. Conservation, positivity, closed averages: SOUND with the earlier conditions.
3. Streaks passive in full: SOUND, walls included, for flow without rotation across it or streamline curvature. The script tests only the case without walls.
4. Turning: SOUND without walls, UNSOUND between walls. Finiteness: SOUND without walls, OPEN between walls.
5. Ko = 1.766: SOUND. Its status: told honestly, with an incomplete count.
6. Reason for the change: SOUND as a reason to leave the third form; UNSOUND as a reason for this replacement in particular.
7. Newly violated: yes, finding 1. To settle first: findings 1, 3, 4, 6.
8. Claims: see the end.

FINDINGS

1. [decides] Rigid turning about the wall-normal axis.
 - This turning is an exact symmetry of the plane channel, so it can't change a swirl's size. P(a.grad)u moves the swirl but does not turn its velocity components. The missing piece, P(axis x u), does not commute with the no-slip Stokes operator. Without walls it does, which is why the script sees nothing.
 - Computed: |C u|/|u| per unit gradient, uniform turning against uniform strain of equal gradient; 170 functions (120 agree within about 20%, usually much better):

 | swirl | P(a.grad)u: turning | strain | P(curl u x a): turning |
 |---|---|---|---|
 | k=(1,2), first Stokes mode | 0.44 | 0.60 | 2e-7 |
 | k=(1,2), wall streak shape | 0.48 | 0.52 | 3e-7 |
 | k=(5,10), wall swirl shape | 0.15 | 0.44 | 2e-7 |
 | k=(5,10), wall streak shape | 0.35 | 0.56 | 1e-7 |

 - H takes the square, so for these shapes turning counts for 12 to 85% of what strain counts for. The shares in a real flow are unknown.
 - The third form's page listed this axis as held "by argument". The fourth page drops the entry without saying so.

2. [limits] Streaks passive.
 - With k1 = p1 = 0 the streamwise surroundings enter only through a_x d/dx = 0. P, V, ln Lambda and hence H and A split into streak and cross-flow parts, with or without walls. The cross-flow part contains neither uu nor uv, and the streak equation is linear in the streaks. So the demand holds in the exchange and in the fading.
 - My wall check (one pair of waves): streak stirrer gives 0; mixing 0; a correlated streak stirrer changes H by 0.
 - Script demands 1 and 2 use plane waves without walls, where the first is zero by construction.

3. [limits] Finiteness at walls.
 - The test is on |C u|^2, not on H. H also has the memories, which damp high modes. With viscous time alone the change from 80 to 160 modes falls from 6.4% to 3.6, 0.9 or 0.2% (viscosity 1e-4, 1e-3, 1e-2 against a unit rate). So the miss is a miss of C, and says little about H.
 - The number is arbitrary: the stirrer is "mode 4 + half mode 5", and the relative sign of two computed modes is not fixed. The other sign gives 2.3% instead of 6.4%. Both miss 2%. The third form's 7.6% used the same stirrer.
 - The growth l^0.85 is one swirl and one wave pair. Very long stirrers at walls were not tested.

4. [limits] What is still ambiguous or unstated:
 - the noise condition does fix the weight uniquely (the same for all s, covariance 2 per triad). The factor 1/2 in A_s and the places in D_s are consistent with it, and H is symmetric and non-negative by form. The third form's two forks are closed;
 - H stands inside its own definition; existence, uniqueness and which solution to take are not shown;
 - "no slip for every field" can't hold for P(a.grad)u itself, which slips. It holds after A_s. Read as an expansion in no-slip Stokes modes it is unambiguous; the page should not be read otherwise;
 - that the stirrer is independent of the swirl is used but not stated.

5. [limits] Reason for the change.
 - The streak demand is exact and was on record before this form. That part is honest.
 - It doesn't single out P(a.grad)u. "The term that stands in the Navier-Stokes equations" is half of it: the exact term also has P(u.grad)a, dropped without mention. That is a choice.
 - So "two choices are gone" is an overclaim: circulation was replaced by another choice.
 - The change moved Ko from 2.07 to 1.77, next to the known range. The page says it knew this and claims no evidence from it. Nothing shows selection by Ko; nothing can exclude it.

6. [limits] Exact demands and points not listed:
 - finding 1;
 - enstrophy of plane motion between walls: not conserved unless A commutes with the curl. Helicity is said to be "not looked at"; in a state that isn't round, H differs between swirl directions, so A does not commute with the curl and conservation is not guaranteed;
 - before a channel solution means something: finding 1 faced, H shown to settle with its own memory, a rule for choosing the solution of H, the starting disturbance and a test that the final state doesn't depend on it.
 The listed violations (spin, shear in the memory, y^2) are correct.

7. [limits] Ko. Own flux and own vectors: 1.7666 on two grids. Cutting the largest stirrers at 0.01 k changes it by 0.02%, the smallest at 1000 k by 0.15%. Area instead of length would give 2.80. No data enters; it is "chosen", not derived. "Fourth value of the night" leaves out 5.08 (frozen time) on the size-change page and the inventor's 1.99, 2.75 and 3.66 for other forms.

8. [minor] The script's turning test is a first-order formula for the change of |k|; it does not build C or H.

MAY BE CLAIMED
 - An unsolved candidate for plane smooth walls, no number from data, choices listed in words.
 - The exchange conserves energy and the averages stay non-negative (earlier conditions).
 - Streaks neither feed the cross-flow motion nor fade each other, walls included.
 - Without walls: no fading by rigid turning, and Ko = 1.766 as a non-blind output.
MAY NOT BE CLAIMED
 - "Rigid turning gives no fading" between walls; that only size change counts there.
 - That the streak demand forces this form, or that it has fewer choices for that reason.
 - Ko as evidence, prediction or derived number; that H settles, or diverges, at walls.
 - Anything about a flow, about curved walls, or success over version 1.

RAN: verify_logs on the script (OK); own ko4.py, wall0.py, turn.py, dbg.py (same directory).
NOT CHECKED: H with its self-consistent memory between walls; the share of turning in a real state; helicity and enstrophy numerically; literature; any flow. "Written before the run" can't be verified (one commit).
