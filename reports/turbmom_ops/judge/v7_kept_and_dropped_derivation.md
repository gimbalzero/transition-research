JUDGE REPORT  mode=DERIVATION  item=`v7 kept and dropped, page 1`  commit=a2cd6bed561845f66978d09d9d54c192a26132fc  (Ragnfrid, 29 December 2026)

# VERDICT: UNSOUND as worded. The identity and the phase split are sound with limits; claims 3 (second half), 4 and 7 and step 2 of claim 6 do not stand.

[H] by hand; [K] own program, `push/v7-kept-and-dropped/judge1/checks.py.txt`, log beside it; [R] replayed. Both page programs replay with identical output [R].

| Claim | Ruling |
|---|---|
| 1 identity | SOUND WITH LIMITS |
| 2 section 3, a to e | SOUND WITH LIMITS |
| 3 T largest; not when W = 0 | first half SOUND for linear maps; second half UNSOUND |
| 4 u u^H must be kept whole | UNSOUND |
| 5 frozen partner | SOUND WITH LIMITS |
| 6 many partners | step 1 SOUND WITH LIMITS; step 2 NOT SHOWN |
| 7 table and stop line | UNSOUND |

## FINDINGS (most serious first)

1. **[decides, claim 7] The last row ends in none of the four.** The page's stop line (page.md section 5) asks that every row end in a measured curve, a chosen length, a chosen measure or the pair closure. Row 1 ends in "none known". The phase-split row ends in section 4: a ladder whose step is a cut. A step refined until the answer stops moving is a numerical limit (rule 11) and needs none of the four; so does computing the dropped part outright. Their defect is cost, which is not one of the four. On the page's own case, <x^2> is exact from step 2 on (error 4e-15, steps 2 to 12) [K]. Only step 1 gives a negative mean square. Nothing on the page shows that low averages fail to settle with rising step, with many partners or with few.

2. **[decides, claim 4] "The kept thing must hold u u^H whole" is false.** For waves with no streamwise variation (kx = 0), u' = (its own linear part) - U' v and v closes by itself, for every U and W. So <v v^H> and <u v^H> form a closed set under linear motion, and they give both plane-mean forces from these waves. <u u^H> is never needed [H; K, check C]. The page's own table also keeps u itself, linearly (Mori), where linear motion needs no memory and u u^H is not kept. What stands: in general a stress needs products of shapes at two heights.

3. **[decides, claim 3] "With W = 0 it isn't" contradicts the page's own definition.** T is defined by commuting with L for every U and W and leaving the force on U *and W* alone. A wave mixed with its mirror image keeps the force on U and changes the force on W (which is odd under the mirror): change 3.6 against a size 2.0 [K, check B]; by hand, only a diagonal mix preserves both. So the mix is not allowed, at W = 0 or not. It becomes allowed only if the condition on W is dropped. The "open choice for an endless box" rests on that dropped condition. The first half holds for linear maps [H]; it needs "no map intertwines two waves' L", not only "no two share one L" (mirror waves are conjugate, not equal), and one-wave irreducibility is assumed, not shown. "Largest" is itself a criterion nothing forces: dropping nothing also leaves linear motion without memory.

4. **[decides, claim 6] Step 2 = "set without fives" is not shown.** "By hand for steps 1 and 2": no derivation is on the page. The stated assumption is strength independent of *partners' strengths*. To factor a five into a two times a three one also needs a wave's strength independent of the *phase pattern* of a trio, which is stronger. It is what the page's own screen record names as the missing piece (a swirl's exchange depending on its present strength), so it assumes away what keeping strengths could add. "Keeping strengths buys nothing there" is therefore not earned. It follows only under that assumption.

5. **[limits, claim 6 step 1] "The spread of a single strength drops out" is false for doubled trios** (k = p + p). There the first step holds <|a_p|^4>: for a' = a* b, b' = -a^2, d2<|b|^2>/dt2 = 2<|a|^4> - 4<|a|^2 |b|^2>; same means, different spread gives 1 against 3 [H; K, check D]. Their weight falls as partners grow, so this is a limit statement. Step 1 also needs independence of whole shapes, not only strengths, and of U and W from them (L carries the kept mean flow, itself random under Pf). Neither is listed in section 6.

6. **[limits, claim 6] "Both are already out"** rests for the set without fives on a screen marked one hand, unjudged (`edge-of-the-possible`, no losses, shear or stirring, at most 12 swirls), and for quasi-normal on Ogura 1963, which the page says it did not read. "Already out" is stronger than that. The counts quoted (85 of 100; 24 of 24 at 55 trios) are as recorded there.

