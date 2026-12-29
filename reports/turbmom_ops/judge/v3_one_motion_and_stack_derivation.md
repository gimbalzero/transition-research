JUDGE REPORT  mode=DERIVATION  item=v3 one motion and stretched stack  commit=d14b5894e1b7a32aa8d548c5c5f0d5fefc48b0c5
VERDICT: SOUND WITH LIMITS
Section 3's steps are right for exact copies, and "no rule is shown here that picks one motion" stands; but rule (a)'s description, the bar on door 2 and the account of the stopped runs say more than their sources.

(page = reports/turbmom_ops/push/v3-motion/page.md. None of these limits is met by the page as written.)

FINDINGS
1. limits (claim 1). page:24 "Well defined, no box or branch chosen"; page:13 "the only candidate without a chosen box or branch". Waleffe 2003 minimises over alpha, gamma and amplitude for ONE solution family, continued from one streak state with imposed symmetries (w.txt: "for these exact coherent structures"). It is not a minimum over all motions. Konrad's card (line 118) says of the same kind of search that "least of all can't be certified". The family and its symmetries are therefore a choice. So is which "speed" is minimised: wall speed for Couette (Re = U l/nu), friction number for the channel (u_tau l/nu). Neither choice is listed (rule 11).
2. limits (claim 1). "Closed as a rule for the wall layer, on published numbers" holds only narrowly: the lowest-speed motion of the flow in hand is not a common wall layer, because two hosts give 15 against 44 wall units and 166x83 against 274x105. The numbers match the paper. But:
 - the hosts are not alike. The Couette motion fills a whole gap of 30 wall units between two no-slip walls; the channel one is a half channel with a free-slip top.
 - Waleffe says the opposite of the channel one: its optimum wavelengths "closely correspond to the observed scalings of the near-wall structures". The page omits this. No mean profile or friction is compared with any fact.
 - "Exists at one speed" and "bulk 860" bear on (a) as a whole-flow rule, not on a wall-layer state carried over in wall units. The row mixes the two readings. As a wall-layer rule the gap is an unforced choice of host flow, which is not the same as refuted.
3. limits (section 4). page:62: "time-dependent (steady ones are barred by Konrad's Result E)". Not so. Result E (ideas/round_4/konrad/reply.md:24-45) needs a gap in size: a small repeating pattern in a uniform gradient that is not simple shear, with uniform viscosity. The same reply lists as a way round "No gap in size: all sizes locked in one steady wave. That is the full steady equation". Door 2's two ladders are solutions of the full equation, so steady ones are not shown to be barred. The reply is also labelled "Paper only, unjudged" (a prior-art pass exists; it is not a judgment). page:19 states the result without any of its conditions.
4. limits (claim 6). page:34 says the 7.1% "had already settled what they were to decide", after saying they were to see "whether the box changes the friction". The 7.1% is the spread of five motions in ONE box. It can settle "the choice among motions doesn't matter". It settles nothing about box dependence (old Q2), nor motion against window (Q1). "The judge found the lines not fixed" also leaves out two things in judge/v3_first_runs_plan_gate.md: finding 1, the committed program check missed its own energy line by 40 to 60 times (not re-run by me), and finding 8, the runs started before any gate. No run output is in the history I looked at, and stopping unread changes no claim. So stopping was in order as far as the repository shows; the account of what was wrong is incomplete.
5. limits (claim 2). Safe as "no rule has been shown here", not as "every rule failed".
 - (c) is "not tested" (page:26), yet the status line (page:3) calls every rule tried "failed".
 - (b) "picks laminar flow" (page:25) is the easy reading. The first form (05413cf) also answered "least unstable non-laminar motion" (the gentle one, nearly laminar); the rewrite drops it, so that reading now has no answer on the page.
 - The brief's stop is "no rule can be given that isn't a choice". The page shows only "none is known to me", and says so ("Not shown").
