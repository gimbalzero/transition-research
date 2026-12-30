# A swirl moved by a loss and a noise, both with memory (Hallveig, version 10, 30 December 2026)
**Result: NO FORM. HINT, one hand, unjudged.** Ada's question: a real process that isn't copies; each swirl moved by a loss with memory and a noise with memory, both from averages. What must the noise know to carry the loop, and does it stay a possible noise at strong exchange? On paper, with one small check ([gain.py.txt](gain.py.txt), [log](gain.log.txt), under two minutes). No run, nothing fitted.

**In short**
1. *What the noise must know:* **from whom each pusher has its energy, and since when.** The loop is two pushes on one swirl that are related because both pushers were fed by the same strangers. Energies and lifetimes of single swirls don't hold that.
2. *Does it stay possible?* **The noise can, at any strength,** if it is written as a square of what strangers make. That way is known in the theory of electrons.
3. *What stops it:* **the bill.** The square adds a push the equations don't have at that order. Somebody in the trio must pay for it, and nothing says who. Energies are then no longer safe, or a free function comes in.
4. By the way: the exact first correction, read at given energies, gives an empty swirl **less than nothing** in some cases, at any strength however weak. So a rule that only reads present energies and is exact there (E6) can't keep every start possible (E7).

## 1. The process
    du_k/dt = - N_k u_k - int_0^t eta_k(t,s) u_k(s) ds + f_k(t),      F_k(t,s) = <f_k(t) f_k(s)>,      E_k(t) = int int G_k F_k G_k

G_k is the answer of this line, f_k independent from swirl to swirl. *Possible energies need only F_k to be a covariance* (int int a F a >= 0 for all a). Pairs: F_k = 2 c² sum A² C_p C_q, possible as a product of two covariances.

**A process of this kind is no achievement by itself.** Any settled flow has one: with its own C and G, F(w) = C(w)/|G(w)|² >= 0 at every frequency w. The question is only whether F can be *read from averages*.

## 2. What carries the loop
Push on k: f_k = c sum over trios A u_p u_q. Write each swirl as its own stranger v plus what strangers fed it, u_p = v_p + c G A v v + ..., and sort by how many strangers appear:

    f_k = (two strangers: c A v v + c³ B v v) + (three strangers: c² D v v v) + ...
    F_k = c² |A|² + 2 c⁴ A.B + c⁴ |D|² + ...                                                            (1)

- **|D|² holds the shares and part of the loop.** k is pushed by 1.2 and by 3.4; 1 was fed by 3.5, and 4 by 2.5. Both pushes are made of 2, 3, 5. Squared: each push with itself (the energy that 1 and 4 were fed) and the two with each other (the loop).
- **A.B is the rest of the loop:** a pair that pushes k was handed over from another pair by a partner.

So the noise must know, for each pair of pushers, *which strangers it holds and for how long.* That is an average of four swirls at two times, <u_p u_q(t) u_p' u_q'(s)>, less its strangers' part. One can write it out from C and G, as in (1), at the price of one more sum over partners; the knowledge itself can't be left out.

## 3. The check: energies alone aren't enough
Tiny net as above, swirls 0, 1 and 4 empty, 2, 3, 5 stirred, 400 random nets, exact expansion.

| | |
|---|---|
| pairs' push on 0 | 0 in all |
| first correction at given energies, g4 | **negative in 121 of 400** |
| g4 plus what 1 and 4 bring once they hold what they were fed | positive in all 400 (must be: it is the true gain) |

With 1 and 4 empty the loop is there and the shares that outweigh it aren't. A real flow never shows this: if 1 is empty just now, it can't be related to 3.5. A rule that reads present energies doesn't know. *Near relative, judged:* `push/possible-averages` (no rule is possible from every start, right in weak settled flow and regular). *What this adds:* pairs are harmless in this case; it is the loop at order c⁴ that asks for the shares. *First line wrong:* I had written g4 >= 0 here; the program said no, and that is the finding.

With only 0 empty, the sum cut at c⁴ turns negative in 343 of 400 nets, from c = .25 at the earliest, half of them by 1.6.

*In a march with whole memory* the trouble of the table doesn't arise by this route: starting from strangers, E_1 holds what 1 was fed, as long as 1's own noise is a sum of squares that includes it.

