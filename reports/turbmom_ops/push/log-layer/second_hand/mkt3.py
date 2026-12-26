# appends the T3 section to numbers.md (run mknum.py first)
exec(open('t3cmp.py').read().split('for t in (0.1')[0])
def fm(z):
    z = complex(z); r = f'{z.real:+.5g}'
    return r if abs(z.imag) <= 1e-7*abs(z) else r+f'{z.imag:+.3g}i'
rows = [(t, tau) for t in (0.1, 0.8, 1.5) for tau in (0.5, 1.0, 2.0)]
D = {(t, c): get('b', t, c) for t in (0.1, 0.8, 1.5) for c in (0, 1)}
out = ["## T3 memory part (form 1c with cap), s=1. Level b (N=20 per component, 24 ages for h, 956 partners), steps extrapolated to zero. Y NOT computed.",
       "Method: rational-Jacobi basis in x=py; h_1(t,sigma) by partner sum and fixed point in sigma; G stepped; cap at each step by ADMM on the linearised nearest-W' problem.",
       "| t | tau | G R G^H 11 | 22 | 33 | 55 | 13 | 23 |", "|---|---|---|---|---|---|---|---|"]
for c, name in ((1, 'capped'), (0, 'WITHOUT cap')):
    if c == 0:
        out += ["Without the cap:", "| t | tau | 11 | 22 | 33 | 55 | 13 | 23 |", "|---|---|---|---|---|---|---|---|"]
    out += [f"| {t} | {tau} | " + ' | '.join(fm(v) for v in D[t, c][tau]['GRG']) + ' |' for t, tau in rows]
out += ["| t | tau | <1,h 1> | <2,h 2> | <3,h 3> | <5,h 5> | cap share (accumulated) | tr(GRG^H)/trR left |", "|---|---|---|---|---|---|---|---|"]
out += [f"| {t} | {tau} | " + ' | '.join('%.5g' % v for v in D[t, 1][tau]['h']) + f" | {float(D[t,1][tau]['share']):.4f} | {float(D[t,1][tau]['left']):.3g} |" for t, tau in rows]
out += """**Reached, level a (N=16, 17 ages) against b, largest over t** (the pass line is 1%, the asked accuracy 0.5%):
- G R G^H, with and without cap: tau=0.5 <=0.34% (reached); tau=1: 22 is 1.1%, 11 and 23 0.6%, rest <=0.5%; tau=2: NOT reached, 22 3.0%, 23 1.9%, 55 1.1%, 11 0.9%, 13 0.8%, 33 0.4%.
- <f,h f>: tau=0.5 <=0.6% (2 just over 0.5%); tau=1 <=0.9% (1); tau=2 <=1.4% (1), 5 1.0%; 2 and 3 <=0.6%.
- cap share: NOT reached. a and b differ by 3% (t=1.5) to 8% (t=0.1); at t=0.1, N=16 to 20 alone lowers it 6% (it lives in high modes and tr R still grows with N).
- At t=0.1: the a-b difference in G R G^H is h (up to 3% at tau=2); the march's basis alone moves it <=0.2%. Which part of h's resolution (ages, partner modes) is not separated.
- Step: halving changes b by <=0.2% (G R G^H), 0.4% (share); values are extrapolated (first order with cap, second without). Cap solver tolerance: <=0.1%.
- h's fixed point in b: the last partner sum moved <f,h f> by <=0.4% (matrix max norm 0.5%); in a 1e-6. Partner quadrature (level a tests): radius 3e-5; angle 5e-3 from 16 to 20 angles at sigma=0.01, 2e-4 at later ages (20 used; no third angle step with the final radial rule); height grid 1e-6.
- Cap takes fastest at the first step, at every t; most at t=1.5. By tau=0.1 / 0.5 / 1: t=0.1 .013/.021/.021, t=0.8 .019/.041/.045, t=1.5 .021/.052/.055.
- At tau=2 G still holds 0.6 to 1.2% of tr R: little, not nothing.
- Strength: s=1 kept because t=1.5 takes 5.6% >= 5%. Thin: it depends on the basis (falls with N), and if "takes" meant (no-cap trace minus capped trace) at one age it is at most 3.8% (t=1.5, tau=0.5) and s would be 0.3.
- Readings: cut q(py)q(py') applied as q R_p q on both heights of the partner, then projected (p-independent in x); G, A, the asked R carry none; h(t) direct at the asked t.
Programs: t3_base.py, t3_h.py (fixed point, usage in head), t3_d.py, t3_g.py (march and cap), t3cmp.py, t3_split.py, t3_rad*.py and t3_sens.py (quadrature). t3_badquad/ holds a first run with a wrong radial rule: do not use.""".split('\n')
open('numbers.md', 'a').write('\n'.join(out)+'\n')
