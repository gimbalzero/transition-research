# Route 9: the trio kept whole (Adelruna, 28 December 2026)
**JUDGED (Berthild, [report](../../judge/push_rival_whole_trio_derivation.md), whose wordings bind): SOUND WITH LIMITS; Q and Q0 are out. UNSOUND as worded: "from its parts: impossible" (it excludes only continuous rules made of open parts' memories at fixed places) and "the one door". Q0 is rival 10's set.** **The settled runs with more viscosity (section 7) and the last counts of check 4 came after the ruling: unjudged.**
**HINT, one hand, unjudged.** Read at 7e43758. Sections 1 to 5 were pushed before any program of mine ran (commit "derivation and lines before any run"); section 5 is unchanged since. Nothing fitted, no measured number, no scored flow.

**In six lines**
1. **Neither form is an equation.** Q fails check 3. Q0 passes 1 to 3 and the exact part of 4, and fails the kill test in all three cells: energies go negative, then it runs away.
2. A trio's loss and what neighbours hand it do come out of one exact term, V k4. That part of the wish is met: first correction right for any L, also for a trio whose own push is zero; a ride costs nothing.
3. What can't be had here is **the memory of the last group kept.** Three ways to close it were looked at; each fails, for a reason that can be named:
4. *from its parts:* impossible if a ride is harmless and the rule is continuous (section 2, by hand);
5. *"as long as the group it came from"* (B, Q): a group that has taken in a strongly damped swirl is given a long life it doesn't have, and then feeds. Moving up one floor moves the fault up one floor;
6. *left out* (Q0): right at weak exchange, nothing ends the foursome's memory at strong exchange.

## 0. The gap, and what broke before
What a trio loses, and what other trios hand to it, both from the equations, with a common ride harmless and no number put in.

| Earlier form | What broke | Different here |
|---|---|---|
| **W1** | foursome keeps its own bare motion, which is right at weak exchange; but the sea's answer and the push on pairs are left out, so the first correction is wrong; at strong exchange the memory grows | every way a trio can turn into a foursome and back is kept, the feeding ones too |
| **W2** | foursome lives on the pairs' legs, which count a ride as forgetting: the harm returns one floor up | no leg has a memory of its own; only groups whose waves sum to zero have one |
| **V** | one curve per swirl, a chosen average, linear motion counted twice; right at leading order only | no curve per swirl; linear motion enters once, on each leg of each group |
| **B** | foursome is given the losses of the trio it came from: 1 where 4/3 is exact; dead on real waves by the line set for it | a foursome moves and dies by its own four legs; its *further* disturbance is solved for |

## 1. Exact
Symbols. u_a: swirl amplitudes, real or wave by wave. du_a/dt = L_ab u_b + V_a,bc u_b u_c + white stirring; L: shear, lift, pressure, viscosity, no slip; V symmetric in b, c, energy kept: V_a,bc + V_b,ca + V_c,ab = 0. R_ab = <u_a u_b>. k_m: connected average of m swirls; k_3 = T, the trios. L_m: L acting on each of the m legs. Settled state.

Two moves only, drawn as a leg that forks:

    (V k_m+1)     : a leg's rate holds two swirls that both belong to the bigger group         group m+1 -> m   "merge"
    (P_m+1 y)     : a leg forks, one half is paired off (R) with another leg, 2 V_a,de R_dq y(e, rest)   m -> m+1   "split"

    0 = L_3 T   + S     + V k4                       S = 2 V R R on each leg                                  (1)
    0 = L_4 k4  + P_4 T + V k5                                                                                (2)
    0 = L_5 k5  + P_5 k4 + V(T,T) + V k6                                                                      (3)

Stirring and R's own balance sit in pair averages only. So for a trio: **loss and gain are both in V k4**, and P_4 T sums over *all* trios that can make the foursome, also for a trio whose own push S is zero.

## 2. Can a foursome's memory be put together from its parts? No
The wish behind W2, V, pairs and "legs": the memory M_g(a) of a group from memories of the swirls, couples and threes inside it.

**Statement.** Let F give the memory of a group with waves summing to zero from memories of its parts whose waves don't sum to zero. If a uniform Gaussian ride of any strength is harmless, and F is continuous (in integrals over age) where its inputs have died out, then F doesn't depend on its inputs at all.

*Proof.* A uniform ride of variance V² multiplies the memory of a part g by exp(-|K_g|² V² a²/2), K_g its waves' sum, not zero; the whole group's memory by 1. So F[M_g exp(-|K_g|²V²a²/2)] = F[M_g] for every V. Let V grow: every input goes to zero in the integral sense, at every age above 0. By continuity F[M_g] = F[0]. QED

- *Generic foursomes have no part that sums to zero* (nor have trios). So nothing inside them can be used.
- *The way round is to divide.* "Independent groups' memories multiply" and a harmless ride together suggest: rates of the logarithm add, ln M_4 = sum of threes - sum of couples + sum of singles. That is harmless, right at weak exchange, and discontinuous. It needs every open memory to stay above zero. A slaved swirl's own memory doesn't: exp(-n a) with a slow tail -x/n² of the other sign (x > 0 when its pushers are drained by it), so it passes zero at age about ln(n²/x)/n and the logarithm ends there. **So that form fails demand 3, by hand; not programmed.**
- *Not covered:* rules that also use groups with sum zero that are not parts (the trios a foursome was glued from); non-Gaussian rides; averaging over an explicit ride at the end.

So a foursome's memory must come from the foursome itself, from bigger groups, or from whole neighbours.

## 3. The form
**Q.** Assumption in words: *what disturbs a foursome (its fives) stays together as long as the foursome itself.*

    T  = Theta_3 S:    (-L_3 - V Theta_4 P_4) T = S                                                            (4)
    Theta_4 = ( -L_4 - V P_5 Theta_4 )^-1            k4 = Theta_4 P_4 T,   k5 = P_5 Theta_4 k4                 (5)
    0 = L R + R L^H + 2Q + W + W^H,    W = V T;       mean flow: nu U' - <uv> = given                          (6)

In age: M_4' = L_4 M_4 + int V P_5 M_4(a-s) M_4(s) ds, M_4(0) = 1, Theta_4 = int M_4. A solution of (5) counts only if this memory dies out; the test is that Theta_4(z), with z added to -L_4, can be followed from large z to 0.

**Q0, always run beside it.** Fives dropped: Theta_4 = (-L_4)^-1. No guess about fives except that they don't matter. Known relatives: O4 and F1 (`foursomes/`, `rings/inventor/`), here with a full L.

Nothing decides between them beforehand, so both are reported in every check and neither is preferred for its numbers.

**What is assumed.** (i) one settled state; (ii) the sentence above; (iii) V(T,T), two trios that meet and feed five, and k6 are left out.

## 4. Free choices
| Choice | Forced by |
|---|---|
| groups with wave sum zero only | uniform ride and section 2 |
| connected averages | independent groups have none; exact |
| own legs, full L, in L_4 | exact |
| all splits and merges kept, as one matrix | one loss per foursome is forced by the slow ride (`foursomes/`), neighbours' push by weak exchange |
| "as long as the foursome itself": ratio 1 | **nothing. Open gap.** B's number, moved up one floor |
| Theta_4 beside P_5, not another order | **nothing** |
| stop at fours | **nothing** but cost |
| V(T,T) left out | **nothing**; it is of the next order |
| which solution: followed up from weak exchange | **nothing** |

By rule 11 Q isn't a final equation as it stands. The question here is whether the kind passes at all.

**Memory kept:** linear motion of trios and foursomes in full, every partner at once. **Given up:** the five's own motion (Q), or the five (Q0).

## 5. Demands, on paper, and the lines
**1. Weak exchange.** Theta_4 -> (-L_4)^-1, the foursome's own four legs: (4) is then exact through the first correction, for any L.
**2. Ride.** A uniform mode r splits off leg j of any group with the factor i k_j.V; summed over the legs i (sum k).V = 0. So P puts nothing into groups that hold r, for one mode or many, whatever r's own time course.
**3. Feeding.** Losses are L's own, never read from an average, so feeding can't be taken for memory. Slaved swirl d (loss n large): T = V R R/n at leading order.
**4.** S = 0 when R = theta 1, so T = 0. One T serves three legs: energy trio by trio. Possible averages: **open**, no proof (F1's proof covers Q0 with diagonal losses, in another completion).

*Programs:* `q.py`, dense tensors for any L, V, R. Reused: nets, moments (`foursomes/programs/lib`, `ring`, `exact`), `trio-memory/programs/damped` for the control in 3.

| Check | Line, fixed now | Control that must fail |
|---|---|---|
| **1a** nets 11 to 15, given energies: coefficient of c³ in every T against the exact series | all within 1e-6 of the largest; also with energies changed so that one trio has S = 0 | B's rule (source trio's losses): off by more than 1e-2 |
| **1b** the same with a full, non-symmetric L and correlated R, exact from raw moments, order by order | 1e-6 | L_4 replaced by its diagonal: off by more than 1e-2 |
| **2** 2-D waves, own couplings, exchange strong (T moved by over 20% from weak); ride of 0, 1, 4 times rms, in 1, 2, 3 parts, own losses of the ride 0 and 5 | T moves by less than 1e-8 | V P_5 and V P_4 cut to "one swirl alone": moves by more than 10% |
| **3a** fed, unstirred swirl, c = .05, .1, .2: energy against moments | relative error falls at least as c^4 to the moments' accuracy, or stays below 1e-4 | F of `trio-memory` |
| **3b** slaved, unstirred swirl, loss 5, 25, 125, pushers' loss .1, three nets, c = .1 sqrt(loss): energy over exact | within 5% in all nine | F: a third to a half |
| **4** equal energies: T; energy trio by trio; 40 random nets at c = 1 and 3 for negative energies | 1e-12; 1e-12; count reported, no line since the proof is open | none for the count |

"No answer" counts as a failure in 1 to 3. Exact numbers at two cuts (moments to two degrees). The first failed check stops the work.

**Then the kill test as printed in the brief**, both forms, size 4, cells S, U, U unstirred, ride 0, 1, 4: out if stress is further from the draws than the pairs' (1.083, 1.116, 1.114) in two of three, moves by over 1% with the ride, or an energy goes negative. No answer in a cell counts as a miss. Two resolutions: the depth of (5) and the step.
**My expectation, before any run:** 1 to 4 pass for both. Q0 fails the kill test (exchange too weak or no settled answer). Q: I don't know.

**A limit seen beforehand.** Many weak, independent partners, no loss: then legs do forget separately and the memory is int G³. Any form that closes at a finite floor can only be near that. Numbers in section 6.

## 6. Results, in the order fixed

| Check | Q0 (fives dropped) | Q (fives last as long as the foursome) | Control |
|---|---|---|---|
| **1a** ten cases, c³ of T | 2e-15 | 4e-9 (read at small c) | B's rule off by .24 to .65 |
| **1b** full L, correlated R, three systems | 1e-13 | same term | diagonal L_4 off by .05 to .47 |
| trio with S = 0 | right in all five | right | |
| **2** ride² 1, 16; 1, 2, 3 parts; own loss 0 (1e-6), 5 | moves 1e-16 | moves 3e-15 | one swirl alone: .72, .93 |
| **3a** fed, unstirred, nets 11 to 14 | error falls as c^4 (powers 3.97 to 3.99 at the smallest c) | the same | not run |
| **3b** slaved swirl, nine cells | **.95 to 1.00** of exact | 1.00 to 1.02 in six, **no answer in three** | F: .25 to .28 |
| **4** equal energies, energy per trio | 0; 1e-17 | 0; 1e-17 | |
| 4, negative energies, two swirls unstirred, c = 1 / 3 (40 nets) | 0 / 1 (-1e-4 of the largest); no answer in 0 / 1 | 0 / 0; no answer in 5 / 10 | |

*3b in full* (Q0 over exact; loss 5, 25, 125): net 0: 1.00, 1.00, 1.00; net 1: .985, .972, .963; net 2: .978, .960, .952. Draws' error .2 to .5% on nets 1 and 2, about 1% on net 0. The last one is within the 5% line by .2 points, after more draws were added because the first ones (1.6% apart) couldn't tell. The miss grows with the exchange *among the pushers* (c over their loss: 2, 5, 11), not with the damping by itself.
*In 4* "no answer" means that following it up in c in ten steps stopped; I didn't look into each case.
*In 2 the test is weak:* the ride cancels while the matrices are put together, as section 5 says; what is tested is the program and the splitting. *3a:* the control named in section 5 wasn't run there. *1b, 3a:* the smaller c (.0125, .025) in 3a were added after the first run, to read the power.

**Q's failure in 3b, and why** (`why`, `why2`). It isn't my solver: the memory M_4 grows. For one kind of group (5) has an answer only while its feeding g (what fork and merge return, over loss²) is below 1/4.

| loss, net | 125, 1 | 25, 1 | 125, 0 | the six with an answer |
|---|---|---|---|---|
| g in Q, at full c | 1.71 | .34 | .27 | 0 to .07 |
| the same with the fives' own losses | .008 | .007 | .002 | .000 to .005 |

The foursomes concerned hold *no* damped swirl. A pusher forks into the damped swirl; that five dies at once (loss 125), but Q lets it live as long as its foursome (loss .4). So Q overrates it by about 125/.4, and what should be a trifle feeds. With the damped swirl's pull on its pushers held fixed, c² grows as its damping, so g does too. (That M_4 grows was tested by following Theta_4(z) along real z only.) **The same sentence at any floor M gives groups of M+1 the losses of M: the fault moves up, it doesn't go** (argument, shown for M = 4).
*A repair that follows from the equations?* Fives must carry their own legs, L_5, exactly. Then *their* further disturbance needs the sentence again, or is dropped. That is the ladder, which the record finds without a limit at the flow's own energies (`rungs/`). To say "own legs of the five times the further disturbance of the foursome" one must divide by the foursome's bare motion: section 2's trouble again. I stop Q here.

## 7. Kill test, Q0 (`flow`)
Size 4, committed cells and exact stresses; marched in time from R = .1, T = k4 = 0; 88 trios and 942 foursomes of signed waves with three motions each, nothing left out.

| | S | U .00005 | U unstirred |
|---|---|---|---|
| first negative energy at t =, step .1 / .05 | 14.60 / 14.55 | 14.70 / 14.70 | 14.70 / 14.70 |
| from ten times the energy, step .05 | 7.20 | not run | 7.20 |
| then | runs away by t = 21 | same | same |

- **Out by the brief's line, three cells of three.** The ride can't change that: it drops out of (1), (2) identically, so rides 1 and 4 weren't marched.
- Not a slip of the program: its five operators agree with the separate code of section 6 to 1e-15 on the smallest wave set with random R; the exchange makes no energy (3e-16). Against the exact flow from the same Gaussian start: at t = 1 stress .675, exact .671 +- .005; at t = 2 .866, exact .717 +- .005. **So by t = 2 (shear 1) the fives already matter by a fifth.**
- With more viscosity it settles: nu = .12, .08, .05 yes; .035 no (negative at 16.3); the cell has .02. Against settled exact draws (one run each, step .1 only, so screen-grade):

| viscosity | stress, Q0 | exact | miss | energy, Q0 | exact | miss |
|---|---|---|---|---|---|---|
| .08 | .0291 | .0297 +- .0001 | -2% | .453 | .463 +- .001 | -2% |
| .05 | .0731 | .0784 +- .0001 | -7% | 1.039 | 1.091 +- .002 | -5% |

  Close where exchange is weak, and worse as it grows: as a series cut short should be.
- *Not claimed:* that Q0 has no steady answer there. I marched, I didn't search for one. An answer that the form's own motion doesn't reach would need a reason to count.

## 8. Many weak independent partners (`legs`)
No loss, every leg alike, strength 1. Exact memory of a trio: area .7201. Closed by "as long as itself" at M legs, all orders of forking and merging counted:

| M | 3 (B) | 4 (Q) | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| area | .577 | .817 | .656 | .778 | .674 | .764 |

Too short, too long, in turn, closing in slowly from both sides. So the sentence *is* a numerical limit where legs are alike and damping plays no part; the slaved swirl is what breaks it.

## 9. What is left of the route
- **Kept:** (1), (2) and L_4 in full. Any later form that closes above foursomes can take them as they are: loss and gain apart from each other, exact at weak exchange for any L, harmless to a uniform ride.
- **Demand that fails:** none of checks 1, 2 and 4 stands in the way. Check 3 (the slaved swirl) excludes borrowed lifetimes; a flow's strong exchange excludes no lifetime; the ride excludes lifetimes made of parts.
- **The one door I see:** a group's further forgetting read from whole neighbours whose waves sum to zero, *added to its own legs' losses*. `foursomes/` has such a rule (glue). It isn't defined between walls, it counts a slow ride of finite size as forgetting, and it has unforced choices. I haven't tested it on this flow and don't recommend it.
- **Disagreement with the brief:** the ordered checks don't touch strong exchange. Q0, which passes them, is a cut series; the brief should ask for something at strong exchange before a flow is run, for instance the table of section 8 or the first negative energy on tiny nets.

**Cost.** Not counted afresh, since both forms are out. From the record (`foursomes/`, 20 motions a leg): 3e8 numbers for trios, 6e11 foursomes; a march would store them. Out of reach on that count, not recounted.

## 10. Not checked
A second hand; slow rides of finite size; walls; strain; a steady search for Q0; Q on the flow; the proof of section 2 for non-Gaussian rides; novelty of section 2 (no search made); `verify_logs.py` (it can't take .txt programs). Two programs of mine were wrong on the way: the first solver for (5) found only the answer smallest in size and reported "none" too often, and the first count in `legs` missed forks that merge out of order (its lines are still in the log, marked). Nothing refused, no closed file opened.

**Files:** `q` (forms), `check1`, `check2`, `check2b` (three parts), `own`, `check3a`, `c3a2`, `check3b`, `sharp`, `vals`, `why`, `why2`, `exist`, `exist2`, `check4`, `legs`, `flow`, `flowcheck`, `shortex`, `steadyex`; logs beside them. To run: drop `.txt`, put them beside `foursomes/programs/` (`lib`, `net`, `exact`), `trio-memory/programs/` (`damped`, `settle`, `fresh`) and, for `flow`, `many-waves`' `build` and `mw` in a folder `many-waves`.

---
## Lab book entry
### The trio kept whole (Adelruna, 28 December 2026)
**Question.** Can the memory of a whole trio, with the memory of its foursomes solved for, be a closed set that rides, feeds and keeps energy?
**Reasoning.** 0 = L_3 T + S + V k4, 0 = L_4 k4 + P_4 T + V k5 are exact; loss and gain are both in V k4. All hangs on V k5. (a) A foursome's memory from its open parts: a ride of growing strength sends every part's memory to zero and leaves the whole at 1, so a continuous rule must be constant. (b) Fives live as long as their foursome: Theta_4 = (-L_4 - V P_5 Theta_4)^-1. (c) Fives dropped.
**Outcome.** HINT, one hand. (b) has no answer beside a strongly damped swirl. (c) passes the checks on paper and tiny nets, then gives negative energies on the size 4 flow in all three cells.
**What broke.** "A disturbance lasts as long as the group it came from": wrong as soon as the new group holds a swirl that dies faster. "Right at weak exchange, rides, feeds: ready for a flow."
**What it taught.** (1) A group's lifetime can't be put together from parts that ride. (2) Own legs' losses must be exact at every floor, the last included. (3) Check strong exchange on tiny nets before a flow. (4) In this flow the fives matter by a fifth of the stress at t = 2 from a Gaussian start.
