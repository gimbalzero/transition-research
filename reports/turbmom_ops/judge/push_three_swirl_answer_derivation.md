JUDGE REPORT  mode=DERIVATION  item=push/three-swirl-answer/page.md  commit=6916d1c9  (Gerhild)

# VERDICT: SOUND WITH LIMITS
The equations, factors and signs are right, and energy keeping is proved. But the printed reason for "one temperature" is wrong (its result stands), three sentences about what is dropped and how long four swirls live are wrong, "the solution ends" is the program's end, and the wall count leaves out the page's own frequency rule.

## Rulings
**1. Equations (1) to (4): right.** Own expansion, own code (`series.py`). Exact c-series from the moment equations, minus the pair closure's own c^4 (sums of exponentials), leaves what the triangle must supply:

| Trio averages at c^4 | needed | triangle, 201 frequencies |
|---|---|---|
| one trio | 0.000008 | 0.000008 |
| net of six, four trios | 0.001335, -0.004491, -0.000617, -0.004610 | 0.001335, -0.004492, -0.000617, -0.004610 |

So h is exact through c^4, first miss c^6. Eight triangles on the net, weight 1 each, signs plus. Seven leg patterns: right. uuu is zero only without a frequency cut: with a cut it is 10, 5, 2.5% of the largest triangle entry at ranges 7.9, 15.7, 31.4, and the program sets it to zero by hand.

**2. One functional: yes; the energy proof holds.** *(limits)* I redid the derivatives: the ring has weight 1, the one-trio graph 1/4. Stationarity gives (3), then (2). Two things carry the proof: one Γ_t per trio (one T_t for three legs), and N real only after summing over the trios of a swirl. One trio's ring part alone isn't real.
- *Several trios sharing legs:* harmless, it is what makes the sum real. *Averages of two different swirls not zero* (two spins, wall heights): D must be a matrix in swirls too; then it still holds.
- *Cut in frequency:* fails slightly, since a cut breaks causality (this explains 6e-4 falling to 2e-5). *Unequal corners or missing types:* fails, as the page says.

**3. "Dropped, one thing: crossed meetings": the formula is complete, the words are not.** *(decides the wording)* "All graphs of (3) with two or more loops" is a complete list. "Crossed" describes only the first (five vertices). The next order also drops a graph that is **not** crossed: the cube with one corner taken off (seven vertices, three loops), present even on one trio.
"At most four lines are crossed" holds for *bare* corners only. With one corner solved once, six lines can be cut in an allowed time order (`cuts.py`, order checked by hand). The solved equation has states of four, five, six and more swirls. That lifetimes come from (1) stands.
"No number is put in, an assumption is": honest, if the assumption is stated as a *choice of where to stop*, not as a physical law.

**4. One temperature: true, printed reason wrong.** *(decides that line)* Shifting û by du/dt leaves a term sum A_a (du_a/dt) u_b u_c / n_a over, which is no total derivative. The right change is u -> -u(-t), û -> û(-t) - u(-t)/F: the extra cubic term is sum A_a u_a u_b u_c = 0. It is linear, so the cut series keeps it: C = F(G + G*), E = F exactly, for one common F, any n, on the solution followed up from weak c, without a frequency cut.
The page quotes 2e-4 (at 0.8 c0). Its own `t9.log` has 2e-3 at 1.5 c0, same range, and 3e-2 at the first range.

