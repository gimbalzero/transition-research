## 12-26, can pair averages be ruled out near a wall? (Perdita; tested by Lysander, judged by Evadne; entered by Odette)
**Question.** Can one prove that no equation on R and U gives the mean flow for every flow, with nothing fitted? It would have saved months.

**Reasoning.**
*Steady flow leaves no twins.* N = -(L R + R L^H), so the same R and U mean the same N. A rule with the answer inside,

    N = -(L R + R L^H) - (w + |P|/E)(R - E R^) + P R^,     E = tr R,  P = 2 Re tr(L R),  R^ = R_d/tr R_d,  any w > 0

makes no energy, keeps averages possible, and has the true state as its only steady state with motion. So "any function" can't be excluded. It breaks linear response and is no use as an equation. For *starts* it can: u' and -u' share R and U, and N changes sign.
*Squares only, on a net.* Two chains of swirls lead from u to v, closed by the shear S. Opposite signs of the chains: v gets nothing, laminar. Equal negative signs: a turbulent state at S_c = n(n²+2P²)(n²+4P²)/(2P⁴). All squares agree, so a squares-only rule with one answer per start misses one of them.
*Could two fluids be such twins?* Put a sign e(k,p) on each whole trio. If the renaming rule holds for both,

    X + Y + Z = 0  and  e1 X + e2 Y + e3 Z = 0  for all fields     ->     e(k,p) e(k+p,q) = e(p,q) e(k,p+q)
    ->  e(k,p) = s(k) s(p) s(k+p)                                  that is only u_k -> s(k) u_k

The sum over heights stands behind one sign, so walls change nothing.

**Outcome.** `JUDGED` (`judge/no_go_pair_averages_derivation.md`), mostly with limits; the wordings there bind. No proof reaches unforced wall flow with true signs, and none that pair equations work there. The idea "a no-go exists" is parked by the examiner.
**Broke on.** "Same squares, other signs, so squares can't be right": at least one of the pair isn't a fluid. Also "the twin box can never show ...": the mean over all signs is itself a squares-only rule, and "they matter" would show that it misses the true run.
**Taught.**
- Before asking for "a rule", say what may stand in it. Without a list of terms, or a cost, the question has the empty answer yes.
- Ask whether a twin obeys the exact laws before building on it.
- Many copies with random couplings have walls, shear and an exact pair equation (at the level of counting). Try any no-go on them first: it must break there.
- Knowing the shape of R is knowing the whole answer less one number.
- On two made-up nets, how squares are treated costs more than the lost signs (`TESTED`).

**Closed.** For steady wall flow: "the full R and U don't hold enough", against unrestricted functions; and showing by signs on whole trios that a squares-only rule must miss one of two fluids. The theorem needs all waves; nets cut to few waves aren't covered, and the true flow cut to such a net breaks the renaming rule too.
**Unsure.** Phases instead of signs. A lower bound on what squares leave out in one settled wall flow: the step nobody has.
**Files.** `push/no-go/` (report, card, reply, test, scripts, logs).
