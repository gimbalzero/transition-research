# Lines: a bridge between the two ends the equations force (Oddny, 29 December 2026)
**Pushed before any program.** Background: [next_rank.md](next_rank.md), E. A screen on made-up nets of four waves.

**The two ends.** du_i = (c N_i(u) - nu_i u_i) dt + noise that alone would hold wave i at F_i. With x = c²:
- *Weak:* E_i(x) = F_i + e1 x + e2 x² + ... , every e worked out exactly from the law.
- *Strong:* E_i -> theta* = sum(nu F)/sum(nu), the same for all waves, **if** exchange alone reaches the whole shell of equal energy. The law's own scaling says how: loss over exchange is 1/c, so E_i - theta* falls as 1/c = x^(-1/2). (How large that term is isn't known: it needs the lossless flow's own memory.)

**The bridge, no number in it.** g_i = ((E_i - theta*)/(F_i - theta*))² starts at 1, falls as 1/x, and has a known series. Take the ratio of polynomials [k-1/k] in x that has the series right up to x^(2k-1); then E_i = theta* + (F_i - theta*) sqrt(g_i). The square is what makes the ratio fall as 1/x; that is its reason.
**Beside it, always:** the plain ratio [k/k] of E_i itself; the bare guess "all energies equal theta*"; the bare guess "all F_i".

**Everything the answer can depend on:** (1) exchange, R = c² theta*/(mean nu)²; (2) how unequal the stirring is, S; (3) how unequal the losses are; (4) the pattern of couplings; (5) the number of waves. This test turns (1) with the rest held, at two S, and one net with an unstirred wave. (3) and (4) are held, (5) comes next if it passes.
**Nets.** Four waves, all four trios, couplings (times c/10) 123: 3, -13, 10; 124: 7, 4, -11; 134: -9, 2, 7; 234: 5, -12, 7. Losses 5, 1, 1, 2. F = (1, S, 1, 1): net A S = 4, net B S = 16; net C F = (1, 16, 1, 0), wave 4 unstirred.
**R** = .5, 2, 8, 32, 128. Orders: series to x^3, x^5, x^7, and x^9 if it can be had.
**Truth:** random paths, two steps, error under 1% in every energy, else the cell isn't counted.
**First control:** without loss or stirring, from three starts on one energy shell, time averages of each u_i² equal within 3%. If not, theta* isn't the strong end for this net: another net, before anything else.
**Second control:** at R = 128 and 512 the truth goes towards theta*.

| Outcome, at the highest order reached | Verdict |
|---|---|
| worst energy within 5% in every counted cell of A, B and C, and nowhere worse than at two orders lower by more than 1% | **goes on:** nets of six and eight waves, a judge first |
| worst energy off by more than 20% in any counted cell with R <= 32, or no real answer there (g < 0, or a pole) | **stops** in this form |
| between | can't tell: two more orders decide, else it stops |

A pass also has to beat the plain ratio's worst miss, or the strong end added nothing.
**Weak points, said beforehand.** (E_i - theta*) may change sign on the way; then the root fails. The weak series probably has no radius at all, since rare strong swirls sit in every average; ratios of polynomials can live with that, but nothing guarantees it. The published neighbour is Kraichnan's use of such ratios on turbulence series (1970, "Convergents to turbulence functions"; from memory, to be read). **And even a pass is far from a flow:** in a resolved flow the smallest swirls never reach the strong end (E, point 2).
**My guess:** the bridge does well in A, fails in C.
**Free choices.** Nets, R, orders, 5% and 20%. None changed after a number.
