JUDGE REPORT  mode=DERIVATION  item="v9 exact trio average on paths"  commit=489fe64bea7295a843b8e4a7e30491745b2348da  (Thorunn)

VERDICT: SOUND WITH LIMITS. The sum and its arithmetic stand (claims 1, 2, 6). The reading of the remainder as one thing, "two swirls share a partner" (claim 4, and the second half of claim 7), is NOT UPHELD and should not be passed on.

REPLAY AND OWN CHECKS
- sum.py.txt at 300, 600, 1200 steps and sum_slope.py.txt: fresh output identical to the four committed logs (diff empty). Run directly; tools/verify_logs.py not used.
- thorunn_exact.py, my own exact side (raw moment equations, no cumulant ladder, no project code): equals the author's chain (A3) to 1e-15 on two other nets (other energies, losses |k|^(2/3) and |k|^4/10), 8 trios.
- thorunn_nets.py, author's lines, D, shift and loop on those nets: exact = K + L and the three-piece sum close, both falling fourfold per halving. Net 1 (1200 steps): sum misses 2e-4 of the miss or less. Net 2 (4800): 4e-5 to 1.4e-2, still falling.
- thorunn_crowds.py: Y = K - K' - D and L read from the committed loss.log.txt, n=8 crowds.

FINDINGS (most serious first)

1. [decides claim 4] "Y + L" is not shown to be one thing, and "share a partner" describes only L.
 - L, the loop, is the drawing where one partner is met by two of the trio's swirls. Y is not: shift(k) loops over the partners of wave k alone (sum.py.txt, "def shift"), and Y is the linearised transfer of those one-swirl quantities. By the page's own section 1 this is the "lines" kind (one swirl meets its partner twice), with a minus sign.
 - No program computes a shared-partner term on paths. "Y + L is the loop read on paths" (section 2) and "two swirls share a partner while the trio lasts" (section 4) rest on one sentence: the trio as a whole must get Y back. That is the uniform-carrying limit. At finite partners, Y + L is what is left after lines-with-exact-path-functions are taken from the exact value.
 - Y is not the small part. Lengths in |P|, sum_1200.log, loss q^2/2, |Y| and |L|: 012: .43, 1.24; 013: .30, .23; 023: .37, .097; 123: .44, .10. So in trios 023 and 123 the "joint term" is mostly Y, about four times L. Equal losses: |Y| > |L| in three of four.
 - The page prints L and Y vectors in its log but never sets their sizes side by side.

