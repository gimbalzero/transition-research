JUDGE REPORT  mode=DERIVATION  item="fives at the edge of the possible"  commit=0210a5b4  (Wulfthryth)
VERDICT: UNSOUND as worded (answer points 2, 3 and 4). The core algebra of sections 1 to 3 is right.
The family that carries the "dial" breaks the staying-possible demand at one of the two kinds of edge the page lists, so it does not show that a choice is left between rules that are right at the edges.

RULINGS
1 Section 1: SOUND WITH LIMITS.   2 Section 2: (2) SOUND; "all the demand asks" UNSOUND.
3 Section 3 table: SOUND WITH LIMITS.   4 Section 4, general: SOUND WITH LIMITS (conditional).
5 Family: program and numbers SOUND; DIAL met by the letter; what it is said to show UNSOUND.
6 Yardstick: UNSOUND (not shown).   7 Exact flow far from edges: SOUND WITH LIMITS.
8 Section 5 and the answer: UNSOUND in width.   Section 6 lists: incomplete.

FINDINGS (most serious first; page = push/fives-at-edge/page.md)
1 [decides] The family is not right at the edge (page 14, 46-52). On the bound-swirl edges its fives send d<P^2>/dt below zero, with the trio's noise and losses included. I took lower averages from real laws with u_a = c u_b u_c (positive squares table), at coupling 1, through the program's own rate():
   k=0: 1870/5021, 1480/4967, 2479/4965 states negative (swirls 1,2,3)
   k=1: 1245/4895, 1130/4951, 1841/4964
   k=2: 1311/4913, 1218/4965, 1858/4924;  k=3: 1392/4912, 1299/4948, 1962/4894
   Control, with the fives taken from the law itself: none negative, and d equals the noise term to 7e-11.
   So k=1,2,3 are not members of "rules right at both ends". The page says the edges are "not obeyed" and "no answer came near them". That does not transfer the 3.4% to admissible rules: what obeying them would change inside is not known. lines.md:2 asks whether "that freedom" moves an answer; this run does not test it.
2 [decides] The trio has edges the table does not show, inside its own sign symmetry. By Hoelder, every law has T^4 <= F12 F23 F13. The averages R=(2,2,2), T=1, F_aa=20, F_ab=.8 pass every table test (squares least 1.2 > 0, bound-swirl distances .375) and are impossible (1 > .512). So the possible set's boundary runs through where the whole table is positive. Consequences: "Of the fives the demand asks only <P2 (B.grad P2)>" (page 29) and answer 2 ("one combination for each such P") hold for the table's edges only. At the others d<S>/dt >= 0 is also asked, and it involves fives. No rule or family on the page is shown right there. Section 1 (page 24) mentions Hilbert in general; section 3 and the answer never say it bites in this trio.
3 [decides] "Going inward needs a yardstick ... here strangers" (page 15) is not shown. Only one family is offered, and it was built with K0. No argument excludes a measure of nearness taken from the averages themselves: the bound-swirl distance 1 - T^2/(R_a F_bc), in the page's own table, is dimensionless and uses no strangers, and so is the squares table scaled by its own diagonal. What can be said: any measure of nearness is a choice, and K0 is one that nothing forces.
4 [limits] Answer 3 drops section 4's condition. "Inward a choice is left: a whole function" is stated flatly; page 37 says "if there is one rule ... That there is one isn't shown". The f h argument is correct for the two demands it names: f zero on every edge leaves edge values alone, and h of third order leaves the first order alone. A smooth f vanishing on the boundary exists abstractly. Not shown: an f or h built without a new yardstick or number, or one that keeps the other demands (uniform ride, a large partner, turned axes). "Right at both ends" must not be read as "right on every demand".
5 [limits] "Rare far events on it change the other fives at will" (page 23) is false under the condition the page states. Take P = u1^2 - c^2 (a squares edge, v a unit vector). The surface runs to infinity in every direction with P2=0, yet |u1|=c gives |<u1 u2^3 u3>| <= c <|u2^3 u3|>, bounded by fours. "Bounded, not fixed" survives. "Argued for general P, not for every P" does not tell the reader that an ordinary edge of the table is an exception. Answer 1's "and no others" carries no such caveat.
6 [limits] What the demand asks is one-sided. It is a bound on one combination, not a value; with several P it is positivity of a matrix, which involves a number for each pair (page 29-30). Answer 2's "one combination for each such P" contradicts section 2. In section 3's table "the same one" is the same combination, under >=, not the law's equation.
7 [limits] "All rules miss it by 6 to 23%" (page 52) means the four members k=0..3 only.
8 [limits] DIAL by the lines: k1 to k3 at coupling 1 = 3.4% of the exact T, over 2%. At coupling 1, k1 and k2 differ by only 0.9%, so there the word rests on k=3. At coupling 2 they differ by 3.6%, so the word survives without k=3. k=3's "none found" is a real fold: my arclength run turns at coupling 1.263, T = -.1419. The page does not say so, and I did not search for other branches at 2.
9 [limits] Section 5: "evening them out breaks the edges" and "the family above doesn't carry over" have no proof or run. They are claims, not results. "Answered on a trio by program" is too wide (findings 1, 2).
10 [limits] Choices missing from section 6 (rule 11), none forced: the split X = R_a T + S_a; reading each five as square times three (the bound edge uses another reading, pair times three); a power of the symmetrically scaled matrix, and that ordering; k in {1,2,3}; the signed power for negative eigenvalues; which settled answer counts (continuation from weak coupling); leaving out the bound and non-table edges. "Flat reading of 'smooth'" is not explained. Missing from "what my examples share": one set of couplings, losses and stirring; all swirls far from every edge; coupling up to 2; only one kind of edge obeyed.
11 [minor] "Checked by drawing a law on the first edge" (page 39) is an algebraic identity for u1 = c u2 u3 and tests nothing beyond it.
12 [minor] "Fixes the fives that contain P's pair part" (page 11) means combinations P2 w; for an empty swirl there is no pair part. The wording "grow as T/R_a times fours" (page 46) is muddled, though the content is right.
13 [minor] lines.md was committed 71 s before the page and log. The order is verified; whether the program had been run earlier cannot be checked. Nothing is claimed as blind.

