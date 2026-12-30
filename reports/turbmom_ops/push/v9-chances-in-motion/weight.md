# What a trio feels of one partner, by the partner's size (Oddny, 30 December 2026)
**JUDGED: SOUND WITH LIMITS; one sentence of section 4 NOT UPHELD** (Ragnborg, [report](../../judge/v9_weight_derivation.md)); corrected as asked, section 5. Ada's question, 07:10 UTC: K + L has no reading in it; written as one sum over partners, does it show by itself which part of a partner's action the trio feels? By hand, with a quick check: [weight.py.txt](weight.py.txt), [log](weight.log.txt), under a minute of machine time. No lines were written; screen-grade. First order beyond pairs, second moments held, no mean flow, loss k².

**In short.** A law comes out at the small end; at the large end only a power does; in the middle nothing.
- **Partner much smaller than the trio: one common viscosity.** Each adds the loss k² U/(5 s²) to every leg, the same for every trio and spectrum (loss k², a spectrum that doesn't grow at large wave number). The loop falls faster, as s^-4.
- **Partner much larger (size s in wave number, s -> 0): its speed drops out, and what is left goes as s².** The coefficient depends on the trio and on the spectrum near its waves, in size *and sign*.
- **Partner of the trio's own size: no law of size alone.** The sign changes with the trio and with the others' energies.
- **Version 2.2's paths give the s² at the large end but not its coefficient** (the judge's numbers, below).

## 1. What is taken
K and L are sums of terms with three energies. The *weight* w(s) is the change of K + L when one more partner of size s is there, per unit of its energy, averaged over its directions, the other energies as they are; read along P, over P. (Terms where two partners' energies meet are counted once for each.) So w is a sensitivity, not a share: summed with the energies it doesn't give back K + L.

## 2. By hand
**Large, s -> 0.** Over the trio's life the partner is a nearly steady flow, V + A.x + ... The uniform part V moves the three waves with factors that multiply to 1, for each V: no term of order s⁰, whatever its law. The mixed term V times A is odd in the partner's wave and averages out over q and -q. What is left is of order s² U: <A A>, the trio strained and turned by a gradient that hardly changes while it lives, and V with the second gradient. So

    w(s) = a s²,    a depends on the trio, its losses, and the slope and curvature of the spectrum around its waves (straining moves waves across it).

Plain pairs hold K alone: that starts at order s⁰, the full speed squared.

**Small, s -> infinity, loss k².** The partners forget at 2 s², fast against the trio. On a leg they act as a loss at once, k² times U/(5 s²) per partner and unit energy (.1998 by quadrature; the judge derives 1/5 from the known formula for such a viscosity, by parts). *Between two legs* they do nothing at this order: a corrected coupling at a size much larger than the partners must again respect a uniform ride, so it can't change. With loss k² the three legs' losses add up to N, and the added ones to N U/(5 s²); since P goes as 1/N,

    w(s) = - 1/(5 s²)      for every trio and every spectrum.

The 1/5 and the independence of the trio are special to loss k². *With a loss alike for all* w goes to a constant that depends on trio and spectrum.

## 3. Check (240 directions, `python weight.py.txt 40`)
**Not converged; don't quote the digits.** Directions and time grid both show: at s = 1 the judge gets -.032 for trio 1 U1 (here -.040) and -.012 for trio 2 U1 (here -.022); at s = .01, +.33 and +.013 for trio 3 (here +.24, -.11). All eight signs at s = 1 stay. At the small end the judge's converged values are .995 to 1.029 at s = 10 and 1.0000 to 1.0003 at 100. The judge's own solution, without a time grid and on the same directions, agrees with this program to four digits.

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
- *Middle,* w at s = 1: 1 U1 -0.040; 1 U2 +0.026; 2 U1 -0.022; 2 U2 +0.115; 3 U1 +0.129; 3 U2 +0.013; 4 U1 -0.076; 4 U2 -0.047.

## 4. What may be said (the judge's wording)
*All: first order beyond pairs, second moments held, no mean flow, average over directions, read along P.*
1. With loss k², a partner much larger than the trio enters as s²; the coefficient depends on the trio and on the spectrum near its waves, in size and sign.
2. With loss k² and a spectrum that does not grow at large wavenumber, each much smaller partner adds a loss k² U/(5 s²) to every leg, so w -> -1/(5 s²); the loop falls faster.
3. In between, w is not a function of s alone: in the cells tried its sign changes with trio and spectrum. *In trio 2, changing only the others' spectrum turns -.012 into +.18.* Read on another normal the flip stays in trios 2 and 4.
4. Plain pairs give the small-partner end. Version 2.2's paths give the s² power at the large-partner end but not its coefficient:

| w / s², s -> 0 (the judge) | trio 1 | trio 2 | trio 3 | trio 4 |
|---|---|---|---|---|
| exact, K + L (U1, U2) | -.21, -.25 | -.30, -.53 | +.33, +.01 | -.08, -.05 |
| version 2.2, K' (both) | -.07 | -.15 | -.006 | -.009 |

*(K' without D.)* At the small end 2.2's paths give 3.4 to 3.7 times the common viscosity at s = 6.

**Safe to pass on:** *On paper, at first order beyond pairs with loss k² and no mean flow, much smaller partners act on a trio as a common viscosity U/(5 s²) and much larger ones only as s² with a coefficient that depends on trio and spectrum; in between there is no weight by size alone, and version 2.2's paths do not give the large-partner coefficient.*

**Not:** a universal weight at the large end; the table's digits; real strength, shear, walls, a turbulent loss; which sizes carry the action in a flow. *No novelty is claimed:* both ends are near known work (Kraichnan 1965 and 1976; Forster, Nelson and Stephen 1977; Yakhot and Orszag 1986; from the judge's memory, not looked up).
**Choices:** average over directions; along P; the eight cells; energies held.

## 5. What was wrong before the judge
*Not upheld:* "reading on own paths gets one end by itself": the power, not the coefficient. *Too wide:* "a law at both ends". *Not good enough:* the table; "within 11%" and "6%" at the small end were sampling noise. The hand value was better than its check.

## 6. Entry for the lab book (Ada enters it)
*Question.* Does the exact sum say by itself which part of a partner's action a trio feels? *Reasoning.* A uniform ride and a coupling that must respect it fix the two ends. *Outcome.* Judged, sound with limits: small partners, one viscosity U/(5 s²); large ones, s² with a coefficient of either sign; in between no function of size. *What broke:* the hope of one weight, and my claim that own paths get the large end right. *What it taught:* that carrying drops out isn't enough; what the gradient then does to the trio must come out right too. *Left open:* the large-end coefficient in closed form.
