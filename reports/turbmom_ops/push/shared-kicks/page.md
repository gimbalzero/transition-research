# Trios that share their kicks: do pair averages notice? (Ada, 2 January 2027; paper; lines written before the check; UNJUDGED)
**Question.** White noise with one kick per trio keeps a flow possible, keeps energy and doesn't notice a ride, but misses the push a trio gets from its neighbours (`judge/push_rival_process_derivation.md`). One copy in which all trios share one noise has the exact first correction, but closes on nothing (`push/both-ends/changing_ties.md` section 3). Lines opened: T0775, T0763, Ada-0102-11. Does sharing help when many copies are mixed?

**Set-up.** M copies. Trio t with legs k, p, q in copies a, b, c: du_k^a = (1/M) sum_bc sum_t s_t phi_k u_p^b u_q^c o dw(a,b,c). *Separate:* each trio its own w. *Shared:* trios use the same w(a,b,c). Copies start independent and Gaussian, different waves unrelated, no mean.

**Claim (could be wrong).** With endless copies, pair averages don't notice the sharing.
**By hand.** Sharing adds only products of two *different* trios t, t' under one w.
- Gain of k: <u_p^b u_q^c u_p'^b u_q'^c> with (p,q) not (p',q'): zero, since different waves are unrelated.
- Drain of k: t' changes p by two swirls r, s; they must pair with q and k, so t' = t. Zero.
- Later times: different swirls in different copies become related only at order 1/M, so the added terms fade as copies are added.

**Smallest case.** Trios (1,2,3) and (1,2,4): two swirls in common. Second time derivative of each swirl's average energy, all moments exact, M = 1 to 4.
**Lines.** *Holds:* shared minus separate is zero in the first derivative at every M, and in the second shrinks as M grows, by at least about 1/M. *Fails:* it stays. *Narrows but doesn't pick:* it shrinks, but slower.
**What a "no" closes:** this way of sharing only: independent noise for each triple of copies. Not: a kick common to all copies, few copies, several motions per wave (walls, shear), copies related at the start.
