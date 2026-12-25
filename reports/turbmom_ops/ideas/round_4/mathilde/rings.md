# Does the renaming rule fix the ring sum in a fluid? (Mathilde, 2026-12-25, paper only, unjudged)

**Answer in three lines**
1. **Not usefully.** The rule fixes one kind of ring exactly (minus half a square) and gives the full cancellation for stirrers much longer than the trio. For swirls of like size the left-over is as large as the rest.
2. The true weight of rings in the pair-average equation is not of the fixed kind, whatever the spectrum. So the rule can't replace the ring sum, and it sets no number. The 3/2 of my card doesn't carry over.
3. **As a way to a number, the road is closed** under the conditions of section 5. What survives is a check any ring-carrying form must pass, and one exact invariant.

Scripts: `rings.py`, `rings2.py`, `rings3.py`, `rings4.py`, each with its `.log`. Made-up fields; no flow solved or stepped.
*Over the limit:* `rings2.py` took 3 min 23 s, not about a minute. No box, slope or weak-shear number was computed.

## 1. The rule with real wave numbers and spins
Waves of definite spin: curl H = s|k| H, s = +1 or -1; signed wave number m = s|k|; u = sum of u_a H_a.

    du_a/dt = (1/2) sum f_abc (m_c - m_b) u_b u_c ,    f_abc = H_a . (H_b x H_c),   k_a + k_b + k_c = 0

For four waves with a + b + c + d = 0 the inner wave is fixed in each channel. Only its spin is summed:

    sum_s s|a+b| f(a,b,n) f(-n,c,d)  +  sum_s s|b+c| f(b,c,n) f(-n,a,d)  +  sum_s s|c+a| f(c,a,n) f(-n,b,d)  =  0

Checked on 200 random quartets with unequal sizes and random spins: 1.5e-13.

