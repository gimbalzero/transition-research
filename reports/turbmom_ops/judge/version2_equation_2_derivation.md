JUDGE REPORT  mode=DERIVATION  item=reports/turbmom_ops/ideas/v2_equation_2.md  commit=239f86c429b8
VERDICT: UNSOUND as a derivation ready to freeze. Usable as a labelled, unsolved candidate.
Reason: conservation, positivity and the arithmetic of Ko hold. But the page gives two forms that differ by a factor 2 where they should agree, the form that keeps L has a memory that blows up with viscosity, and the fading rate is not defined between walls.

RULINGS
1. Conservation and positivity: SOUND, with conditions the page omits. Closed and exact averages: SOUND only for infinitely many copies.
2. Fading rate H: UNSOUND as a definition between walls. "Carrying drops out": SOUND for uniform sliding, UNSOUND for "carrying whole". "Vanishes at a wall": UNSOUND as stated.
3. Ko = 1.343: arithmetic SOUND. No number from data enters: SOUND. As the output of the equation as written: UNSOUND for the plain form.
4. Table of choices: honest in tone, UNSOUND as complete.
5. List of violated demands: UNSOUND as complete. Survival on paper: OPEN.
6. Claims: see the end.

FINDINGS (step = numbered step of the page)

1. [decides] The memory with L has the wrong sign and diverges (step 2).
 - L is defined by du/dt = Lu, so the forward motion is exp(+sL). The page and script use exp(-(sL+hH)). Viscosity then amplifies instead of damping.
 - For a triad with fading m and viscous decay a (m = 1):

 | a | page | exponent sign reversed | exact damped triad 1/(m+a) |
 |---|---|---|---|
 | 0.1 | 1.23 | 0.83 | 0.91 |
 | 0.5 | 4.0 | 0.44 | 0.67 |
 | 0.9 | about 100 | 0.28 | 0.53 |
 | 1 and above | infinite | 0.16 at a=1.5 | 0.40 at a=1.5 |

 - Between walls, using the script's own operators plus viscosity 0.02, H+L has growth rates near 39. Viscous decay has no upper bound, so finer grids make this worse at any viscosity.
 - The script leaves viscosity out of L and does not say so. The spin test cannot see the sign, because the strength is even in the drift.
 - Under shear the sign reverses the shear's action in the memory.

2. [decides] Even with the sign reversed, the K construction is right only for pure turning. For a decay a it gives m/(m+a)^2, not 1/(m+a). As H goes to 0 the exchange goes to 0, while the exact weak-turbulence value is 1/a. "The exact linear motion in the memory" is therefore not what K delivers for viscosity, nor for the stretching part of shear.

3. [decides] The two forms disagree without L (step 2).
 - Averages contain the product twice, so the plain form has strength integral of exp(-2rm) = 1/(2m). The K form has K = 1 and the factor sqrt2, giving 1/m.
 - The page never gives the noise normalisation. With the one that makes the K form classical, the plain form has half the exchange and Ko = 2.13, not 1.343.
 - The "exact identity" row holds for exp(-sm), which is not the strength of the written J. Script test (3) never squares J.
 - The page does not say which form is the candidate.

4. [decides] H is not defined between walls (step 4).
 - "x (time)" stands for an implicit operator integral over three memories. M contains one of them in the middle; the position of the other two is not given. H is symmetric and positive only for some placements.
 - The squeezing counterpart, its wall behaviour and its motion under L are "not yet specified" (choice h). Conservation and positivity hold for any H, so those checks say nothing about this one.
 - The page discloses that H has not been built.

5. [decides, for that claim] H does not vanish at the wall as an operator.
 - I computed M^T M u for one no-slip triad, with constant time. Tangential Hu at the wall is 4.6% of its maximum on 48 and 96 points; normal Hu is 0. The projection P allows slip.
 - So exp(-sH)u leaves the no-slip fields on which L is defined, and H+L needs a further rule.
 - Its wall-normal vorticity does vanish, as y. That supports the page's estimate "y, not y^2" (open item 2).

6. [limits] "Carrying a swirl whole counts for nothing" is too strong.
 - It holds for uniform a, and for uniform sliding along flat walls.
 - A surrounding solid turning a = W x r gives div((a.grad)u) = -W.(curl u), not zero. Rigid turning is counted as tearing.
 - For surrounding swirls much larger than the torn one, turning supplies 5/8 of the conversion and straining 3/8 (by hand; sampling gives 0.62). Swirls larger than 3.3 times supply 13% of A without walls. The share next to a wall is unknown.
 - So "tearing is the part pressure has to undo" is an assumption, not an identity.

