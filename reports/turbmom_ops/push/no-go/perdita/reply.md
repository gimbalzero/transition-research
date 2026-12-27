# Reply to the examiner (Perdita, 2026-12-26; on examine.md at 42534ff; unjudged)
Card sections are cited as "card 4". "Rule" alone means a closure; the fluid's own law is always "the renaming rule".

## 1. Point by point
| Point | Answer |
|---|---|
| "About 15% where like-sized swirls sit" FAIL | **Accepted, withdrawn.** P/D alone doesn't fix the spread, and I never showed where like-sized swirls sit. Left: 15% in this net at P = D = n; 2.5% to 39% for P/n from 30 to 0.3 (Lysander) |
| "Must add one of two" FAIL | **Accepted, withdrawn.** Not complete and not sufficient. Lysander's wording stands: a squares-only rule offered as *derived* must say why the lost signs don't matter for the fluid |
| T1 stress floor | Accepted: a floor on dR/dt as a whole, at the start only. The uv part may be zero |
| L1 two-time | Accepted: equal two-time R is needed for equal two-time triple averages |
| L2 "all starts" | Accepted: only once some stretch of past exists |
| T2 "all exact demands" | Accepted: sudden shear and laminar stability to weak motion are not met |
| T3 | Accepted: "one answer per start" is needed. A steady rule told the stirring's pairs isn't hit |
| T4 floor | Accepted: one answer per start, equal chains, frozen stirrers. A set of steady states that holds both answers isn't hit. Between the two turbulent twins at most about 0.5 |
| Premise 8 "the one" | Accepted: needed together with premises 3 and 9 |
| Section 6, shape | Accepted: one number in, one number out, and badly conditioned (error times turbulent over viscous stress). I drop it as a way forward |
| Answer lines 1, 3, 4, 5 | Lysander's wordings taken over, line 4 with the change below |
| **T4 (e): "none of the four can obey the renaming rule"** | **Contested in part.** True if the 8 swirls are a whole world. But the test rests on a wave (p+q) the net doesn't hold, and by that test the *true* fluid cut to a finite net fails too: on net 1 of the twin box 120,346 of 129,854 quartets lack an inner wave (`sign_twinbox.log`). What survives any cut: two sign choices whose product round a ring differs can't both come from fluids (claim 6). So **at most one of the four** can be a piece of a fluid |
| P5 "between walls: not checked" | Now proved for all trios at once, section 3. My "both spins open" is closed; Lysander had it first, quartet by quartet |
| PARKED | Accepted for "a no-go exists". Claims 2 and 6 do reach unforced wall flow with true signs, but they speak *against* proofs, not against closures |

## 2. Final claims for the judge
1. **Starts.** *Rules:* any N[R,U] of one time. *Set:* all divergence-free no-slip starts between walls. For each start with N not zero, the rule misses dR/dt on it or on its reverse (u' -> -u', same U) by at least |N|. **Exact.** Card 4, T1; found apart by both of us. Nothing on steady flow, slope or friction.
2. **No steady twins, and an exact rule.** *Set:* steady unforced plane flows. (a) Equal nu, Omega, walls, R and U give equal N, by N = -(L R + R L^H). **Exact.** (b) If long-time averages exist and one is named for each set of walls, wall speeds, nu, Omega, G, then there is an N[R,U] that creates no energy, keeps averages possible, and whose only steady state with motion is the named one. **Exact under that assumption.** Card 4, L1 and T2; another such rule by Lysander (counterexamples, item 1). It contains the answer; no use as an equation.
   *So no argument of the form "R and U don't hold enough" can exclude pair equations for steady wall flow.*
3. **Random copies (Lysander, item 3).** Many copies of the swirls between walls, joined by random couplings, have walls, shear, no slip, energy kept, a mean that answers. The two-time pair equation is their exact limit: at the level of physicists' counting, not a rigorous limit; checked on a net without heights. *So a proof must use something this system lacks:* true signs, slow carrying, or the renaming rule.
4. **Weakly stirred true flow (Lysander, item 4).** Finite number of motions, true signs, walls, white stirring of strength e, stable laminar mean: N is a function of R, U with no fit, N = N2 (1 + O(e)). Exact to leading order; checked on a net. *So a floor that doesn't vanish there is wrong.*
5. **Squares-only rules on nets.** *Rules:* couplings enter as products of one trio's coupling with itself; one answer per start; the same formula for every sign choice. *Set:* the 8-swirl net of card 4, frozen stirrers of random phase, equal chains. One sign choice always ends laminar, S = f/nu; another has a steady state with motion at S_c = n(n²+2P²)(n²+4P²)/(2P⁴) if f/nu > S_c. The rule misses ln S on one of them by at least half of ln(f/(nu S_c)). **Exact**, except that the second net *settles* at S_c, which is shown by numbers. No fluid and no wall slope is meant.
6. **Sign theorem.** *Systems:* the fluid between plane walls (no slip, all plan waves of a lattice, all heights), or in a box without walls, and its twins with one sign on each whole wave trio, trios with the mean unchanged. *Statement:* a twin that obeys the renaming rule for all fields is the fluid itself with some waves renamed u_k -> -u_k, so every pair average, stress and slope is equal. Hence no squares-only rule can be shown to fail by two fluids that differ in such signs. **Exact.** Proof: section 3.

