# Least push on a pair (C1): what it does from a Gaussian start (Tyra, 29 December 2026)
**Status: JUDGED, upheld with limits** ([audit](../../../judge/v6_least_push_audit.md), its wordings bind; own program of the judge gives the same numbers). *Corrected after it:* I had the sign of the error wrong; and "two thirds depends on v times w" was mislabelled. Lines and amendment: [lines_c1.md](lines_c1.md). Program: `c1.py.txt`; numbers: `c1.log.txt`, trial run `c1_first.log.txt`. Round turbulence without mean flow, no viscosity, start only.

| Spectrum | Net | A: share of the push C1 can't hold | B: error in the first change of the hand-over | B2: the same, separations > 1 | error at r = 0 |
|---|---|---|---|---|---|
| narrow | 16 | 0.645 | 1.04 | 0.906 | 0.77 |
| narrow | 24 | 0.640 | 1.04 | 0.909 | 0.29 |
| narrow | 32 | 0.639 | 1.04 | 0.908 | 0.32 |
| broad | 24 | 0.715 | 1.89 | 1.730 | 0.27 |
| broad | 32 | 0.715 | 1.89 | 1.713 | 0.30 |

(B, B2: root mean square error over the exact value; r = 0: over the largest exact value.)
**By the lines: C1 is out in this form.** The line was 0.10; the smaller of B and B2 is 0.91 and 1.71. "At every size C1 moves energy in the right direction but too fast: at k = 2 about 2.5 to 2.8 times the exact second time derivative." (*My first text said C1 gains energy there. False: the program prints exact minus C1.*)
**Energy total:** *undecided.* The error at r = 0 moves by about a tenth from net 24 to 32, right at the limit I had set. So I don't say that C1 breaks the energy, nor that it keeps it.
**The assumption that broke:** that a pair's push is no more than what is forced. "Of the mean square of the pair-averaged push, 70 to 78% is not a sum of a v-part and a w-part; C1's gradient term recovers 6 to 7 points; 64 to 72% lies outside C1's shapes." Pressure comes from products of what happens at two places. No condition in C1 fixes that part, so least push sets most of it to zero.
**Also a choice, missed on the card:** equal weight for all separations; another weight is another form, not tested. The run didn't pass its lines as first committed (a control was struck after the trial run; ruled fair). A closure of the quasi-normal kind gets this start right by construction, so the test can fail a form, never recommend one.
**Not shown:** anything about shear, walls, later times or settled flow; that no rule on pairs can work.

## Where the round stands (three of six by the authors' own word or by hand, not judged)
| Candidate | Stands |
|---|---|
| K1 sticky meetings | needs a length put in: outside our rules as it is. Passed on to version 10 through Ada. With a followed distance and a smooth push: every number fixed, and out ([pair_r.md](pair_r.md)) |
| K2 A, C3: neighbour predicted linearly | no hand-over between sizes in states without lopsidedness |
| K2 B: least lopsided pair | parked: no law for the pair averages |
| K3: my neighbours' reaction | a pair closure of version 2 |
| C1: least push | out in this form (judged) |
| C2: particles carry impulse | one place: out by hand (parity rule); two places: parked ([impulse.md](impulse.md)) |
