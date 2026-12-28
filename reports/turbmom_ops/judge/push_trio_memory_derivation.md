JUDGE REPORT  mode=DERIVATION  item=`push/trio-memory/`  commit=14004032  (Ermenhild, 28 December 2026)

# VERDICT: (1) to (4) SOUND WITH LIMITS. Forms F, B, J are HINTS, not ready to freeze. UNSOUND as worded: the proof for fed flow, F "where L3 only damps", J's second order, the pair comparison
[H] by hand, [K] own program, [R] replayed.

## Rulings
**(a) (1) to (3): SOUND WITH LIMITS.** Re-derived [H]; nothing is dropped: no initial force, non-Gaussian trios sit in K. With mixing linear motion they give T's third derivative to 3e-6 [K]. `fresh.py` has no L; the page doesn't say so.
- [limits] K isn't the flow's own two-time average: X moves by *projected* motion, averaged over the *Gaussian* with R(s). Line 1 needs that said.
- **[decides] The exact K needn't be of positive type.** With K(s,s) = R3(s) and first slope L3 R3, positive type demands dR3/dt >= L3 R3 + R3 L3^H: exchange may never lower a trio's R3 [H]. In the page's three nets it does, for 1, 2 and 2 of 4 trios [K].

**(b) (4): SOUND WITH LIMITS.** Every step and sign holds, with viscosity, feeding shear and stirring [H]. Assumed: a solution exists; finite net; K, extended by K(s,t) = K(t,s)^H, positive over all pairs of times along the solution's own R(t).
- "The exact flow obeys the same inequality": right, from a Gaussian start. It doesn't make K positive.
- **[decides] In changing flow, positive type and exact first slope exclude each other** wherever exchange lowers a trio's R3. The kernels in `possible.py` don't have the exact first slope.

**(c) Riding: SOUND WITH LIMITS.** Uniform: exact, inside K too. "Only trios together": right [R].
- [limits] The table is an early rate for one smooth weight. That F or B keep the cancelling isn't shown.
- [limits] "No product of single memories" holds for products of C at fixed places, not for memories that move with the fluid.

**(d) Forms.** (5) and (6) follow from the assumption *plus* the unforced root and order.
- **[decides] F isn't positive "where L3 only damps".** It needs L3 R3 + R3 L3^H <= 0. Unequal viscous rates break that once motions are correlated, as between walls: rates 1 and 10, correlation .9, gives b^H T < 0 in (5) [K]. With one number per swirl it holds.
- **[decides] Fed flow.** With W R^-1 added, the legs in a steady unstirred state only turn: viscosity and feeding leave the trio's first slope [H]. First slope and second order with L are lost, against "for all ... exact" (section 5).
- **[decides] J isn't exact at second order with L.** Losses that differ among trios inside one J go to the closure. Two trios, losses 1 and 3: exact .667; J by (5) .414, by (6) 1.0 [H].
- **[limits] F's start is wrong at the third derivative without feeding too.** `fresh.log` ("whole"): off by 23 and 34%, one trio with the wrong sign. The page prints only the pairs' miss.
- **[limits] B can lose its memory:** none for one trio with f < -d²/4 [H]. For 300 random sets of very unequal energies (not settled), (6) gave no answer in 113 [K].
- Energy per trio: exact. Second order with L: right for unfed F and for B. The forms are written for steady flow only.
- **[decides] Rule 11: a pure number stands in them.** "As long as the trio" sets to 1 the rate of four swirls over three, the number `card.md` names as missing. A disturbance living 1/r as long makes a trio without outside loss remember sqrt(r) times as long [H]. "3 to 6%" is its size in damped nets; without loss, "two strangers" moves the area by 14% [K].

**(e) Damped swirl: SOUND.** A third in F for every d, exact in B [H, R]. Nets replay; five of nine have no F answer. Fed F gives a half [H].

