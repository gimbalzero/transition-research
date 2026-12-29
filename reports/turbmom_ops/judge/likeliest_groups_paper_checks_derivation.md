JUDGE REPORT  mode=DERIVATION  item="likeliest state given small groups, paper checks"  commit=954b953  (Wynflaed)

VERDICT: UNSOUND as a page. Core algebra holds with limits; section 5's identification is false; section 3 leaves out terms that matter for a fluid; the stop (lines 3-4, section 6) is shown only at s = 3, for trios without rings.
One sentence: the rate -q/R on a trio's legs is right, but the page draws "no settled state", "any s" and "already on file" further than it supports.

RULINGS
1 Ruler: SOUND WITH LIMITS.  2 Exact law: SOUND WITH LIMITS as an identity, UNSOUND as a reason to drop the form.
3 Leg rate and matrix: SOUND; "no settled state" from it at 954b953: UNSOUND for a fluid; s = 4 remarks: not shown.
4 Second system: numbers SOUND (screen); form solved and "why" need limits.  5 "s = 3 is the form on file": UNSOUND.
6 Ride, energy, orders: SOUND WITH LIMITS.  7 Stop line: applies at s = 3; scope and "claim that broke": UNSOUND.
8 Choices: INCOMPLETE.  9 (v3 H1): SOUND WITH LIMITS; ways out not all stated rightly.
10 (across.md reading): SOUND WITH LIMITS as to disorder; "nothing can drain" and the memory gloss: UNSOUND.
Correction a9296ea: RIGHT, with limits.

FINDINGS, items 1-8 (most serious first). "page" = push/likeliest-groups/page.md. [H] by hand, [K] run.

1. [decides 5] "At s = 3 the form IS one already out" (page line 9; also in v8 page "For Ada") is false. The record's must-pass case (edge-of-the-possible/page.md) is du = -nu + x_1+...+x_N, each push ONE damped random wave. The brief's s = 3 form follows the joint law of (u, x_i, x_j). The system is linear, so the conditions for u², u x_i, x_i x_j close exactly: <x_i x_j> = 0 and n<u²> = sum<u x_i> = Nv/(n+m), the truth. Any solution of the form (s >= 2) is right in second moments there; the record form is N times too big [H]. They are different equations. What is true: they give the same trio drain where each push is a PRODUCT of two waves, so that freshness is a four-wave average (section 4's system, exactly if only coupled trios are groups; and in section 3's leg rate at leading order).

2. [decides 3 at 954b953] Section 3 keeps foursomes only through the shared wave k. Chains through another wave x, T_ilx T_xjm/R_x, have N terms where trios share two waves (a fluid) and can be as large as T_ijk. So "no settled state ... as at equal energies" does not follow there. I did not catch this myself; I accepted the omission until I read the correction.
   a9296ea: the correction is right [H]. With reality of the field, i+j+l+m = 0 makes x = -(i+l) serve both trios, so the sum is free; each term N^-3/2, N of them. The rings do not contain T_ijk, so the leg rate is untouched, and the written balance has the right shape. Limits: "as large" needs the N terms to add in step, not shown (random signs make them smaller); "rings might balance" is open, not likely or unlikely; the five lines, the status and section 6 ("Stopped for unstirred flow") were not reworded to match. For finitely many waves with no noise anywhere, section 2 still excludes a finite-J state, rings or not; the ring question matters for unstirred trios inside partly stirred sets, and for infinitely many waves.

3. [decides 7, limits 2] Section 2 does not by itself count against the form. Without noise the exact flow has no settled state with a density at all: the divergence is -sum nu < 0, so every invariant measure is singular [H]. "No settled state with finite J, whatever s" is equally true of the truth, and of the form at s = n. The page says the exact flow "obeys the same law", not that it fails too at q = 0. "There the thinness sits in ties of very many waves" is not shown as worded (see item 10). Against s >= 4 the page has this and a "rough, not checked" line. So "Stopped for unstirred flow" is not shown beyond s = 3.

4. [limits 4; bears on s] On section 4's system s = 4 gives the EXACT <a²> [H]. The pairs do not feel a, so the law of (u_i,v_i,u_j,v_j) is autonomous and Gaussian, <x_i x_j> = 0, then (n+2m)<a x_i> = g, for any g (assuming a solution exists). "It takes five waves" is true of the tie given a; the right answer needs only the four-wave law. The system fails s = 3 and says nothing against s >= 4. Not stated.

