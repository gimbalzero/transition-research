JUDGE REPORT  mode=DERIVATION  item=carried swirl, two proofs  commit=A 7468aa3a888e462a5e0f8814257e04f312cc8780, B b76431bc1774b3fa9850b61fded26b279913416e

VERDICT: A: UNSOUND. B: SOUND WITH LIMITS for (1), (a), (b) and the one-swirl form; UNSOUND as worded for "all must be held", (d) and "any closure on averages".
Neither shows that the brief's question "can't be done on pair averages" in general. B shows a narrower exclusion that holds. A shows what its own route would need, with one wrong formula and one unshown step.
(Both copies differ from the committed pages only by the removal of names.)

1. THE CLAIMS, SPELLED OUT
A. Class: its own size-by-size step, plus (through an older example) rules told only two-time pair averages at places. Flows: endless box, larger swirls entered as many weak Gaussian pieces; no wall. From prescribed courses, not a shown settled state. Exact to second order in each newcomer. The "can't" is: the step needs the small pairs for every course of all larger swirls.
B. Class: every rule told only one-time pair averages, or the joint laws of all groups of s frozen swirls (any fixed s), with losses, couplings and pair averages at the start, and asked to be exact for EVERY joint law. Flows: made-up nets, weak trio, frozen swirls turning one wave k into one k' and back, T settled, the frozen law set by the start. Exact, with no error floor.

2. STEPS
A
- (1): follows, to second order in the newcomer's coupling, newcomer Gaussian, its free part independent of the small swirls. Checked (mine_A.py): two small swirls under an imposed frozen strain plus a weak newcomer; exact change of (bb,bc,cc) = (-1.2677,-1.2078,-0.7889) = term 1 + term 2. "Exactly" means to this order. It holds when <B|V> is not zero.
- (2)-(3): THE FIRST WRONG STEP. N is defined with <B><B> subtracted, so (2) drops <a|V><B|V>. Given larger courses that strain the small swirls, <B|V> is generally not zero. Same case: exact T_a 0.60240, (2) gives 0.15014; difference 0.45227 = <B>^2/n_a. Right when <B|V>=0 (no courses, uniform ride).
- (4): a labelled claim. The equal-sharing cancellation follows only if r = E x identity in the very course. Under an imposed straining course r is not that (<bc|V>=0.563 above), so it is shown only for unstrained pairs.
- "Small swirls Gaussian given the larger courses" is used at every level. Pairs Gaussian given a are not Gaussian after averaging over a, so it cannot be exact at two levels in a row (the desk's point; I did not find it myself).
- Section 1 point 3 and Answer 2, "the whole step can be written ... closes on pairs given the courses": does not follow. The second term of (1), the small swirls' payment, is a joint fourth-order average; the entry says (3) does not supply it, and (4) gives only Sig and N. It is never written in pairs given courses. So the budgets of the small legs, demand 4, and the count "equations as many, (1)" are not established.
- Section 3 point 1: follows with a condition. One step needs derivatives at zero course only; whole courses are needed when this is repeated for every larger swirl. It shows what this recursion uses, not that no set of averages could serve.
- Section 3 point 2: does not follow. The cited example (N3) is a uniform ride with two coloured stirrings that DIFFER between the two flows. A rule told the stirring, or the answers G, is not excluded (record judge: "Doesn't follow: anything against closures that carry G, or for unstirred or white-stirred flow"). A quotes only the G limit. One of its two laws is also non-Gaussian, which A's own premise for newcomers rules out. So nothing here excludes "pair averages" for a rule that shares A's premise.
- Section 3 point 3: "to second order in the course C_a is enough": follows for the average of 1. "Of order one for like sizes" is an estimate. Count: cost only, excludes nothing.
- Section 2: demand 1 follows. Demand 3 for the newcomer's T_a follows (re-derived). Demand 5, brake: follows for T_a (Sig itself carries the ride's phase; Sig times C_a does not). Demand 2 "exact for any strength": only for Gaussian courses. For a frozen two-valued c = +-V the averaged first term gives the Gaussian value: 0.1722 against the exact 0.25 at V=1. Demand 6: not shown, as A says.
- Section 4: recomputed. c2, c4/c2 = .54, -1.42, 3.15, e = .43/.27/.18 (leading correction) and 68-90% are right. With the whole function: .41/.28/.17 (against the gradient value). "Along one line" is a toy: in the incompressible formula the m=1 gain is zero. It is a dye; "out for like sizes" is not shown for swirls. No program or log is committed with A.
B
- (1): follows. Conditions: k' trio same loss and no drive; E_k = E_k', so that the pair averages do not move with the law.
- (2a): follows for a rule told ONE-TIME pair averages (and anything about the frozen swirl, whose two-time average equals its one-time one). "Starts" must mean pair averages at the start: a rule told the start's LAW of the frozen swirl is not excluded. It does not reach memories (point 4).
- (2b): follows. Re-run: the log reproduces (.6557/.5000, .650/.800, .649/.571). The page shows only n=4,6; I checked that it holds for every even n: tied minus free is proportional to (-1)^(n/2) x integral of e^-t sin^n(t/sqrt n), never zero. It shrinks: .150, -.078, .044, -.027, ... .0018 (n=24), .0002 (n=40). So there is no size of miss that a larger group size cannot get under, in this construction. n swirls all turning k into the same k' is a made-up net (the desk's point, which B's limits do not name).
- (2c): the first step that does not follow. "All that can't be changed must be held together" after a Gaussian claim. Under that claim the sum s is Gaussian with variance equal to the sum of the pair averages, cross ones included; (1) is then a closed function of pair averages. Nothing needs to be held. What follows is only that the swirls may not be averaged one at a time.
- (2d): does not follow; B calls it an argument on "hold or average" rules. It leans on (c), and the three options are not shown to be all. The record cited for "every order exact" needs connected terms without means (B says so) and also rules told whole histories from a Gaussian start, covariant, with a series smooth at an empty swirl, on made-up nets; it "gives no sum and no closure".
- Section 2's opening ("the line between the two isn't in the flow"): a reading, not a result.
- (2) of section 3: the drive term follows. Re-derived and computed on a q grid (mine_B2.py): -0.6150 = A_q R_k R_p + A_k R_p R_q + A_p R_k R_q; -1.2750 without the flux term; relaxation rate 6.5 = sum of losses. The entry's "drawn" check is only a Gaussian moment identity; it never runs (2). Conditions: the first line of (2) omits the diffusion term d2(pM)/dq2 that a stirred q needs (the second line has "+ noise"; T's drive is unaffected); holding the state is exact only if q's future depends on its present state alone (frozen, or white-stirred), so demand 2 is not met for "any law" of a course. Existence of a settled solution for unstirred q, and positivity of M: not shown.
- Section 5, "Demand 2 is too strong for any closure on averages": does not follow and is contradicted (point 4). B's own section 3 meets demand 2 with conditional averages.

