JUDGE REPORT (Godgifu)  mode=DERIVATION  item=push like-sizes, larger swirls felt only as a gradient  commit=2ac5a0625b2f2c714c2e77b765fe3aee998101cd
VERDICT: SOUND WITH LIMITS. The count of section 1 is right. The word "DROPPED" is good for swirls much smaller than y; for swirls of size y, where the stress is made, the honest word is "between / undecided".
Reason: the tally leaves out the mean shear, which the page itself calls "the one true gradient" and of the same order at size y. Counted in, the share there is about .7, not .11 to .23.

FINDINGS (page = reports/turbmom_ops/push/like-sizes/page.md; my programs: chk.py, chk2.py in the report's folder)
1. [decides] The mean shear is left out of the score (page sections 2, 3). The lines count swirls only, and by their letter DROPPED follows. But the claim is "the larger ones as a uniform gradient, nothing else", and T0993, which the page cites, says "whether mean flow or larger swirl". My estimate of (mean^2 + swirls 3 times larger)/(mean^2 + all swirls up to k), with S = u_tau/(kappa y), loss = u_tau^3/(kappa y), kappa .41, 5/3 constant 1.5 (measured numbers, used only to test):
   ky          .5    1     2     3     5     10
   share      .91   .72   .48   .39   .32   .27   (p^-1 below 1/y, p^-5/3 above)
   With 5/3 throughout: .69 at ky = 1, .51 at 2. Other constants (kappa .38; 1.7) move this by about .03. By the page's own edges that is "between" at ky about 1, "dropped" from about 2 up.
   Good to the order of magnitude only: neither law holds at ky about 1. Near 1 and below, most of the share is the mean shear.
2. [decides] Neither row covers the swirls the conclusion is about. The table says 5/3 is for swirls "much smaller than y" and 1 for "larger than y"; section 3 and the ledger then speak of "where the stress is made", size y.
   For the swirls-only share the gap can be closed: if E falls by less than 3^2.37 = 13.5 over every factor 3 in size up to k, then s(3) < 1/2 (put p = q/3 in G(k/3)). The page says only "any law flatter than p^-2.37".
3. [limits] The n = 1 row is weak. p^-1 is a law in the wavenumber ALONG the wall. p^2 E(p) then gives the gradient along the stream, not those across and normal to the wall, which for long wall motions aren't of order p. So .11 isn't the share of the whole gradient; the true one is unknown. The shell formula needs equal directions, which fails at and below ky about 1.
4. [limits] The cut at k. Leaving out smaller swirls fits the claim, which is about larger ones, and it helps the claim: cut at 3k, s(3) = .05 and .01. The other tilt is not named: "everything of its size" includes the swirl's own gradient, which it doesn't "feel" from others. Without its own octave (k/2 to k) s(3) = .58 (5/3) and .44 (1). So the 5/3 row crosses the page's lower edge through a choice the page neither lists nor forces. The edges .5 and .9 are also unforced and missing from "Choices"; r = 3 and the measure are owned.
5. [limits] The measure. Mean-square gradient is a fair first count of strength. It is not a count of effect, and nothing forces it. Others, swirls only, r = 3:
   - rms instead of square (the natural one for an effect linear in the gradient): .48 (5/3), .33 (1).
   - square x life: .48 and, not on the page, .33 for n = 1 with life 1/(p u).
   - the page's life weight isn't forced either: larger swirls outlive swirl k, so during k's OWN life their gradients stand still and the share goes back to about .23.
   - energy handed down, by leg ratio of trios (standard EDQNM closure, 5/3 law, my run, two nets agree; a closure's answer, not a fact): smallest leg under 1/3 of the middle one .46; under 1/2 .64.
   - stress budget: the production of shear stress, -<vv>S, comes wholly from the mean gradient (exact in parallel flow); its removal by pressure and its spreading by swirls are not split by size here. Production speaks for the gradient picture, removal is open.
   So with own size kept and the mean left out, each of these gives less than half at r = 3, several only just; none gives .9. By exchange and at r = 2 the larger ones have the bigger part.
6. [minor] Last paragraph: .48 is called "between the lines' edges". It is below .5, so by the lines it is still DROPPED. s(2) = .63 isn't what the line asked. Ledger line Ada-0102-8 gives the line as "at least half" and leaves out the .9 edge.
7. [minor] Section 2 scaling (ky)^(-2/3): right at fixed y. "Same order" at size y follows from y and u_tau alone; its number doesn't (my estimate S/rms about 1.2). "Neither can be left out" shows both are strong, not what either does.
8. [minor] Very small swirls in the viscous range (k eta above about 1.2; above .9 from about 3, Pao's spectrum) do feel mostly larger ones. So "any swirl" would be false.

CHECKED AND RIGHT: G(k), s = r^-(3-n), all eight shares, 1.7 and 1.4, exponents 2.37 and 2.90. Small p: converges for n < 3; removing all motion below k/10 lowers s(3) from .23 to .19, so the small-p end doesn't make the verdict. Lines and answer written together is declared; so is that the exponents enter no equation.

KNOWN ALREADY: that strain and exchange in the 5/3 range are mostly local in size is textbook (Kolmogorov, Kraichnan, Tennekes & Lumley; from memory, not read here). My .64 at ratio 1/2 agrees with a figure of about 65% I remember from Kraichnan 1971; not confirmed. The repository's own judge already had "right for unlike sizes only" (judge/push_claims_first_gate.md:63). New here: the count, not the conclusion.

VERDICT PER CLAIM
(1) Count: UPHELD; n = 1 row with limits (3), own-size tilt unnamed (4).
(2) Shear scaling: UPHELD. Use beside a wall: only for ky well above 1.
(3) Measure: fair as a count of strength, not decisive; not forced.
(4) "DROPPED as the base of an equation": follows for ky well above 1 and for swirls alone by the page's own measure. NOT SHOWN for near-wall flow as a whole: "between", with the effect undecided. The picture isn't confirmed either: about .7 at ky = 1 is short of .9.
(5) Too strong: "The picture leaves out most of what a swirl feels" (false at ky about 1 once the mean is counted); "What is missing is swirls of like size acting on each other, in shear" (an inference); ledger "can't be left out where the stress is made" (strength shown, need not shown); ledger outcome "failed" without "much smaller than y".

MAY BE SAID: In a 5/3 range, swirls at least 3 times larger give .23 of the mean-square gradient up to a swirl's own size, .48 of it in rms or weighted by life. / For swirls much smaller than y, larger ones as a uniform gradient are not most of the gradient. / At size y mean shear and like-sized swirls are of one order, and this count doesn't settle whether the picture can carry an equation there.
MAY NOT BE SAID: The picture is dead, or refuted, near a wall. / Larger motion gives .11 to .23 of what a stress-making swirl feels. / Like-sized swirls have been shown to matter for the stress. / .11 holds for the full gradient of long wall motions. / Any of this is new.

NOT CHECKED: published work (none opened); spectra from a wall flow; the split of pressure's work by size; the viscous layer next to the wall; the branch sources behind T0942, T0993, T1014 (ledger lines read, and the gate's verdict row on main for T0993). The page has no check script; I recomputed it.

Ledger: change Ada-0102-8: outcome "held in part"; judged "with limits"; cause "this form only"; why "shown for swirls much smaller than y, by swirls alone: .23 of the mean-square gradient (.48 in rms or by life). Not shown at size y: with the mean shear counted the share is about .7 (order of magnitude), between the lines .5 and .9"; taught "Like-sized swirls are as strong as the mean shear at size y; strong isn't yet needed"; open "Which measure is forced; the swirl's own gradient; the whole gradient of long wall motions; the removal of stress by pressure, split by size".