2. [decides claim 7, second half] Carried to the crowds the split is arithmetic, and the description fails there too.
 - "D 6 to 26% of the miss, miss with D put in 0.90 to 1.14 of it" is right, and "what is left = Y + L" holds as an identity (K = K' + D + Y), D in the two C lines. Y was never computed on crowds by shift(); it follows by subtraction.
 - |Y| and |L| in |P| from loss.log: 1U1 .025, .018; 1U2 .026, .018; 2U1 .223, .039; 3U1 .183, .814; 4U1 .036, .171; 4U2 .030, .010; 2U2 .010, .014; 3U2 .040, .060. |Y| > |L| in four of eight, in 2U1 by almost six times.
 - So "the assumption that breaks is that the three swirls have no partner in common" is not earned. That 2.2 has no vertex correction was already known (carrier.md section 2, textbook). At first order beyond pairs, with exact two-time functions on the lines, what remains is that correction by the classification of drawings: the numbers cannot test it. It is stated in fixed-place terms; on paths it is "everything but the lines".
 - "My earlier list of four other assumptions named one term four times": not shown. No computation separates or identifies the four. What can be said: they were never separate numbers; there is one remainder.

3. [limits claims 1, 5, 7] "D is small" belongs to this net and the crowds.
 - My net 1: D/miss = 6.4%, 0.4%, 1.0%, 0.1%.
 - My net 2: trio 012, D .026 against a miss of .032 (80%, still moving 3% per halving), remainder .019; trio 023, 23%; the others 8% and 6%.
 - The page says "on this net", which is right. "3 to 11%, joint nearly all" must not travel without it. Note also that for trio 012 on the author's net the joint term (1.665) is longer than the miss (1.600).

4. [limits claim 2] The closing is one identity, not a second test.
 - miss - (D + Y + L) = (exact - K - L) + (K - K' - KD - Y). The second bracket is zero by linearity once fixed + shift = (g_p, g_p U + D) line by line. So "it closes" tests two things: exact = lines + loop, and the line identity. Both pass, and they are real checks: shift() uses neither g_p nor D.
 - It tests no grouping. Any split of the remainder closes equally well (Y with D as "reading terms", L alone as "loop").

5. [limits claim 3] It follows from linearity and the definitions, more than from the expansion.
 - g_p is the exact answer change on paths (verified), and D is defined as C_p - G_p R. So the exact lines are (g_p, g_p U + D): D can't be in an answer. "D in all three misses by 3 to 12%" is just the size of the effect of adding D/U to the answers; adding any non-zero extra term to an identity breaks it.
 - The expansion does supply one fact: each lines-term holds one answer and two averages, so the slots are unambiguous (2.2's G G G sigma form hides them).
 - On my nets the all-three version misses by 1 to 57%.

6. [limits claim 1] "Exact" holds with more held than "energies".
 - sum.py holds each trio wave's whole 2x2 second moment at U P, and every unstirred wave at zero. The net is not isotropic. With stirring of given strength, the anisotropic part of a trio wave's second moment would arise at second order and enter the trio at third, the order computed. It needs tuned, not ordinary white, stirring. Section 6 does not list this.
 - Within that definition the ladder is complete: my recursion, which assumes no cumulant structure, agrees to 1e-15, coinciding waves and trio-wave partners included. Every term is a line or a loop term (K + L = exact).

7. [unlisted choice] Section 6 says nothing else is chosen. Bundling Y with L under one name is a choice, and findings 1 and 2 show it carries the headline. The held tensor (6) is another.

8. [claim 5] 6 to 16 times reproduces (7.9, 6.4, 10.9, 15.8), for loss q^2/2 only; with equal losses D is zero on paths and not at fixed places.
 - Label at the later time, by hand: the identity lines - shift + loop holds for that reading too, with D and Y redefined as that reading's C - G R and shift parts. At a given wave the two labels differ in general, so both are other numbers. I can't give their size, or say whether D vanishes at equal losses. 2.2 is the earlier-label closure, so 2.2's miss stays the same and only its split changes; "the piece 2.2 drops" has no later-label counterpart.

9. [minor] Section 2's large-slow-wave numbers, K = -13320 P, exact -39 P, 2.2 -7 P: Y and L do cancel to under 1%, but what is left (about -32 P) is over four times 2.2's own value.
10. [minor] The two-curves line printed by sum.py itself is 12 to 25% off at 600 steps and still several to 13% off at 1200 (first-step difference). The page cites only sum_slope.log, which agrees to 0.12% and reproduces; it should not be read from the main logs. "Their second part is of higher order here" I did not check.
11. [minor] Closing figures (2e-4, seven of eight; 8e-4) are the 1200-step ones; at 600 the eighth is 3e-3. Fine as written with the logs.

RULINGS
(a) Ladder exact at this order under finding 6: yes. Every term line or loop: yes. shift() holds all the shift: yes (line identity 2e-4 at 1200; sum closes on my nets). Y independent of K' and D: yes as computed; the closing adds nothing beyond the line identity (finding 4).
(b) Done, above.
(c) Finding 5.
(d) Findings 1 and 2: the description is right for L, not for Y + L; one remainder, not one identified assumption; may be carried to the crowds only as "the rest".
(e) Finding 8.
(f) Below.

ALLOWED WORDING
1. "With every wave's second moments held, white stirring, no mean flow, at first order beyond pairs, the exact trio average is fixed-place lines plus the loop."
2. "Read with 2.2's paths, 2.2's miss is exactly D in the two averages plus a remainder: the loop minus the shift parts of the three lines. Checked on one six-wave net (and by me on two more)."
3. "Since the path answer is exact at this order, D sits in the averages by its definition."
4. "D is one piece of the miss. The rest is one remainder, made of the fixed-place loop (two swirls share a partner) and, taken out, what each line's own path shift does. Neither part is generally the small one. Which mechanism it is, is not shown."
5. "How large 'the dropped piece' is depends on the reading: on this net, unequal losses, 6 to 16 times larger at fixed places. The later label isn't computed."
6. "The second slope of D's trace at small age equals the viscous part of two-curves' (3), to 0.12% on this net."
7. "In the eight n=8 crowds, D in the two averages, D is 6 to 26% of 2.2's miss and the remainder 90 to 114%."

ONE SENTENCE SAFE TO PASS ON
"On paper only, at first order beyond pairs with second moments held and no mean flow, version 2.2's miss in a trio average splits exactly into the piece D of the two-time average that it drops and a remainder (the loop minus the three lines' own path-shift parts); on the net and crowds tried with unequal losses D is mostly small but not always elsewhere, and the remainder has not been traced to any one mechanism."

WHAT THE RESULT MAY CLAIM: wordings 1 to 7.
WHAT IT MAY NOT CLAIM: that the remainder is one thing or is "two swirls share a partner"; that 2.2's broken assumption has been identified by these numbers; that D is small in general; that the all-three placing is ruled out by evidence beyond the definition of D; anything about real strength, shear, walls, stirring of given strength, or whether a closure with the remainder would do better.
NOT CHECKED: tools/verify_logs.py (the .py.txt programs were run directly and diffed); loss_split.py.txt not rerun (the earlier audit did); the radius convergence of the crowds; two-curves' pressure part; loop.py's formula by hand (checked only numerically, through exact = K + L); the K = -13320 P run (read from paths_result.md and paths_lines.md, not rerun); the later label numerically; whether the sum is already in print. There is no frozen prediction in this item, so mode points 5 (prediction, blindness) do not apply. No closed file opened. Nothing written in the repository. Only my own processes ran.
PROGRAMS (beside this file): thorunn_exact.py, thorunn_nets.py, thorunn_crowds.py. To run thorunn_nets.py, work in a copy of the folder's *.py.txt files.
