JUDGE REPORT  mode=DERIVATION  item=v6 step 1b  commit=ff574ce70b1b740d63f5a2f79f8e3d46b77a1e3b
VERDICT: UNSOUND
T2b keeps the demands the page lists, but the list omits an exact one that removes both coefficients offered, so "the stop line is met" does not follow; section 5's result holds only under conditions the page does not state, and section 8 item 2 is wrong as worded.

Paths: page = reports/turbmom_ops/push/v6-one-particle/page.md. Programs and output: chk1.py, chk2.py, chk3.py, checks.log in /tmp/claude-0/s/546368170825/scratchpad/asgerd_out/. Marks [decides] [limits] [minor].

RULINGS BY CLAIM
1 (T2b): holds against the listed demands, if a base closure exists. Fails as a statement about exact demands (finding 1).
2 (c w s^2, c(s)): does not stand as written (findings 1, 2).
3 (stop line met): does not follow.
4 (dS/dt): holds with conditions (finding 3). "Any followed averages" is false without them.
5: partly (findings 4 to 6).

FINDINGS (most serious first)

1. [decides] A missing exact demand: weak fields (page 18-31, 49-60). As the amplitude a goes to 0 at fixed shape, without mean shear, Navier-Stokes becomes the linear Stokes equation, so third averages change at the viscous rate, with a correction smaller by a factor of order a. w = loss/energy does not depend on a. The added term changes a third average T by -3 c w T, the same order as the whole exact rate. A base closure that meets this demand stops meeting it once the term is added. chk1: three waves of one size, random shift; exact rate/T = -0.0300, with the term -0.036 (c=0.1) and -0.090 (c=1), unchanged for a = 1, 0.01, 0.0001. That state is periodic. A homogeneous state with far places independent (identical non-Gaussian swirls of one size placed at random) gives the same order by the same linearity (argued, not run). So no constant c > 0 survives. Nor does c(s): s is a ratio independent of a, so a weak field with s not zero still gets an order-one error. What this does not show: that nothing free is left. The demand does not by itself exclude a coefficient that vanishes with amplitude; none is on the page.

2. [limits] Claim 2 also needs (page 60): (a) continuity of c at 0; c(0)=0 alone allows c = 1 for every s not 0, which fails at the same order as a constant. (b) c >= 0. (c) s built on "du/dx" picks an axis; in uniform shear it is not a scalar (requirements R2). "Removes this c" is right: from a Gaussian start T = 0, so the first time derivative is untouched and the second is wrong. "Right at first" means only that. The Gaussian-start demand is not in section 2's table, so "every demand listed in section 2" and the list used in the claim differ.

3. [decides for the wording of claim 4] Conditions of dS/dt = -nu sum k^2 (page 65-72, 93-95). The step itself is right: ln P* is a sum of multipliers times the followed functions, so dS/dt = average under P* of the divergence of the motion. I re-derived it, and chk2 confirms it on a damped, driven three-mode exchange: trace = -1.7; one-mode chances give -1.69986, all pair chances -1.69995. It needs:
(a) Finitely many amplitudes. The sum grows without bound with the cut; nothing is shown about the field itself.
(b) The most disordered distribution exists, is attained, has finite S and changes smoothly. For "any followed averages" this fails: following <x^2> and <x^3> has no maximiser, and following sets that leave a direction unbounded gives S infinite.
(c) Followed averages are of fixed functions of the present amplitudes.
(d) "Mean shear keeps volume" is not true wave by wave. For a wave k in shear the amplitude volume changes at khat.S.khat (chk1: determinant 1.2247 = |k0|/|k|). It cancels only if the waves kept are mirror symmetric. In uniform shear the wave numbers move, and no such fixed finite set is shown.
(e) "Smooth chances" is the wrong condition; it must be "finite disorder". Settled states of such closed equations exist. chk3: pair averages with the Gaussian rest, on the Lorenz system (a driven three-mode set) at r = 10, settle at mean (0,0,9) with a non-zero fluctuation (variance 48 along one direction). That is the exact equal mixture of the two steady flows. S there is minus infinity. So "has no settled state" is false without the qualifier. Smooth f_n that only singular fields can carry are also not excluded.
With (a) to (e), the candidate cannot hold still any f_n that has a finite-disorder completion. Whether real settled f_n have one is an assumption, natural but not proved.