3. THE TWO STATES
B(a): same couplings, losses, stirring and one-time pair averages. The laws differ only in an unforced, undamped swirl, so the difference is a chosen start, not something a forced flow settled into (white Gaussian stirring with loss would fix the law). Allowed by demand 2 as worded. Reach: rules that must be right for every law.
B(b): allowed on the same terms; made up, as B says.
A(N3): same two-time pair averages at places; different stirring, different G, one non-Gaussian ride. Allowed only against a rule told neither stirring nor G. That limits A's "no" to that class.

4. EXCLUDED AND NOT EXCLUDED
- Plain pairs with whole memory: fail demand 2 (one value for both laws).
- A rule with one stated physical claim on the large swirls' law: NOT excluded by either. In B's own case, "Gaussian" plus pair averages gives the exact value.
- A rule told memories as well as pair averages: NOT excluded by B. In B's case the small swirl's own answer is G_k(t) = e^(-n_k t) <cos st>, which differs between the two states, and T = S x integral of G_k G_a G_b dt IS the exact value, for Gaussian, two-valued and every n=4,6 free or tied law (mine_B.py, all equal to (1)). Plain products of separately averaged legs, given exact answers, succeed here because only one leg is turned. A rule given G, or the two-time average of k, escapes (a) and (b); one that must compute them from swirl laws of fixed size does not. From A: excluded only if told two-time averages without G and without the stirring.
- The settled flow of a given geometry: NOT touched by either. Neither has a wall or a settled state selected by forcing for a given geometry.
- The exact answer, or a rule told the law of the carriers: not excluded.

5. SAME, CONTAINS, CONTRADICTS
They share one reading (given what carries k, forgetting comes from averaging over it). The exclusions are different and neither contains the other: B's concerns every law with no size-by-size step; A's concerns its step and an example about rides with differing stirring. A never proves B's statement, and B says nothing on A's step. No contradiction in results: A's "demand 2 exact" fits B only because A's courses are Gaussian; B's "a held course misses the drive" concerns a scheme without A's push term N. The desk's "same root: pair averages do not hold the law, from fourth order" is right for B's construction and is not shown by A for rules in general.

6. PARTIAL FORMS AGAINST THE BRIEF
A (small pairs beside followed courses). 1 met. 2 Gaussian courses only. 3 newcomer's T_a only; small legs not written. 4 not met as written: (2) drops a mean product, payment unwritten. 5 brake side by hand; carrying side rests on "given the course", no case with a wave of finite length and its neighbours. 6 not shown. "Any ratio" as a whole step: not established. Choices listed; not listed: independence of the newcomer's free part, the dropped <B>. Order of entry and size between walls are owned gaps. A's "meets demands 1, 3 and 5" is to be read with these limits.
B (one swirl by its state). 1 met for that swirl, not for a ride split over unheld waves (B says so). 2 frozen or state-only q, one at a time. 3 first order met for trios with q; trios without q have no form. 4 one T for trios with q. 5 no shared integral in the one trio; the carrying case with all neighbours not shown. 6 not shown. Which q is held is a border chosen by hand, which the brief does not allow; B says it is not the answer.
Neither gives a prediction, so there is nothing to freeze and no case to score.

