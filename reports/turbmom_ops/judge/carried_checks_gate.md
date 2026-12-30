JUDGE REPORT  mode=GATE  item="carried swirl, checks and comparison"  commit=1af6fb9e3aa63ea5fb897d06fa18e156f5a543db
VERDICT: MAY BE USED AFTER THE LISTED CHANGES. Until then no "fails" from check 2, nothing is claimed from check 5 about the brake, and no exam is drawn.
Reason: most reference values replay, but one printed number is false, check 2 omits the condition that decides its answer, neither page tests the brake, and the exam is not defined well enough to draw.
Files are in reports/turbmom_ops/push/v6-one-particle/desk/carried/. I ran a copy of examples.py.txt with 1,2,3,5 (verify_logs does not take .txt): output identical to examples.log.txt. Own programs (quadrature, Lyapunov, Monte Carlo) are quoted below.

FINDINGS (most serious first)

1. [decides] Check 2 does not say what process c is. "Gaussian, forgets at rate b" (checks.md, check 2). The script assumes Ornstein-Uhlenbeck. A smoother Gaussian c, same V, correlation (1+bt)e^(-bt), gives for V=1: b=1 0.169 (OU 0.156); b=10 0.110 (OU 0.070). With the integral time matched: 0.166 and 0.072. (My Monte Carlo reproduces the OU table to within 1%.) These shifts are as large as or larger than the gap to "must fail" plain pairs at b=10 (0.0712 against 0.0696).
   Change: "c is a stationary Gaussian Ornstein-Uhlenbeck process, <c(t)c(t')> = V^2 exp(-b|t-t'|), V the standard deviation, independent of the white stirring; energy of p is the settled <p^2>."

2. [decides] No tolerance anywhere in checks 1, 2, 3, 5a. Two readers can score the same near miss differently.
   Change: "A form passes a number if it agrees to the digits printed here, its own answer converged to that at two resolutions."

3. [decides] The brake is tested nowhere. 5b is check 3 again: q is unstirred and weak, GAINS energy (settled: gain = 2 x 0.5 x energy > 0) and carries nothing. It is not "the same q" as 5a's wave of speed V. A form that treats the two by different devices passes both. So demand 5 as the desk restates it (one q carries and is braked) is not tested.
   Change in checks.md: delete "Asked of one form with the same q" and "asked of the same form at once"; write "5b repeats check 3. No check here has one q that both carries a trio and loses energy to it." Add the same to "What the six don't see".

4. [decides] Exam line "gives q's payment the wrong sign" cannot fire. compare.md section 5 draws q unstirred and judges settled answers. Then the budget forces q's net gain >= 0 for any form with possible averages and balanced energy. "The brake" in the why-column is not tested.
   Change: delete the line, or say "q is unstirred, so this line tests only the budget; the brake is not tested." Whether q is stirred must be fixed before any form is handed in.

5. [decides] The exam cannot be drawn by a third person. Not stated: number of waves; meaning and width of "like-sized"; definition of size ratio; ranges of losses and stirring; stirring's time law; exchange strength; settled or grown from which start; whether a miss is absolute or relative, per swirl or summed, with q or without; whether "grows" means between the ends or at any step; standard error of what; how plain pairs are computed. "Stated kind, unknown member" names no kind.
   Change: "Before either form is handed in, the desk commits the exam's generator (all distributions and counts), the plain-pairs program, and each line as a formula with its norm, its swirls and its ratios. The drawer adds only the seeds. Each form's program, with grids, step and rule for picking a solution, is committed before the seed hash is opened. Each form's answer is converged within 2% at two resolutions. It is stated who runs it."
   (The last two sentences are research rules 2 and 7, absent from the page.)

6. [decides] Exam line "largest energy miss greater than that of plain pairs" is not a good line. Nothing requires plain pairs to miss. If they are nearly right (q weak because unstirred, or two faults cancelling), a form with a small honest error fails. The record has ride-mending forms missing more than plain pairs in exchange at some rows (riding-pairs section 5, nu .05, streak 1.8: P .17, V .59, which carries a uniform ride exactly; W2 .65, which does not; the author reads a possible cancellation). That is exchange, not energy, and V has no proof of possible averages; the risk is the same. It is also a nearness line, against "nearness ranks nothing".
   Change: add "This line and the 'grows' line apply only if plain pairs' miss, and the change in it over the ratios, stand clear of three standard errors. Otherwise: can't tell." And report the line as "worse than plain pairs", not as a failure of an exact demand. The "grows" line has the same weakness: nothing shows a sound but approximate form's miss must fall from 1/2 to 1/8 when coupling strengths and q's energy change with the ratio; the record says a cut net spoils riding.

