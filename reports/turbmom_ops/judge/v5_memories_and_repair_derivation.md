JUDGE REPORT  mode=DERIVATION  item="v5 memories and repair"  commit=74255f325bfa9568cf028861f8e9754fd8c50f73  (Torgunn)

VERDICT: A (memories.md): UNSOUND as worded for Answer 1, Answer 2 and section 3 ("smallest"); SOUND WITH LIMITS for sections 1, 2 and 4. B (carried.md, repaired): SOUND WITH LIMITS.
The algebra of both pages holds. A's two seas exclude a narrower class of rules than the headline says, and B keeps two leftovers of what it withdrew or was told to limit.

FINDINGS, ITEM A (most serious first; memories.md line numbers)

1. [decides claim 3] "Only the memory of the whole trio does it" is false for the page's own example (lines 5, 34-36, 54).
 - The only thing that differs between the seas is the one-time triple of the three sea strengths, <chi_k chi_p chi_q> = -1 in A, +1 in B (chi = +1 at rest, -1 moving). With the couplings, losses and the lower moments it gives Theta exactly. That is three frozen sea swirls at one time, no memory of the trio.
 - Averages of TWO legs together with the THIRD sea swirl also give it exactly: Theta = alpha <m_k m_p> + beta <m_k m_p chi_q>, alpha, beta = e^(-n_q a)(1 +- cos sa)/2. Checked in both seas (seas.py: A .063912, B .134906, rebuilt to all digits). One leg with the other two sea swirls differs between the seas too.
 - So "averages of one or two of its swirls" is true only if each leg is joined with its OWN sea swirl. Section 2 says "with their sea swirls"; the headline and section 3 drop it.
 - "Needed" shows that one shared list is not enough. It does not show that the trio's memory (six amplitudes: three legs now and earlier) is necessary, or smaller than other sufficient sets. "Smallest" is not shown.

2. [decides Answer 2, line 6] "Any rule built from averages of two legs pays more unknowns than it saves and still isn't exact for every law" is not shown. The count "three for one" is version 7's (4), with one C per pair of a closed trio. No count is given for any other two-leg rule; the plain product of single-leg memories uses fewer unknowns. "The trio's own memory is one function a trio" holds when the sea only turns each leg; section 1 itself says a sea that turns the trio into its neighbours makes Theta a table from trio to trio.

3. [limits claim 1, "Enough", line 35] (1) needs the drive S to be independent of the sea's course, that is, a sea that does not reshape the legs' strengths or correlate the legs. "The sea doesn't answer" and "independent start" do not say this. In section 2 it holds only because each companion has the leg's energy and loss. With companion energy 3x or .2x the leg's (legs stirred to .3, 1, 1.5): exact T against S int Theta is .991/.952, 2.973/3.256, .258/.274, 1.022/.936; with equal energy they agree (seas.py). The condition is in the example and missing from the statement for "every law of the sea". "Theta is a two-time average of three with three" also needs the legs stirred independently (Gaussian, uncorrelated).

4. [limits claim 2, lines 21, 31] "Agree in ... all pair averages; every memory and answer" holds for the values WITHOUT the trio's own action back. In the closed net the budget of a leg plus its companion is (loss) x (sum of their two pair averages) = stirring + what the trio hands over. Since T differs, these pair averages differ, at second order in the coupling, and so do the legs' memories and answers. A rule told the actual coupled pair averages, losses and stirring reads T off the budget. The page says "weak trio in a sea it doesn't change" but not that the shared list is the uncoupled one.

5. [limits claim 4, lines 40-43]
 - Fixing Theta needs the sea's means and all cross-averages between sea swirls, the losses, and a sea independent of the trio's stirring.
 - (4) is exact when the three legs' phases are jointly Gaussian and each leg only turns. Checked by hand; a nonzero mean also cancels.
 - A sea Gaussian in time has no one-time third cumulant among its swirls, so no exchange of its own. If every swirl is also somebody's sea, the claim contradicts what is being computed. "Where the claim is weak" (line 43) does not say this.

6. [minor] Choices missing from section 5: companion of equal energy and loss (load-bearing, finding 3); companion in no other trio; sea only turns each leg; frozen two-valued strengths; which joint averages are on the shared list; what "smallest" counts. "At least one is missed by 5/16 S/n or more" (line 31) is the large s/n value; at finite s/n half the difference below.

A, THE CHECKS THAT PASS
 - Pairwise independence of the three strengths, both seas; every entry of the shared list at zeroth order in the coupling. I found nothing on that list that differs.
 - (2), and T = 0 and 5/8 S/n for s >> n.
 - Finite s/n, with N = sum of losses: T_A = (S N/16)[15/(N^2+s^2) + 1/(N^2+9s^2)]; T_B = (S/8)[5/N + 3N/(N^2+4s^2)]; T_B - T_A = 2S int e^(-Na) sin^6(sa/2) da > 0 for every s != 0. An 8x8 solve agrees. The seas differ at every s, but weakly for slow sea (.006 S at s/N = .3, N = 1).
 - Version 7's (4) equals the product of single memories here, one value for both, midway between.

