JUDGE REPORT  mode=DERIVATION  item=push stress-removal, what takes the stress away  commit=ea9a374de3eb706698b7af9c53f33103bd1b36bc  (Wulfrun)
VERDICT: SOUND WITH LIMITS, as a negative about one model. The closing sentence about a wall is UNSOUND. "BREAKS HERE" is not met to the letter; read strictly, the page's own lines give NARROWS.
The equations and tables are right and the round, one-brake result is robust to the cut. The result depends on birth shape and brake, its "no limit" half is not shown, and nothing on the page reaches a wall.

VERDICT PER CLAIM
(1) Budget, equation (1), 3/5, k_x=0: UPHELD.
(2) Linear solution and both tables: UPHELD. The .3 cut is fair. Two sentences about the tables are wrong.
(3) Independence of round birth and one brake: NOT UPHELD from r of about 2 up; upheld at r=.66 for the births tried.
(4) "Budgets and possibility put no limit": TRUE ONLY at one instant with the spectra given; NOT SHOWN as a general statement; misleading for a steady crowd.
(5) Lines: in git 2 min 56 s before the outcome. HELD not met in the braked crowd. BREAKS HERE half met. Strictly NARROWS.
(6) "Where the question breaks": UNSOUND.
(7) Known before: yes, in this repository (T1086), not cited.

FINDINGS
1. [decides] page.md, "Where the question breaks": no step leads from this model to a wall. The page computes an even shear with no wall, viscosity or exchange between heights, and lists walls as not checked. Each part fails:
   - "Near a wall the stress sits in swirls long along the stream": neither computed nor cited.
   - "the mean flow ... doesn't take it back": its own table contradicts this at r=10 (.57 and .75 for the two bands from .05 to .3, .55 for all below .3, my run). It is exact only at k_x=0.
   - "only other swirls do": the remover in the model is an imposed brake. Viscosity, transport across heights and the wall's pressure were left out, not excluded.
   - "at a rate no budget gives": see finding 2.
2. [decides] "No limit". BREAKS HERE needs "budgets and possibility set no limits on the rest". The page itself writes "no proof that none exists with more", so that half is not shown.
   - What is true: a Gaussian crowd has zero swirl-on-swirl part at that instant. I can also support "any size" at one instant: take a skewed field with probability p and amplitude p^(-1/2), otherwise rest. The spectra stay fixed, the triple averages grow as p^(-1/2), and u -> -u flips the sign. The page gives no such argument. It needs spectra holding at least one closed trio; without one the part is exactly zero, so "anything" is not unconditional.
   - In a steady even shear without viscosity the budget fixes the rest completely once the spectra are known: S<vv> minus (1). The repository already says so (first_principles/PRESSURE_giveback.md section 4, "not free: each is fixed by the balances once the shape of the eddies is known"). What is missing is the shapes and the slope, not a bound on this term given shapes. "A rate no budget gives" hides that.
