# Gain kept apart from loss (Mildred, rival 10, 28 December 2026)
**HINT, one hand, unjudged. Derivation and [lines](lines.md) pushed before any program ran; results follow.**

## Before starting: what broke, and what is different here
- *Rival 7:* one rate per wave, from the total balance of <u xi>. Gain sat inside the loss, so a fed swirl seemed to remember. Weak exchange failed at leading order.
- *Rival 8:* one positive number times the trio's own push. The neighbours' push was missing, and how long the foursomes last was a free number r.
- *Here:* what a trio loses and what it is handed are two terms, each written out from the equations for averages of four at one time. Nothing is a rate per swirl.

## 1. Exact
du/dt = L u + A(u,u) + white stirring 2S. Indices hold wave and motion; A_ajk = A_akj; u.A(u,u) = 0. R = <uu>, T = <uuu>, Q = connected average of four, P5 of five, all at one time, means zero.

    dR_ab/dt   = [L R]_ab + A_ajk T_jkb + (a<->b) + 2S_ab                                                    (1)
    dT_abc/dt  = sum over legs a of { L_aj T_jbc + 2 A_ajk R_jb R_kc + A_ajk Q_jkbc }                         (2)
    dQ_abcd/dt = sum over legs a of { L_aj Q_jbcd + 2 A_ajk [R_jb T_kcd + R_jc T_kbd + R_jd T_kbc] + A_ajk P5_jkbcd }   (3)

**The two accounts of a trio.** The push of fours, A_ajk Q_jkbc, is sorted by how the four was born:

- **loss:** born when j or k itself split and one part paired off with the other, k or j. Leg a went out and came back; b and c only looked on. Rate matrix on leg a.
- **handed over:** all other births. A bystander took part, so another trio, or the same trio through two legs, pays in.

This sorting doesn't depend on the basis: it names lines, not entries.

**A. At weak exchange both are forced.** In a settled state P5 enters (3) two orders later, so Q is its births over the foursome's own four losses, the judged term. The neighbours' push stands beside the loss with the *same* foursome memory.

**B. Neither account alone is blind to a common ride; only their sum is.** Give all swirls a uniform V. The fours (V,a,b,c) last Th:

    loss = -Th sum_a (k_a.V)² T,     handed = -2 Th sum_{a<b} (k_a.V)(k_b.V) T,     sum = -Th ((k_a+k_b+k_c).V)² T = 0     (4)

So the brief's wish, two accounts *each* read from averages that don't feel a ride, can't be had with the sorting that weak exchange forces. One may instead call "loss" only the net return to the same trio. That is blind to a uniform ride, but not to a slow wave d: its handing over goes to the trio shifted by d, so the net return jumps from 0 to Th k²V² as soon as d isn't zero. The sum has no jump.
**C. The sum is blind only if all births of one foursome share one memory** (known for a slow wave: `../foursomes/page.md`).

## 2. A closed set
Leave P5 out of (3). *In words, and it could be wrong:* **what five swirls share never acts back on four.** (1) to (3) are then closed, hold no number, and both accounts come from averages at one time.
*Not new as a set:* on nets it is O4 (`../foursomes/`) and the ladder cut after rung four (`../rungs/`). Sorting it into accounts, waves with a ride, and starts were not tried there.