**5. Possible averages: open. I found neither a failure nor a general proof.**
- *Weak coupling, all swirls fed:* C(w) > 0, because N is of order c² against 2nF. An unfed swirl's leading N is a sum of squares, so its energy starts positive.
- *Slow strong carrier:* here (1) to (3) become algebra. C(w) > 0 at eleven ratios of loss to carrying from 3 to 0.02 (`static.py`).
- *One trio, one unfed swirl, 25 random trios, seed 1, the page's program:* no negative N(w) at |w| < 7; smallest 5e-4 of its largest value (`neg.log`, screen-grade).
- *"The solution ends near c = 4.1 to 4.7" is not shown.* With small steps the same program goes on smoothly to c = 4.98 (65 frequencies) and 4.38 (129; the page's end was 4.108), where I stopped. No sign of a fold (`end.py`, `end20.py`). 4.7 is in no log, and `t5.log` breaks off at c = 4. The unfed trio was asked for c = 4 and stopped at 2.503; the page doesn't say so.

**6. Slow carrying: right, needs one condition.** *(limits)* The exact hand-down is independent of a uniform carrier because the speeds sum to zero; so also for Navier-Stokes. V² cancels *at lowest order in the trio's own coupling*, for any couplings, since the form is exact there. Beyond that not even V² need cancel: a carrier line joining opposite sides of a ring is the dropped crossed graph (seen by drawing it, not computed).
Growth, own algebra (`carry.py`; very slow carrier, weak own coupling; x = rms of k_j V over the trio's summed loss rate):

| x | 0.04 | 0.12 | 0.20 | 0.40 | 0.81 | 1.2 | 2.0 | 3.2 |
|---|---|---|---|---|---|---|---|---|
| Lost, full vertex | 0.004% | 0.2% | 1.1% | 6.4% | 22% | 35% | 53% | 68% |
| Lost, pairs | 0.5% | 4% | 10% | 25% | 47% | 60% | 73% | 82% |

It starts as x^4 (pairs x²) and most of the hand-down is lost for both when carrying is strong. The page's 20% and 46% fit. R1 (requirements) is broken as written.

**7. Cost: counts follow, but the wall is too cheap by the page's own rule.** *(limits)* `cost.py` uses 65 frequencies, while the book says quote nothing below 129 against 257. That is 8 to 64 times more: **2e12 to 2e13 core hours a round, about 12 to 13 powers over**, before asking for a wall's wider range of rates. The rest of the table is right to a power of ten, for 65 points.
*Reductions missed:* round symmetry and steady state are already used. Mirror symmetry of the channel gives perhaps a factor of ten. Random sampling of the loop sums needs no physical choice and lowers operations, but not the 7e15 stored bytes, which alone put it out of reach. I know none that closes the gap.

**8. Widest true sentences.**
> "Solving the three-swirl answer with one triangle gives a closed set of equations without any fitted number. It is exact through c^4, keeps energy, and gives one temperature under equal feeding. It stops the series at a chosen order. It breaks slow carrying from the fourth power of the carrier's speed on. Whether its averages are always possible isn't known. On three practice nets it was closer than whole-memory pairs on every twin."

**May not be said:** only crossed meetings are missing; four swirls at most; it obeys slow carrying to second order in general; the solution ends; averages are possible, or safe with an unfed swirl; anything about walls or fluids; that it is a law or first-principles.

## Corrections, in exact words
1. Section 1, "In words: *three swirls ... crossed order.*" -> "The first dropped graph has five vertices and is crossed; from seven vertices on, uncrossed ones are dropped too."
2. Section 1, "time reversal with û shifted by du/dt is linear" -> "time reversal, u -> -u(-t), û -> û(-t) - u(-t)/F, is linear". After "Computed: 2e-4 at the second range" add "at 0.8 c0; 2e-3 at 1.5 c0".
3. Section 1, "The proof fails if" -> "The proof needs no cut in frequency, and N summed over all trios of a swirl. It fails if".
4. Section 1, "(c up to 2.5)" -> "(c up to 2.5, where my follower stopped; c = 4 was asked for)".
5. Section 2, "at most four lines are crossed, and each line" -> "with bare corners at most four lines are crossed; with solved corners any number. Each line". And "So a four-swirl state lives" -> "So every such state lives".
6. Section 2, "**No number is put in, but an assumption is:** while the four live they are strangers, apart from what (3) builds up again." -> "**No number is put in, but a choice is:** we stop after one loop. No physical reason for stopping there is known."
7. Section 5, "**The solution ends** near c = 4.1 to 4.7 (memory about 0.2), while the pair closure still has one at 0.07. Whether that is a fold or my iteration isn't known." -> "My follower stopped near c = 4.1 to 4.2; with smaller steps the solution goes on to at least 4.98 (65 frequencies) and 4.38 (129)." Book, "Why one trio's solution ends near a memory of 0.2." -> strike.
8. Section 6, "The order V² cancels, as it must; later orders don't." -> "At lowest order in the trio's own coupling V² cancels; V^4 doesn't. For strong carrying most of the hand-down is lost, as with pairs." Book, "Only the first order in the carrier's energy cancels." -> add "and only at lowest order in the trio's own coupling".
9. Answer (d) and section 3: "about eleven powers of ten" -> "eleven powers of ten at 65 frequencies, twelve to thirteen at the 129 to 257 we ask for". Book likewise.

## Not checked
The page's table against own exact answers or an own full solver (I only compared the table with its logs: it agrees). Orders c^6 and up by computation. Nets with averages between swirls. Flores & Fouvry and the other papers. Timings. Accuracy on the 40 nets (the examiner's job). `verify_logs.py` not run (programs stored as .txt). My runs of the page's program are at 65 to 129 frequencies. No closed file opened, repository untouched, nothing refused, only my own processes stopped.
