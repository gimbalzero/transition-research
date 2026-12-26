from t2tab import get, pairs
def fm(z):
    z = complex(z)
    r = f'{z.real:+.5g}'
    return r if abs(z.imag) <= 1e-7*abs(z) else r+f'{z.imag:+.5g}i'
head = """# Second hand: T1, T2s, T2 (from made_up.md alone)
## T1 (v and eta, order-8 differences in z, y=ln(1+e^z); Bartels-Stewart; Gauss in t). B=50, q0=1
| e | J(e), h=0.15 n_t=32 | J(e), h=0.10 n_t=32 |
|---|---|---|
| 0.05 | 1.6905474 | 1.6905493 |
| 0.1 | 0.6566504 | 0.6566499 |
| 0.2 | 0.2333304 | 0.2333311 |
| 0.4 | 0.0744068 | 0.0744068 |

| c | I, h=0.2 n_t=20 | I, h=0.13 n_t=28 | e at root |
|---|---|---|---|
| 0.5 | 0.1824737 | 0.1824733 | 0.2335847 |
| 1.0 | 0.1001036 | 0.1001035 | 0.3363911 |

Each I: same root from 3 brackets on both sides (base grid). Lyapunov/Sylvester max residual 3e-7 (relative to source); max Re eig = -e (all stable); I>0.
## T2s (the check) at |k|=1.
**h corrected:** the first table (t2s_table_h_wrong.txt, numbers_h_wrong.md) contracted d_i a_j* d_i r_j instead of d_j a_i* d_i r_j. The slip was found when the two programs were compared
(by Honorine, in t2.py), not before: h here is NOT a blind agreement. G1, G2, X are unchanged. The new h matches a numerical d_i d_j (a_i* r_j) to 2e-8. <a,X b>, a,b = fields (1,3,2 of wave k); G1 gain, G2 loss, X=G1+G2+h.c.; h is <a,h b>
Readings: b factors 2 (gain) and 4 (loss); cut on every partner's R (loss: R_q only, not G_p); h without cut; G = phase*projector.
| t | tau | a,b | G1 | G2 | X | h |
|---|---|---|---|---|---|---|
"""
out = head
for t in (0.3, 0.9, 1.4):
    B = get('sgl_8_8_8_1.3_1.0', 'sh_8_8_8_1.3_1.0', t)
    for (tau, a, b), v in B.items():
        out += f'| {t} | {tau} | {a},{b} | ' + ' | '.join(fm(v[n]) for n in ('G1','G2','X','h')) + ' |\n'
out += """
Resolutions: partner polar quadrature (n_r,n_th) = (6,6) and (8,8), about 6700 and 12000 partners, 224 heights. Largest relative change: G1 9e-7, G2 3e-5, h 9e-4, X 1.2e-3 (t=0.3, tau=0.5, (3,3), where X is a 2% remainder).
Height grid: 224, 280, 350, 826 points agree to 2e-11 at sample partners.
Other readings, largest relative shift: cut chi(p)chi(q) in the loss moves X by 5e-3 (same small X; elsewhere <=1.8e-3); putting the cut on h would move h by 3.7e-2 (T2: 2.9e-2).
Checks: Green operators and projector against closed forms (1e-9); trio energy balance of b (1e-17); T2 gain and loss at one partner against explicit fields with a finite-difference pressure solve (1e-3, still closing with the step).
T2 (unsmoothed, beside it): t2_table.txt, same columns; changes G1 5e-7, G2 2e-5, X 4e-4, h 9e-4. T2s with changes and shifts per row: t2s_table.txt.
Programs: t1.py, t1b.py, t1c.py, t1d.py, t1m.py (operator against sympy, x,y,z form); t2.py, t2run.py, t2tab.py, t2check.py, t2y.py, t2brute.py (run with T2S unset).
"""
open('numbers.md', 'w').write(out)
