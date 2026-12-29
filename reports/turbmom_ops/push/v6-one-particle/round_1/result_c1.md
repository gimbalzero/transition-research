# Least push on a pair (C1): what it does from a Gaussian start (Tyra, 29 December 2026)
**Status: `HINT`, at a judge.** Lines and amendment: [lines_c1.md](lines_c1.md). Program: `c1.py.txt`; numbers: `c1.log.txt`, trial run `c1_first.log.txt`. Round turbulence without mean flow, no viscosity, start only.

| Spectrum | Net | A: share of the push C1 can't hold | B: error in the first change of the hand-over | B2: the same, separations > 1 | error at r = 0 |
|---|---|---|---|---|---|
| narrow | 16 | 0.645 | 1.04 | 0.906 | 0.77 |
| narrow | 24 | 0.640 | 1.04 | 0.909 | 0.29 |
| narrow | 32 | 0.639 | 1.04 | 0.908 | 0.32 |
| broad | 24 | 0.715 | 1.89 | 1.730 | 0.27 |
| broad | 32 | 0.715 | 1.89 | 1.713 | 0.30 |

(B, B2: root mean square error over the exact value; r = 0: over the largest exact value.)
**By the lines: C1 is out in this form.** The line was 0.10; the smaller of B and B2 is 0.91 and 1.71. Where most energy sits (k = 2, both spectra) the exact flow loses energy and C1 gains it.
**Energy total:** *undecided.* The error at r = 0 moves by about a tenth from net 24 to 32, right at the limit I had set. So I don't say that C1 breaks the energy, nor that it keeps it.
**The assumption that broke:** that a pair's push is no more than what is forced. In a Gaussian field two thirds of the slow push depends on *v times w*, both velocities together: pressure comes from the product of what happens at two places. No condition in C1 fixes that part, so least push sets most of it to zero.
**Not shown:** anything about shear, walls, later times or settled flow; that no rule on pairs can work.

## Where the round stands (three of six by the authors' own word or by hand, not judged)
| Candidate | Stands |
|---|---|
| K1 sticky meetings | needs a length put in: outside our rules as it is. Passed on to version 10 through Ada |
| K2 A, C3: neighbour predicted linearly | no hand-over between sizes in states without lopsidedness |
| K2 B: least lopsided pair | parked: no law for the pair averages |
| K3: my neighbours' reaction | a pair closure of version 2 |
| C1: least push | out in this form, if the judge agrees |
| C2: particles carry impulse | one place: out by hand (parity rule); two places: parked ([impulse.md](impulse.md)) |
