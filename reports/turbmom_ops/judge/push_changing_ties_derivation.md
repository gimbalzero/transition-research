JUDGE REPORT  mode=DERIVATION  item=push/both-ends/changing_ties.md  commit=3ec7b420  (Alvhild, 30 December 2026)

# VERDICT: UNSOUND as a whole page (section 3's reason, section 4's list). Section 2, its core, is SOUND WITH LIMITS.
| Section | Verdict |
|---|---|
| 2 ties with memory never mix | SOUND WITH LIMITS: all three facts hold; conditions are missing |
| 3 white ties | UNSOUND as worded: two claims fail by counterexample |
| 4 what is left | UNSOUND as a complete list; point 4 SOUND WITH LIMITS |
| 5 choices | INCOMPLETE |
| 6 table | SOUND WITH LIMITS: four entries need their judge's qualifiers. "No order" is right |

One sentence: ties with integrable memory, blind to a ride that is independent from copy to copy, can't mix copies of equal energy; but the reason given against white ties, and the list of doors, go further than what is shown.
[H] by hand, [K] own program, [R] read. The page has no program, so there was no log to replay.

## Section 2
1. **The formula is right [H].** With independent copies only a trio's own earlier self counts, with the same abc. All three parts of the bracket carry the same Q and the same e^(-N s). Ties of two different trios don't meet at this order. A mean that isn't zero sits inside Q as a constant, harmlessly.
2. **(i), (ii), (iii) hold [H].** The bound sqrt(pi/2)/(cV) is right, with c the smallest reach of the trio. Several c do no harm: each Q is a sum of cosines, so M(0) is a sum of parts >= 0. Complex ties: the real part is N/(N² + w²), same end. Not settled: not covered.
3. [limits] **"Finite Q(0)" is enough but not needed.** Any Q that can be integrated at s = 0 gives M -> 0. Q = s^-.5 falls 1.77, .65, .21, .02 at V = 0, 10, 100, 10^4; s^-.9 falls too, slowly (9.5 to 4.0) [K]. So heavy short memory is no door. What escapes is a true spike at s = 0.
4. [limits] **Endless n:** holds if (1/n) sum Q_abc(0) stays bounded. If ties get faster and stronger as n grows, the limit is white, and the bound is lost.
5. [decides wording] **Conditions not written:**
   - *Equal energies and losses in all copies, stirring independent between copies.* With unequal energies the bracket differs by abc and can have either sign, so M(0) = 0 no longer makes every Q vanish.
   - *The law of the ties may not know the ride's strength.* The page lets it know "the settled energies". If the ride is one of the swirls, V² is one of those. A mixed tie with memory whose strength is set by V then gives 1/N at every V [H].
6. [limits] **"Each copy goes by itself" also excludes a fixed turn of the copies,** since V_a belongs to copy a and a turned table mixes copies. That is stronger than the rivals' "after a turn", and comes from E1, not E6. The page should say so. No contradiction, no counterexample.
7. [limits] **"As dear as the flow"** is a fair inference, not a result: no count, and no proof that nothing closes for flickering unmixed copies. Such a copy is also not shown to meet E6.