## 2. What it fixes
Take a trio (a,b,c). A ring runs round it through d, e, g: the couplings are f_ade, f_beg, f_cdg, with e = -(a+d) and d + g = a + b. Multiply the rule by f_cdg and by a weight W(d,g), and sum over spins:

    Ring[ m_e W(d,g) ]  +  Ring[ m_e' W(d,g) ], partner with d and g swapped  +  Square[ m_c W(d,g) ]  =  0        (1.4e-15)

So:
- **Fixed:** weight = m of one inner wave, once, times something that doesn't depend on that wave and is even under d <-> g. Then **Ring = -(1/2) Square**, for any wave numbers.
- **Not touched:** weights odd under d <-> g (the two rings cancel, 0 = 0), and weights in which m_e appears squared, not at all, or with the energy or lifetime of e.
- The square's outer wave c can also flip its spin; in a round field that part averages out.

This is the fluid form of the 3/2: with equal inertias every weight is of the fixed kind.

## 3. What the equations ask for
Rings first enter dE/dt at the fourth order in the couplings, from a Gaussian start. For one ring (six waves, four trios) I worked out the full weight P of  d⁴/dt⁴ sum_i h_i E_i  for arbitrary h_i, E_i, m_i:
- P has 1920 terms: products of four differences of m and three energies.
- **1692 of them have a wave that enters only through m, once.** That looks promising, but the evenness is missing.
- I asked by linear algebra whether P, after all relabellings of the ring, lies in the set the rule can remove, repeated use of the rule included. **It doesn't: 0.75 of its length stays.** A weight built from the rule leaves 0.000 in the same program.

*Meaning:* 0.75 depends on how one measures length among terms; that it isn't zero doesn't. The proof treats energies and test weights of the six waves as independent, so it covers arbitrary spectra. A special spectrum could do better by accident.

**Is the left-over small in a real field? No.**

| Test | Result |
|---|---|
| rings/squares in the 4th derivative, one-hump spectrum, energy handed past size 1/0.5, 1/1, 1/2 | +0.58 ± 0.10, +0.12 ± 0.08, +0.07 ± 0.06 |
| same, narrow band, 1/0.7, 1/1, 1/1.5 | +0.66 ± 0.28, +0.60 ± 0.24, +0.17 ± 0.10 |
| wide band | too noisy to use |
| one long stirrer, 10, 30, 100 times longer (exact carrying asks -1) | -0.91, -1.07, -1.03, each ± about 0.1 |

A fixed ratio would show as one number. It changes with the size looked at, by more than the noise for the one-hump field. Even the sign differs from the long-stirrer case. The last row is the control: the program finds the cancellation where it must.
*Caution:* a fourth derivative is a sum of terms of both signs, so these ratios show "not constant" and nothing about a settled flow.

**By size of the stirrer.** The fading of a trio's hand-down when all three members share one stirrer of size ratio r = |q|/|k|, over the fading from own pushes only (three trio shapes, size of the left-over):

| r | carried only | full action |
|---|---|---|
| 0.01 | 0.0001 to 0.0002 | 0.0001 to 0.0003 |
| 0.1 | 0.01 | 0.02 to 0.03 |
| 0.3 | 0.07 to 0.10 | 0.2 to 0.3 |
| **1** | **0.2 to 0.8** | **1.2 to 4.2** |
| 3 | 0.5 to 1.2 | 2.6 to 8.9 |

The left-over grows as r². At like sizes rings no longer cancel own losses; with the full action they often add to them. There is no small quantity to expand in.

## 4. Why: the invariant and the weight
**Exact.** Let one flow carry three vorticity-like fields w1, w2, w3. The volume they span, w1 . (w2 x w3), stays with the fluid. The change of its sum over space is zero to first order (4e-15), hence to all orders, for every flow. **This is the renaming rule.** So a trio average weighted by f alone never fades, whatever stirs it.
**But the energy hand-down isn't that volume.** Written in vorticity it carries the weight

    [ h_a (m_c - m_b) + h_b (m_a - m_c) + h_c (m_b - m_a) ] / ( m_a m_b m_c )

Stirring moves the trio to other wave numbers, where this weight differs. The fading of the hand-down *is* that difference. It is small for long stirrers and of order one for like sizes. And the volume itself says nothing for one flow with itself: w . (w x w) = 0.
**Second reason.** The rule is linear in products of two couplings, all at the same order. It holds no energy and no time, and it holds for couplings c f as well (the judge's point). So it can set ratios of coupling sums. It can never set a lifetime, and in pair closures the lifetime is the unknown. Couplings were never unknown: with given energies and times the ring sum can simply be computed, at the price of one more wave integral.

## 5. The pair-average equation at that order
T = average of three swirls, K = the genuine fourth-order part:

    dE_a/dt = sum A_abc T_abc - 2 nu k_a² E_a ,          A_abc = f_abc (m_c - m_b)
    dT/dt   = (A E E, three terms) - viscosity + A.K
    dK/dt   = (A E T, twelve terms) - viscosity                 <- fifth-order part dropped: the assumption that lets one stop

Putting K back into T gives own losses (squares) and shared pushes (rings).
- **Energy:** kept, because the sum of A over the three members is zero whatever T is. The fourth-order ring part and the square part each sum to zero over all waves separately (exactly, `rings4.log`). So replacing the fixed part by -1/2 of its square also keeps energy.
- **Possible averages: not guaranteed.** Dropping the next order is the step known to give negative energies in this family (Ogura 1963, from memory). The rule doesn't mend it: it says nothing about signs of energies.
- **What replacing would change:** some rings become squares; the rest must still be summed. *Which* part is called fixed is not unique, because the split of P needs a measure of length. That would be a new choice. No integral is saved.

**Conditions of the closing.** (i) The rule is used as stated, alone or repeated. (ii) Rings enter with the weights of the exact equations at the order where they first appear. (iii) Energies of the six waves are free. Not covered: the whole series of rings summed at once; special spectra; walls (the rule holds there, its sums were not done); rules joining four-wave groups with pressure.

## 6. What is left standing
1. **A free check for any form that carries rings.** Give every wave the energy of a long stirrer and look at the ratio: own losses and shared pushes must cancel, the left-over falling as r². The trio form's shared terms have this structure when all nine terms share one lifetime (already judged).
2. **An exact statement I had not seen here:** the triple volume doesn't fade. A closure in which each member fades by itself makes it fade.
3. For road (a) on the blackboard: rings may still matter; they must be *computed*, not deduced. That is the trio form or beyond, with its cost and its open lifetime.

**What I got wrong before.** On the card I called 3/2 "the only place where a symmetry fixes a number" and proposed the fluid sum as the next step. In the example equal inertias had removed the weight, and the weight is where the physics sits.
**Weakest point here:** the non-removal is shown at first ring order only, by one program with one built control. A second person should redo the membership test.
