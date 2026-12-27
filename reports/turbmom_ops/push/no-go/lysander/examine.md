EXAMINER REPORT  mode=EXAMINE  card=b3d078e (Perdita)  lines=c71b491, unchanged  (Lysander)

| Statement | Verdict | First wrong or unproved step; wording that holds |
|---|---|---|
| T1 starts | **PASS**; its stress floor **SCOPE** | "It isn't zero as a tensor" doesn't make the uv part non-zero. It is a floor on dR/dt at the start, not on U |
| L1 no steady twins | **SCOPE** | "the same two-time triple average" needs the same *two-time* R; one-time R isn't enough |
| L2 past fixes future | **SCOPE** | true once some stretch of past exists. At the start itself T1 still applies, so "all starts: exact rule exists" is too wide |
| T2 exact rule | **PASS** under premises 4, 5; its "Meaning" **SCOPE** | "all exact demands" is wrong: sudden shear and weak motion aren't met, as the card itself says |
| T3 skewed stirring | **PASS** on the net; as a floor **SCOPE** | "a rule ... misses one" needs one answer per start; a rule with two steady answers can hold both |
| T4 algebra and invisibility | **PASS** | every step rederived |
| T4 floor without upper limit | **SCOPE** | "names one answer": see ruling 1. Not a floor on the equation's set of steady states |
| P/D table | **PASS**; "about 15% where like-sized swirls sit" **FAIL** | numbers reproduce; P/D alone doesn't fix the spread (0.025 to 0.39 at P/D = 1) |
| P5 | **PASS**, and wider than claimed | holds with both spins. But it is a fact about couplings, not about closures |
| Section 6, formula for E | **PASS** as algebra | exact, but badly conditioned |
| Section 6, "the shape is what must be added" | **SCOPE** | the shape is the whole answer less one number |
| Section 6, "squares-only rules must add one of two" | **FAIL** | the list isn't complete, and "strangers" isn't sufficient |
| "Premise 8 is the one the proof can't do without" | **SCOPE** | needed, but so are premise 3 (one answer) and premise 9 (frozen, equal chains) |
| Answer lines 1 / 2 / 3 / 4 / 5 | SCOPE / PASS / SCOPE / SCOPE / SCOPE | wordings at the end |

**Idea "a no-go exists": PARKED.** What passes is the version for all starts (V1 in my list) and the one for nets with free signs (V7). Nothing here reaches unforced wall flow with true signs (V6), and the card says so. Core not hit.

## Where we agree independently, and where not
- *Same, found apart:* the reversed start with its floor |N|; N = -(LR + RL^H), so no steady twins; a selecting rule that holds the answer; analyticity for the two-time case; random copies as the pair theory's true home.
- *Better in the card:* its rule needs only the shape R^ and keeps laminar flow as a solution; mine holds all of R_d and drops laminar flow. T3 and T4 are new to me.
- *Only in mine:* written-out cases that are exact (random copies with walls; weakly stirred true flow). They matter here, see section 6. Also: with stirring, N is still a function of R, U if the rule is told the stirring's pairs.
- *Differ:* the card asks for "a rule that can be evaluated without having solved the swirls". I say a named list of terms or a cost is needed; that phrase isn't yet a definition.