7. [limits] Conservation and positivity need conditions the page does not state:
 - the noise is read in the Stratonovich sense (read as Ito, energy grows);
 - the same noise acts on all three members of a triad, and a wave and its conjugate use conjugate operators;
 - the number of copies goes to infinity, otherwise the averages do not close;
 - every integral converges, which fails under finding 1.
 With these, <Au, B(Au,Au)> = 0 for any A that keeps fields solenoidal without flow through the wall. I also checked the K form between walls, without viscosity: 7e-14. The page's test did not include K.

8. [limits] Ko.
 - Redone with separate quadrature and flux formula: 1.34278, 1.34281, 1.34281 on three grids; A = 0.3433, B = 0.7425.
 - Factor 1/2 (one of two swirl directions), sin^2 factors and triad rates are correct by hand derivation. The flux normalisation gives 0.2198 Ko^1.5 against the textbook 0.218 (from memory).
 - Ko scales as g^(2/3). With g = 1.064 I get 1.400, which matches the value remembered for Kraichnan's model. So 1.343 is that known model at g = 1, not a new result, and it tests nothing about walls or L.
 - It assumes the k^(-5/3) spectrum and the 1/m strength.

9. [limits] Hidden choices missing from the table:
 - which form, and the noise normalisation and reading;
 - the K construction itself (many constructions share the spin strength; the script says the weight was picked to give it), and where exp(-rH) sits relative to K;
 - viscosity absent from the plain form's memory;
 - a carries the swirl without turning its direction; a is independent of u;
 - conversion back from squeezing, and swirl-to-swirl scrambling, are ignored;
 - the mean shear also converts swirls to squeezing but is not in H;
 - the placement of the memories in H.
 The project rule asks for one physical assumption in words; the page lists eight choices.

10. [limits] Exact demands not listed:
 - weak turbulence and the viscous sublayer: in the plain form H scales as velocity, so its memory grows without limit as turbulence weakens; the exact one is bounded by viscosity;
 - rigid turning (finding 6);
 - helicity: conserved by the exact exchange without walls, but by this one only if A commutes with the curl. That is not guaranteed in a lopsided state;
 - enstrophy in two-dimensional motion, for the same reason.

11. [limits] The known obstacle, memory 2.6 to 5.6 times too short in conserving, positive forms (DERIV_LRA_T 9.23.9), is not among the open points. Nothing shows that this rate cures it at a wall.

12. [minor] The two-grid test uses the same flux grid (48) twice (`flux_factor(min(n, 48))`). My recomputation shows no harm.

13. [minor] "Demands written before each run" cannot be verified: page, scripts and logs entered in one commit. The two missed demands are disclosed.

ORDER IN WHICH THE OPEN POINTS COULD KILL IT
 a. Findings 1-3: which equation it is, and whether its memory is finite with viscosity.
 b. H and its squeezing counterpart between walls (findings 4-5).
 c. The weak-turbulence and viscous limit (findings 2, 10).
 d. Shear (page item 1). It cannot be tested before a and b.
 e. Wall vorticity y against y^2; memory length at the wall; the slope constant.
 f. Cost. It decides whether this is a usable 1-D equation, and is unmeasured.
 1.343 being low does not kill it.

MAY BE CLAIMED
 - An unsolved candidate family. For any linear smoothing that keeps fields solenoidal without flow through the wall, applied alike to givers and receiver, the exchange conserves energy, and the averages stay non-negative in the many-copies limit while the integrals converge.
 - Kraichnan's test-field rate at g = 1 with the classical 1/m exchange gives Ko = 1.343, with no number from data; not blind, and known apart from the choice g = 1.
 - The 1/m-normalised K form returns the first form's spin strength where H and L commute.

MAY NOT BE CLAIMED
 - "Exact linear motion in the memory", or one defined equation.
 - That the plain form as written has the classical limit or Ko = 1.343.
 - That H vanishes at the wall, that only tearing counts, or that every choice is counted.
 - Derived, first-principles, one assumption, or anything about shear, the wall layer, the slope constant or any flow.

RAN: verify_logs on both scripts (both OK); own checks t1, t2, t3, t5 (output in out.txt, same directory).
NOT CHECKED: Kraichnan's papers and other literature; H with its real time operators; helicity and enstrophy numerically; any flow. My wall check of H is one triad at constant time. An uncommitted file, validation/turbmom_v2_wall_squeezing.py, appeared in the worktree while I worked; it is not mine and was not read.