5. [limits 3] "Never forget" is a rate in the third-moment condition, leading order, weak trios, near-Gaussian p. With rate zero the trios need not stay weak, so the assumption undoes itself: the safe conclusion is "no settled state of that weak kind", nothing about strong ties or finite N. With agitation q = nu theta the rate nu theta/R is tiny, not zero. Re-derived [H]: C4 = TT/R through k; the W/R term; 0 = -nu R + W + q; leg rate -q/R; A = L + W R^-1, AR + RA^H = -2q; at q = 0 R^-1/2 A R^1/2 is anti-Hermitian. "Open: whether turning ends memory" sits badly with line 3's "Between walls nothing is stirred", which reads as if it did not.

6. [limits 7] "Not touched: stirred nets, where version 9 found good agreement" (page, section 6). Version 9's agreement is for a different closure (polynomial ladder with a ruler; origin/claude/v9-chances-in-motion, partners.md; not in this commit), and its audit says it depends on the ruler. Nothing here tests this form on a stirred net. Partly stirred nets are not "untouched": their all-unstirred trios have the same zero leg rate at s = 3.

7. [limits 7] "In a settled unstirred flow the many-wave ties are where the forgetting is" and "What the failure asks for: groups' histories" are not shown. What failed is one likeliest completion at s = 3. A memoryless form with a derived random push is not excluded (the v6 judge barred the same inference, "A rule needs a past"). The pair-closure expectation is labelled a hint; keep it so.

8. [limits 2] Conditions missing from section 2 and line 4: finitely many waves; exchange and mean flow volume-free on the KEPT set (between walls a mirror-symmetric set with a given steady mean; uniform shear has moving wave numbers, so no fixed set and no statement); p smooth, decaying, ln p usable as a test function; existence of p. Line 4 says "finite disorder", section 2 "finite J": different things, and at q = 0 J does not enter. The v6 judge barred the statement without conditions. The identity 0 = sum nu - sum q J is right.

9. [limits 4] The program does not solve the brief's form. The brief takes "all groups G of s waves". fed.py solves one trio (a,u,v) given the others' mean push at a, the max-entropy state only if the coupled trios are the sole groups. With all triples, (a,u_i,u_j), (a,u_i,v_j) etc. are followed too. By pair-flip symmetry no triple couples u_i v_i to u_j v_j, so the ratio should agree at leading order in g (argued [H], not run). "Exponent holds trios only" is not listed as a choice.

10. [minor 4] Reproduces: my rerun of fed.py is identical to fed.log.txt [K]. N = 16: 3.145 (log), 3.18 (seed 2), 3.03 (half step), hand 3.03; "within 4%" is the logged run, scatter reaches 5%. One seed, one step, declared screen. Ratio (n+2m)/(n/N+2m) re-derived. "Exact" <a²> holds for any g. "Without bound" needs m -> 0 and N -> infinity; at fixed m the ratio stays below (n+2m)/2m.

11. [limits 1] Ruler: right. r exp(sum phi) and exp(sum phi) are one family if ln r is a sum of s-wave functions in THIS basis, and <Lf> = 0 does not mention r. Also needed: r > 0, int p ln r finite. "Any energy weight" (brief) holds for quadratic ones, not any function of total energy. Contrast with version 8 (exponent in L f): right. "Settled state of a closure reset every instant": right, fixed points only. "The form Tyra met" is an analogy (her places are not wave groups). Unlisted: the ruler goes because of the order of steps (likeliest given the laws, then laws from the conditions).

12. [minor 6] Ride: harmless for an exactly uniform independent ride in a homogeneous state; nothing about sweeping by large finite waves. Energy, helicity: kept (s >= 2). c^(m-2), c^s, c^(2s-2): consistent counting, unchecked, as labelled. The brief's "whether the conditions fix p" is not answered.

13. [minor 7] Brief's stop line: at s = 3 it applies in substance (stirred, weak exchange: q/R = nu, only own losses; unstirred: zero, worse). Step 1 was another colleague's; I saw no committed result of it at this commit.

