JUDGE REPORT  mode=AUDIT  item=`push/where-miss/`  commit=78e74ac6  (Hadeline, 28 December 2026)

# VERDICT: UPHELD WITH LIMITS. The weak-exchange result is right, and exact. NOT UPHELD as worded: "cancelling errors" as the cause of the small miss, and "the flow's lifetime ratio is not the missing number"
[H] by hand, [K] own program, [R] replayed. Made-up nets of six only.

## (a) Lines first, and followed: YES, WITH SLIPS
Lines at 62958a30 (04:55), results at 35558af5 (05:29), lines unchanged since. All counts in the report follow from the logs.
- [limits] c = .5 and 2 aren't in the lines. The report doesn't say that at c = .5 one r **does** explain net 0 (1.25), with "no decision" on nets 12 and 13. "None of 18" is c = 1 and 3 only.
- [limits] Moments "agree within 1.2%": on nets 11 and 16 they aren't converged (N = 12 and 14 differ by 1.6 and 1.8%), so those two aren't checked.
- [minor] Putting measured lifetimes into B has no line.

## (b) Weak exchange: UPHELD, EXACT [H, K]
Split f by the foursomes m in the push on trio t. Stirring touches only pair averages, so a four-swirl average beyond Gaussian dies at n4(m), the sum of its own four losses. At given R:

    exact:  N_t T_t = c S_t - c² sum_t',m Phi^m_tt' /(R3_t' n4(m)) T_t'
    B:      the same, with N_t' (the losses of the *source* trio t') for n4(m)

- [decides] Against the exact series this holds to 5e-11 on all nine nets, 36 trios. **No other term enters at this order.** R's shift is real and often as large, but sits wholly in S(R), so B has it right at given R. B's own energies are wrong only at c^4.
- Equal losses: exactly 4/3, every trio, as c goes to 0.
- [limits] Unequal losses: "each trio wants its own r" is arithmetic, not a lifetime. The true n4/N_t' lie between .75 and 2.45; the wanted .57 and 3.2 fall outside their own nets' ranges (.93 to 2.15; .82 to 2.13). Each *foursome and source trio* has its own ratio; a trio has none.
- **Was more claimed for B?** The page and the ruling ("second order with L: right for unfed F and for B") mean order in *time* after a start as strangers. That stands, as the report says; no ruling is overturned. The words that must change are section 5's "second order with L are exact": true only "in time after a start", not of the settled forms. The hidden ratio 1 is now a shown error, not only a gap.

## (c) "Partly cancelling errors": NUMBERS UPHELD, READING NOT
- "At given R" is fair: B is a rule for T from R. 4.9 to 22.3% at c = 3, se .24 to .51: resolved. It isn't the error in B's own answer, whose trio error is 2.2 to 8.5%.
- **[decides] Another reading is better.** The pair balance damps errors in T whatever their cause. I multiplied B's T by 1 ± .1 and solved again [K]. At c = 3 a fraction .19 to .48 reaches the energy handed over. Generic fraction against what B's miss shows (own R over given R):

| net | 0 | 1 | 2 | 11 | 12 | 13 | 14 | 16 |
|---|---|---|---|---|---|---|---|---|
| uniform error in T | .19-.22 | .32-.36 | .24-.27 | .26-.30 | .42-.47 | .26-.29 | .28-.32 | .43-.48 |
| B's miss | .20 | .29 | .26 | .25 | .43 | .23 | .30 | .16 |

  Only net 16 needs more than damping. (Net 15 has almost no net miss either way.) So no lucky second error in B is shown; the measure is blunt.
- Cancelling trio against trio, by the report's own line: 5 of 18 at given R, 8 of 18 at own R.
- [limits] "A crossing, not accuracy" goes too far: at every c tried the miss stays under 5.6%, and three of nine nets show no change of sign.

## (d) Ratios: NARROW FINDING UPHELD, CONCLUSION NOT
- Follows: one number per net doesn't bring all four trios within the draws' error at c = 1 and 3.
- [limits] That line is very strict. In five of nine nets at c = 1 one r (1.19 to 1.25) cuts the trio error by half or more (net 0: 8.1 to 1.0%). At c = 3 it mostly helps little.
- **[decides] "The flow's measured lifetimes don't repair B" wasn't tested as said.** `measured.py` puts in the *mean over four trios*, which the report doesn't state. With each trio's own ratio [K], c = 1 gets better in 6 of 9, not 4; c = 3 still gets worse in 8 of 9.
- **[decides] The measured ratio isn't the quantity B needs.** At c = .1, where the reason is known to be lifetimes alone, it leaves 25 to 57% of the miss on nets 11, 13, 14, 16, trio by trio. A probe that fails where lifetimes are the whole answer can't acquit them elsewhere. The lines say only the *area* counts in a steady state; the age to 1/e was used.
- Ratios by foursome weren't tried at strong exchange; nothing follows about them.

## (e) Net 12: UPHELD
Moments .09859 (N = 10 to 16 steady). My own integrator, another scheme, two runs: .0984 and .0982, each ± .0007. The earlier judge's scheme with 24 new seeds: .0976 ± .0008, one run scattering by 4%. So their .0942 is 4 to 4.5% low, and "± .7%" should have been about ± 2.3%.
Touched, all at c = 1:
- Net 12: B +2 becomes -2.5 to -3; F 0 becomes about -4; pairs with their own memory +16 becomes about +11.
- `judge/push_trio_memory_derivation.md`: that column; "draws to about 1%"; "about 6 to 16%" in "May be said".
- `theory_book/README.md`, "leading line": "6 to 16%". On the twelve cases the top is then about 15. (Net 12 at c = 3, +16, isn't touched.)
- The same in the lab book and the header of `trio-memory/page.md`.
- "Within about 7%" and B before pairs stand.

## (f) Controls, convergence, logs: SOUND WITH LIMITS
- Net 12's draws and net 16's lifetimes replay digit for digit [R].
- [limits] The draws carry a step error of first order: on five nets the leading trio averages lie .2 to .8% under the moments, about the *whole* step difference; the report counts half. No conclusion turns on it.
- [minor] Lowest lifetime ratio is 1.255, not 1.27. Programs need files not committed (draws, split life logs).
- [minor] `theory_book/README.md`, entry on form B's miss: "twelve tiny nets" were nine nets, eighteen cases.

## May be said
- "In a stirred, damped steady state at weak exchange, form B's first correction beyond pairs is wrong. Exactly, each foursome that disturbs a trio dies at the sum of its own four losses; B uses the losses of the trio it came from. For equal losses the ratio is 4/3. Nothing else is wrong at that order (nine made-up nets, by hand and by program)."
- "B is exact to second order in time after a start as strangers, not to second order in the exchange of a settled state."
- "With the true energies put in, B's trio averages are off by 5 to 22% at the strongest exchange tried. The energy handed over shows only .15 to 5.6%, largely because the pair balance damps errors in the exchange, whatever their cause."
- "No single ratio brings all four trios within the draws' error at c = 1 or 3."

## May not be said
- That B's small miss is luck, or mainly errors that cancel.
- That the flow's lifetimes don't repair B, or aren't what is missing.
- That each trio has its own lifetime ratio of .58 to 3.15.
- Anything on waves, shear, walls, stress or many trios.

## Not checked
c = 3 by a second route; lifetimes on other nets; pairs and F (net-12 figures rescaled, not rerun); damping for other closures or, at c = 3, for errors that differ by trio. `verify_logs.py` can't take .txt programs. Nothing refused, no closed file opened, repository unchanged. Programs a1 to a6 lie beside this report.