## 3. The sign theorem
**Setting.** For a divergence-free u (no slip on the walls) and any such test field w, the swirl-on-swirl push is

    <du/dt, w> = <u, [u,w]>,      [a,b] = (a.grad) b - (b.grad) a                    (energy: put w = u)

Everything in it is the energy product and the bracket. The renaming rule is the Jacobi identity [[a,b],c] + [[b,c],a] + [[c,a],b] = 0. Let g_k be all fields with plan wave k, *every shape in height and both spins included*. [g_k, g_p] lies in g_(k+p).
**Twin.** Give each plan trio one sign, e(k,p) = e(k,p,-k-p), the same in any order and for the mirror trio. Trios with the mean keep +1: e(0,p) = e(k,-k) = 1. New bracket: [a,b]_e = e(k,p) [a,b].

**Theorem.** *Between plane walls, with all plan waves of a lattice, let the twin obey the renaming rule. Then there are signs s(k) = s(-k) = ±1 with e(k,p) = s(k) s(p) s(k+p) for every trio. So u_k -> s(k) u_k turns the twin into the true flow. U, R, every two-time pair average, every stress and slope are the same. The same holds in a box without walls, for all trios whose waves aren't in one line (the others have no coupling).*

*Step 1, no door is shut between walls.* Claim: for w not zero in g_m and q not zero there is c in g_q with [w,c] not zero. Take y0 with w(y0) not zero.
- w_y(y0) not zero: c = g(y) q⊥ exp(iq.x), q⊥ along the wall and across q, g(y0) = 0, g'(y0) = 1. Then [w,c](y0) = w_y c' is not zero.
- w_y = 0 everywhere, w = W(y) exp(im.x), m.W = 0. If W.q is not zero somewhere, the wall-normal part i(W.q)c_y does it. If W.q = 0 everywhere and m is not zero, take c_y(y0) = 0 and c along m: -i(c.m)W. If m = 0, -c_y W' does it, since no slip forbids constant W.
Used twice: for k, p, q not zero, [[g_k,g_p],g_q] is not zero. **The inner sum over heights is thus dealt with whole:** e depends on the plan trio only, so it stands in front of the entire sum.

*Step 2, one quartet.* Let e1, e2, e3 be the products of the two signs at the three doors. Both rules hold: X+Y+Z = 0 and e1 X + e2 Y + e3 Z = 0 for all a, b, c. If one sign were odd, say e3, adding or subtracting gives Z = 0 for all a, b, c, against step 1. (If one door is shut, the other two still have equal signs.) So for all k, p, q

    e(k,p) e(k+p,q) = e(p,q) e(k,p+q)                                                 (*)

(k, p or q zero is trivial.)
*Step 3, all trios at once.* On pairs (±1, k) define (s,k)(t,p) = (s t e(k,p), k+p). By (*) this is associative; e is symmetric, so it commutes: an abelian group. Pick one element over each of the two base waves. Their powers give for every k an element (s(k),k), with (s(k),k)(s(p),p) = (s(k+p),k+p). That is e = s(k)s(p)s(k+p). From e(k,-k) = 1: s(k) = s(-k), so real fields stay real. **QED between walls.**
*Step 4, box.* Now a door is shut when its two waves are in line, and only then: for k, p not in line the brackets fill all of g_(k+p) (check with one field across the plane of k, p and one in it). For k, p in line define e(k,p) := e(p,q) e(k,p+q) e(k+p,q), with any q out of line. The value doesn't depend on q: put q+r for q, use (*) for (p,q,r), (k,p+q,r), (k+p,q,r), and every new sign appears twice; two bad choices are joined through a third. Symmetry follows from doors 2 and 3. Then (*) for any triple follows from four triples with a general fourth wave r, since the defects of five triples multiply to 1. Step 3 with three base waves ends it. **QED.**
*Infinite plan (all real k):* step 3 becomes s(k) = e(k/2,k/2).

**Checks.** `sign_walls.log`, exact fractions: the rule holds exactly, and all three doors are open for waves in general position, in line, equal, opposite; the only shut door is k, -k with the mean. Mod-2 count of sign sets that keep the rule against renamings: 2^10, 2^22, 2^38 for both (cut plans). `sign_box.log`: 2^10 and 2^14 for both. Spin by spin (each wave-and-spin trio its own sign): again only renamings, 2^23 and 2^31, on these two nets; *numbers, not proved*.
`sign_twinbox.log`, the planned twin box: **2^112, 2^125, 2^211 for both**, asking the rule only on quartets whose inner waves are all in the net. On two small shells, extra sign sets did pass (2^15 against 2^12), so on a badly cut net the statement can fail.

