# Pairs around one real streak: corrected page (Vivienne, 1 January 2027)
> **Yardstick at s = .25, net 20, replaced 1 January 2027:** push -.125 +- .002 by all draws, not -.138; see [result.md](result.md).
Judged: derivation sound with limits, plan **cleared with conditions C1 to C9** (Seraphine, [gate](../../../judge/purist_1_around_a_streak_gate.md)). First version: [equations_1.md](equations_1.md). **No reading of the theory has been made.** A second program is to be written from this page alone (C7).

## 1. The claim, and what it no longer rests on
*Pairs take a streak for one more random swirl. Kept as the real thing it is, with pairs for the rest, the push and the brake on its roll come out better.* This could be wrong.

**Struck (C4):** "it obeys the turned shear, that is the reason to expect more push". True for very wide streaks, empty here: push over squeeze is 2 at net 20 and 6 at net 8. The number -.10 was a guess; by its own inputs it would have been -.076. **I give no new number.** What is left as a reason: a strong streak's pull on a swirl is exact, and being carried by it isn't counted as forgetting.
**Against it, from the record:** T0957 and T1031 (a twin with every trio of the waves (0,0,n) exact and random signs on the rest keeps .740 +- .021 of the roll, hardly more than the full twin's .713); `ada-day/page.md` section 9, which names this very idea and expects it to miss by about as much; T1030, T0945, T1000, T0834. *Taken back:* "the larger part lies between pairs and twin": in that flow most of the gap lies between flow and twin.

## 2. The flow and the averages
Box: kx = a/3, ky = b/2 - S t kx, kz = n (a, b, n whole numbers); S = 1, nu = .04. Waves with 0 < k^2 <= K at the moment are in the net (K = 8 or 20). A field is sum over waves u(k) e^(i k.x), u(-k) = u(k)*.
**Held:** the wave (0,0,+-1): along-stream speed a(z) = A **sin** z, A = s S, no cross speed. It is the same in every copy. (Sine: then every number below is real.)
**Column:** all heights n at the same (kx, ky). Averages given the streak: C(t,r) with parts C_nn'^ij = `< u_i(n,t) u_j(n',r)* >`, G(t,r) the mean answer, both full matrices in n and in the three parts.
K_n = (kx, ky(t), n), P_n = 1 - K_n K_n^T/K_n^2.

**Mean waves given the streak** (0,0,n): by half a wavelength's shift with x and y reversed, n = 2, 4 vanish. So only odd n >= 3: Ubar_n = (U_n, V_n, 0). **At K = 8 there are none.**

    (1)  dU_n/dt = - S V_n - nu n^2 U_n + F_n^x,      dV_n/dt = - nu n^2 V_n + F_n^y
         F_n^j = - i n  sum over all columns (both signs) and heights l of  < u_j(l) w(l - n)* >

**Linear motion** of a swirl in S y + a(z) + Ubar(z):

    (2)  (L u)_n = (- S v e_x + 2 K_n kx S v / K_n^2 - nu K_n^2 u)_n
                 - P_n (A/2) [ kx (u_(n-1) - u_(n+1)) + e_x (w_(n-1) + w_(n+1)) ]
                 - P_n sum_j [ i (kx U_j + ky V_j) u_(n-j) + i j (U_j e_x + V_j e_y) w_(n-j) ],     j = +-3, ...

**The quadratic term:** N_n^i = - i P_n^ia K_n^b sum_(p+q=k) sum_l u_p^a(n-l) u_q^b(l), all ordered pairs of columns; the held wave is in L and not here.

    (3)  dG(t,s)/dt = L G - int_s^t Sig(t,r) G(r,s) dr,      G(s,s) = P
    (4)  dC(t,s)/dt = L C - int_0^t Sig(t,r) C(r,s) dr + int_0^s D(t,r) G(s,r)^T dr          (t > s)
    (4') dC(t,t)/dt = L C + X + transpose,    X = - int_0^t Sig(t,r) C(r,t) dr + int_0^t D(t,r) G(t,r)^T dr
    (5)  Sig_nn'^ie(t,r) = P_n^ia K_n^b(t) sum_(p+q=k) sum_(l,l') [ xy = ab and ba ]
              { C_p^xf(l,l') G_q^yf(m,m') K_q^e(m',r)  +  C_p^xd(l,l') K_q^d(m',r) G_q^ye(m,m') },      m = n-l, m' = n'-l'
         D_nn'^ij(t,r) = P_n^ia K_n^b(t) P_n'^jc K_n'^d(r) sum_(p+q=k) sum_(l,l')
              { C_p^ac(l,l') C_q^bd(m,m') + C_p^ad(l,l') C_q^bc(m,m') }

With A = 0 all is diagonal in n and this is `ada-day/box321/pairs4` without the wave (0,0,1).
**Start:** C(0,0) = .0166667 P for k^2 <= 3.2, no mean waves. **Edge:** a height that enters the net starts with C = 0, G = P; one that leaves is dropped.

**The roll as a passive wave (C3).** The wave (0,0,+-1) has no spread and drives nobody. For the brake a nudge v is put on it; it moves by what the swirls do to it, the streak still held: (3) for the column (0,0) with the heights n = +-1 added in their y-part only. The exact runs nudge with a phase drawn at random against the streak; their mean is the part G_11^yy (the part that joins n = 1 to n = -1 drops out). *In the sums (5) for all others this G isn't used.*

## 3. Readings
- **E:** energy of all waves but those with kx = ky = 0. **N:** `<v'^2> - <w'^2>` of the same.
- **Push per slope:** M = 2 `<v'w'>`_1 S/(k A), `<v'w'>`_1 = sum over all columns and heights of C_(l,l-1)^yz.
- **Brake:** g = 1/int_0^8 G_11^yy(t, t-tau) e^(-tau/2) dtau - 1/2 - .04.
- Averaged over a net period (1.5). Printed beside: push per E, the part out of phase, E by size, mean waves (C8).

**True values** (exact held runs; errors about .003):
| net | s | E | push | brake | N |
|---|---|---|---|---|---|
| 8 | 0 | .744 | | .110 | -.017 |
| 8 | .25 | .877 | -.115 | .122 | -.019 |
| 20 | 0 | .767 | | | -.061 |
| 20 | .25 | .876 | -.138 | .119 | -.070 |
| 20 | .5; .75 | 1.112; 1.446 | -.131; -.129 | .157; .201 | -.096; -.119 |

## 4. Rules of the run
- **Settled (C1):** E, push and brake change by less than 1% between two windows of 9 time units and by less than 2% over the last 30. Otherwise "no settled state found up to t = ...", and no ratio.
- **Companion (C2):** the same program at s = 0 with ordinary pairs' push and brake on the passive wave, beside every ratio. Known from the gate: at net 8 it starves (.18 and falling at t = 156, true .74). Then equal times are compared and called that.
- **Nets (C5):** net 8 gives no word and can veto none: "the theory against the exact net-8 flow". **The one word falls at net 20, s = .25:** either the failing one or "go on". Success needs all three slopes. Two errors of the true value and the closure's own step and past errors must lie wholly inside a row.

| push / true | E / true | wording (Seraphine's) |
|---|---|---|
| .85 to 1.15 | .9 to 1.1 | "In this cut flow, with the longest streak held, pairs about that streak give the swirls' energy and their push on the roll within 15%" (all slopes) |
| .85 or more | below .9 | "the push is right in size with too weak swirls; push per energy is too large by ..." |
| **.65 or less, s = .25** | | **"this form, pairs about a held streak, doesn't mend the push at net 20"** |
| else | | the numbers |

- **Brake:** within 15% at each slope and .75/.25 above 1.35. No word of its own, and it can't rescue a missed push.
- **Checks before a settled push is read (C6):** s = 0 against pairs4 to 1e-8; exchange off against exact linear motion, s = .75; cosine against sine; energy account with the streak's work; lowest average; one check with the mean waves alive (n = 3); second order in time with the streak on; half step and longer past on the settled state, 2%.
- **Second program (C7):** from this page alone, by somebody who hasn't seen the first.

**Not said, whatever comes:** that the route or the claim is dead; anything of a living streak; that the turned shear explains it; that it is new (Kraichnan 1964, Frederiksen: pairs about a real mean flow that depends on place); net 8 as a second confirmation.
**Choices:** the streak as the one real wave; pairs for the rest; the net; start; how long it runs. *No choice:* from which known flow it is looked at (answers.md, section 2, upheld).
