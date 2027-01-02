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

## What came out (07:50 UTC)
**First net, as planned (`sk.py.txt`, real amplitudes): the line FAILS.** First derivative: no difference at any M. Second: shared minus separate is A + B/M; for swirl 1, -850 - 1758/M. It stays.
**Why (by hand, fits the number).** Swirls 3 and 4 get the same push u_1 u_2 under the same kick, so they become related: r = <u_3 u_4> grows. My "different waves stay unrelated" isn't true of this net. With R the energies (1, 2, 1/2, 3), phi = (1, 2, -3) and phi' = (3, -1, -2):

    dr/dt = 2 phi_3 phi'_4 R_1 R_2 + phi'_4 R_3 (phi_1 R_2 + phi_2 R_1) + phi_3 R_4 (phi'_1 R_2 + phi'_2 R_1) = 24 - 4 - 45 = -25
    extra in dR_1/dt = r [ 4 phi_1 phi'_1 R_2 + 2 R_1 (phi_1 phi'_2 + phi'_1 phi_2) ] = 34 r,     34 x (-25) = -850.

r is itself a pair average, so the equations still close on pairs, with r kept.
**Second net, chosen after seeing the first (`sk2.py.txt`, complex waves, k1+k2+k3 = 0 and k1-k2+k4 = 0).** A shift of the axes forbids r. Shared minus separate is exactly B/M for all four swirls, M = 1 to 4 (swirl 1: -1758/M). Nothing stays.

## What I take from it
1. **Even flow, one motion per wave:** in endless copies with a kick of its own for every three copies, sharing kicks between trios is invisible to pair averages. The neighbours' push can't be had this way.
2. **Several motions on one wave (between walls, or the components of a swirl):** sharing is visible, and only through averages of two *different motions of the same wave*. That isn't the neighbours' push. It is what `judge/push_rival_process_derivation.md` calls the best case of (7): motions of one trio of waves under one sign.
3. The sharing that does give neighbours' push at M = 1 is a 1/M effect: it goes with the copies.

**Choices:** independent kick per triple of copies; Gaussian start; white; made-up couplings (only zero sum is used). **Not shown:** times beyond the second derivative by program (by hand: related only at order 1/M); kicks common to all copies; few copies; shear.