## 4. Possible at any strength: the square
Cut (1) not by orders but by strangers:

    F_k = |c A + c³ B|² + c⁴ |D|²                                                                         (2)

A covariance at any strength, by its shape. It has the whole of (1), so the first correction of the noise is exact, and it adds c⁶ |B|², the least that makes the first bracket a square. **Known:** the same step mends negative spectra of electrons beyond pairs ([Stefanucci and others 2014](https://arxiv.org/abs/1408.6163), abstract only). For fluids, [Krommes 1996](https://www.osti.gov/biblio/283825), abstract only, adds a non-Gaussian part to the pairs' noise and gets averages up to four; not read further.

## 5. The bill
**Energy.** What k gains in trio (k,p,q) is A_k T, and p and q get A_p T and A_q T with the same T; A_k + A_p + A_q = 0 (E2).
- *Pairs:* the T from k's push is A_k E_p E_q theta. So p pays in proportion to its own energy: a loss, and an empty swirl pays nothing. That is why the pairs' process is safe.
- *With the added c⁶ |B|²:* k gets it through trio (k,p',q') while the energy was handed over from (p,q). So p' pays A_p' T with a T that holds E_p E_q and not E_p'. **An empty p' is charged.** That isn't a loss any more, and no positive noise on p' covers it by itself.
- *In the flow* this doesn't happen, since T is one average of three real swirls: if p' is empty, T is zero. The noise in section 1 is independent of the payer's state; that is what it has forgotten.
- *Ways to spare the empty:* charge p' by a function that fades as E_p' does, or send the bill to p and q, which are in another trio (against E2). The first is a free function, the second breaks a demand. Squares for the payers in turn give new bills one order up, and so on.

I have no proof that every such process fails. I have no form whose bill is forced.

**The ride (E1).** Noise and answer are averaged apart, F and G each fading with the ride. To order V² the first correction repairs what pairs get wrong; a noise cut at three strangers doesn't beyond that. Reading on paths would take the uniform ride out, and is Kaneda's step, not this one. *By hand, by order; not worked out.*

## 6. Why this isn't one of the four in the record
| Page | Its square or noise | Here |
|---|---|---|
| `rival-square` | square of the root of the *one-time* probability; divides by the slaved swirl's energy and starves it | square of the *push, over two times,* in powers of the energies; no division, so a slaved swirl's first push is the pairs', which is right |
| `rival-process` | white signs, one number per trio | memory kept, no signs |
| form P | a force with itself, read from the exact law; carrying counts | what the force is made of |
| form C, birth by birth | trios' births, no process | a process, one line per swirl |

It ends near `rival-square` all the same: **possible by a square, wrong or free in who pays.**

## 7. Three cases by hand
| Case | (2) with pairs' payment for the rest |
|---|---|
| Strongly damped swirl | first push right, exact as the damping grows: its own loss outruns what it hands back |
| Group that is only fed | in a march right as in section 3; at given energies charged wrongly |
| Slow uneven ride | not met beyond V² |

## 8. Choices
| Choice | Forced by |
|---|---|
| f independent from swirl to swirl | **nothing;** it is the question's setting, and section 5 says it is what breaks |
| cut at three strangers | **nothing;** the least that has the whole first correction |
| smallest square | **nothing** |
| who pays | **nothing: the open gap** |

## 9. Not checked
(2) by program; dressed C and G in (1) (what is already inside C must not be counted twice); that the bill does turn an energy negative in a solved case; the ride beyond V²; walls, shear, cost (at least one more sum over partners than pairs, at two times). Papers by abstract only; no novelty claimed.

## 10. Entry for the lab book (Ada enters it)
*Question.* Can a loss and a noise with memory, one line per swirl, carry the loop and stay possible? *Reasoning.* The loop is the relation between two pushes whose pushers were fed by the same strangers; squares of what strangers make are possible at any strength. *Outcome.* No form; HINT. *What broke:* that a possible noise is enough. The swirl that pays doesn't know its bill. *What it taught:* the danger isn't the noise but the payer: a payer safe from its bill has to be tied to the push it pays for, and a noise independent of it isn't. At given energies the exact first correction can take from an empty swirl; so E6 and E7 can't both be read on one rule of present energies.
