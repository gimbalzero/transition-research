JUDGE REPORT  mode=DERIVATION  item=v3 medium from relatives  commit=96d65b0a2724a37aafdae1fabf1bf1d30603aa7f
VERDICT: UNSOUND
The narrow core of section 2 stands, but section 3's "no ceiling" is argued with motions that are not the eddy whose medium is used, section 5 concludes more than follows, and section 1 leaves choices unlisted.
(page = reports/turbmom_ops/push/v3-motion/medium_from_relatives.md)

FINDINGS
1. decides. Section 3 (page:21-25). The trial motions sit at Y >> bH inside the medium of eddy H, which is held fixed. By the form's own definition a motion of size Y has the medium of the relatives smaller than bY. M(y/(bH)) equals the share of the eddy's own g (ln y weight) above y/b, so the medium can follow the motion itself. Read that way the ratio int(g/y) / int(y M 2s:s) is unchanged by stretching the motion, and the 1/M(Y/(bH)) growth is gone. What page:23 shows is that one frozen medium of finite reach gives no bound over all disturbances. It does not show that nothing in the energy balance limits an eddy in its own medium.
 - For b<1 the conclusion can be rescued, by another argument: take rolls with g>=0 confined to a band [1, 1+d] with 1+d < 1/b. All of the motion's own medium lies below y/b, so M=0 on the whole support, the drain is zero and the ratio is infinite. Such a motion does not stand on the wall, so it is not one of section 1's relatives.
 - For b=1 (and b>1) this construction fails: M is not zero where the motion is. Whether a ceiling exists there is open. I neither proved nor disproved it.
 - "~1/M" also holds only for motion detached at height Y. A motion of size Y that reaches the wall also strains the layer where M is near 1.
 - My check of the frozen-medium statement (fixed.py, M=exp(-y), single Fourier mode, slip wall): the largest kappa runs from 2e2 to 3e30 as the wavenumber falls from 1 to 0.125. It does diverge. These are not converged numbers, as expected of a divergence.

2. decides. Section 5 (page:31-33). From section 2 and the judged stack result it follows only that the gradients cannot all come from exact stretched copies: some motion at height y is ever finer than y. The judged report binds here: page.md section 3 says nothing there is against "cycles whose *large* parts are copies while the fine parts differ", and the report forbids claiming such cycles are ruled out.
 - "Doesn't stand on the wall" is not derived. A wall-standing eddy whose internal layers sharpen with y u*/nu is not a stretched copy, gets finer than y, and is not excluded.
 - "Lives in the eddy's own strain" and "strain nearly even over the fine motion" assume a gap in size. Section 4 (page:29) says there is no gap. Fine motion starting at size y and going down has no such separation at its upper end.
 - "nu_e = a u* y" is dimensional analysis given that the fine motion depends on u* and y only, and is a scalar. If it is what lies below a cut of size l = c y, then a depends on c. That is the border b again, not only "a number from elsewhere".

3. decides (claim 1; rule 11). "With n and the shares as outputs ... left: b, a scalar answer, existence" (page:14) is not the full list. Unlisted or not owned:
 - One motion, one shape, one branch, one box shape, stretched. Card 4A lists "family, symmetry" and the wall join as free or open; the page drops them.
 - The sharp cut at bH. It is a cutoff; a graded weight is another reading, and nothing forces either.
 - Larger relatives are in neither the mean nor the medium, and the relatives do not feel the eddy whose medium they are.
 - The viscosity is read from the relatives' share of the MEAN stress and then applied to the eddy's own strain, instantly, uniform in the plane. "Answer the mean shear as a viscosity does" covers only the first half.
 - g>=0 is assumed. n copies per ln H' are added with no cross-stress, though sums of solutions are not solutions.
 - n is not a test: it rescales whatever stress a state has to fit u*^2, so the momentum condition can no longer fail (in C'' it could, by g>u*^2). The page should not count this as a gain without saying so.
 - "Smaller relatives" means b<=1. The example and the doubling test use b=2 (page:28-29), which puts larger relatives and the eddy itself in its own medium.