14. [limits 8] Unlisted choices: which groups (all or coupled); basis of waves; s; strictly positive exp p (singular states excluded by form); order of steps; which and how many waves; symmetric set and given mean; white, additive, uncorrelated stirring; which solution counts; section 4's one-way system (no back-reaction); program's bins, tails, Euler step, case list. No lines before the program: declared.

ITEM 9 (likeliest_holes.md on origin/claude/v3-motion, H1)
 [H] Right: <L ln p> = sum g - sum D J, so at D = 0 no smooth positive exp(sum phi) meets the conditions, any s. The mirror-image argument for zero mean-flow trace is right (reflecting x turns L_U into L_-U), on a kept set that is its own mirror image.
 Limits: finitely many waves (sum g diverges otherwise); finite averages, no flux, ln p usable as test function. The page itself rightly says s = n fails too, from the singular truth; so "for s below n it is the form's" means only that the form's demand of a positive density is what fails.
 (a) agitation: the loss-weighted mean of J is 1/theta, right. "A likeliest p made from smooth laws of groups isn't [that steep]" is asserted, not shown: the group laws are unknowns. "No dial" also needs the set of waves to end somewhere forced.
 (b) incomplete: with laws of s waves and no common density, <L f> involves s+1 and s+2 waves (quadratic exchange), so the conditions cannot even be written. New words for "likeliest" are not the only thing missing.
 (c) right that H1's argument no longer applies (ln p holds L f) and that the ruler returns. Whether any positive p meets those conditions is not shown; and the price is larger than stated, since the whole laws are no longer held, so the brief's guard against a rare strong part goes too.

ITEM 10 (across.md on origin/claude/upbeat-ptolemy-prz23u, read at c9eed9b)
 Right [H]: for a density and volume-free exchange and mean flow, total disorder falls at sum of losses. If the s-wave laws are steady AND have a finite-disorder completion, the likeliest completion is a fixed ceiling and the true disorder falls without end below it: the order goes into something those laws don't show.
 Limits: "many waves" is only "more than s". "Only because" fails if small-group laws are themselves singular (a few-wave relation, a low-dimensional attractor). In the settled state nothing is draining: it is singular already.
 "So nothing can drain into them" is wrong as worded: in a closure reset each instant the squeeze still happens, into the followed laws themselves, which is why they can't stay smooth and steady.
 "A closure must say how ties leave the groups" holds at most for closures that claim a positive joint density; a closure of averages claims none. "That is the missing 'what ends the memory' of versions 2, 7, 10" is not shown: a disorder balance gives no memory time.

WHAT MAY BE SAID
- "If ln r is a sum of s-wave functions, the reference drops out. Existence and uniqueness are not shown."
- "Finitely many waves, volume-free exchange and mean flow, smooth decaying settled p: sum nu = sum q J. With no noise there is no such state, for the form at any s and for the exact flow alike."
- "At s = 3, many weak partners, near-Gaussian: a leg's rate in the trio condition is -q/R. Without rings (random couplings or a tree) wholly unstirred trios then have no weak settled state away from zero drive. With rings, as in a fluid, the balance is open."
- "On a made-up one-way system s = 3 overstates <a²> by (n+2m)/(n/N+2m) (screen); s = 4 is exact there if a solution exists. There s = 3 drains like the 'present strength' form."

WHAT MAY NOT BE SAID
"The s = 3 form is the form already out." "The form is stopped" for every s, or for s >= 4, or "for a fluid" at s = 3 on section 3's balance. No finite-J state as a fault the exact flow lacks. That the second system counts against s >= 4. "Stirred nets are fine" or "version 9 supports this form". "The forgetting is in the many-wave ties"; "the failure requires histories"; "a likeliest state can drain nothing". "The program solves the brief's form" without "with coupled trios only".

NOT CHECKED
Prior art (none made). s = 4 beyond finding 4. Existence or uniqueness of p. All-triples form by program. Ring sizes and orders in c by computation. Matrix case by program. Anything between walls numerically. H2-H5 of the v3 page, its check.py, and the rest of across.md (H2 touches the same ring point; I did not rule on it). Version 9's runs. tools/verify_logs.py does not take .txt: I ran a copy with python -I. Other branches were read for items 9, 10, a9296ea and finding 6 only. No closed, sealed or scores file opened. Worktree not edited. My work directory removed; this report is the only file left.
