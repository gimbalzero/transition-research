JUDGE REPORT  mode=DERIVATION  item=no_go_pair_averages  commit=c231540  (Evadne, 2026-12-26)

| # | Claim | Verdict | What decides |
|---|---|---|---|
| 1 | Starts | **SOUND** | u' -> -u' keeps R and U, turns N; the larger miss is at least the size of N |
| 2 | No steady twins; an exact rule | **SOUND WITH LIMITS** | holds on the true operator; but the rule cancels linear response, so it is no rule the project would take |
| 3 | Random copies | **SOUND WITH LIMITS** | exactness is counting, not proof; the list of what the system lacks isn't complete |
| 4 | Weakly stirred true flow | **SOUND WITH LIMITS** | "stable" must mean more than stable to small disturbances |
| 5 | Squares-only rules on nets | **SOUND WITH LIMITS** | the second net does *not* always settle at S_c |
| 6 | Sign theorem | **SOUND WITH LIMITS** | every step of the proof is right; limits: what "twin" means, matched starts, cut nets |
| 7 | "No argument of the form ..." | **SOUND WITH LIMITS** | true only for unrestricted functions told the whole R and U, and only for the steady answer |
| 8 | Twin box: "can never show" | **UNSOUND** as worded | "never" is false: there is a squares-only rule that "matter" would show to miss the true run |

## Claim 6, step by step (question a)
Setting: <du/dt,w> = <u,[u,w]> rederived; right, also with no slip and with the mean.
- **Step 1, no door shut: right.** All five cases rederived. The case left when W.q = 0 and m is not zero does force m along q in the plan. The outcome [w,c] keeps no slip and no divergence, so the claim may be used twice, also when k+p = 0 and the first bracket is a mean flow.
- **Step 2: right.** If one sign is odd, one door must vanish for all fields, against step 1. The sum over heights stands behind one sign, so nothing has to be known about it.
- **Step 3: right.** The pairs form an abelian group over a free one, which splits; s(k) = s(-k) follows from e(k,-k) = 1, so fields stay real. Waves in one line and equal waves need no extra care between walls.
- **Step 4, box: right.** Doors shut only for waves in one line; otherwise the brackets fill the whole space (rederived with one field across and one in the plane). Independence of q, symmetry, and the five-triple step hold with a general fourth wave. k, -k comes out as +1 by the mirror rule.
- Infinite plan, s(k) = e(k/2,k/2): right. It is only a remark and isn't used.

**Limits**
1. **[limits] What "obeys the renaming rule" tests.** The equation of motion fixes the bracket only up to a part that is antisymmetric in all three swirls: such a part does no work and drops out of du/dt. The page tests one bracket, the true one with signs on it. So a twin could in principle obey the rule with *another* bracket and the same motion. The page doesn't mention this.
 My check, box only: on one quartet alone the freedom does save an odd twin (trivially, by switching brackets off). On a 26-wave net it doesn't: 4 random sign draws, 4 starts each, miss never below 0.21 against about 1e-11 for the true signs (`a2.log`). So the theorem probably survives this. That is numbers, not proof, and nothing was checked between walls.
2. **[limits] Is it the fair meaning of "fluid"?** Yes, for a system whose swirls are carried by real motions. It is a definition, not a consequence of energy, helicity, uniform speed or slow carrying. A twin that keeps only those (the guarded one) isn't touched; it merely may not be called a fluid.
3. **[limits] "Every pair average is equal"** holds for matched runs: the start, the stirring and the choice among several lasting states must be renamed too, and averages must be even along the plan. Averages of three swirls change sign with the trio. The same start in both systems gives two different runs.
4. **Twins left out:** signs that depend on spin (numbers on two nets only), phases (open, said), changed sizes (seen by squares), signs on trios with the mean, reversed or hidden stirring, random copies.

**MAY:** "Between plane walls, with all plan waves of a lattice, and in a box: if one sign is put on every whole wave trio, trios with the mean unchanged, and the bracket with these signs still obeys the renaming rule, then the signs are a renaming u_k -> ±u_k. With start and stirring renamed too, all pair averages, stresses and slopes agree. So two fluids can't differ in this way, and no such pair can show that a squares-only rule fails."
**MAY NOT:** "one law leaves no twin at all"; "a squares-only rule can't be shown to fail for a fluid"; anything on cut nets without the words below; "derived support for squares-only rules".

