JUDGE REPORT  mode=DERIVATION  item=`push/followed-swirls/page.md`  commit=31029850  (Ermlind)

# VERDICT: SOUND WITH LIMITS for sections 1, 3 (algebra) and 5. UNSOUND for three statements: the "trio's first slope" entry for form A, "the tree is forced", and the headline without its scope
Neither form may be frozen. B deletes an exact term by a rule nothing forces, which rule 11 doesn't allow in a final equation.

## Rulings
**(a) T1, T2: SOUND WITH LIMITS.**
- T1, by hand: harmless for all V, with p and q not parallel, gives M_k phi = M_p phi = M_q phi. M's on different legs commute, so [M_k^d, M_k^e] phi = 0. M keeps the support of phi, so the grouping follows.
- T2: the identity is exact, [D'^d, D^e] = [M_k^d, M_k^e] (my program: 1e-14). I get the bound with 2/kappa, and kappa/16. No n enters.
- **[limits] Assumed, beyond the listed scope:** one scalar coupling per trio, the same for every component of V; hermitian M from equal energy weights; independent large swirls of equal strength; X dropped *as weighted by phi*.
- **[limits] T1 fails without the first.** Couplings that differ by component of V can leave phi alone and not commute (three spin-1 copies: total turning 0, commutator 1.4, equal loss). That is algebra, not a flow, and no way out for pairs (there X/U = .5).
- **[decides for finding 1]** "The price is that something random must be followed" is wider than the proof. Couplings that vary in time and processes that aren't copies aren't covered. Our record has a process white in time behind Kaneda's theory.

**(b) T3: SOUND WITH LIMITS.** By hand: the bare slope is 1, carrying and stretching each supply .3 of pressure's .6. So .4 with all roles, .7 without carrying.
- "Any two, not three" is earned for this class of copies: the exact slope needs kappa = 1, the other two need kappa = 0.
- **[limits]** .7 isn't the price of the no-go. It is the value *if the other two carriers stay at full strength*, which is B's choice.

**(c) T4: SOUND by hand** for scalar frozen couplings with both laws kept trio by trio. **T5: SOUND** for a Gaussian restart at a fixed T going to zero. A restart time set by the motion itself isn't treated, so "no way out" is too wide.

**(d) Form A: UNSOUND in two claims.**
- **[decides] "Trio's first slope: exact with a shared member" is false for n > 1.** The push of the small swirls on V is an average over n copies, so its first slope is 1/n of the exact one. One trio, by hand and by draws (a passenger's own slope is wrong too):

| n | 1 | 2 | 4 | 8 | exact |
|---|---|---|---|---|---|
| push into V | 1.080 | .543 | .272 | .135 | 1.082 |

 The drain of V is right. For n -> infinity small swirls no longer push V at random at all.
- **[decides] "Forced" holds only under an unstated demand:** each group gets back exactly its own force and nothing from other groups. With strength and the *mean* payment right, three groups on two large copies also work (C at 120 degrees; (2/3) C^T C = 1). The strict demand, applied to siblings inside a group, already fails for n > 1, by the 1/n above.

**(e) Form B: SOUND WITH LIMITS as algebra; the rule is a free choice.**
- Energy per carrier between no-slip walls: right (div-free carrier, no flow through the wall).
- Pair equations: I find the same factors 4 and 2. **[limits]** As printed, F is ambiguous. If the two u in N_s(u,u) are different copies the push is right (1.00); if they are one swirl it is twice too large (2.00).
- Possible averages: earned for finite n; for n -> infinity only as far as Kraichnan's argument goes, as the page says. No slip, linear motion: right.
- **[decides] The rule is free under rule 11.** "Strangers do the rest" is a physical claim, but T3 shows it wrong at first slope. The rule removes an exact term because that term does harm in copies: a shortcut, not a consequence. The page owns the free function r, not that this bars B as a final equation.
- **[limits] Two rules under one name.** In round flow, size is the 3-D wave; between walls, the wave in the plane. So a test in round flow doesn't test the wall form.

**(f) Section 5: SOUND WITH LIMITS.** C R^-1 C^H <= R holds for averages over real draws (R(s) invertible, or on its range). Energy: driving <= 2 sqrt E, loss >= nu (pi²/2) E, so 16/(pi^4 nu²) is right, for total energy per unit wall area.
- Bounded: C, not the answer G; for B's pair equations only by Kraichnan's argument. An end isn't shown, as the page says.
- **[limits]** "Nothing is cut" is true of ages only: B cuts carrying.

**(g) Cost: NOT SHOWN.**
- About 70 matches the archive, whose own numbers grow as Re^4.1.
- **[limits]** The 3e10 has no count behind it. At the project's 1e9 operations a second the page's own factors give 15 to 30 core hours *without* the answers.
- **[decides for cost]** The line is 30 only for no growth; at Re³ the table in `marks.md` allows none. With "Re^6 or worse" B misses the pass line.

**(h) Page and programs: agree, with gaps.** All four programs give their logs again, line by line. My own code repeats the B table (-.02, .28, .43).
- [minor] `walls.py` runs one shared swirl, not the tree, and not the pair equations. Its uniform-speed check looks only at the linear term, so it can't fail. Its couplings have sum phi² = 1 on average over copies, not in each as printed (.63 to 1.26). T4 and the cost have no program.

**(i) Tests: could fail, but not ready.** To fix beforehand:
- B: what counts as settled, faded and "depends on the largest size" (numbers); range, grid, last age; which size rule. A pass says nothing for walls.
- The net test: age, quantity, line. 7/4 is known now, so a miss at the start is no discovery.
- A: at first slope the exchange *must* move with n (1/n), so the kill needs a limit and a tolerance. It must also be compared with the exact net.

## Free choices
*Owned up to:* S, size step, n; r and its form; plane size; frozen couplings; ties (as unchecked).
*Not, or not as choices:* scalar couplings; full strength for the other two carriers; the sharp jump; two meanings of size; averaging the return push over n; the strict payment demand; linear mixtures as rides; equal copy weights; Gaussian start; -5/3 spectrum and direction average in the table.

## May be said
- "Copies with one frozen scalar coupling per trio can't close on pairs, be carried harmlessly by large swirls, and have the exact first slope, all three; more copies don't help. Two hands agree."
- "Leaving out the largest swirl's carrying keeps energy, also between no-slip walls, and stops forgetting from growing with the largest size, at first slope and for a -5/3 spectrum. A very large swirl's drain then starts at .7 instead of .4 u'² p²."
- "In both, for finitely many copies, two-time averages are bounded. That memory ends isn't shown."

## May not be said
- That any theory on pairs must follow something random, or must start 7/4 too fast.
- That the family tree is forced, or that A has the exact first slope.
- That B rests on physics alone, has no cut or no choice, "keeps 100%" of the swirls, or is affordable.
- That B's pair equations are proved or solved.

## Not checked
Kraichnan 1964 and the other sources; novelty; settled states; the many-copy limits against draws; the full tree; T4 by program. `verify_logs.py` can't take .txt programs, so I ran copies. No closed file opened, nothing refused, repository unchanged. My program: `chk.py`, `chk.log`.
