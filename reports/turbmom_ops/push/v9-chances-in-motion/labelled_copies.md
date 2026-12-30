# Can a crowd of copies hold the loop and forget the longer rings? On paper (Oddny, 30 December 2026)
**UNJUDGED.** Asked for in [next_form.md](next_form.md); Ada's yes 03:56 UTC, paper only. Counting program: [labels.py.txt](labels.py.txt), [log](labels.log.txt). No flow is solved.

**In short.** The idea isn't mine: it is Kraichnan's of 1961, who left open whether such a crowd exists. **By the short proof in section 3 it doesn't:** in a crowd of real copies, all trios sharing one pattern of coupling, keeping the loop at full weight forces the crossed ring of six to stay at full weight too, and in the end the crowd is separate copies of the flow itself. On *six waves alone* labels can do it. A crowd with corner labels exists for any flow, but holds only *half* the loop, every flat ring with it, and I know no closed equation for it.

## 1. What is in print ([search by Vigdis](../../prior_art_reports/loop_in_a_crowd_before.md); Kraichnan 1961 read in full by her, the rest in part or by abstract)
- *Kraichnan 1961, J. Math. Phys. 2, 124, sections 6 and 7:* copies whose couplings have random phases with chosen correlations; every closed ring gets a weight. **Pairs plus exactly the bare loop:** shown impossible there, on a random oscillator (its answer grows without bound where |G| <= 1 must hold). **His second model:** weight 1 for every ring that shrinks to pairs when loops are contracted, 0 for all others. That is the pair equation with *solved corners*. He found no couplings that do it and no proof that it is safe.
- *Our own record:* the push [dressed-corner](../dressed-corner/page.md) solved that same equation on the size 4 flows (judged, "no decision"): it closed about .3 of the pairs' miss, and as much on sign-scrambled twins.
- *Gauthier, Brachet and Fournier 1981* (abstract as quoted by a search page, not opened): on a cubic test equation solved corners stay possible over a larger but still finite range than pairs.
- *Crowded models elsewhere* (random tensors, spin glasses, many-component flows): their limits lose the loop. Rating of my idea: N0, known.

## 2. Labels that work, and where
Give each wave a label pair, one label for each end of its arrow, 1 to N; a trio couples only copies whose labels meet at its three corners. A free corner is summed over N labels.
**On one tetrahedron, six waves: yes.** Every trio can be given one cyclic order so that the four faces agree (program, B: no contradiction). With coupling² = 1/N the pair bubble has weight 1, the loop 1, the crossed six 0. These are the labels Ada asked for.
**In a flow: only half.** There one trio lies in many fours, which ask for opposite orders: 224 fours of 18 trios already contradict each other (B, plane, waves up to 2.3), and so on every lattice tried. A real, mirror-blind coupling holds both orders alike, coupling² = 1/(2N). Counted exactly:

| ring | N to infinity |
|---|---|
| pair bubble | 1 |
| the loop (four corners) | **1/2** |
| two loops in one (prism, six) | 1/4 |
| crossed six (K3,3) | 0 |
| cube, eight, holds no loop | 1/8, *not 0* |

It is a crowd of flows whose velocities are N x N matrices. It is safe by construction and keeps energy. But rings that aren't made of loops stay, so solved corners aren't its equation.

## 3. Why full weight is impossible (exact, for any N)
**Setting.** N real copies of every wave; every trio couples them by one real tensor J_abc, the same in any order of a, b, c (each copy's equation is symmetric in its two inputs, and energy is conserved trio by trio). Same loss for each copy: sum_bc J_abc J_ebc = 1 if a = e, else 0. Then pairs have weight 1. Write M_a for the symmetric matrix J_a.., and |X|² = tr X X^T. So sum_a M_a² = 1 and sum_a |M_a|² = N.
- Weight of the loop: k4 = (1/N) sum_ab tr(M_a M_b M_a M_b). Weight of the crossed six: k33 = (1/N) sum_abc tr(M_a M_b M_c M_a M_b M_c).
- **(1)** sum_ab |M_a M_b - M_b M_a|² = 2 N (1 - k4). *So k4 <= 1, and k4 = 1 only if all M commute.*
- **(2)** In k33 swap the neighbours M_c M_a. What is left is sum_b |F(M_b)|², with F(X) = sum_a M_a X M_a; since sum_b tr(M_b F(M_b)) = N k4 and sum_b |M_b|² = N, it is at least N k4².
- **(3)** The price of the swap is sum_ac tr([M_c, M_a] F(M_c M_a)). F never lengthens a matrix (sum_a M_a² = 1), and sum_ac |M_c M_a|² = N, so by (1) it is at most N sqrt(2(1 - k4)).

    k33 >= k4² - sqrt(2 (1 - k4)).

**So as k4 goes to 1, k33 goes to 1, however many copies.** Kraichnan's second model asks for k4 = 1 and k33 = 0. In this setting no crowd has them, nor comes near: above k4 = .80 the crossed six can't be 0. *At k4 = 1 exactly* the M commute, can be made diagonal together, and J falls apart into N separate flows: the crowd is the flow.
Checked on 15 random tensors up to N = 12: the bound holds in all, by .22 or more.
**What the setting leaves out:** a tensor that differs from trio to trio. On six waves that is just the way out (one cyclic order per trio). For a flow, section 2 shows only that *corner labels* can't use it, and version 4's count (`push/v4-mean-and-swirls/true_fours.md` on branch claude/v4-mean-and-swirls) that *signs* can't. That nothing can is not proved.

## 4. Ada's two traps
1. *"True fours make the crowd the flow":* with labels as well, in the setting of section 3.
2. *"What does your crowd hold that dressed-corner didn't?"* **Nothing:** Kraichnan's second model is that equation. The corner-label crowd holds different things, half the loop and the cube, and has no closed equation that I know.

**Cost.** Solved corners need, for each trio, a table over two ages; near walls also over three heights. Pairs need one age and two heights per wave. That isn't an equation for walls.

## 5. What follows
- **Stop** the search for a crowd that vouches for "pairs plus loop". By my own first question it fails on paper; whether the idea is dead is for the judge, not me.
- *Not shown:* that solved corners give negative energies. Only that no crowd of this kind promises they don't.
- *Still true:* the loop is missing from pairs and doesn't fade ([crowd_result.md](crowd_result.md)).
- *What broke:* my belief that rings can be kept or dropped one by one. A loop kept at full weight means that the order of couplings doesn't matter, and that keeps the rest.
- **Choices:** real copies; one tensor for all trios; the same loss for each copy.