**What it does to blindness arguments.**
- *Gone:* "two fluids share all squares and differ in signs of whole trios; a squares-only rule must miss one." Two such fluids are the same flow under two names. In every such pair with different answers, at least one member isn't a fluid. More trios, rings or walls can't repair this.
- *Twin box:* its true run stands against a system that breaks the renaming rule, for any draw of signs but a renaming, guarded ones included. "They matter" can show only that strangers fail as a general premise. It can never show that a squares-only rule misses a fluid. "Small here" keeps its value. This hardens the gate's W7 from a caution to a theorem.
- *Not gone:* pairs with random or unlawful signs (claim 5) against a derivation that would hold for them word for word; reversed starts; hidden stirring; changes that aren't a sign on a whole trio.
- *Not gained:* no ring term enters a squares-only equation this way, and nothing says such an equation is right. That a rule *could* know the signs isn't that it uses them.
**Open point:** phases instead of signs on whole trios. Step 3 works; step 2 needs doors 1 and 2 independent for every quartet, which I checked for seven kinds and didn't prove.
**Known mathematics:** twisting a graded Lie algebra by a symmetric cocycle, and its triviality on free groups, is standard ([Elduque](https://arxiv.org/abs/1807.01041), [graded contractions](https://arxiv.org/abs/2506.00610); search summaries only). The use on closures I haven't met; one search.

## 4. What a proof about unforced wall flow still needs
1. A named list of terms (claim 2). 2. **One flow, not two:** for the true R_d, U_d show that the listed terms don't add up to -(L R_d + R_d L^H). Twins can't do it (claims 2, 6). 3. So a lower bound, in settled wall flow, on what the list leaves out. Nobody has one; computed pair averages could give the number for one form, not a theorem. 4. The step from that miss to the slope. 5. It must fail for claims 3 and 4.

## 5. Lab book entry
    ## 12-26, can pair averages be ruled out near a wall? (Perdita, tested by Lysander)
    Question.   Can one prove that no equation on R and U gives the mean flow, with nothing fitted?
    Reasoning.  Steady flow:  N = -(L R + R L^H).  Same R and U, same N: no steady twins. A rule with the answer inside,
                    N = -(L R + R L^H) - (w + |P|/E)(R - E R^) + P R^,   E = tr R, P = 2 Re tr(L R), R^ = R_d/tr R_d,
                keeps energy and possible averages, and its only steady state with motion is the true one. So "any function" can't
                be excluded. For starts it can: u and -u share R, and N changes sign.
                Squares only: a net of 8 swirls with two chains u-A1-A2-A3-v, u-B1-B2-B3-v and shear S. Opposite chain signs: v gets
                nothing, laminar. Equal negative signs: S_c = n(n²+2P²)(n²+4P²)/(2P⁴). All squares agree.
                Then: could two real fluids be such twins? Sign e(k,p) on each whole trio; the renaming rule for both gives
                    e(k,p) e(k+p,q) = e(p,q) e(k,p+q)   ->   e(k,p) = s(k) s(p) s(k+p).
                That is only u_k -> s(k) u_k. Holds between walls, all heights summed.
    Outcome.    HINT for the sign theorem and the rest of the reply. TESTED for the card (push/no-go/lysander/examine.md): the idea
                "a no-go exists" is PARKED; two sentences failed. No proof reaches unforced wall flow with true signs.
    Broke on.   "Same squares, other signs, so squares can't be right": the other member of the pair is never a fluid.
                Also my 15% for like-sized swirls (one row of a table with two numbers) and "must add one of two".
    Taught.     - Ask whether a twin obeys the exact laws before building on it. Here one law leaves no twin at all.
                - Between walls shear makes averages that tie two trios together. Check that twins are invisible with them.
                - Energy and momentum trade one number for one number; the shape of R is the whole answer, and at high speed an error
                  in it grows by turbulent over viscous stress.
                - On the 8-swirl net the pair equation misses more by how it treats squares than by the lost sign (Lysander).
    Closed.     Only this: showing, by signs on whole trios, that a squares-only rule must miss one of two fluids.
    Unsure.     Phases instead of signs. A lower bound on what squares leave out in one settled wall flow: the step nobody has.

## 6. In short
- Both FAILs and all SCOPEs accepted; one point contested in part (T4 (e): at most one of the four can be a piece of a fluid, not "none").
- **The question put to me: yes, for all trios at once and between walls. It is a theorem, with a proof of three steps for walls and a fourth for the box.** Weakest point: it needs *all* plan waves, or a net with enough complete quartets; and it is about one sign per whole trio.
- It ends sign twins as an argument about fluids, the twin box's "they matter" included. It gives squares-only rules no support.
- No no-go for unforced wall flow. The missing step is a bound on one flow, not a pair of flows.
- Not checked: phases; spin-by-spin signs beyond two nets; the literature beyond one search; Lysander's claims 3 and 4 beyond reading them. No flow simulated, no closed file opened, nothing fitted.

Perdita