WHAT I VERIFIED AS RIGHT
- (1), by Cauchy-Schwarz. Counts C(N+2,3) of C(N+4,5) for P2 not zero; 15/21 and 70/126 for an empty swirl.
- (2), including that the extra Ito term 2D<P d2P> vanishes; that drift terms vanish under any law; that an exchange-kept P2 asks nothing.
- Section 3: all three X_x = F_ax T/R_a; the demand's A_b X_c + A_c X_b; the squares row; strangers 3 R_a T against edge values 3 R_a T (x=a) and R_b T (x=b).
- Family: obeys every squares edge for k>0; has strangers' first order; k=0 is connected fives dropped.
- The program solves what lines.md states. My rerun (trio.py from claude/v4-mean-and-swirls) gives a log identical to fives.log.txt; table numbers match it. verify_logs.py not used (the script takes a folder argument).
- Section 7: exact T and the edge distances agree at D=16 and D=18, also at coupling 1.5 (squares .924, bound .974-.980). T^4/(F12 F23 F13) <= 6e-4, so the flow is far from finding 2's edge too.

SAFE WORDINGS
- "A table edge with no spread in P forces <P w>=0 on any law there: C(N+2,3) combinations of the C(N+4,5) fives for a general P. Staying inside the table asks only one-sided conditions on fewer of them."
- "The possible averages have further edges the table does not show, already for one trio."
- "If one smooth rule meets both the edge and near-stranger demands, many do. No such rule has been exhibited."
- "A family obeying the squares edges and strangers' first order, but not the bound-swirl demand, gives settled T differing by 3.4% of exact at coupling 1."
- "For this one all-stirred trio, up to coupling 2, the exact flow is far from the table's edges."

WHAT IT MAY NOT CLAIM
- That rules right at the edge and near strangers differ by over 3% in any flow, or that the dial has been shown to move an answer between admissible rules.
- That the table's edges are all that staying possible asks, for the trio or larger nets.
- That a strangers' yardstick, or an outside yardstick, is needed.
- That far events always free the other fives. That the question is answered for a trio or for five swirls.
- That edges are irrelevant to flows in general (unstirred members and the nets of six are nearer).
- Anything on form, real waves, shear or walls.

NOT CHECKED
The literature and Hilbert's theorem (from memory only); the archive search; "a sum of squares for one or two swirls" beyond the theorem's statement; the .25 of the nets of six (read from its page, not rerun); five-swirl symmetrisation; other settled branches; couplings between the printed ones except 1.5 and the continuation; whether the family meets the non-table edge demands. No closed file opened; no repository file changed.

MY CHECKS (seed 0; head = fives.py.txt up to "R0 = D/n")
Finding 1: a = swirl; m = 3..6 points with weights Dirichlet; u_b, u_c = exp(N(0,.6)); u_a = sign(A_a) exp(N(0,.6)) u_b u_c (sign symmetry implied); y = R, T, F from these; skip if edges(y)[0] < 1e-6; r = rate(y, 1.0*base, k); with c = R_a/T, d = dR_a - 2c dT + c^2 dF_bc; count d < -1e-9; 20000 draws per k.