4. limits (claim 2). "Relatives alone can't be the medium, for any b, any shares, steady or not" (page:18). The judged result does reach a family whose members drain each other through nu_e: its energy balance is that of the whole Navier-Stokes field, where transfer between members is not heat, so nu_e, b, n, delay or a tensor answer cannot change it. Also, the model's own budget does not close: each size takes its full production from the mean and is handed more by larger ones, which its equation does not receive. Safe only with all of:
 - members are EXACT stretched copies, speeds unchanged, lengths and times stretched;
 - the summed field is the whole fluctuation and the averages repeat;
 - y u*/nu -> infinity inside the constant-stress layer, averages even in x and z, no mean V or W;
 - the sum and its gradients converge ("falling fast" must be fast enough).
 None of these is stated on the page beyond "copies" and "constant stress". "Steady or not" means unsteady motions with steady averages. Not reached: members whose shape changes with height in wall units; detached smaller motions with smaller speeds living in the larger ones' strain, including copies of the same shape; anything not a copy.

5. limits (page:25). "The 0.6243 of form C' ... ceiling on kappa" is wrong for C'. In C' 0.6243 caps lambda, and kappa = lambda/(1-F) with F unfixed. Card 4A and its examiner say so. It is a ceiling on kappa for D78 M8 (and for this form only in the limit b -> infinity, M=1). The remark that it rested on a viscosity growing for ever is right.

6. limits (section 4, page:28-30). The 10% line is the examiner's line for switches and is strict enough; it is not unfair. But:
 - it does not say around which b it doubles or halves;
 - its upper side can leave the form (b>1);
 - with section 3's claim, no largest kappa is defined to move. So "could fall either way" is not shown, and the author's expected failure is an argument, not a result;
 - the example (0.37, 0.61, 0.78: arithmetic checked, M=exp(-y/(bH))) shows how the medium moves at y=H/2, not how kappa moves.

7. minor. "No largest slope" (page:20) means no largest kappa; the speed's slope in ln y is 1/kappa. "What would hold it down" reads as size but means kappa.

8. minor. The page has no check script (nothing on it was script-checked; I checked the steps by hand). The 4A floor outputs are .out files, which verify_logs skips; floor.py run directly reproduces floor3.out exactly, lambda <= 0.62431.

EXACT / ASSUMED / CONSTANTS / CHOICES
Exact: the stress sum GIVEN independent copies; the whole-field energy balance behind section 2. Assumed: copies, superposition, eddy viscosity from smaller ones, existence, constant stress. Constants: none fitted or measured; b unfixed. The 10% is a chosen test line. Choices: finding 3. Prediction: none, so no blind test applies.

ANSWER ON STRENGTH OF THE READING
This is a narrow reading of the idea: identical wall-standing copies, mean shear only, instant scalar answer, sharp size cut. Section 2 kills the exact-copy stack whatever the answer law. It does not reach relatives that differ with height, detached or strain-fed relatives, or cycles with copied large parts and differing fine parts.

WHAT THE RESULT MAY CLAIM
- "Under constant stress, a medium made of exact stretched wall-standing copies, with repeating averages, cannot take the mean's energy to heat at high y u*/nu, so it cannot go with a finite kappa: for any b, shares or answer law."
- "With the medium of one eddy held fixed and b finite, the energy method over all disturbances gives no upper limit on kappa."
- "For b<1, even with each motion taking its own medium, detached motions have no drain." (my argument, finding 1; not on the page)
- "A second kind of finer motion, not an exact copy, is needed; this form says nothing about it."
WHAT IT MAY NOT CLAIM
- That energy sets no ceiling on kappa for an eddy in its own medium for every b.
- That 0.6243 bounded kappa in C'.
- That the needed fine motion does not stand on the wall, lives in nearly even strain, or is described by one number a u* y.
- That only b, a scalar answer and existence are left.
- That "relatives" in any wider sense cannot be the medium, or that form C is refuted.
FOR FORM C, STILL OPEN
Fine motion of any kind that is not an exact copy (attached or detached); its answer (scalar or not, delayed or not); where the cut lies; whether an eddy exists at all in such a medium; the wall join.

MY CHECKS
In /tmp/claude-0/s/484204089563/scratchpad/meref_work: med.py (card's floor.py operator with a free wavenumber and weight y M(y)), fixed.py, self.py (an attempted self-consistent iteration; it starts from a frozen medium, runs off at once to detached modes and decides nothing; not used). Band argument of finding 1, exact: rolls independent of x with u = -c v (c>0) give g = c<v^2> >= 0 supported in [1,1+d]; M(y) = int_{y/b}^inf g dy'/y' / int_0^inf g dy'/y' = 0 for y >= 1 when 1/b > 1+d.
Worktree left unchanged.

NOT CHECKED
The papers. D78's scripts (its M8 text was read, its number matches floor.py). The other seed cards, side_results.md, demands page. Existence of any state of section 1's equations. Whether a ceiling exists for b>=1. Closed, sealed, scores files and runs/v3 were not opened.
