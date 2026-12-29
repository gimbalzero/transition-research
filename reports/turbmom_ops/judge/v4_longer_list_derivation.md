JUDGE REPORT  mode=DERIVATION  item="v4 longer list" (push/v4-mean-and-swirls/longer_list.md)  commit=cb5aa1a00
VERDICT: UNSOUND
A is correct but only restates the equations; B does not follow from its stated premises; claim 3 rests on A alone and is worded too broadly.
Judge: Hallgerd. Marks: [decides] [limits] [minor]. LL = longer_list.md.

FINDINGS (most serious first)

1. [decides] B needs a premise the page does not state, and as written it is false.
 - (c) says M is a sum over trios of WAVES, and waves (u') vary along x. So no trio in M has a leg that does not vary along x. (a) speaks of terms with U, which are not in M: they sit in the exact linear operator and the exact mean equation.
 - Steps 1-2 carry the coefficient from a trio with a mean leg to M's trios. That needs (d): one coefficient function governs every trio, mean legs and wave legs alike, and turning may turn a wave into part of the mean. (a)+(b)+(c) do not say this.
 - Counterexample to the literal text: give each wave trio the weight g = 1 + a*min/max (a > -1, a != 0) of the three HORIZONTAL wavevector lengths, and leave all terms with U exact. M is quadratic, depends on the trio only, keeps the U terms exact, commutes with turns about the wall normal (among wave fields), and M != N. My check (hallgerd/chk.py; periodic box, random field, modes -2..2, a = 1): energy sum 1e-16, helicity sum 6e-17, |M-N|/|N| = 0.61, 90-degree turn mismatch 4e-15. A box tests only the quarter turn; that g is unchanged by any turn follows from its depending on lengths alone.
 - The same g tends to 1 when one partner is much longer horizontally in every horizontal direction (by the formula; not a claim about wall-normal scale). It so escapes two of the objections that sank let_go.md's family (turning on the wave trios, carrying by large swirls), though it still breaks Kelvin.
 - Under (d), step 2 is right (any horizontal wavevector can be turned to k_x = 0; a collinear trio then lands wholly in the mean, which is exact too). But (d) forbids the model to tell mean from waves. Every model that alters only wave-wave trios, the restricted one included, tells them apart by construction, so under (d) B says little more than "altering only those trios singles out x".

2. [decides] The fairness of (b) is not argued, and the loophole is misdrawn. The exact symmetry turns the state AND the direction of averaging together. (b) turns the state and holds x. A rule that carries the averaging direction e and depends on legs' components along e respects the real symmetry and falls outside B; the restricted model is one. "Where it doesn't reach" names only a direction "taken from the state ... and not fixed in the rule". A direction that is chosen, not read from the state, and turned with everything, is not named.

3. [decides for wording] A is a tautology and the page does not say so. Kelvin's theorem for every loop at every instant and state is the momentum equation up to a gradient; with div u = 0 and the walls that is the whole of the equations. So "demand A, then M = N" is "demand the equations, get the equations". The steps are right (the circulation rate gains the loop integral of D; curl D = 0, div D = 0, no flux). "Kelvin's theorem alone leaves nothing" and "Whether it is right to demand Kelvin's theorem ... a choice" never tell the reader that this demand is the equations themselves.

4. [limits] Claim 3 is broader than A. A covers one class: one velocity u = U + u', the exact mean equation, M divergence-free, no flux, no x-mean, and circulation of u itself round loops carried by u. "Each reduced one breaks Kelvin's theorem" does not cover models with further fields, several carrying motions, or a circulation theorem for another velocity or other loops (from the literature, not checked here: alpha-type models keep one of that kind). "In single motions" holds where curl D != 0, not in every motion (u' = 0 breaks nothing). "The whole list" adds nothing to the argument: Kelvin does all the work, and "it can only say what such a model breaks" is not shown beyond this.

5. [limits] Claim 4 is incomplete. Missing: (d) (finding 1); the turned-direction case (finding 2); A's equivalence with the equations (finding 3); coefficients that depend on the state (on U, say, or the spectrum) while M stays quadratic in u', which (c) excludes but the loopholes do not list ("M isn't quadratic" is not that); and B's need for continuously turnable wavevectors with mean legs, so a layer without ends. In that layer page.md section 2 says the mean-over-x share of the cross-section-varying motion tends to vanish (if the correlation is integrable with positive integral), so the split B is about may be nearly empty there. The page states only "layer without ends; a periodic box allows few turns".

6. [minor] Uniform push. LL says D = 0 "but for a uniform push along x or z; D holds no mean over x, and the mean flow's own balance fixes the one along z". A uniform push IS a mean over x, so "no mean over x" removes both at once; no mean balance is needed. (If loops round the box are included, as "every closed loop" says, it never arises.) That M has no x-mean is used and not listed among M's properties. No-slip walls raise no problem: D need not vanish tangentially, the loop argument is unaffected. A periodic box without walls would also leave a uniform y component, removed the same way.

7. [minor] B's coefficient is really a kernel in three heights and three components. Exactness for arbitrary divergence-free U at (0,k_z) does pin it on divergence-free arguments, so one trio at a time is fixed; the page does not show this. The values used sit on a set of measure zero in a continuous spectrum, so B also needs the coefficient defined pointwise or continuous there; (d) with turn invariance supplies it only if stated so. Trios with a leg without any horizontal variation are U(y) legs, exact in the mean equation, and raise no further issue.

8. [minor] page.md "For Ada" 17:23 repeats "only the full flow meets it. So the list can't lead to a cheaper moving model" without the class of finding 4.

The let_go family is rightly excluded: its g depends on k_x, so (b) already fails among wave trios unless c = 1; (d) is not needed for that sentence.

WHAT THE RESULT MAY CLAIM
- A: "For a model with one velocity u = U + u', exact mean equation, and M divergence-free with no flux and no x-mean: demanding Kelvin's theorem for all loops carried by u, at every state, is demanding the Navier-Stokes equations, so M = N. This is a restatement, not a new restriction."
- B: "If ONE trio coefficient, depending only on the trio and heights, governs mean and wave legs alike and is unchanged by turns about the wall normal with no regard to x, then exactness of the mean-leg terms forces it to be exact everywhere (layer without ends)." With: such a rule may not know the averaging direction.
- Claim 3: "Within A's class, a moving-wave model that differs from the flow breaks Kelvin's theorem (for u, loops carried by u) wherever curl(M - N) != 0; the restricted model generically does."
- Claim 4: the two loopholes it lists are real; the list is not complete.

WHAT IT MAY NOT CLAIM
- That (a), (b), (c) as written force M = N.
- That turning symmetry of the equations excludes exchanges that single out the averaging direction.
- That Kelvin's theorem is an extra demand which, with the list, "turns out" to leave no freedom.
- That every reduced model of moving motions breaks Kelvin's theorem, or that no cheaper moving model exists.
- Anything about averages, T, or the mean flow (the page rightly claims none).

NOT CHECKED
No check script or prediction exists (none run; tools/verify_logs.py not applicable). Alpha-type models and the converse Kelvin theorem are from my own knowledge, no paper opened. The renaming-rule sentence was checked only against theory_book/README.md's one row. Whether my counterexample meets demand 9, demand 10 or a full wall-bounded run (only a periodic box). Version 3's list was read on origin/claude/v3-motion, unjudged. Nothing closed or sealed opened. Worktree unchanged; my files are only in scratchpad/hallgerd/ (report.md, chk.py, kept).