**(f) Settled nets: numbers SOUND [R], comparison UNSOUND.**
- **[decides] "Pairs, whole memories" sets C = G R,** wrong for unequally stirred swirls. With C solved for itself [K, step checked], against the page's draws: +9, +12, +9% (page: +19 to +22), about +6 to +15% at strong exchange. About half the gap was that shortcut.
- *What survives:* six new nets, unequal losses, c = 1, draws to about 1%, miss in % [K]:

| F | -9 | 0 | -7 | -4 | -10 | -9 |
|---|---|---|---|---|---|---|
| B | 0 | +2 | -3 | -3 | -3 | -4 |
| pairs, own C | +6 | +16 | +7 | +8 | +9 | +14 |

- [limits] "Within 7%" is one sum of energies per net, for one stirring and one loss. F leaves it on new nets. It says nothing on stress.
- [limits] A row is missing: in `settle.log` "two strangers" is nearer than F at weak exchange (+2, +2, +4). The nets can't choose the assumption.
- *Choice by result:* no sign of it in the closure. Two choices served the proof, not physics: X(b.X) dropped (owned), W R^-1 added (called only "gap").

**(g) "Pair averages alone, harmless uniform carrying, exact first slope, together": earned as algebra, for the *trio's* first slope,** in B and unfed F. It doesn't contradict Ermlind, whose no-go covers frozen scalar copies. Their first slope is a swirl's own forgetting (.4 against .7); these forms don't contain it, so it isn't recovered. *Possible R as well:* only unfed F, damped as in (d).

**(h) End: SOUND WITH LIMITS.** One damped trio in F: right [H]. **[decides]** With feeding, the algebra can hide a growing memory; "must be refused" has no written test, and which solution counts is open.

**(i) Cost: NOT SHOWN.** 6e10, draws, weights and hours have no committed count. "Guess" is the right word.

**(j) Page and programs agree** on (3), (5), (6). Seven logs replay. Not on the page: no L in `fresh.py`; C = G R in the pairs. No program for J, fed F or changing flow.

**(k) Cheapest test: can fail, not ready.** Fix beforehand: nets, waves, shear, starts; steady solve or march (B isn't written for one); what "R negative" and "no answer" count as; quantity, line, draws' error; pairs with their own C; the test for a growing memory. So few swirls have few neighbouring trios: it says little on slow riding.

## Choices the page doesn't own as choices
The ratio 1; the same K for disturbance and trio, entry by entry; leftover linear motion put into J's disturbance; no refusal test.

## May be said
- "From a Gaussian start on a finite net the exchange is exactly T = int K b, K the projected memory of whole trios. A uniform ride drops out. Two hands agree up to T's third derivative, linear motion included."
- "If a closure's trio memory is of positive type over all pairs of times, R can't reach zero in finite time, with viscosity and shear. The exact memory needn't be of positive type."
- "Form B feeds a slaved swirl exactly and, on twelve made-up settled cases, hands over energy within about 7%; pairs with their own two-time average miss by about 6 to 16%. That R stays possible in B isn't proved, and B can be without a steady memory."
- "Form F gives a slaved swirl a third of its energy."

## May not be said
- That the proof covers the exact memory, viscosity between walls in F, or, with the exact first slope, a fed flow.
- That the forms contain no number, or keep the flow's full memory: they replace it.
- That J is exact at second order, or affordable.
- That whole-memory pairs miss by 15 to 22%, or F stays within 7%.
- That "two of three" is overturned.

## Not checked
Real waves, walls or feeding in any solved form; F or B under a slow ride; papers and novelty; `settle.py` (not replayed, its log used as printed). (4) for energies alone, without memory, is already the lemma in `card.md`. Theory book, `card.md` and the inner-limit ruling read in part. `verify_logs.py` can't take .txt programs, so I ran copies. No closed file opened, nothing refused, repository unchanged.
Programs here: `a.py`, `nets.py`, `diac.py`, `long.py`, `sign.py`.
