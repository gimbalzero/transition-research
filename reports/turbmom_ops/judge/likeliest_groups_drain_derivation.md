JUDGE REPORT  mode=DERIVATION  item=drain of disorder, group by group  commit=0f2f461  (Leofrun)

VERDICT: UNSOUND as a whole. Sections 1-3 are SOUND WITH LIMITS. Section 4's algebra is right but what is drawn from it is not. Section 5's second bullet is unsupported.
Reason: balance (1) is correct, but "the split is in the past" and "fails ... not for a small s" go beyond, and partly against, what is shown.

RULINGS
 1. Section 1 (balance): SOUND WITH LIMITS.
 2. Section 2 (nothing new): SOUND WITH LIMITS.
 3. Section 3 (fed swirl): SOUND WITH LIMITS.
 4. Section 4 (rate): UNSOUND as worded.
 5. Section 5: bullet 1 SOUND WITH LIMITS; bullet 2 UNSOUND; bullets 3-4 are open statements, not rulings.
 6. List of choices: INCOMPLETE.

FINDINGS (most serious first; line references are to push/likeliest-groups/drain.md unless named)

1. [decides] Section 5, "fails for this reason and not for a wrong ruler or a small s" (l.38). Sections 1-4 analyse no s-dependence. The brief says the form is exact at s = n, at one instant, so "one instant" cannot be the cause by itself where a smooth law exists. page.md section 4, on the very fed swirl used here, says "s = 3 can't hold that tie; it takes five waves (a and two pairs)". That is a small s. "Not a wrong ruler" rests on page.md section 1, not on this item.

2. [decides] Section 4, "the split is in the past" (l.32). The two cases share R, nu and W for wave a. They do not share the present law. Each meets the trio balance "with its own T", and T = drive / sum of (nu+mu), so the present three-wave tie differs by the factor that the forgetting differs by. The mean push given the group also differs (fed swirl: +A(a - Tuv), no noise on a; other case: -mu a plus noise F). "Can't be told apart from the energies and the losses" holds for those data only. What is shown: the wave's energy balance, and (1) built from such balances, do not fix F and mu separately. Not shown: that no relation using the whole present law and the equations fixes them.

3. [limits] Section 4, is the second case possible? The item only posits it. It can be built (my construction, large-partner-number argument, not a proof). Take many energy-keeping partnerships with fast partners, V = (1, -1/2, -1/2), partner energies S, partner memory time theta. Then F = theta S^2, mu = theta S, W = theta S (S - R). S = 1.2 R and theta = 5 nu/(1.2 R) give mu = 5 nu, F = 6 nu R, W = nu R. So it is not only a made-up Langevin model. But its partners' energies and couplings differ from the fed swirl's, so a closure that sees all waves sees the difference. The counterexample therefore limits what one wave's (R, nu, W) can fix, not what a one-instant closure of all waves can fix.

4. [limits] Section 2, "ties made = ties undone by outsiders and losses" (l.20). This is right as the triple-moment balance, T times sum of nu included. It is wrong if "ties" means the disorder measure of section 1. Subtract the three single-wave forms of (1) from the trio's: every nu_a cancels exactly, so losses undo no disorder ties. What is left is: change in <dm/du> between group and single, plus q (J_trio - J_single).

5. [limits] Section 2, signs. The noise part has a forced sign: a marginal's Fisher measure never exceeds the group's (J_group >= J_single), so noise always undoes ties. "No sign forced" can be said only of the outsiders' mean push. In the unstirred case the outsiders' total in (1) is also forced positive, equal to the sum of losses (section 1 says so).

6. [limits] Section 1, mean flow (l.12). "Exchange inside G and mean flow keep volume" is a condition, not a fact about mean flows. In homogeneous shear the solenoidal amplitude at one wavevector has trace k.A.k/k^2 (per real part), not zero, and wavenumbers move, so there is no settled state per labelled wave. My check (linear Gaussian, six variables, traceful block inside G): (1) misses by -0.4, exactly the block's trace. With the trace added it closes to 2e-15. Between walls it depends on how the linear terms are split between group and outsiders. I did not derive that case for U(y).