## Cut nets (question b)
- The theorem doesn't reach them: its proof uses waves that a cut net lacks. **The true fluid, cut, breaks the rule too:** about 93% of the quartets on net 1 and 94% on net 2 lack an inner wave. So neither run of the twin box is a fluid in the theorem's sense.
- Own count, own code: net 1 2^112, side net 2^125, net 2 2^211, each equal to the renamings. The page's numbers stand (complete quartets with four different waves: 9393, 63,858, 47,957).
- **MAY:** (i) "If the net's signs are cut from a full fluid-like twin, they are a renaming" (exact, for any net). (ii) "On the three planned nets, any signs but a renaming break the rule on at least one complete quartet, where the true signs keep it" (counted).
- **MAY NOT:** "the true run obeys the rule and the twin doesn't"; the same for other nets (the page's own shell: 2^15 against 2^12). "Hardens W7 from a caution to a theorem" is too strong: exact for signs that extend to a full fluid, a count for the nets.

## Claim 8 (question c)
- **Does it follow from claim 6? Only in part.** "The miss may fall on the twin, which isn't a fluid" needs just that the twin isn't one; the gate had this (finding 2). Claim 6 adds that no other draw of whole-trio signs repairs it.
- **[decides] "Can never" is false.** Take the rule "the mean answer over all signs". Flipping any trio leaves it unchanged, so it depends only on squares: it is a squares-only rule. If the true run differs from the plain random twins by X, this rule misses the *true* run by X, the full gap and not half. The same goes for any squares-only rule known to be right for the twin.
  With guarded signs the mean also knows the guarded rings, so the example is strict for plain signs. In A plain signs carry no mark, and B alone gives no joint word.
- **[limits]** "A fluid": the true run is a cut net, so nothing in the box speaks of a full fluid without a further step.
- What each outcome would tell:

| Outcome | Tells | Doesn't tell |
|---|---|---|
| They matter | in these boxes true signs don't act like random ones; a derivation that rests on "strangers", or would hold word for word for the twin, is wrong there | that a given squares-only form misses the true run, unless its answer for the twin is known; the cause; anything on walls |
| Small here | losing the signs of like-sized trios costs little there; this doesn't rest on claim 6 | that squares-only forms are right. It also weighs less than before, since the pair-of-fluids argument it would answer is already gone |
| No decision | nothing | - |

- **MAY:** "'They matter', by itself, doesn't show that a given squares-only rule misses the true run, and no other choice of whole-trio signs, except a renaming, makes the twin a fluid. It does count against any rule or derivation that must also be right for the twin. 'Small here' keeps the meaning W7 gives it."
- **MAY NOT:** "can never show"; "the twin box has lost its use".

## Claims 2 and 7 (question d)
- **2(a)** exact: a rearranged steady equation. It needs the full R: both heights, all plan waves, swirls of plan wave zero included.
- **2(b)** checked on the **true** linear operator between walls (no slip, pressure, rotation; 4 plan waves, 64 shapes, `cd.log`): energy made 6e-17, averages stay possible, P/E a straight line to 2e-16 with the slope the page gives, steady at the true state. Uniqueness is right: P = 0, then R = E R^, then one root. Every condition *stated in claim 2* is met.
- **[limits]** Not met, partly said in the card and not in the claim: N is of first order in R and cancels L altogether. So the rule breaks linear response, sudden shear and laminar stability to weak motion. The brief lists linear response among the known laws. That a repaired rule keeps a single answer isn't proved. Where the true answer is laminar the rule isn't defined (easily mended). It also assumes no cross-stream mean.
- **[limits] Claim 7 is wider than claim 2.** Left untouched, and all of a kind the project would accept or use: (i) rules that see less than the whole R and U, such as values at one height or sums over spins and waves, without being told walls, nu and G; two places can agree there and differ in N; (ii) rules that must also be right for starts, where claim 1 does exclude; (iii) stirred flow if the stirring isn't told; (iv) rules that must also obey linear response; (v) any named list of terms. "Pair equations" in our work means (v).
- **MAY (7):** "If each flow has long-time averages and one is named, then no argument that rests only on 'the full R and U don't determine N' can exclude every function N[R,U] for the steady answer of unforced plane wall flow. For written-out forms this says nothing, either way."
- **MAY NOT:** "no argument ... can exclude pair equations"; "an acceptable exact rule exists"; "all exact demands are met".

## Claim 5 (question e)
- Rederived by symbols: S_c right; mixed signs have no steady state with motion; the laminar proof holds.
- **[limits] S_c isn't always where the net settles.** At n = 1, P = 3, nu = 0.01, f/(nu S_c) = 100 the state is unstable (growth +0.010) and S swings between 0.42 and 1.65 S_c. Its late mean stays near: 1.00 to 1.04 S_c in the four swinging runs, so the floor changes by at most 0.04 in ln S there. Unstable patches exist for every P from 0.5 to 10 at small nu (`d2.log`). At the card's own setting it is stable.
- Premises: squares only, one formula for all signs, and one answer are needed. Random phases are needed to hide the signs. Frozen stirrers and equal chains are needed for "always laminar" and for a floor without limit, not for a floor as such.
- "One answer per start" is fair for an equation that is stepped in time. It isn't for one read as a steady equation: laminar and S_c can both be among its solutions, and laminar solves *both* nets.
- **MAY:** the claim as worded, with "has a steady state with motion at S_c; where that state is stable the miss is as stated, and where it swings the mean stayed within 4% in the cases run."
- **MAY NOT:** "settles at S_c" without a range; any fluid, any wall slope.

## Claims 1, 3, 4
- **1.** MAY as worded. MAY NOT: steady flow. The fact isn't new (`judge/phase_import_notes_audit.md`); the floor is a short addition.
- **3. [limits]** "So a proof must use" is as strong as the counting behind it. The list of three is short by at least one: one copy against endlessly many. Whether the copies stay turbulent unforced between walls isn't shown. MAY: "At the level of counting, the random copies obey a pair equation. A proof against pair equations must use something they lack, for example true signs, slow carrying, the renaming rule, or being a single copy." MAY NOT: "exact limit" without "at the level of counting"; "must use one of these three".
- **4. [limits]** Orders check: triples e², next terms e³; three stable legs leave no zero in the operator. But a laminar state that is only *linearly* stable may share the flow with a lasting turbulent one. Bell-curve stirring reaches it in the end, and "steady for ever" then needn't mean "near laminar", however small e is (argued, not computed). MAY: as worded, with "laminar state the only lasting one, or averages over the time spent near it", and "for classes that contain N2". MAY NOT: strong or unforced flow.

## Taken together (question f)
- **Nothing here says stop.** No sound part excludes a written-out pair equation for unforced wall flow with true signs.
- **Nothing here says it will work.** The exact rule holds its own answer, the random copies aren't the fluid, weak stirring isn't turbulence, and claim 6 only removes one argument against.
- **What it does change:** two kinds of argument are used up, "R and U don't hold enough" for unrestricted functions and "two fluids with other signs". A squares-only form offered as *derived* still has to show where the fluid's own signs enter; W7's rule stands. What squares leave out in one settled wall flow is untouched, as the reply says.

## Where the examiner and I differ (opened after my own ruling, `own_ruling_before_examine.md`)
- Same: claims 1, 2, one answer per start, frozen stirrers and equal chains, no idea declared dead.
- He gave "no steady twins" and the exact rule PASS and named sudden shear and weak motion; I add that linear response goes too, and that this narrows claim 7.
- He lists S_c's stability as unchecked beyond growth rates; I find it unstable in part of the range.
- His "two fluids differ only by a renaming" was quartet by quartet; the group step for all trios is the reply's, and right. His "none of the four" nets obeys the rule is right for the 8 swirls as a whole world; "at most one is a piece of a fluid" is right for the extended reading. Both may stand, with these words.
- Neither he nor the reply raises the freedom of the bracket (limit 1) or the sign-averaged rule (claim 8). He didn't rule on 7 and 8 as sentences.

## Replays and own scripts
`sign_walls`, `sign_box`, `sign_twinbox`, `exact_rule`, `wall_net` replay their logs exactly, timing lines apart (`replay/`). Own: `a_bracket.py`, `a2_bracket_net.py`, `b_count.py`, `c_true_L.py`, `d_net.py`, `d2_net.py`, logs `a_bracket`, `a2`, `b1`, `b2`, `cd`, `d2`. No flow simulated, no closure solved on a wall flow, no closed file opened.

## NOT CHECKED
Limit 1 between walls or by proof; phases; signs by spin beyond the replay. Lysander's scripts for claims 3 and 4 (read, not rerun); a rigorous limit for 3; the second lasting state in 4 by numbers. `skew_stir`, `net_twins`. The twin box in shear with moving waves (no count made there). The literature and any novelty. Existence of long-time averages for the full equations.