3. [limits] Birth shape and brake matter. My runs, entries "back / share of the stress", swirls below .3 k0 at birth (weight = <vv> at birth over directions, k0=1):
   | birth, brake | r=.66 | 2.2 | 3.3 | 10 |
   | round, one brake | .01/.62 | .21/.77 | .31/.82 | .55/.93 |
   | weight (1-ky^2)ky^4 | -.17/.50 | .32/.79 | .45/.86 | .68/.96 |
   | weight (1-ky^2)^3 | .07/.74 | .17/.78 | .23/.81 | .40/.90 |
   | round x exp(-(kx/.2)^2) | .00/.97 | .11/.98 | .20/.99 | .46/1.00 |
   | round x kx^2/(kx^2+kz^2) | -.18/.39 | .53/.59 | .66/.65 | .87/.78 |
   | round x kx^2 | .03/7.2 (total stress near zero) | .35/.59 | .48/.57 | .74/.59 |
   | round, tilted against the shear | -.03/.41 | .22/.70 | .33/.78 | .58/.92 |
   | round, tilted with the shear | total stress has the other sign | .19/1.17 | .24/1.04 | .39/.97 |
   | round, leaned at birth (u=-v added) | .01/.33 | .22/.55 | .33/.64 | .58/.84 |
   | round, brake x (k/k0)^(2/3) | .04/.60 | .34/.80 | .43/.86 | .63/.94 |
   | round, brake x kx/k0 (long swirls live longer) | .35/.99 | .63/.99 | .68/.99 | .76/.99 |
   | same, brake x 3kx/k0 (r then means less) | .02/1.00 | .39/.99 | .49/.99 | .68/.99 |
   - Two cases pass .5 at r=2.2: births poor in k_x, and long swirls that live longer (only if r is read from the brake of the shortest swirls; with the brake three times as strong it stays below .5 until r above 3.3). That is close to the page's own "what would kill this page" (share above .5 at small r) if 2.2 counts as small; "small" is not defined. At r=.66 none of my shapes does it.
   - The reason at small r: with no extra lean at birth, back/made at birth is (2 kx^2/k^2)(1-ky^2/h^2), h^2=kx^2+kz^2, so at most .18 for kx<.3k. Small shear times life therefore gives a small share almost by construction.
   - "Not nearly all" also depends on birth: with births weighted by kx^2 the whole crowd gives .94 to 1.00 back (r=.66 to 10), above the HELD line.
   These births are tests of dependence; I don't claim the fluid makes them.
4. [limits] The page leaves out its own pure-shearing result. The lines promised the share for "swirls born round and sheared for S t". r.txt has it (.773 at S t=6, .865 at 10); the page doesn't show it. Continued on two fine nets (1000x800, 2000x1200, equal to four digits): .899 at 13, .907 at 14, .939 at 20, .962 at 30. So the HELD line (>.9 "for swirls shaped by the shear") is passed in pure shearing beyond S t of about 13. "HELD: no" holds for the round crowd with one brake at r<=10 only.
5. [limits] The length split was chosen with the outcome. The lines say "the swirls that carry most of the stress" and don't say how these are picked. Length at birth and the .3 cut first appear in the outcome commit. The list of choices names both but not that they came late. How you pick matters:
   - By length it is robust for round births. The longest swirls carrying half the stress give .00/.07/.12/.26 at r=.66/2.2/3.3/10.
   - Cuts .1 to .5: below .5 at r<=3.8. At r=10 the cuts .3, .4, .5 give .55, .59, .62.
   - By k_x/k at the time the stress is carried, below .3: .03/.15/.23/.48, holding .55/.66/.71/.84 of the stress. The claim doesn't change; it gets slightly stronger at r=10.
   - Directions densest in stress, holding half of it: .16/.12/.16/.31. Smallest k_x/k_h: .05/.09/.11/.19. Both agree.
   - By age it reverses: at every age the crowd gives back at least .568 (lowest near S t=1.3 to 1.5), so no age group falls below .5. By widest span (small k_z) the half gives .72 to .78.
   So length is a sensible picture, since k_x is the one thing shear leaves alone, but "the swirls that carry the stress" has to say "picked by length".
6. [limits] "What takes the rest is the swirls' own pressure and exchange": assumed, not found. The brake takes all motions of a swirl alike. The second row of the first table is 1 minus the first row by construction, no second measurement. In the whole-crowd budget exchange adds to zero, so there the rest is swirl pressure (and viscosity) only.
7. [minor] "within 2.5% by length except one entry": false. At r=2.2 the band .05 to .15 is .045 against .048, over 6%. The .14/.15 entry differs by 7%. Both are over the page's own 2% line. My separate code agrees on the shares of the stress to about .01, so nothing turns on it.
8. [minor] "Short swirls ... carry next to nothing": true of .6 to 1 at r>=2.2. At r=.66 that band carries -.10, and the band .3 to .6 is the largest single carrier (.48) and gives back .39. "Hardly touches them": .35 at r=2.2 for the band holding most of the stress there.
9. [minor] Sources. Equation (1), the 3/5, k_x=0 and the split 1-g are in T1086 and PRESSURE_giveback.md (13 December). The page doesn't cite it, and lists no ledger lines found.