FINDINGS (most serious first)
 1. decides (B): memories are not excluded; "any closure on averages" is wrong (entry_B section 5; mine_B.py).
 2. decides (A): section 3 point 2 does not give "no rule on pair averages" (riding-pairs N3 and its judge (c)).
 3. decides (A): (2) drops <a><B> (mine_A.py).
 4. decides (A): the payment term is never closed, so the "whole step" is not written.
 5. limits (B): (c)'s "all must be held" and (d) do not follow.
 6. limits (A): equal sharing only for r = E x identity; Gaussian-at-every-level tension; demand 2 Gaussian only.
 7. limits (B): exact exclusion with no error floor; made-up nets; frozen law set by the start.
 8. limits (B): missing diffusion term; state-holding needs a state-only q.
 9. minor: A has no committed program for section 4; B's script names another page in its docstring; B cites a claims file, added after handing in, that I did not have; B's table of choices has no line for the made-up k' of equal loss.

WHAT MAY BE CLAIMED (copy as is)
B: "For made-up nets with frozen passive swirls: no rule that is told only one-time pair averages, or the joint laws of groups of a fixed number of those swirls, together with couplings, losses and pair averages at the start, gives the exact settled exchange for every joint law the swirls can have. This is by two laws that agree in all it is told. It gives no lower bound on the miss as the group grows."
B: "One swirl that nothing can change, frozen or driven so that its present state is all that matters, can be held exactly by averages given its state."
A: "To second order in a weak Gaussian newcomer, the change of the small pairs is a term from the newcomer's two-time average plus a term from the small swirls' answer to it. Repeated over ever larger swirls, this recursion needs the small pairs as a function of the larger swirls' whole courses; no short description is known to us that would replace it."
A: "Given courses that do not strain the small swirls on average, T_a = brake times the newcomer's two-time average plus chance push times its answer, with the closing claim stated."
Both: "Given what carries and strains a small swirl, its motion in it is exact; a rule that must be right for every law of the carriers cannot work from their one-time pair averages alone."

WHAT MAY NOT BE CLAIMED
- "It can't be done on pair averages" without B's words "made-up nets, every law, one-time".
- "Two proofs of the same thing", or that A proves a no-go.
- That rules told memories or answers, or rules with a stated claim on the large swirls' law, are excluded.
- That anything is shown for wall flows, or for the settled flow of a given geometry.
- That demand 2 is too strong for any closure on averages, or that a border or an arbitrary share is unavoidable.
- That A's step meets demands 2 (any law), 4 or "any ratio", or that B's form answers the brief.
- That "a gradient fails above a ratio of .18-.43" holds for swirls.

DIFFERENCES FROM THE DESK REPORT (opened after own_reading.md was written)
- Desk: both hold in their main step and say the same at the root. I: A's step to "can't" (3.2) fails and its closed step is not shown.
- Desk puts "<B>=0" as an unwritten condition on (1). (1) holds with <B> not zero (checked); the condition bites (2). Desk passes (2)-(3) on "same conditions" without saying that (2) is then wrong as written.
- Desk does not raise the unclosed second term, nor that equal sharing needs unstrained pairs (its test sets r = E x identity).
- Desk: A meets 2a "any law". No: Gaussian only.
- Desk: B(c) follows. Its first half does; "held" does not.
- Desk notes k's two-time average differs and that a rule given it "isn't" excluded. I go further: given exact answers, the plain product form is exact in B's case, so B section 5 is false. Its exclusion table has no line for memories, which the brief's question needs.
- Desk has two things I had not: the two-level Gaussian tension (1.163) and that B(b)'s net does not exist in a box without walls. I agree with both as limits; I did not rerun 1.163 and did not prove the second.
- Desk's section 4 numbers agree with mine.

NOT CHECKED
The pressure, walls, waves in a box; A's (4) away from the cases above; N3's own program (I relied on its judged report); Walburg's proof; B's eydis claims file; literature and novelty; whether B-like examples can be built that also defeat memories; settled solutions of (2) for unstirred q; demand 6 for either. requirements.md read only in its first part. tools/verify_logs.py not used (the programs are .txt); I ran a copy. Outside the folder I read AGENTS.md, requirements.md and the two committed entry pages (to confirm the copies). No scores, sealed, final-check or exam file opened; nothing in the repository changed.
My programs: out/mine_A.py, mine_A4.py, mine_B.py, mine_B2.py (logs beside them), b_check_copy.py, own_reading.md.
