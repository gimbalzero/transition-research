JUDGE REPORT (Plectrud)  mode=DERIVATION  item=push/whole-answer/page.md (Ada-0101-23)  commit=b34c8960

VERDICT: **UNSOUND as written, core right.** Nothing here is ready to freeze; the page predicts no number.
One sentence: the exact energy account and the "whole answer" hold once a line the page leaves out is put in, but the F of section 2 gives a **negative energy** from possible starts, by hand, by program and with real Navier-Stokes waves, so the page's own kill line 2 is met.

Marks: [H] my algebra, [K] my program, [R] read, [M] memory. Programs, outputs and lines written before the runs are in /tmp/claude-0/s/755704392552/scratchpad/judge_whole/: lines.txt, whole.py/.txt, more.py/.txt, ns.py/.txt.

| Question | Ruling |
|---|---|
| 1. Energy from b -> b + e(t) a | upheld, exact at every moment, but not for an F[C, G] with D = 2 dF/dC as written |
| 1. Ride, turning | ride upheld for a laid-on ride; turning only for a round net **and a round kept set** |
| 2. F, factors, payment | upheld with the bb line added; no double counting; pairs themselves are lost wherever a trio has two kept waves |
| 3. Table | K says nothing new; P right; R right in order, reason incomplete |
| 4. Section 3 | the iteration doesn't end, that is all; "don't come together" not shown |
| 5. Negative energies | **settled: no, they aren't kept positive** (from possible starts) |
| 6. Cost | fair per round; "hours" for the whole work is too low |

FINDINGS

1. **[decides] Negative energies.** What each outcome would mean was written first (lines.txt).
   *By hand.* Waves q, r, s start Gaussian and filled; m = q+r+s and the partners p1 = r+s, p2 = q+s, p3 = q+r start empty. Let Xi be the product of the two corners on the path to m through p_i. At leading order, unit energies, <m^2> is t^4/4 times:

   | | |
   |---|---|
   | truth | (X1+X2+X3)^2 |
   | pairs | X1^2+X2^2+X3^2 |
   | this F, p1 kept | truth **- 2 X2 X3** |

   The cross terms are T0948's loop over four trios. F holds only the loops with exactly one kept line. The loop through p2 and p3 has none, so it is missing, and what is left is no square. Lowest possible: -.414 of pairs' value.
   *By program.* All of F solved in real time on seven real modes and six trios, corners summing to zero, X = (-1.5, 1, 1):

   | | truth | pairs | F, p1 kept |
   |---|---|---|---|
   | <m^2> at t = .5, step .025 | .0017 (drawn copies, step .031) | +.0448 | **-.0131** |
   | the same, step .05 | | +.0427 | -.0134 |
   | <m^2>/t^4 at t = .1, 16 steps (by hand -.4375; 1.0625) | | .923 | -.377 |

   It stays negative with the empty modes filled to .3% and 1% of a full one, not at 3%.
   *With real waves.* Navier-Stokes corners, random q, r, s and polarisations, p1 the largest wave of the seven: negative in 16 of 1400 cases, lowest -.26 of pairs' value [K, leading order only].
   *Limits.* This is for starts with nearly empty waves. A settled flow wasn't tried. With all seven modes alive (six random energies .1 to 1, 14 random nets, t = .6) none went negative.
   *Where it sits.* In a **crowd** wave. The kept wave's own energy stayed positive in every run. Its kicks matrix was very slightly negative (-2e-5 against 1.6e-2, zero start).

2. **[decides] F[C, G] with D = 2 dF/dC is wrong, and not by a factor.** In F2 the derivative by C holds G(t,s)G(s,t), which is zero by causality [H; K: exactly 0]. Kicks come from the derivative by a third line, B = <b b>, set to zero afterwards. The energy argument needs it too: b -> b + e a turns B = 0 into e(G + G^T). An F of C and G alone isn't even closed under the change. Lab book repeats F[C, G].

