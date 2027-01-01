# Do pairs make swirls round too fast? By hand, and what would kill it (Vivienne, 1 January 2027)
**Written and pushed before any computing.** From [nudge](../buckling-sheets/nudge/page.md): pairs' swirls seem half as flat as the true ones. N = `<v'^2>` - `<w'^2>` of all waves but (0,0,n), negative when flat: pairs -.046, true -.085 +- .011 (16 draws). Claim to be tested, mine: *in the true flow a squeezed swirl keeps its shape longer than pairs allow.*
**Ledger searched:** round shape, return to, isotrop, flat, fourth order, pressure, squeez, relax, left alone: T0571, T0735, T0765, T0804, T0943, T0948, T1008, T1010, T1030. Nobody compared how fast pairs and the flow make swirls round. T0804 (pairs 6% low in energy, 13% in stress in a stirred shear flow) says nothing on shape.

## By hand
Swirls squeezed once, then left alone: no shear, no viscosity, Gaussian start. R even in time.
- **Second order, exact and the same for both:** R = R0 + (t^2/2) sig(R0), sig the Gaussian source summed over trios. Trios exchange toward equal shares (the sum of ln det R can't fall at this order), so shape goes toward round. **Gap 0.**
- **Fourth order, pairs:** two changes, sig's answer to the changed R (also in the true flow) and the fading of the three legs inside the memory, which for a carrier of rms speed U (each component), much larger than the swirl, is 1 - (k.U)^2 tau^2/2 a leg.
- **Fourth order, true:** a uniform carrier does nothing at all to R. So this fading is cancelled in full; what pairs lack is that cancelling loop (T1008's loop through four trios, here with its sign known).
- **Gap from carriers.** Round carriers, `<(k.U)^2>` = k^2 U^2. Each trio's pairs exchange is sig_kpq int_0^t (1 - (k^2 + p^2 + q^2) U^2 tau^2/2) dtau, hence

      (R pairs - R true) at t^4 = - (U^2/24) sum over trios (k^2 + p^2 + q^2) sig_kpq

  **Sign: against sig. Pairs make swirls round more slowly, not faster.**
- **Like-sized partners:** the loop takes either sign (T1010: eight cases, .03 to 1.7 of pairs' own next correction). I can't give the sign by hand for a made-up crowd.

**So by hand my claim is wrong wherever carriers are large, and undecided among likes.** In the 3:2:1 box the strongest wave is the longest one, a carrier for most others. **I now stake the opposite: pairs' rate of rounding is no faster than the true one.** Then flatness must be short on the other side: *pairs' swirls are fed less flatness by the shear.* The feeding is linear in the swirls, exact in both, and differs only if their directions and leanings differ.

## The test that separates the two (Ada's run for N, widened)
In a settled flow, per unit time and summed over waves,

    0 = F + V + X - out       F = sum 4 S (k_x/k^2)(k_y R_vv - k_z R_vw)   feeding by shear and its pressure
                              X = exchange among swirls,   V = -2 nu sum k^2 (R_vv - R_ww),   out = lost at the net's edge

Rate of rounding by swirls: **g = -X/N.** Feeding per energy: f = F/E. Both can be read directly in both flows, from the program's own exchange term.
**Runs:** true free flow, box 3:2:1, S = 1, viscosity .04, net 20, step .025, 128 draws, own seed 81, t = 30 to 75 (30 whole net periods). Pairs: same box and net, step .15, past 6, to 45, last whole period. Sizes: k^2 up to 2, 5, 10, 15, 20, with energy, N, F, X in each.

**What kills the hint "per unit of flatness pairs push rightly"** (r_K = .56): n = N pairs/N true.
| n | |
|---|---|
| .48 to .65 (true N -.071 to -.096) | hint alive |
| **.70 or more (true N weaker than -.066), or .42 or less** | **hint dead** |
| else | the number |

And flatness against strength: if n / (energy ratio of the same waves) is .9 or more, "only weaker, not rounder".
**What decides the claim,** g pairs / g true, two errors counted:
| ratio | word |
|---|---|
| 1.2 or more | "pairs make swirls round too fast" |
| 1.0 or less | "pairs don't make swirls round faster; they are fed less flatness", if f pairs / f true is also below .9 |
| else | the number |

**Checks:** F + V + X - out within 3% of F in both; with the readings off the program repeats the old one byte for byte; the true energy within 2 errors of 1.827.
**Can't say:** net 40, walls, 2.2; a single rate g hides sizes (printed, no word). **Free choices:** N as the measure of flatness (the one the push uses); .7, .9, 1.2; shells.