A, WHICH RULES ARE EXCLUDED (made-up nets, sea law set at the start, leading order)
 - Excluded: rules told only couplings, losses, stirring, uncoupled pair averages, memories and answers of single legs, joint averages of two legs with their own sea swirls, and sea swirls two at a time. This includes (4) and the plain product.
 - Not excluded: rules told the sea's law or three sea swirls together (one-time is enough here); one-time triples of the sea; one-time triples of the legs (that is T itself); two legs with the third sea swirl, or one leg with the other two; the coupled pair averages with stirring and losses; rules with a stated claim on the sea.
 - Not addressed: the drive's law or settled state of a forced sea (nothing drives s here); a real flow's couplings.

FINDINGS, ITEM B (carried.md)

7. [claim 5 holds] (2), (3) with the mean product are right to second order in the newcomer's coupling, for given larger courses and a newcomer whose free part is Gaussian and independent of the small swirls. Re-derived; step.py, two strained small waves with <B> = .394: exact T .342533, (2)-(4) .342533, without <B><B> .121182. In that toy the small swirls are linear, so (4) is exact there; it does not test (4).

8. [claim 6, limits] (5) is the right expression to the same order, and receipts A_a X, A_b X, A_c X sum to zero (toy: +.342533 / -.342533). What the energy account forces is how X is shared. The VALUE of X uses (4), including the Gaussian four-swirl part; the page says "(5) needs nothing beyond (4)". Balance holds for any X used on both sides, so it is no evidence for (4).

9. [limits claim 6] (6) is not defined well enough to check in full (line 40). dr is never defined: the left side reads as a change in one course, the right side mixes averages (<a ...>, <dr dr>). The small law P is written nowhere. Reading it as d<dr>/dt, I get the given-course terms by expanding to second order. The "a's push times chance excess" term in P'' I could not verify; the page owns it as the claim stretched.

10. [limits claim 7, line 60] Section 3 is still headed "Why it doesn't close on pair averages", though section 7 withdraws exactly that and Answer 3 says it isn't shown. The body supports only "this step needs whole courses".

11. [limits claim 7, lines 9, 80, 107] Section 7 says the judge's limits on section 4 are written in. One is not: the earlier report found the "along one line" row a toy (in the incompressible formula that gain is zero). The row stands, and supplies the lower end .18 of the headline ".18 to .43" (also page.md's lab entry). Section 4 still has no committed program or log.

12. [minor] The other items of section 7 (mean product, payment, point 2 withdrawn, equal sharing, demand 2, demand 5) are written in as stated, and the quoted "Still stands" matches the earlier report word for word.

13. [limits, outside the two pages] page.md (status line, Ada entry, lab entry) repeats A's overstatement: "only the whole trio's own memory fixes its exchange; averages of one or two swirls don't"; "Only the trio's own memory will do".

SAFE WORDING
 1. "For a weak trio whose legs are stirred independently, only turned by the sea, with strengths the sea does not reshape and a start independent of it, T = S int Theta da, Theta the average of the product of the three legs' factors."
 2. "Two made-up seas, set at the start, agree in losses, couplings, stirring, uncoupled pair averages, single-leg memories and answers, joint averages of any two legs with their own sea swirls and sea swirls two at a time, and give T = 0 and 5/8 S/n for s >> n (they differ at every s). No rule told only those is right for both."
 3. "Averages that join at most two legs with their own sea swirls are not enough for every law of the sea. The trio's memory is enough under the conditions of 1. That it is necessary, or smallest, is not shown."
 4. "If the sea is Gaussian and independent of the trio, its means and two-time averages, with losses and couplings, fix Theta; if the legs only turn with jointly Gaussian phases, version 7's (4) is exact. The Gaussian sea is an assumption."
 5. "To second order in a weak Gaussian newcomer independent of the small swirls, (2)-(3) give its exchange, mean product included."
 6. "(5) gives what each trio with the newcomer receives, shared as the couplings say; its value, and (6), rest on claim (4), stretched once more in P''."
 7. "Section 7 states the withdrawals; the heading of section 3 and the one-line row of section 4 do not yet follow them."

WHAT THE RESULT MAY CLAIM: the seven wordings above.
WHAT IT MAY NOT CLAIM: that only the trio's memory can fix its exchange; that it is the smallest set; that any two-swirl rule costs more than it saves; that rules told the sea's law, three sea swirls, one-time triples, forced settled states or true couplings are excluded; anything for walls or a real flow; that carried.md shows pair averages cannot close.
NOT CHECKED: the closed files (none opened); the branch reports cited by link for the two-proofs round (I used the copy given to me); section 4's ratios (unchanged numbers; relied on the earlier report); (6)'s P'' cross term; whether true couplings allow seas like A and B; a Gaussian straining sea; the coupled second-order averages by program (finding 4 rests on the exact budget identity); the riding-pairs programs; novelty. No committed program or log belongs to either page, so tools/verify_logs.py had nothing to run.
RUN: my own seas.py and step.py (logs beside them) in /tmp/claude-0/s/486310496883/scratchpad/torgunn_out; a few seconds of one core; nothing left running; the worktree is unchanged.