## The ride (question 2)
8. Steady, independent, Gaussian is one case of E1's rides, so using only that makes the "no" stronger, not weaker.
9. [limits] **Independence between copies inside one draw is a reading of E1.** The true flow asks that a ride differing from *draw to draw* does nothing. If all copies of a draw share it, it drops out for any ties (Torgunn's finding 4). Independence is forced only when each copy carries its own large swirls. Section 5 owns this; the bold line's "This needs only E1 and the leading order" doesn't.
10. [limits] Between the two lies **a ride shared by groups of copies:** inside a group any mixing passes (followed-swirls T1, judged). "Shared by all" misses it.

## Section 3
11. [decides] **"It misses E6 ... no finite theta >= 0 gives that" is false for white ties in general.** The cited judgement bars rules of the form (number >= 0) x (the trio's present push). White ties lead there only if each trio has its own noise and the fours factorise. Neither is written.
    Counterexample [K]: one copy, phi_t = xi(t)/sqrt(N_t), the *same* white noise xi for all trios. Leading order right, energy kept. Trio with zero push, energies held, first correction to its transfer:

    | net | exact | one shared noise | a noise per trio |
    |---|---|---|---|
    | three trios in a row, equal losses | .341604 | .341604 | 0 |
    | the same, unequal losses | .000636 | .000636 | 0 |
    | ring of four, equal losses | -.004001 | -.004001 | 0 |
    | ring of four, unequal losses | .007189 | .003479 | 0 |

    So the neighbours' push does arrive. With all losses equal the whole correction is exact, with a push too [H, K]; with unequal losses the ring misses. This copy is unmixed and no closure, so it doesn't harm section 2; it breaks section 3's reason.
12. [decides] **"Then the energies close on themselves" is false for finitely many copies.** The rate then holds averages of four, which don't factorise: <u_k² u_p²> has the source 8 theta A_k A_p <u_k² u_p² u_q²> [H]. It needs endless mixed copies and independent noises.
13. [decides] **"A white part and a part with memory: the second mixes nothing" is false unless the two parts are unrelated.** Fact (iii) holds for the whole Q, not for a piece of it. Two mixed patterns of the same reach, (a,b,b) and (a,b',b'), with Q = 2 theta delta + q and 2 theta delta - q are both possible processes (spectra >= 0). Their memory parts cancel for *every* ride: sum .5 at V = 0, 1, 10, 100, each alone moving (.417 to .256) [K]. A pair with different reaches also cancels, for steady Gaussian rides [K]. E1 at leading order therefore allows mixed ties with memory beside a white part.
14. The remark that E6 for such a sum "isn't worked out" is honest; the sentence before it isn't earned. White ties under E1 one order further aren't treated either, and the page doesn't say so.

## Section 4
15. [decides] **Not complete.** Missing:
    - real processes that aren't tied copies: noise with a memory of its own, random parts inside a copy. Ingileif called this *the widest hole*, and Marit's and Hallveig's pages list it;
    - white ties shared between trios, or tied to a part with memory (11, 13);
    - ties whose law knows the ride's strength; rides shared by groups; unequal energies or related copies;
    - ties that act on direction, spin or leg, or on more than one trio at a time;
    - E1 or E6 nearly met, or E6 for one spectrum.
16. **Point 4:** slower ties and ties that know the losses: right. The mixed overlap (1 + g/N) e^(-g s) passes E3 and fails E1. *More copies:* right only with bounded Q (4 above).
17. [minor] Kaneda's step isn't shown to be copies: its judge says this family doesn't supply a system behind it. Form A's price is, by its judge, a push back n times too small, and its tree isn't forced.

## Section 5 (rule 11)
18. Add: equal energies, losses and weights; independent stirring; one n; the ties' law blind to the ride's strength; one trio at a time; E1 read inside one draw; E3 read trio by trio; in section 3 a noise per trio and endless copies. All are limits of a "no", none is tuning.

## Section 6
19. **Marit:** add "finitely many, equal energy" and "after a turn". Cut claim: "from such a process".
20. **Ermengild:** add "equal, unrelated, finitely many; at all energies and losses". Her page was ruled UNSOUND as first worded; "judged with limits" fits section 3 only. Also cut: that changing ties are excluded.
21. **Hallveig:** "for a trio by itself" holds *on nets of real swirls with free couplings*; it fails for waves with free phases. Cut claim: right (ruled unsound as written, neither proved nor refuted). Her first headline, "only unmixed copies pass", was cut too.
22. "Not covered: closures with no process behind them, and the four points" leaves out processes that aren't copies (15), and point 4 isn't a door.
23. **"No order" is right:** an order needs a form that meets all another meets and one more. The brief's word is "not ordered". "Three hands and not three independent ideas" is fair.

## May be said
- "Copies of equal energy, independently stirred, each carried at its own independent speed. If settled ties have a memory that can be integrated, and their law knows neither the ride nor its strength, then a harmless ride at leading order leaves no tie between different copies."
- "Changing ties with memory are no way round for such copies. White ties escape this argument. With a noise per trio and endless copies they give the old family, which misses E6."
- "Three rivals, no form, not ordered."
## May not be said
- That white ties as such miss E6 or close on energies; that beside a white part memory mixes nothing.
- That E1 alone forbids mixing, whoever shares the ride; that section 4 lists all that is left.
- That no real process, or no equation, has both ends right; that the cost is shown.

## Not checked
White mixed ties under E1 and E6 together; unsettled ties; literature; real wave nets; the rivals' proofs again (their judges' reports taken as they stand). No closed file opened, repository unchanged. Programs beside this file: clock.py, clock_push.py (finding 11), mem.py (3, 13).