4. [limits] "The assumption that broke" (page 73). What the calculation removes is "the rest carries no order beyond what the followed chances force, at every instant". "Forgets at once" is a gloss. "The squeezed part goes into ties between the followed places and the rest" is not shown: it can be any order the f_n do not display, including order wholly among unfollowed places. Supported: "into order that the followed chances do not show".

5. [decides for section 8] Items 1 and 2 (page 85-86).
"Unlike for more places" is wrong for the flows item 2 assumes. With finitely many amplitudes, n large enough places fix every amplitude (3n equations), so f_n fixes the push and more places remove the freedom too. T1 works only because new patches can always be added, that is, with infinitely many amplitudes, where the embedding theorem cited does not apply.
Takens speaks of one system's own record, for generic dynamics and observables on a compact invariant set. It does not cover T1's made-up starts, symmetric flows automatically, or the past of chances without a further step (not given). "A moment later the velocities differ" is about the future.
"The simplest such claim fails because it has no past", "both point the same way: the followed particle needs its past", and "A rule needs a past" (95) do not follow. What failed is one reset. The page's own line 72 says random stirring adds disorder and can balance the loss: a memoryless rule of that kind is not excluded. T1 excludes exactness for every flow, not a memoryless rule that claims which states are visited.

6. [minor] Section 6 (page 77) follows for n = 1 plus pairs, uniform shear, a maximiser existing, and states unchanged by x -> -x, u' -> -u'. Then f_1 is even in u' and so is P*. "Look the same upside down" should say this. 10 variables and about 10^12 numbers: right.

7. [limits] Also needed in T2b and not stated: a base closure at n places meeting the demands is not shown to exist (section 5 says so itself); and "drag plus push keeps averages possible" needs the continuity and uniqueness that section 5's "What stays" asks of the base. Under those conditions the term's own action is right: chk1 gives rate 0 for first and second averages and -3cwT for third. A second unlisted demand: the form of equations (2), (3) (D_ij positive, P_ii = 0 at each velocity) for the sum; not shown either way.

THE STOP LINE
Not met as argued. T1 stands as a limit on exact rules from present chances (not re-run by me here). T2b shows that the listed demands do not fix a closure, if one exists. It does not show that exact demands leave one free.

WORDING THAT MAY BE COPIED
- "In flow without walls with the same averages everywhere, the listed demands of section 2 do not fix a closure at n >= 2 places: if one meets them and keeps averages possible, adding the drag-and-push term with c >= 0 gives others (under continuity and uniqueness)."
- "The constant c fails a Gaussian start at second order in time. It also fails the weak-field (Stokes) limit, and so does any coefficient that does not vanish with the amplitude, c(s) included."
- "For a flow cut to finitely many amplitudes, driven steadily, with mean shear only over a mirror-symmetric set, and followed averages for which the most disordered distribution exists: resetting to it at every instant gives dS/dt = -nu sum k^2. So the closed equation has no settled state of finite disorder. It may have singular ones."
- "For every n some made-up states share n-place chances and differ in rate. Whether a past removes this freedom is open."

WORDING THAT MAY NOT BE USED
- "Exact demands leave a number (or a function) free"; "the brief's stop line is met".
- "Right at first from a Gaussian start is met by c(s) for any c with c(0) = 0, so a function stays free."
- "Any followed averages" or "no settled state with smooth chances" without the conditions above.
- "A rule needs a past"; "for a past, unlike for more places, there may be no freedom".
- "The squeezed part goes into ties between the followed places and the rest."

NOT CHECKED
T1's numbers, patches programs (filed as .txt; not re-run; tools/verify_logs.py not used) and equations (1)-(3), which are outside the five claims; any cited paper, Takens included; prior art and record pages of section 7; the maximiser for a continuum field; the far-independent weak-field state numerically; wall-bounded bases other than a symmetric channel. No closed file opened. The earlier report was opened only after my own checks; I agree with its T1 and reset results. It does not raise findings 1, 3(d) or 5; on 3(e) it already said "finite disorder", which the page dropped. Worktree unchanged. My first runs of chk1(C) and chk2 had two slips of mine, noted and corrected in checks.log.