3. **[holds] With B put in, section 1's energy claim is right.** Shifting gives, at each time alone, the sum over all waves of (Sigma C + D G^T)(t,t) = 0. [H]
   - K: F unchanged to 12 digits under shifts of .3 and 1 on made-up lines. Sum of <force x swirl> 1e-17 against single terms of 1e-2, at every step, with full two-time memory. Brakes and kicks checked against finite differences of F to 9 digits. The acausal part is exactly 0, so the answers are causal.
   - Conditions the page doesn't state: each corner local in time; all three legs of a trio in the net *and* carrying b; a jump of 1 in the answer at equal times, no corner closed on itself; Gaussian start; for waves, b turned opposite to a. A trio may be missing, but only as a whole.
   - It covers swirl on swirl only. It is an account of the sum and says nothing of the sign of any one energy (finding 1).

4. **[holds] Factors and payment.** W.P/2 with one kept line gives pairs' exchange once. The one-rung loop comes with 1/4, the same as 6 of the tetrahedron's 1/24. The marked kept line prevents double counting. [H] dF/dW gives the crowd's whole first-order mean answer and the scatter of its stress, the latter through B. [H]
   - dF/d(crowd line) must include the change of the exchange kernel inside P. Left out, energy is made: 3.3e-3 against terms of 1.9e-2 (half that at half the step, per step as the terms are) [K]. The page says "the other derivative", which includes it, but never names this part.

5. **[decides] Two or more kept waves.** As written, F2 holds only crowd trios and P only crowd lines.
   - A trio with two or three kept waves is then missing altogether, **also its ordinary pairs part**. The page owns this in brackets. Energy still closes, as whole trios drop out.
   - Not owned: a *picture* can hold two kept lines though no *trio* does. In finding 1's net such loops drop out as well. <m^2>/t^4 by hand, truth .0625: none kept 1.0625, p1 -.4375, p1 and p2 .8125, all three 1.0625, that is pairs again.
   - So section 3's test ("add waves one by one, the answer must stop moving") isn't defined for this F. With every wave kept no crowd trio is left and nothing is exchanged. Kill line 3 is met on this net too, at leading order.

6. **[limits] R.** "To first order in the kept wave's energy only" can be read two ways. Brake and kicks are whole at *zeroth* order in W; the push W.P is whole at first order, wrong at second. The reason given (P's kernel is F2's, the crowd obeys F) is right but incomplete: a laid-on wave also changes the crowd's trade with *other* kept waves, an error of the order of their energy. [H] Nothing says W is small; a streak is the wave for which it isn't. Turning also needs the conditions ruled in the last report (one settled state, endless fluid, wide slow wave). And a fixed kept set isn't round: turning the axes moves a kept wave off the set, so F isn't unchanged. "Turning all axes" in section 1 doesn't say so.

7. **[limits] K.** In stock.md K means real kicks of full size on a real streak. Here the streak is an average, and "yes, on average" is met by plain pairs as well. The row shows no gain over pairs.

8. **[decides the wording] T0720 is cited for something it doesn't show.** "The first correction alone is known to fail (T0720)": that entry is about version 2.1's next one-time form with C = G R on paths, not the loop over four trios. Its judge names as one cause that trios are treated as strangers, nearly the opposite. No entry I was given shows that the full loop goes negative. In finding 1 at t^4 *all* the loops together give a square; *part* of them fails.

9. **[limits] "No model of real swirls is behind it."** True of F as it stands. But dF/dW alone, on a crowd obeying F2, is what one real wave feels from very many randomly coupled crowds, each coupled to it weakly [H, not computed]. What has no model is the payers' share at full size. The page mixes the two.

10. **[decides the wording] Section 3.** Shown: adding the missing change gives a new F whose change is missing again. Not shown: that no F closes on itself. P is already an endless sum held by finite equations, so "never ends" doesn't by itself mean "no closed finite set". The next sentence ("an argument about this construction, no proof for every closure") is fair; the bold one goes further, and the ledger's "taught" repeats it with "by this road" but without "no proof". The electron parallel is from memory and marked for checking; I remember the same [M].

11. **[limits] "The demand is sharp only for waves much wider than their swirls", so a border might be harmless.** That holds for turning. The judged statement is that pairs leave brakes and kicks frozen for waves of *any* width, and the missing loop isn't small in a crowd of many corners (T1010: .03 to 1.7). In finding 1 the border decides the sign of an energy.

12. **[limits] Is it nearer the truth than pairs?** Not in general. 14 random nets, t = .6, p1 kept, summed miss over seven energies: F nearer in 7, pairs in 7; nearly equal in most. One net, one time, one step: a hint only.

