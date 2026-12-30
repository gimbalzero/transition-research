# Judge's report: audit of the carrying exam for version 2.2
Stored word for word. Judge: Ingvild (fresh, neutral brief). Item: `push/v3-motion/exam_22_result.md` at 1d57deeaf. The page was corrected afterwards.

JUDGE REPORT  mode=AUDIT  judge=Ingvild  item=carrying exam for version 2.2  commit=1d57deeaf
VERDICT: UPHELD WITH LIMITS
The scored verdicts are right and were frozen beforehand. The page leaves out unfavourable comparisons, and some readings go further than the values.

CHECKED AND HELD
- Recomputed with my own code from the closures' logs, the JSON and VALUES.json: both MISS, form "-", pairs "+", "Both fail, on opposite sides", told apart, pairs' miss "claimed", nearer (in the ratio) form. No 1% sentence is due (form is 1.13% over at 1.2). File and value hashes match.
- score.py and beside.py reproduce both logs byte for byte; score.py's test output matches.
- Lines and score.py are unchanged since the second-coder conditions; round.cpp and exam_start.py since b6af0e005; flow_D since its gate; bed_D and make_D changed only for that gate's conditions.
- Closures committed 00:54:43; first draw hashes 01:16. The 00:56 production start is self-reported. The broken-off run is V=3 only; the other 28 hashes are unchanged.
- Draws: my own code, two other seeds, coarser cut (10.7) and step (.03), box 12 pi: rho - 1 = 1.38, 1.61% (t=.8) and 3.41, 4.19% (1.2), against 1.74, 4.15. Consistent. Their scatter fits e of about .2%.

FINDINGS (most serious first)
1. limits. "It keeps its change under carrying within 1.7%" misleads. The form's change is 2.4% against 4.2%: 43% short. The 1.7% is the ratio rho.
2. limits. No-closure comparison left out. The page's own "hand-made drain" guess (1.02, 1.06) is off the draws by .26% and 1.78%; the form by .61% and 1.71%. At .8 the guess lies inside the form's limit (.30) and the form does not. scored.log's "outside" means not inside at both times.
3. limits. Unfavourable levels are missing. At V=3, t=1.2: form -18.7%, pairs +1.5% (beside.log); the page gives only the change. The lines demand raw misses beside every verdict; t=.8 is omitted (form -4.9 without, -5.5 with carriers; pairs +.8, +6.8).
4. limits. "My reading" is marked unjudged and "Not shown", but:
- 57% and 63% hold at t=1.2 only (64% and 70% at .8).
- The form's known fault without carriers has an unknown part in rho, which could by itself be the shortfall.
- "carrying is right" is not tested: the form has no carrying term to fail in a uniform ride.
- It leans on the hand-made drain; the promised drain from the draws is not reported.
- Under "Beside, no verdict", "which the form gives too little of" states a cause as fact; only a smaller total change is seen.
5. minor. The second-coder condition S4 asks, beside every result, that rho_ride and the raw misses have no measured resolution error. The result page says only "n is no bound"; scored.log has the full sentence.
6. minor. Two "beside" rows promised in section 6 are absent from page and logs: the drain from the draws' energy below 1.5, and the memory of k>=1.5 at t=1.2.
7. minor. "the form's answer isn't nearer to the truth than pairs'": at 1.2 it is 11.8 low against 12.0 high; at .8, 5.5 against 6.8. "About as far" is what the numbers carry.
8. minor. "pairs ... +.9% off" at V=3, t=1.2 is inside what pairs' limit would be there (about 2.5%); at .8 (3.5%) it is outside (about 1.4%). V=3 carries no verdict.
9. minor. The "had not opened" note was committed 30 s after the values were pushed; this cannot be checked. It is harmless, since L follows mechanically from e and n. verify_logs cannot run beside.py alone (it needs the values from another branch).

MAY CLAIM
"Scored once, both closures miss against six draws, on opposite sides: in band energy at V=1, in this box, at t=.8 and 1.2, the form's ratio is .6 and 1.7% low and pairs' 5.9 and 11.3% high. The form's ratio is nearer. Its change under carrying is about 57 to 64% of the draws'; its energy itself is about as far off as pairs'. Carrying, the drain of the carriers, the form's fault without carriers and the box are not told apart, and errors may cancel." For pairs, "of the size that carrying alone would cause", only with the four numbers and "no evidence of the cause".

MAY NOT CLAIM
That the form passes, keeps carrying right, or beats a no-closure guess; any cause; anything at V=3 as a verdict; anything on stronger carrying, shear, walls or other boxes.

NOT CHECKED
The draws' run files (not committed), so I could not tie VALUES.json to the run hashes. The closures' programs were not re-run, only their logs compared with the JSON. Flow C's published energies (closed directory). No closed file was opened. Repository unchanged; my scratch directory is removed.