CHECKS MADE
- Signs by hand: -<v p_x>-<u p_y> = <p(u_y+v_x)>; p_hat = 2iS k_x v_hat/k^2, which gives (1). Round: <kx^2>-2<kx^2 ky^2> = 1/3-2/15 = 1/5, times 2S q = (2/5)S q; made (2/3)S q; 3/5.
- Own code (j.py, k.py, m.py): mode equations stepped in time by RK4, other net, not the closed form. Whole crowd .590 .593 .606 .630 .694; made = back + braked to 1.0000 (.99998 at r=10), which also tests the sign and factor of (1).
- r.py and b.py replayed: output byte-identical.
- 62 to 77 per cent below .3 for r=.66 to 2.2: confirmed (.62, .77).
- Git: lines 639d33ee at 04:44:32, outcome ea9a374d at 04:47:28. Git shows the order of the commits; it can't show that no program had been run before the first.

KNOWN ALREADY (from memory, not confirmed against papers): the split into rapid and slow pressure; the isotropic 3/5 (Crow 1968); linear shearing of round turbulence (Moffatt; Townsend; Rogers and Moin; Lee, Kim and Moin) and its streaky long-time state; vanishing triple averages in a Gaussian field. I know of no publication of this exact table and did not search.

WHAT THE RESULT MAY CLAIM
- "In an even shear the mean gradient's pressure takes back (1); swirls with k_x=0 lose nothing to it; round ones lose 3/5."
- "For swirls born round, sheared linearly under one equal brake, it takes back .59 to .69 of the made stress for S/beta from .2 to 10: not nearly all."
- "In that model the swirls long along the stream (below .3 k0) carry 62 to 77 per cent of the stress and give back .01 to .21 for S/beta from .66 to 2.2; at 10 they give back .55."
- "With other birth shapes, or a brake weaker on long swirls, the long ones can give back more than half."
- "Spectra at one instant don't fix the swirl-on-swirl part; in a steady even shear the budget does, once the shapes and the shear are known."

WHAT IT MAY NOT CLAIM
- Any part of "Near a wall the stress sits in ... at a rate no budget gives".
- "BREAKS HERE" without "one model, picked by length, and the no-limit half not shown".
- "Budgets and possibility put no limit", or "it can be anything", without "at one instant" and the steady case.
- "HELD: no" for shear-shaped swirls in general, without the pure-shearing values.
- That other swirls were found to take the stress: the brake was put in.
- The ledger's "The unknown sits in one place: how other swirls end the stress of swirls long along the stream": the shapes and births are equally unknown.

NOT CHECKED: published papers and measured spectra; any wall, viscosity or uneven shear; the real swirl-on-swirl part; whether any of these birth shapes or brakes occurs; which S/beta belongs to a real layer; bounds from equations for more than second moments; births whose shape varies with size.

Ledger: change Ada-0102-9: judged "with limits"; proof = this report; cause "this form only" stays. happened: "Round births, one brake: .59 to .69 taken back. Swirls below .3 k0 give back .01 to .21 at S/beta .66 to 2.2, .55 at 10 (two codes). Births poor in k_x give .53 at 2.2, a brake in proportion to k_x gives .39 or .63 by how r is defined; births weighted by k_x^2 give .94 to 1.00 for the whole crowd. Pure shearing passes .9 beyond S t of about 13." taught: "In a steady even shear the swirl-on-swirl part is fixed once shapes and shear are known; the shapes are unknown as well as the brake. Nothing shown for a wall." open: add "which births and brakes the fluid has". sources: add T1086 (equation (1) and 3/5 were there on 13 December).