## Ruling 1: T4
**(a) Is every squares-only term the same for the four signs? Yes [proved].** Averages join only swirls of one plan wave. The only pair in one wave is u, v (k+p, k+p+q, k+q and the primed ones all differ).
u touches the net only through trios {k,p,k+p} and {k,p',k+p'}; v only through {k,q,k+q} and {k,q',k+q'}. In a term with one trio used twice, both ends carry the same sign, also when the average between is <u v*>, made by shear, and at two different times.
Shear closes the ring u-A1-A2-A3-v-u, but that ring holds four different trios. Stirrer averages are given. The first term that sees s1 has four couplings and S.
Determinants by algebra (`t4.log`), l = growth + n: signs (-,-) give l(l²+2P²)[l(l²+2P²)(l²+4P²) - 2P⁴S]; mixed signs have **no S at all**. Laminar proof, energy and S_c are right.
**(b) Is "one answer" fair?** For a rule read as an evolution: yes. The same start gives the same path, and every start *with motion* I or the card tried separates the true twins (7.5 against 50).
For a rule read as a steady equation: **no**. R = 0 always solves it, so its set is {laminar, S_x}; with S_x = 7.5 both twins are in the set. A solution set is all that the project's "steady answer" test would see, unless it says which solution counts.
Between the two *turbulent* twins (-,-) and (+,+) the floor stands without this trouble, but it is bounded: S ratio 1.51 at P = n, at most 2.87 seen (weak push), 1.001 at P = 30n. So half-spread at most about 0.53, 0.21 at P = n.
(The (+,+) state swings, so its 11.36 is a threshold; the card's run averages 11.35.)
**(c) Frailty.** "No upper limit" needs equal chains and frozen stirrers. Chains that differ by 1% put mixed S at 611, by 10% at 60, by 30% at 19. With forgetting, P/D = 10: 30.
**(d) What the squares-only equation itself gives** (two-time pair theory, own code, n = P = 1; f/nu above all of these):

| Stirrers | pair equation | (-,-) | (+,+) | mixed |
|---|---|---|---|---|
| frozen | **18.33** | 7.50 | 11.36 | never (laminar) |
| D = 0.1 | 21.0 | 8.54 | 12.8 | 30.0 |
| D = 1 | **30.6** | 18.2 | 24.8 | 24.1 |
| D = 10 | 201.9 | 188.7 | 204.8 | 196.6 |
| D = 100 | 10843 | 10787 | 10893 | 10839 |

Second way, frozen: copies with random links give 20.2(28), 19.2(15), 18.49(33) for 8, 24, 64 copies. Frequency grid 350 to 1000: same to 0.02%.
So it calls every twin turbulent, the mixed one wrongly. At D = 1 it lies **outside** all four, and is off by more (0.21 to 0.52 in ln S) than the half-spread the signs force (0.15). As in the six-swirl test, how squares are treated costs more here than the lost sign. For fast forgetting it is right.
**(e) A stronger limit than the card states.** The card says neither twin is *claimed* to obey the renaming rule. **None of the four sign choices can** [proved; `p5.log`]: the net has no wave p+q, so the rule asks that the stirrers p and q commute. On u they don't: through p first gives A2, through q first gives nothing.
T4 thus compares four nets, none of them fluid-like.

## Ruling 2: the table
Reproduced by my own moment program to all printed digits (1.203, 0.629, 0.365, 0.153, 0.096, 0.041, 0.005). The scripts rerun identically.
**But P/D is not the only number.** Half-spread at P/D = 1: 0.394, 0.153, 0.029, 0.030, 0.025 for P/n = 0.3, 1, 3, 10, 30. At P/D = 0.33: 0.285 to 0.001. The table is the row P = n. The card's own second table shows it (0.017 at P/D = 0.32, against 0.10 in the first).
"At a push of about one per memory, where like-sized swirls sit, it costs about 15%" can't be said. Holds: "at P = D = n it costs 15% in this net; between 2.5% and 39% for P/n from 30 to 0.3." That like-sized swirls sit there is not shown.

## Ruling 3: P5
- *The algebra holds, with both spins too.* The card leaves that open because X² then multiplies trios of different spin. But a twin flips a whole wave trio, both spins at once, and in X² = (sum over inner spin)² every **wave trio** still stands twice.
  On 396 random sets of waves with the fluid's own couplings: rule met to 2e-15, XY = (Z²-X²-Y²)/2 to 9e-16. If one channel is flipped, the rule is broken by twice that channel: X+Y+Z = 0 and X+Y-Z = 0 give Z = 0.
  So **no two fluids that obey the rule differ by signs of whole trios, except by a renaming**, where all three channels are alive. Between walls X sums over all inner heights of one plan wave and the same count holds [my argument, not checked numerically].
- *What it doesn't do.* It returns signs of couplings, which any rule for the fluid may know anyway. It doesn't put ring terms into a squares-only equation, and it isn't a sum with the energies' weights (judged: the first ring sum doesn't become squares). XY is of fourth order in couplings.
- *Does it support answer line 4?* The line's claim is true, but for a shorter reason, (e) above: under the rule T4's net isn't allowed at all. P5 adds that other twins *of this kind* don't exist either. It doesn't exclude twins that differ in the *sizes* of couplings, but those aren't squares-blind.

## Ruling 4: section 6
Formula rederived; right (U' and E; stationary with moving mean from three starts, E/E_d = 1 to 1e-13, `rest.log`).
What must be known: the profile rho(y) **up to a factor**, and one number, e^ over that factor. What comes out: one number, the strength. One in, one out: the energy balance is traded for the amplitude. The rest of U(y) is already in rho, since nu(U' - U'_lam) is E(rho - rho_m).
It is a worse place to stand than it looks. U' is the small difference of two large terms, so an error in rho grows by about (turbulent over viscous stress). Made-up mean, half layer, 1% bump or tilt in rho, slope at y = 0.1:

| Re | 200 | 1000 | 5000 |
|---|---|---|---|
| stress over viscous part | 5.5 | 47 | 237 |
| change of slope, bump; tilt | -3.4%; -2.6% | -26%; -16% | -130%; -74% |

So "what fixes the shape?" isn't a smaller question than "what is the mean flow?" at high speed; for 1% in the slope the shape is needed to about 1% divided by that stress ratio. "Any proposed shape can be put in" is true, but any shape returns some E, so that alone tests nothing.
**"Must add one of two" fails on both sides.**
- *Not complete* (T2 of my lines): weakly coupled waves are described by squares with true signs because phases scramble, and weakly stirred wall flow because motion is weak: neither uses X+Y+Z. Slow carrying is a third exact law of the true signs. A rule may also be right without a derivation.
- *Not sufficient:* the mean over random signs isn't a squares-only answer on a finite net (judged, twin plan, finding 1). On T4's net at D = 1 the pair equation gives 30.6, while the four signs lie between 18 and 25.
Holds: "A squares-only rule offered as *derived* must say why the lost signs don't matter for the fluid. Two possible reasons are strangers and the fluid's own exact laws."

## T3, checked by exact moments
Gap at c = 0.15: 0.09456, 0.09456, -0.18911 (card: 0.0948, 0.0948, -0.1894, noise 0.01). Over formula 0.9456, 0.9856, 0.9964 as c halves, so the error is c³. Neither twin defeats a *steady* rule told the stirring's pairs Q: N = -(LR + RL^H + Q) holds for both, since their R differ. The words "fails (T3)" in the class table need "for one answer per start".

## Answer lines, wording that holds
1. "For the *steady* answer and any function of R and U, no proof can exist, if each flow has one long-time average (or one is named). For all starts there is a proof (T1)."
2. Holds as written, for equal nu, rotation and walls.
3. "On sheared nets with free signs, a squares-only rule that gives one answer per start misses ln S on one of two. For equal chains and frozen stirrers the miss has no upper limit; between two turbulent twins it is at most about 0.5." No slope of a wall flow is meant.
4. "The proof needs signs that break the renaming rule: no member of the net obeys it. It also needs one answer per start, and for the unlimited part frozen stirrers and equal chains."
5. "Pair equations between walls are not excluded by anything here. A derivation that would hold word for word for nets with other signs can't be right for all of them; whether it is right for the fluid stays open."

## Not checked
P5 between walls by numbers; the T4 net from real wave vectors; the P/D of any fluid; stability of S_c beyond the card's and my growth rates; the literature list and searches; form 1c. L2 for the full equations. No flow simulated, no wall closure solved, no closed file opened, lines.md untouched.
Scripts: t4.py, t4b.py, p5.py, rest.py with logs; rerun/ (the card's own scripts). Worth another look: T4 if somebody builds twins that obey the renaming rule, or adds wave p+q; the 15% if P/n and P/D are derived for like-sized swirls.
