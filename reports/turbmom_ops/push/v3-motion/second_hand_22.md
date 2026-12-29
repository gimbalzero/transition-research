# Equations cut to a set of waves: does a partner whose product is dropped stay in the loss of memory? (Ealhswith, for version 2.2, 29 December 2026)
**Independent second hand.** Read for this: `push/next-form/page.md` with its judged corrections, and of version 2.2 only page.md and lines.md at 341707f28 (16:14 UTC). Not read: anything of theirs after 16:50 UTC, or their judge's report. Paper plus a small program; unjudged.

## Answer
**It stays, but not as the page's h. On the fluid's own paths a dropped partner makes the swirl forget more, not less.**
Neither simple way is right for swirls read on true paths: dropping the partner altogether, or keeping its h from (5).
*Dropping it altogether* belongs to another reading: a swirl followed not on the fluid's paths but by the cut equations' own carrying (section 3). Either can be used. They are different memories, and one closure may not mix them.

## 1. Why
Take partner q, bent wave m = k + q outside the set. The cut equations drop the product, so the swirl k is neither bent nor carried by q. **The path still moves with all of u,** q's part included. In the full equations being carried and riding along cancel, and only the pressure loss h is left. Here nothing cancels: the path slides past a swirl that q doesn't carry.

## 2. The term, second order in the partners, any gradient, any age, with viscosity
Notation of the page; q and -q are two partner waves. c_q(r,t) = int_s^r dr' C_q(t,r') k(r'), the partner's speed at t with the path shift it has made by r. **For every q with k + q outside the set,** drop its parts of h, S_q and Z_q, and put into the answer

    P_k { - 1/2 < |k.eta_q(t)|² > G_k(t,s)  +  int_s^t dr c_q(r,t)* q(r)^T G_k(r,s) },      k.eta_q(t) = int_s^t dr k(r).u_q(r)

As a rate, first part: - Re[ k.c_q(t,t) ] G_k. It is the full loss by carrying. The second is the nudge's change of the path meeting the partner; for real averages it cancels between q and -q when both products are dropped, not otherwise.
**A second gap, from the same cause.** If k + q is kept and k - q isn't, (5) isn't complete for q either: + P_k (c_q + c_q*)(t,t) q^T G_k has to be added, which cancels only between q and -q. *Derived and checked without shear and viscosity only.* It is a relative of the judged correction to (7).

**Program** (`second_hand_22/check_cut.py`): one partner, the cut linear equations and the paths solved directly, averaged over the partner's phase, second-order part read off.
| Case | Miss of the rule |
|---|---|
| nothing dropped, no shear or viscosity: (5) alone, a control | 4e-10 |
| both products dropped: plain; viscosity .3; shear 1; shear 3; ages .4 and 1 | 7e-10 or less |
| the same with (5) kept instead (plain case) | 86% |
| the same with the partner left out | 100% |
| one dropped, one kept, with the unpaired term / without | 3e-10 / 7% |

My first rule had a sign wrong in the second part (missed by 45 to 110%); the program showed it, and the hand derivation gives the sign. That output is kept (`check_cut_first_wrong.out`).

**How large.** In the plain case, one partner of about k's size: loss .56 where the product is dropped, .32 where it is kept. As q becomes small, the kept one's loss goes to zero as q², the dropped one's stays (.50 at a tenth of the wave number): **a nearly uniform ride does harm at the edge of the set.** That is true of the cut equations themselves, which aren't the same for a moving observer there.

## 3. The two consistent ways
| | A: true paths | B: the cut equations' own carrying |
|---|---|---|
| Swirl read by | the fluid's path | undoing dw/dt = - cut[ (u.grad) w ] |
| Dropped partner | section 2 in place of its h, S, Z | gone altogether |
| Kept partner with its opposite dropped | the unpaired term | the same term (each bent wave stands by itself in the derivation) |
| Three swirls at one place and time | read the same on paths as at fixed places, so T needs no new term from the reading | cut carrying isn't carrying of products: the three aren't moved together, and T gets terms that G x G x G doesn't have |
| Uniform ride | felt at the edge, as in the cut equations | not felt, though the cut equations do feel it |

B's column is by hand, not run. **I'd take A:** it is what the page's words say ("everything is read on the moving fluid"), and T stays as it is. B is the page's equations with every sum over kept products only.
**So "leaky" and "not leaky" in 2.2's lines** (a path shifted by every partner in the net, or only by those that stay inside): as far as I can tell from the lines, the first keeps the pressure loss h of dropped partners, which is neither A nor B; the second is B, up to the unpaired term. I haven't looked into the program.

## 4. What follows, and what doesn't
- *Direction, for one partner:* A forgets faster at the edge than "leaky", which forgets faster than B. What that does to energy and stress on their nets I don't know.
- *Size:* it touches only waves that have a partner leading out of the set. On nets of 122 waves that is most of them; it fades as the net grows, for waves well inside.
- *Not a matter of nearness:* that one way lands closer to the draws chooses nothing.
- Full answers put in for bare ones: as open here as on the page. Beyond second order nothing is shown.
- When a wave leaves the moving net within a memory integral, a product changes from kept to dropped along the way. The derivation allows for it only with the switch taken inside the integrals; not worked out, and in shear it matters.
- *Not checked:* the unpaired term in shear and with viscosity; a sum over many partners by program (at second order they add); anything on T.

## 5. Set beside version 2.2's own answer (17:30 UTC; read after mine was sent)
Ermengild's page, section 3c at 3f1389b on `claude/kaneda-shear`: derived way B alone, then took A, because the three swirls' common memory needs it: for a slow large partner and one swirl of the trio at the edge, the cut equations keep the full loss k.c.k, which A gives and B doesn't. That is their count, not mine; it turns my "I'd take A" into a reason. **No disagreement.**
- *New on their page:* a bent swirl that leaves makes the answer jump by - P_k S_q, and what follows is the rule for dropped products. **Checked with my program,** without shear and viscosity (`second_hand_22/check_leaving.py`): the jump to 8e-10, the time after it to 3e-9. Their cases with shear, a leaving partner and an incoming wave I haven't repeated.
- *Signs, for whoever codes it:* the second part reads + c_q* q^T when the bent wave is k + q and - c_q q^T when it is k - q. The two pages say the same thing in the two labels.
- *Open for both:* two swirls of a trio at opposite edges (a cross term A misses); everything beyond second order. Unjudged on both sides.
