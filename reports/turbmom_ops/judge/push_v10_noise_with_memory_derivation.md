# Item: "v10 noise with memory" (judge Hallbera), commit 775254dd

JUDGE REPORT  mode=DERIVATION  item="v10 noise with memory"  commit=775254dd66d0afc9294f43cf8a2a03ff0737a6cf

VERDICT: UNSOUND as worded (the check is right and "no form" stands; claim 1 is sound with limits; claims 2 to 5 need fixing).
Reason: the two headline obstructions, "a rule of present energies can't meet E6 and E7" and "the bill makes energies unsafe", do not follow, and the noise formula leaves out what decides whether it is a noise at all.
Lines refer to reports/turbmom_ops/push/v10-gas-of-swirls/noise_with_memory/page.md.

FINDINGS

1. [decides] Claim 3, "can't meet E7" (l.45 to 54, In short 4, lab entry): FALSE as stated. It assumes the rule's first correction is g4 itself at all energies down to E1 = E4 = 0, uniformly in c. No settled weak flow has that state (E1 >= c² U2_1), so E6 doesn't ask it.
 Counterexample on the page's own trios, energies only:
   dE_x/dt = -2 N_x (E_x - U_x) + 2 sum_t A_tx (c² T2_t(E) + c^4 T4_t(E) w_t)
   T2 = pairs' transfer; T4 = their M(t,3) - d_t at U = E; w_t = product over payers p in t (A_tp T4_t < 0) of 1/(1+r²), r = 2 c^6 |A_tp T4_t|/(N_p E_p); w = 0 if E_p = 0.
 - Energy, by proof: one number per trio.
 - E7 (energies), by proof, from every non-negative start at every c: pairs take from a swirl only in proportion to its energy; the correction takes at most c^4|A T4|/(1+r²) <= N_p E_p/(4c²) per trio.
 - E6, run on 60 of their nets, settled, empties {0} and {0,1,4}: |E_rule - (U + c²U2 + c^4 U4)|/c^4 falls by 4 at each halving of c (.04, .02, .01), so the error is order c^6; w = 1.0000.
 - At the page's corner: the plain cut sum takes from the empty swirl 0 in 121 of 400 nets, this rule in 0.
 It is a limiter with a free power, barred by rule 11 and no candidate. It only refutes "can't".
 This is also on record. push/possible-averages has the same clash WITH the condition "regular in the limit of weak motion up to an empty swirl", and says "a smooth way round exists"; its ruling (judge/possible_averages_derivation.md, claim 2) forbids wording it as "must". The page drops the condition. What it adds: a scalar witness, at order c^4, from the loop, with pairs harmless. It does not add a wider theorem.

2. [decides] "The exact first correction can take from an empty swirl" (l.9, l.77): misread as worded. In the exact motion an empty swirl has u = 0, so every trio holding it, or holding an empty member, has T = 0. g4 at E0 = E1 = E4 = 0 is the settled series continued to energies that no flow with these stirrings has. The page half says this (l.52, l.66).

3. [decides] Claim 5 and In short 3, "Energies are then no longer safe" (l.8): does not follow for section 1's process. There E = GFG' >= 0 for ANY causal eta, negative damping included, and any covariance F (l.14 says so for F). A square F can't give a negative energy. What can fail is E2: with F_p = 0 and E_p = 0 no eta on p makes p pay. Energies go negative only if one drops the process and marches "transfer = A T" as bookkeeping. The page does not separate the two. Also, the process has f independent between swirls (l.13), so its own <u_k u_p u_q> is zero: it has no T. E2 is not a property of it.

4. [decides] "The square adds a push the equations don't have at that order" (l.7, l.64): false. c^6|B|² is one of the exact order-c^6 terms of the push's covariance. What the square does is keep it and drop the others at that order (A with the c^5 two-stranger term, the three-stranger cross terms, the four-stranger square). So the charge to an empty p' (l.65) is a product of the cut, not shown to be a property of the noise. With u_p' truly zero, every term built through u_p' vanishes. An "empty p'" with non-zero B is again finding 2's state. The page's "In the flow this doesn't happen" (l.66) is right; "no positive noise on p' covers it" is unproven. And the payer is not free: E2, which the page states (l.59), fixes it as A_p' T. What is open is only how to cut without breaking E2. The exact c^4 loop already gives a gain not proportional to own energy, so the square does not introduce that.

5. [decides] Claim 4 and (1): the noise is not the push, and (1) is not defined enough to be either.
 (a) The push c A u_p u_q has a ONE-stranger part at c²: put u_p >= c G A_p v_q v_k into c A u_p v_q and contract v_q v_q; what is left is v_k. (1) lists two and three strangers only.
 - If eta = 0 (F = push covariance), a c^4 |one stranger|² term is missing from (1) and (2), so "the first correction of the noise is exact" (l.57) is false.
 - If eta holds that part, then f = push + eta u_k, and eta applied to c G A v v is a c³ two-stranger term that belongs in B. l.35 to 39 define f as the push and B from the push only. eta beyond pairs is never written.
 (b) Dressed or bare strangers. With bare v, an unstirred swirl has v = 0, |A|² for it vanishes, and (2) is not "pairs plus a correction" (l.18). With dressed C (needed to read F from averages), |A|² already holds the shares, and |D|²'s "each push with itself" (l.42, the page's own words) holds them again: for Gaussian strangers that self term is identically C1_fed C2. At one time, 1 and 4 empty: exact gain = S + g4, dressed |A|² + |D|² gives 2S + g4. Removing the self terms leaves the loop alone, which has no sign (g4 < 0 in 121 of 400), so the square is lost. "The noise can, at any strength" is therefore shown only for an undressed, truncated expansion (positive, but not a noise read from averages). Section 9 admits "(what is already inside C must not be counted twice)" as unchecked; it is what claim 4 turns on.