7. **[limits, claim 1] Line 1 of "In six lines" says exact for "any start".** It isn't: (1) needs Q f(0) = 0, else there is a further term. The lab book entry drops the condition too. Section 2 states it correctly. The algebra of (1) is right for a linear, time-independent P [H]. Existence of the dropped-part propagator is assumed. "Harmless if the settled state is reached from every start" is conditional and fails where laminar and turbulent states both exist. Robertson's form for kept averages was not checked.

8. **[limits, claim 2] What (a) to (e) buy is small, and the page doesn't say so.** P drops one real number per wave. The kept thing Pf is a probability law over every wave's whole shape and strength and the plane means: not smaller than the flow. "The mean flow has no memory" is Reynolds' equation; the stress's own change still needs memory. PNP = 0, PL0 = L0P and (c) are right [H]. (d) holds for any averaging that keeps translation symmetry, so it doesn't favour this split, and between walls the plane means leave no uniform ride for swirls to make. (e): the circle measure follows once T-invariance is imposed; the settled flow is not T-invariant (N breaks it) and the law of strengths is not forced. The split needs waves, so two directions in which the mean flow is uniform: it does not exist as written for a developing flow.

9. **[limits, claim 5] The numbers hold and measure a necessary condition.** d2<P_l> and <x^2> = -1/3 re-derived [H]. E1 failed as written [R]. The E1b table is a true test: a negative direction rules out any set of chances. Rebuilt from the full turn generator with rows deleted [K, check A]: with averages to l = 24, every step 1 to 12 is impossible, so "every step" now has support to 12 (not all M). The page ran 1 to 6; its M = 12 control is exact by construction for l <= 12. This is one cut (patterns deleted, unweighted), one case with no losses and a frozen partner, where nothing ever decays. The cut is a choice and is not listed. The failure is of the set of all averages; mean and mean square are exact from step 2.

10. **[limits, claim 7] Rows that are incomplete.** "u, linearly" lists only form P, though `exact-law/page.md` has D (Kraichnan's two curves), Q and K; all are pair-type closures, so the conclusion is not changed, but the row is not whole. "Few waves": the page lists t-model or a finite length "measured or chosen". The same authors' dynamic-tau model (arXiv 1611.02143, abstract and section 3 read) takes the length from the Germano identity and calls itself parameter-free; it still chooses a test filter and a finite memory support, and uses a length scaling read from full simulations (its eq. 23), so it stays "measured and chosen" and should be named with that reason. "The t-model has no settled state" is asserted, not shown: a growing factor does not by itself exclude one (where the term it multiplies vanishes, as in laminar flow, it settles). Row 2's "equal energy in all waves" I did not check.

11. **[minor]** The status line still announces the check as next. E1 lines were pushed before the program; E1b was written after E1's result, said so, and was pushed before its own result (4aca1a8, d1330ff, db40a55). The quotes from arXiv 1611.03311 I searched for ("not tractable", "dimension N + M", "inverse problem") are there; the inverse problem gives a fitted constant, tau = 0.2 / spectral radius.

## Choices not listed
The cut in section 4 (which patterns are deleted, with no weights); shapes per Fourier wave (two uniform directions); "drop what commutes with linear motion" as the criterion; independence of shapes, of U and W, and of strengths from trio patterns (only "independent strengths" is listed); which settled state, where more than one exists. None was seen to be made because of a result.

## WHAT MAY BE SAID
- "For a fixed linear averaging and a start with nothing in the dropped part, the kept chances obey an exact equation with memory, with no steady measure."
- "Dropping one phase per wave, mean flow and linear motion act without memory and every swirl-on-swirl effect on the kept chances is memory. The kept object is as large as the flow."
- "Cut at its first step on a trio with a frozen partner, the memory gives <x^2> = -1/3. Cut this way at steps 1 to 12, the averages are not those of any chances; the mean square is exact from step 2."
- "With independent wave shapes and many partners, step 1 is the quasi-normal closure."
- "No way was found on this page that is both cheaper than the full motion and free of measured input, chosen length, chosen measure and the pair closure."

## WHAT MAY NOT BE SAID
- That every route ends in one of the four, or that the stop line is met.
- That u u^H must be kept whole, or that T is not largest at W = 0 under the page's definition.
- That keeping strengths is shown to add nothing, or that step 2 is shown to be the set without fives.
- That the phase ladder cannot give the stress: only its joint averages on a lossless made-up case were tried.
- Anything about a flow, or about Mori-Zwanzig or exact memory in general. This is HINT grade, one case.

## The approach as a whole
The split is clean bookkeeping: it moves the whole difficulty into the memory, as the brief said it would, and it drops almost nothing. That is a statement on this split and these cuts, not on every kept set.

## NOT CHECKED
4B and section 3 with real wave shapes by program; whether any cut settles with rising step when partners are many or losses present; Robertson's form; papers the page marks as read from abstracts or not read, except as above; Choi-Lvov-Nazarenko and Eyink-Shi; novelty. No sealed, score or closed file was opened. No flow was solved.