7. [decides] Check 1's "4.5 on (ii) with ages kept to 10" is false. The script masks ages where the Gaussian factor is below 1e-6, that is beyond age 2.15 (V=1) or 0.72 (V=3). My quadrature, V=1: to 2.15: 4.48; to 3: 4.4e6; to 10: 5e113. The log's 83 at V=3 is likewise cut at 0.72.
   Change: "right on (i); on (ii) there is no limit as the age grows (V=1: 4.5 to age 2.15, 4e6 to age 3)."

8. [limits] Lean towards one route. Holding averages for each current value of an OU c, with c's own law, is exact at EVERY b (it is how the desk's own table is computed). So a form given q passes check 2 by build at all four b, not only at b=0 as "A pass at b = 0 alone..." suggests. A size-by-size form with a neglected piece can hardly pass an exact value. compare.md section 6 admits "by build" but not that it holds at every b, or that the OU condition is what makes it so.
   Change: add to compare.md section 6: "For the Ornstein-Uhlenbeck c of check 2, a form given q passes at every b by build."
   Also hints: the "must pass" lines name methods (multiply legs first; solve per course then average; memory over the sum of losses), and 5a's remark tells a form in waves which neighbouring trios to keep. Label them "how the reference was computed", and report that both rivals could read them.

9. [limits] "Fewer is better" (compare.md section 3) with "No score is made of the count" lets the preference be chosen afterwards. Change: "Each is named. The count decides nothing." Also unsettled: who rules that a repair is forced by the equations, whether a repair is allowed after an exam fail (that flow is then seen), and what follows if one passes and one fails. Change: "The judge of section 6 rules whether a repair is forced, before it is tried. No repair after the exam. Pass or fail is reported per form and nothing else follows." Rule 6's "name the assumption that broke" should be required. Rule 11: the page lists two unforced choices; four ratios, the factor one third, plain pairs as yardstick, the 1/2 to 1/8 span and "largest" are also choices. List them.

10. [limits] Check 6. 6a, 6c, 6d name no system or time, and the only "must fail" is a hand-made matrix. Change: "asked of every answer the form gives in checks 1 to 5 and the exam; no other net." 6b's "must fail" is too wide: a loss of q proportional to a tie with another swirl vanishes when q is empty. Change: "a form with a loss of q that does not vanish when q is empty."

11. [minor] Check 4: the gains are 2AT, so the sum is off by 1.2 x (1/6 - 1/6.5) = 0.0154, not 0.6 x = 0.0077. Also write "can't fail" for any form with one T per trio.

12. [minor] Check 2 and table row 2(b): "no settled average exists" for the equal-signs c is false for b>0. For OU, second moments stay bounded if 2V^2/b < 1 (e.g. V=1, b=10). Write "need not exist".

RULINGS ASKED
1. First table. Row 1 right. Row 2: (a) right, though the judged page the brief cites already averages over q's course; (b) overstated (12); the replacement tests only a q that turns, never one that strains, and needs finding 1. Row 3 right. Row 4 right. Row 5: right that it is a finding about forms; the replacement is not what 5a/5b test (3). Row 6 right as limited to pair averages beside third averages (other-foundations A, finite nets).
2. Checks. 1: values 1/3, 0.239, 0.235, 0.127, 0.142 confirmed by own quadrature; "4.5" wrong (7). 2: frozen values confirmed by quadrature, OU time-dependent by Monte Carlo (four cases, b up to 10); condition missing (1). 3: 0.1108, 0.1200, 1.44 confirmed; one set of losses only, though the demand says any. 4: identity right, factor slip. 5a: 1/3 and the neighbouring-trios remark are right for this carrying-only model with equal losses (the three shifts cancel because the carrying waves sum to zero); 0.266, 0.150 confirmed. 5b: see 3. 6b: the second derivative is right for one feeding trio; wording (10).
3. "What the six don't see" is true about the middle. Also unseen: the brake (3); strain by q; possibility at strong exchange; no exchange at equal energies (in the record, in no check); that an uncoupled swirl changes nothing; a c that is not Markov.
4. compare.md: findings 4, 5, 6, 8, 9. Research rules 2, 7 are not met as written, 11 only in part; rule 6's frame is followed.
5. Finding 8. No sentence I found says how to repair a failed form.

WHAT MAY BE CLAIMED (after the changes): a form failed or passed the named exact cases, each pass marked where it could not fail; an exam fail names which line and that it is a line of the desk, not an exact demand (except possibility).
WHAT MAY NOT BE CLAIMED: that a form meets demand 5 or gets the brake right; anything for a q that is not OU; anything about strain by q; that passing shows a form right.
NOT CHECKED: the plain-pairs values in check 2 (replayed only, no own code); check 3's random draws (replayed only); 6c, 6d and the "not a check" line beyond the arithmetic; other-foundations and version 7's sheet beyond the lines quoted; the theory book; whether either rival branch holds results (not opened). No closed file opened; repository unchanged.