6. [limits] Claim 2, "beyond energies and lifetimes of single swirls" (l.6, l.43): overstated. (1) is written entirely from C, G and couplings, as l.43 says, and their program computes g4 from six energies, losses and couplings. What is shown at most: it is not a function of the TWO pushers' C and G; it needs sums over partners. The knowledge is not beyond single swirls.
 Also: "the loop sits in |D|² and A.B" covers the noise only. The first correction of the energy also needs the c^4 damping (its vertex correction), which the page does not give or discuss. So no E2 and no E6 is shown for (2), and section 7's "(2) with pairs' payment for the rest" misses the c^4 payment as written.

7. [limits] Claim 1 is right and can be said more strongly: eta = 0 and F = (w² + N²) C already does it (the page's version also needs G with a causal inverse). So eta is wholly unfixed by C, and "what the noise must know" depends on a split of eta and F that nothing forces. Such a process gives each swirl's own two-time average only.

8. [limits] Unstated assumptions, absent from section 8: strangers Gaussian (the sorting and the orthogonality of the sectors need it); which eta; bare or dressed C and G; linear answer, one line per swirl; settled (section 2); weak-exchange expansion uniform up to empty swirls (finding 1).

9. [limits] Unsupported: "In a march with whole memory the trouble ... doesn't arise" (l.54) and section 7 row 2 "right as in section 3" (nothing marched; (2) never programmed). Lab entry "a noise independent of it isn't" (l.103) is general; l.68 says there is no proof. Pairs' line process (DIA's Langevin model) has independent noise and a safe payer.

10. [minor] The check: gain.py.txt run from a copy with python3 reproduces gain.log.txt exactly (0.7 s; verify_logs.py does not take .txt). The recursion is the right stationary moment hierarchy; all table numbers match. "S, their push on 0 with that energy" is right in set A (swirl 0 has no second-order energy there). In set B "g2 + g4 at E0 = 0" is again not a state a flow has. Page, program and log came in one commit, so "I had written g4 >= 0" can't be checked.

11. [minor] Section 6: the four rows are fair as far as read (form P is push/exact-law's). Missing: push/trio-memory (keeps all trios, proof of possibility, its conflict with the slaved swirl) and the process of push/possible-averages, both nearer than "form C".

WELL KNOWN (from memory, no paper opened): pairs as a one-swirl Langevin model with damping and noise from C and G (Kraichnan's direct interaction; Leith 1971); noise is the irreducible part of the force's covariance, not the whole push (Dyson/MSR); next-order (vertex) corrections can give negative spectra; restoring positivity by completing a square (Stefanucci and others, cited on the page).

WHAT THE RESULT MAY CLAIM (safe wordings)
- "Any settled set of single-swirl two-time averages has a one-line process with independent noises, so its existence says nothing."
- "On the tiny net with 1 and 4 given as empty, the fourth-order term of the settled series, read at given energies, is negative for an empty swirl 0 in 121 of 400 random nets, pairs being zero there. No settled weak flow has that state."
- "So a rule whose first correction is that polynomial at all energies, regular up to the empty swirl, would take energy from an empty swirl. A scalar, fourth-order instance of the clash in push/possible-averages."
- "Writing the noise as a square of undressed stranger terms keeps it a covariance. Whether this works with C and G read from averages, without counting shares twice, is open."
- "One hand, no proof: I found no cut of the noise whose energy balance trio by trio is also safe."

WHAT IT MAY NOT CLAIM
- That a rule of present energies can't meet E6 and E7, or "from every start" without the regularity condition.
- That the exact first correction takes from an empty swirl of a real flow.
- That the square makes energies unsafe, adds terms the equations lack, or that nothing forces who pays in the exact balance.
- That (2) is possible at any strength AND holds the pairs' noise and the whole first correction with dressed C.
- That the noise must know more than single swirls' C, G and the couplings hold.
- Anything on E1, E2, E6 for (2), on a march, on walls or shear.

NOT CHECKED: (2) by program; a march or a settled solve of (2); the ride paragraph (l.70); section 7 rows 1 and 3; the two linked abstracts and every literature statement; E2 to E5 for anything but my energy balance; my counterexample under kit check 2 as written (it has a proof on these trios only; a net with longer feeding chains needs a higher power in r); physical meaning of c in r. Closed files not opened.

Commands: git log/show in the worktree; cp gain.py.txt to my own directory and python3 gain.py, diff with the log; one script ce.py (rule of finding 1; reuses their trios and moment recursion), a few seconds. My directory is removed; nothing in the worktree touched.
