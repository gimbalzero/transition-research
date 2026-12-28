# How much do the exact demands fix? (Ingunde, 28 December 2026)
**JUDGED (Walburg, [report](../../judge/push_between_nets_derivation.md), whose wordings bind): the main result is sound with limits, for connected terms without means; as worded ("every term") it is unsound. Also unsound: "slaving carries nothing from low order to high"; repeated slaving does. (3) binds rules for all nets that are told whole histories. It ranks no closure and gives none.**
Read at de49641b. **HINT: one hand, screen-grade, made-up nets, unjudged.** Nothing measured or fitted. [H] by hand, [K] by program.

## In six lines
1. **The demands listed so far don't fix the rule.** A family (2) meets them, with a free function of one variable [H].
2. **One more exact demand kills that family:** *a swirl the others can't change may be counted as mean flow.*
3. This demand links orders: it fixes order n in the coupling from order n-2. With covariance it fixes the whole weak-exchange series, starting from linear motion alone [H; K at low orders].
4. So no finite list of known orders is needed. But what the relations compute is the exact series itself, order by order. **They give no closure.**
5. Hence a closure inside the class of section 2 is either exact or breaks one named relation. Which one it may break needs a new physical statement.
6. Open: a difference invisible at every order.

## 1. What "all demands" means, and a survivor
Net: du/dt = L u + s A(u,u) + white stirring 2Q; s = 1 is the real one. R_s, T_s are its exact averages. Pair balance:

    L R_s + R_s L^T + 2Q + [s A T_s + transposed] = 0                             (1)

Take fixed weights w(s) with sum w = 1:

    R' = sum_s w(s) R_s,      T' = sum_s w(s) s T_s                               (2)

(1) is linear in R_s and s T_s, so (R', T') obeys the real pair balance. As a rule T'(R', L, A) it needs Q read back from R'; near the exact rule I assume that can be done.

| demand | (2) |
|---|---|
| turned basis, copies, full R and L | kept: every member is exact, w is the same for all nets |
| side by side, relabelling, arrow, amplitude | kept, same reason |
| energy trio by trio | kept: T' is one symmetric object |
| uniform and slow ride | kept: cancels in each member |
| slaved swirl, unstirred too | kept: member s is driven by its own pushers |
| hidden fast swirls (section 3) | kept: only s²AA/d enters |
| weak end, all orders known | kept if sum w s^k = 1 for k = 2, 4, 6 ... as far as known |
| equal energies | kept |
| first response there | kept if sum w/s = 1 |
| possible R | small departures on a given net: yes; in general not shown |

Finitely many conditions on a function w: something always stays free. `family.py` holds one member (six values of s; conditions k = -1, 0, 2, 4, 6).
- **All w >= 0:** sum w = sum w s² = sum w s⁴ = 1 forces s = 1. So "every member is a possible flow" plus two known orders leaves only the exact answer. Survivors need negative weights.
- **All orders at once don't help:** w = exp(-ln² s) sin(2 pi ln s) has zero moment for every whole power. Added to the exact answer it changes no order.
- (2) contains the exact answer: it shows a list incomplete, it isn't a proposal.

**Slaving and copies carry nothing from low order to high:** (2) obeys both whatever its weights at high order.

## 2. The demand that links orders
**Passive swirls.** Let a group U be so large that the others can't change it, moving by its own linear law. It enters the others as L(t) = L + sum_g U_g(t) M_g. Exactly, by averaging over U's course:

    T(net with U) = < T(net without U; L(t)) >_U,    T_Upq = < U R_pq >_U          (3)

The left counts U as swirls (couplings, R_U), the right as mean flow. (3) is the limit of energy-keeping nets: U's own coupling a -> 0, a²R_U fixed. The slow ride is a special case. Family (2) breaks it: left, M is multiplied by s; right, it isn't. *Check* (`family.py`; one frozen swirl of size V turning p into q): tiny but real, up to 8e-8 of an energy near 1 for the six-value w, 7e-8 to 3e-6 for the flat w at weight .1.

**Statement** [H]. Let a rule for all nets
- (i) follow histories, L(t) included, from a Gaussian start with averages R;
- (ii) be covariant under every change of basis;
- (iii) have a series in t and A whose terms stay finite and smooth when a swirl is empty (R_k -> 0);
- (iv) be right for linear motion with any L(t);
- (v) obey (3) for passive groups.

Then every term of its series is the exact one.

*Proof, sketched.* By (ii), (iii) and amplitude, a term with n couplings is a sum of joinings of n tensors A, (n+3)/2 tensors R and some L (invariant theory: there are no others). Take the lowest n where the rule is wrong. Every joining has at least one R line. Give that line to U: its A slots become M's and what remains has n-2 couplings (n-1 if the line ends on an open leg). There the rule is right by assumption, for any L(t). So the error, with that line cut, is zero on all nets. Different cut joinings are independent in large enough nets, and a cut joining tells which joining it came from. So each weight's error is zero. n = 1 rests on (iv). QED, if independence holds at all orders.

*Check* (`nets.py`, `nets2.py`; energy-keeping nets of 3 to 4 swirls plus U; connected joinings): weights left free.

| couplings, L's | joinings | one frozen U | one U of any tempo | group of two |
|---|---|---|---|---|
| 1, 0 or 1 | 1, 3 | 0, 0 | 0, 0 | 0, 0 |
| 1, 2 | 9 | 3 | 1 | 0 |
| 1, 3 | 19 | 9 | 3 | 0 |
| 3, 0 | 11 | 0 | 0 | 0 |
| 3, 1 | 76 | 0 | 0 | 0 |