7. [limits] Section 1, smoothness and size (l.14). With no stirring, the settled law of a dissipative system generally sits on a thin set. A group with more dimensions than that set has no density, so J and (1) are undefined. "For every group of every size" holds only for groups whose settled law is smooth and positive enough. Lack of a density is not special to "the whole set".

8. [limits] Section 1, "a flow with the same strength at every group size". The arithmetic is right: over any partition into separate groups, the sum of (<dm/du> + qJ) equals the total loss. It is constant because losses add up. No current from one group size to the next is defined or shown, so the likeness to the energy cascade is a metaphor. With stirring, the split between noise and outsiders changes with group size.

9. [limits] Section 1, complex waves. (1) is right when a runs over independent real coordinates (real and imaginary parts, each polarisation, k and -k counted once). "For a wave a" with one J_a does not say this. Two readers could differ by factors of 2.

10. [limits] Section 2, "follows from the group's own laws and adds none" (l.17) and section 5 bullet 1. True only if <L f> = 0 holds for every f of the group, ln p_G among them, with p_G a positive law. A closure that keeps a finite list of moment balances need not satisfy (1). Such a closure is where the "check" could bite.

11. [limits] Section 3 is not an independent test of (1). By section 2, (1) here combines the R and T balances that give R and T. What it does test is the regression A, to order 1/N. All formulas rederived: R, T, T^2/R = n/(N(n+2m)), A, both sides. Exact residual with this A: -2mn^2/(N(n+2m)(2Nm+Nn-n)), order 1/N^2. A is the best LINEAR guess from (a, uv), and the large-N conditional mean; it is not shown to be the conditional mean at finite N. The pairs take no back reaction, so energy is not kept; this is a weak-push system. "Outsiders don't touch it" means their net in the T balance is zero; their conditional mean push is not zero.

12. [minor] Section 2, one wave: for Gaussian p, <dm/du> = <u m>/R for any smooth m, so m need not be linear. For non-Gaussian p, (1) is not the energy balance. Trio: the "nothing else" at second order needs the t^2 terms of ln p to drop out through their own balances; the page does not say so.

13. [limits] Rule 11. The list ("weak ties in 2 to 4; one answer rate mu in 4") leaves out: what counts as one wave and as a group; disorder measured against flat measure in those coordinates; settled, smooth, positive law; "best guess" taken as linear regression; no back reaction and large N in 3; white-noise stirring; in 4, a white fresh push and an instantaneous linear answer; and the choice of which data the two cases must share (not T), on which the conclusion turns. No fitted number found; 5 and 6 in section 4 are illustrations.

14. [minor] No script for this item is committed, so verify_logs had nothing to run. The "For Ada" line in push/v8-likeliest-state/page.md already passes on "which lies in the past" (finding 2). The item labels itself a hint.

SAFE WORDINGS
- "For a settled, smooth, positive group law, with exchange inside the group and mean flow keeping volume, the outsiders' mean spreading plus the noise term equals the group's losses. It follows from the group's full Fokker-Planck balance."
- "It gives no relation beyond the group's balances. In the weak-tie form it combines the energy and triple balances."
- "Those balances do not by themselves give the trio's forgetting rate. Two cases with the same energy, loss and net gain for a wave can forget six times differently; their triple ties differ too."
- "In the fed swirl to order 1/N the outsiders' net effect on the trio's triple is zero."

MAY NOT BE SAID
- That the split between fresh and answering cannot be read from the present law, or "is in the past".
- That an instant's likeliest state fails for this reason and not for a small s.
- That (1) holds under any mean flow, for any group of any size, or for singular laws.
- That something flows from one group size to the next.
- That losses undo disorder ties.
- That the drain can never constrain a closure; or that any of this is new.

NOT CHECKED
Prior art (none searched, by the item or me; the balance has the look of a textbook marginal entropy balance, but I cite no source). The archive search terms. page.md's claims (context only; no judge report on it seen at this commit). The pair closure's "memory times response" statement against a source. Rings (trios sharing two waves). The U(y) case. The finite-N non-Gaussian conditional mean. "At rest there is one" beyond the standard equilibrium relation.

Computation run (mine, one process, seconds, in leofrun_work, then removed): Lyapunov solution for a random linear Gaussian six-variable system for finding 6, and a sympy limit and residual for finding 11. Repository not changed; no closed file opened.
