# What a trio feels of one partner, by the partner's size (Oddny, 30 December 2026)
**UNJUDGED.** Ada's question, 07:10 UTC: K + L has no reading in it; written as one sum over partners, does it show by itself which part of a partner's action the trio feels? By hand, with a quick check: [weight.py.txt](weight.py.txt), [log](weight.log.txt), under a minute of machine time. No lines were written; screen-grade. First order beyond pairs, second moments held, no mean flow, loss k².

**In short.** At both ends yes, in the middle no.
- **Partner much larger than the trio (size s in wave number, s -> 0): the trio feels its gradient, squared.** Weight proportional to s². Its speed drops out altogether.
- **Partner much smaller (s -> infinity): the trio feels one common viscosity.** Each partner adds U/(5 s²), the same for all three legs, whatever the trio and the spectrum. The loop drops out.
- **Partner of the trio's own size: no law of size alone.** The weight changes sign with the trio and with the spectrum of the others.

## 1. What is taken
K and L are sums of terms with three energies. The *weight* w(s) is the change of K + L when one more partner of size s is there, per unit of its energy, averaged over its directions, the other energies as they are; read along P, over P. (Terms where two partners' energies meet are counted once for each.)

## 2. By hand
**Large, s -> 0.** Over the trio's life the partner is a nearly steady flow, V + A.x + ... The uniform part V moves the three waves with factors that multiply to 1, for each V: no term of order s⁰, whatever its law. The mixed term V times A is odd in the partner's wave and averages out over q and -q. What is left is <A A>, that is s² U: the trio strained and turned by a gradient that hardly changes while it lives. So

    w(s) = a s²,    a depends on the trio, its losses, and the slope of the spectrum around its waves (straining moves waves across it).

Plain pairs hold K alone: that starts at order s⁰, the full speed squared.

**Small, s -> infinity, loss k².** The partners forget at 2 s², fast against the trio. On a leg they act as a loss at once, k² times U/(5 s²) per partner and unit energy (an average over directions, .1998 by quadrature). *Between two legs* they do nothing at this order: a corrected coupling at a size much larger than the partners must again respect a uniform ride, so it can't change. With loss k² the three legs' losses add up to N, and the added ones to N U/(5 s²); since P goes as 1/N,

    w(s) = - 1/(5 s²)      for every trio and every spectrum.

*With a loss alike for all* the small ones don't forget faster than the trio, and this end isn't there.

## 3. Check (240 directions)
w(s)/s² at the large end, -5 s² w(s) at the small end (hand: 1):

| trio, energy | s = .01 | .03 | .1 | -5 s² w at 6 | at 10 | K alone at .01 |
|---|---|---|---|---|---|---|
| 1, U1 | -0.21 | -0.21 | -0.20 | 0.95 | 0.94 | -0.111 |
| 1, U2 | -0.25 | -0.25 | -0.24 | 0.95 | 0.94 | -0.111 |
| 2, U1 | -0.29 | -0.29 | -0.27 | 1.03 | 1.01 | -0.167 |
| 2, U2 | -0.54 | -0.54 | -0.53 | 0.99 | 0.99 | -0.167 |
| 3, U1 | +0.24 | +0.36 | +0.37 | 1.01 | 1.01 | -0.033 |
| 3, U2 | -0.11 | +0.01 | +0.02 | 1.11 | 1.03 | -0.033 |
| 4, U1 | -0.09 | -0.09 | -0.09 | 1.00 | 1.04 | -0.042 |
| 4, U2 | -0.07 | -0.06 | -0.06 | 1.02 | 1.05 | -0.042 |

- *Large end:* w/s² is steady within a few per cent from .01 to .1 in six cells; in trio 3 it isn't at .01 to .03 (K and L cancel to one part in a thousand and more there, below what the time grid gives), and in trio 3 with U2 it is close to zero. K alone is .03 to .17 there, a thousand times larger and more.
- *Small end:* within 11% of the hand value at s = 6 and 6% at 10.
- *Middle,* w at s = 1: 1 U1 -0.040; 1 U2 +0.026; 2 U1 -0.022; 2 U2 +0.115; 3 U1 +0.129; 3 U2 +0.013; 4 U1 -0.076; 4 U2 -0.047.

## 4. What it says
1. A law of the weight comes out at the two ends, not put in: gradient squared, and a common viscosity. Those two are what any reading should give back; reading on own paths and plain pairs each get one end by themselves, pairs the small one.
2. Between them, where most of the energy may sit, the weight isn't a function of the partner's size. So **no single weight by size can stand in for the loop at this order**: it needs the shapes, and the others' energies.
3. It isn't a form. A weight that joins the two ends would be a choice.

**Not:** real strength (there the partner's own life cuts the large end as well), shear, walls; that the ends carry most of the action in a flow.
