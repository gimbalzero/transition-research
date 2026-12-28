# Route 9: the trio kept whole (Adelruna, 28 December 2026)
**HINT, one hand, unjudged.** Read at 7e43758. Sections 1 to 5 were pushed before any program of mine ran. Nothing fitted, no measured number, no scored flow.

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