A frozen swirl isn't enough: terms with a loss on every R line escape. Covariance alone leaves all joinings free. Joinings with means were left out.

**Do the relations compute?** Yes, order by order. The third order was solved from (3) with the first order as only input; on three fresh nets it gives T's t³A³ part as computed directly, to all eight decimals printed. But the recipe is Gaussian averaging itself: it returns the known series, not its sum. So: **more than "the exact flow is the only solution", less than a closure.**

**Still open.** A rule that differs invisibly at every order isn't reached by the proof. The flat member of (2) dies at finite V by (3); I have neither another nor a proof that none exists. *Weakest statement that would close it:* "the exchange holds nothing that its weak series doesn't show". For the exact flow on a finite lossless net this looks provable (bounded, smooth in amplitude times time; sketch only).

## 3. Hidden fast swirls
Slow swirls a, b, c, d; fast ones slaved. Set 2: pushed by ac-bd and ad+bc. Set 4: by ac, ad, bc, bd. As their loss grows **both give the same slow law**, a' = -a - k a(c²+d²) + stirring. So T must agree. Pairs on their own memory (`hidden.py`), energy of a:

| k | exact | pairs, set 2 | pairs, set 4 |
|---|---|---|---|
| .1 | .868 | .869 | .862 |
| .3 | .745 | .748 | .726 |
| 1 | .584 | .590 | .544 |

Step errors about 1e-4. The answer depends on swirls nobody can see (in field theory: the Fierz ambiguity).

## 4. The closures
Carried by one frozen swirl, x = (rate/loss)²; sizes of the series' terms (`carry.py`). A swirl's answer: exact 1, 1, 3, 15; a whole trio: the same sizes, signs alternating.

| | full covariance | copies | slaved swirl, lasting pushers | hidden fast swirls | passive swirl: first wrong term |
|---|---|---|---|---|---|
| **Pairs, own memory** | yes | yes | lowest order [H] | **broken** [K] | **x²** (2 for 3) |
| **Three-swirl answer** | yes, if C, G are matrices | yes | not shown | not tested; I expect a break | **x³** (14 for 15) |
| **B** | yes, if solved as one matrix over all trios | same | yes (judged) | **broken**: rate too high beside small fast swirls (judged) | **x** for a U with losses (weak limit, judged); **x²** if frozen (2 for 3) |
| **Own losses (O4)** | yes, with the full matrix L | yes | yes (Irmburg, by hand) | not tested | **x²** (1 for 3) |
| **Glue** | **broken**: "returns to itself" depends on the basis (its page) | **broken** likewise [H, not run] | yes (Irmburg, by hand) | not tested | not worked out; slow ride broken (its page) |

Fives (O5) go wrong at x³ (9 for 15). None passes (3), as section 2 demands of anything not exact. "Yes" under covariance is by reading the equations, not by running them.

## 5. What this means for us
- More exact demands won't single out a closure of this class: (3) already pins every order, and pins the exact one.
- A closure must drop one of (i) to (v). Dropping (iii) or (v) at order-one exchange is where a physical claim is needed.
- A claim that could be wrong: *"what disturbs a trio is, for that trio, passive."* Solve the random linear problem whole, and correct only for back-reaction. Near Friedrun's shared random motion. **PARKED:** back-reaction is of the same size among equals, and I have no rule for it.

## 6. Choices and weakest points
*Chosen:* white stirring; energy as given form; T' weighted by s, forced by (1); in the check, no means; time series from a start instead of settled states; k and the six values of s, examples only.
*Weakest:* independence at all orders is assumed, checked to three couplings and one L; (iii) is a demand on rules, and R^-1 forms with cancelling poles need care; (2) as a function of R' assumes Q can be read back; the breaks of (2) shown are tiny, 3e-6 at most.
*Kills line 1:* a listed demand that (2) breaks. *Kills line 3:* a joining that escapes passive groups.
*Slip:* my first count kept rounding noise as equations and showed 0 everywhere; mended, both programs rerun.
**Not checked:** real waves, walls, settled forms of the table, novelty.

**In print** (search summaries only, unless said): [Kraichnan's random oscillator and random coupling](https://arxiv.org/abs/1011.2383), pairs exact for a model with random couplings; [Fierz ambiguity](https://arxiv.org/abs/hep-ph/0205154). From memory: 1, 3, 15 against 1, 2, 5; Gaussian averaging as second variation in L. No search was made for section 2's statement; it may be known.
**Ours:** only pages named in the brief were read (the audit and the blackboard only in part); no proper search of the ledger.
**Files:** `nets.py`, `nets2.py`, `family.py`, `hidden.py`, `carry.py`, each with a `.log`.

---
## Lab book entry
### How much do the exact demands fix? (Ingunde, 28 December 2026)
**Question.** Do the relations between nets (covariance, copies, slaving, added swirls) fix how foursomes disturb a trio?
**Reasoning.** Averaging exact answers over the coupling's strength, sum w(s) s T_s, keeps every demand listed, slaving and copies included. But a swirl that nobody can change is also mean flow, and there (2) contradicts itself. Used on any R line, that relation lowers the order by two.
**Outcome.** Listed demands: a function stays free. With passive groups of any tempo: every order is fixed, from linear motion up; what comes out is the exact series, not a closure.
**Label.** HINT, one hand, unjudged.
**What broke.** "Slaving links orders": it doesn't. "A frozen swirl is enough": it leaves 3 of 9 weights. "More exact demands will single out a closure."
**What it taught.** (1) A list of orders is never enough, the relation is. (2) Every closure not exact, in this class, breaks a relation we can name; compare closures by which and where. (3) Pairs give two answers for one slow motion, depending on fast swirls that can't be seen.