13. **[limits] Cost.** (kept) x (paces) x (tens) per round is a fair count. Say 5 kept waves, 100 paces, 30 repeats, 3 sweeps each: 45,000 sweeps, half a day *per round* at one second a sweep. Rounds (18 to 30 for pairs) aren't in "work for hours": that makes days to weeks. Left out: the change ties wave p to K-p, so mirror and parity savings go; both orders of ages; the scatter part; and in a sheared box nothing is steady, so paces don't separate.

14. **[limits] Hidden choices.** Owned: F2, one kept line, which waves. Not owned: the pictures with two kept lines (5); kept waves known by averages only, where stock.md asked for real ones; a Gaussian start; the rungs taken from crowd trios only. "P with pairs' own exchange: forced by whole" is right for a crowd obeying F2, and this crowd doesn't. "No number, no cut in age": right. No fitted number found, no sign of a choice made by a result.

15. [minor] "Energy is safe" reads as "energies are fine"; only the sum is. "What is the smallest equation that doesn't": smallest isn't shown. Kill line 1 can't fail for an F built this way; it tests a program, not the idea. The page's status line, "nothing computed" and "unjudged" are honest.

MAY BE SAID
- "If all brakes, kicks and the payers' share are derivatives of one scalar of closed pictures with whole trio-corners, in the three lines <aa>, <ab>, <bb>, then swirls on swirls make no energy, exactly and at every moment. A judge's seven-mode program confirms it to rounding."
- "With one kept wave, this F gives that wave the first-order answer of a pairs crowd with brakes and kicks changing, and the crowd pays exactly."
- "This F gives negative energies in crowd waves from some possible starts with nearly empty waves, because it holds the loops with one kept line and drops the others. Pairs and the truth don't."
- "Adding the missing change gives a new scalar whose change is missing again."

MAY NOT BE SAID
- That D = 2 dF/dC, or that F[C, G] without the <bb> line gives the kicks.
- "Energies never negative: not known"; that T0720 shows the first correction beyond pairs to fail.
- That it is nearer the flow than pairs, or that K is a gain over pairs.
- That turning holds exactly for a fixed set of kept waves, or that the answer is whole for a strong streak.
- That whole answers, no energy made and a closed finite set *can't* come together.
- That adding waves one by one tests the border, for this F.
- That every scalar of this kind, or every whole answer, gives negative energies: only this F was shown to.
- "Work for hours" without "per round".

NOT CHECKED: a settled, fed flow; shear, mean flow or viscosity in the toy; whether negative energies appear once all waves are alive for long; the whole answer compared by program with a crowd under a laid-on wave (algebra only); the many-crowds model of finding 9; two kept waves by program; real waves beyond leading order; cost by timing; literature; the branch files behind T0948 and T1010 (ledger lines only); tools/verify_logs.py (the item has no script). Steps: one halving for the main negative value; none for finding 12.
Limits kept, with two remarks: my first run used about three cores for 30 s (numpy's threads) before I set one. Two long tool outputs were cut; the system saved one copy outside my folder, which I didn't open. Nothing written outside my folder, nothing committed.

Ledger: change Ada-0101-23. tested: "Paper; then a judge's seven-mode net with all of F solved in real time, one wave kept." outcome: failed. cause: this form only. judged: "with limits" (Plectrud: unsound as written, core right). why: "shown, by hand and program: F holds the loops over four trios with exactly one kept line and drops the rest, so the energy of a crowd wave is no square: truth less 2 X2 X3 at t^4." happened: "Energy account exact to rounding at every moment (needs the <bb> line; D isn't 2 dF/dC). <m^2> at t = .5: -.013; pairs +.045; truth +.002. Negative too in 16 of 1400 random Navier-Stokes triples at leading order. 14 random nets with all modes alive: none negative, nearer than pairs in 7." taught: "One scalar makes the sum of energies safe, not each energy. Part of the loops can be worse than none; at t^4 all together give a square. Keeping more waves one by one leads back to pairs on this net, so it doesn't test the border." open: "A settled flow; pictures with two and more kept lines; a whole answer that stays a square; whether any scalar closes on itself; cost." proof: the stored judge report. reason_checked: in full. Related: T0948, T1008, T1010, Ada-0101-22; T0720 is about another form.