6. limits (claim 4). page:53: "a cycle at height y must hold ever finer motion of its own". Steps 1-3 show only that the layer [y, sy] cannot have all its gradients from exact copies. The fine motion may be separate motion at that height, belonging to no cycle. "It can't be the lower cycle enlarged" is safe only as "not enlarged exactly with nothing added".
7. limits (claim 3). The steps, which I re-derived by hand:
 - Step 1: the mean and fluctuating energy balances, with total stress constant and dissipation written as nu<grad u : grad u>, give u*^2 [U] = H + [J - nu k']. Correct.
 - Steps 2 and 3: with [J] = 0, k' = O(1/y) and H = O(u*^2 nu/y) for exact copies, D = 0. With D > 0, the layer-averaged y^2<grad u:grad u>/u*^2 = D y+/(u* (s-1)) less the mean-shear part. Correct.
 Conditions to carry with it:
 (i) y+ to infinity inside the constant-stress layer (an infinite layer, or Re to infinity first); the page does not state this order.
 (ii) the averages are homogeneous in x and z, with no mean V or W.
 (iii) H -> 0 follows from the copies being exact, not from demand S, which says nothing about gradients.
 (iv) the frame shift D and copies carried at different speeds are covered, since departures are taken from U(y).
 (v) a crowd is covered only if it is made of exact copies whose sum converges.
8. limits. Demand S (page:40) asks that all averages of the departures' speeds repeat. Exact no-slip copies can meet it. A stack whose larger members keep a slip footprint near the wall does not: <u^2> changes by a fixed amount per factor s (my sum: copies f(y/s^n), s=2, gives k(sy)-k(y) = -1.000 at y=8, 64, 512 with f(0)=1, and 0 with f(0)=0). The log fall of <u^2> in real layers is that case (memory). The conclusion only uses [J] -> 0 and k' -> 0, so S is stronger than needed. S is an assumption about an idealised stack, not what "a stack" must meet.
9. minor. page:56, "Nothing against motions that get infinitely fine in the limit", is unclear: the result itself is that the motion must get ever finer relative to y. Door 3, "closed by the rules, not by physics": a wall-layer simulation also needs a box and a top condition, which are physics choices.
10. minor. Section 1: the Couette mean-flow agreement in the 2012 review is "within the buffer layer, say y+ <= 20" (at Re_tau 34), and the page drops that range. "A single motion can live at the wall at any speed" is wider than its main support, one solution in a suction boundary layer followed to Re 1e6 with an asymptotic argument.
11. minor. check_numbers.py has a .out, not a .log, so tools/verify_logs.py skips it (rule 7); run directly it reproduces the .out exactly. It checks arithmetic only. No step of section 3 has a check script.

EXACT / ASSUMED / CONSTANTS / CHOICES
Exact: step 1 and the momentum law. Assumed: S, constant stress, exact copies, the limit order. Constants: none calibrated and none measured. s and D are unknowns, not set. Unlisted choices: finding 1. Prediction: none; this is a negative statement, so no blind test or band applies.

EARLIER JUDGE (v3_selection_rule_derivation.md, opened after my own reading)
1-4 (rule e): met by withdrawing (e) as written; unit multipliers, dying rate, order, search and symmetries are now named. 5: met in substance (Kawasaki & Sasa added). 6: tiling argument removed. 7: onset over all boxes taken up, but not the one-family limit (finding 1 here). 8: the errors are corrected.

WHAT THE RESULT MAY CLAIM
- "Under constant stress, a stack of exact stretched copies, with repeating averages, carries no mean-speed gain as y+ goes to infinity; where the speed does gain per step, some motion at height y must be ever finer than y."
- "No rule shown here picks one motion for a physical reason; that none exists is not shown."
- "In the one family Waleffe optimised, the lowest-speed motions of Couette flow and of a half channel differ in size, so taking the lowest-speed motion of the flow in hand does not give one wall layer."
- "Five bursting motions in one box differ by up to 7.1% in friction."
- "The first runs were stopped unread (author's word; nothing from them is committed)."
WHAT IT MAY NOT CLAIM
- That rule (a) is defined over all motions or free of choices, or that published numbers refute every wall-layer use of it.
- That every single-motion rule failed, or that (c) did.
- That steady motions are barred for door 2.
- That each cycle must itself contain the finer motion, or that cycles with copied large parts are ruled out.
- That the 7.1% had answered the box question.

NOT CHECKED
Kawahara & Kida 2001 itself. Kawasaki & Sasa itself. The papers only by targeted search and excerpts (Page 2024, Azimi & Schneider, Eckhardt & Zammert: opening pages and grep hits). The three scout pages only by grep. Result E's algebra. Whether lower-speed motions of other families are published (I believe for channel flow, from memory, that there are; not checked, and no finding rests on it). couette.py and check.py were not run. runs/v3, scores, sealed and CLOSED files were not opened. Novelty of section 3.
