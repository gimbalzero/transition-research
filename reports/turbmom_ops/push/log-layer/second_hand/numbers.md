# Second hand: T1, T2s, T2 (from made_up.md alone)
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
| 0.3 | 0.5 | 1,1 | +3.8325+0.69213i | -3.6605-1.4047i | +0.34397 | +2.7945 |
| 0.3 | 0.5 | 2,2 | +161.08+9.7778i | -183.54-27.531i | -44.913 | +3.0642 |
| 0.3 | 0.5 | 3,3 | +0.75264+0.068516i | -0.74515-0.015372i | +0.014975 | +1.2297 |
| 0.3 | 0.5 | 1,3 | +0.85296+0.49211i | -0.78039-0.39043i | -0.16952+0.11974i | +0.39803-0.027175i |
| 0.3 | 0.5 | 2,3 | +2.5163+3.2722i | -2.0467-3.2652i | -1.4135-0.89255i | +0.095328-0.02656i |
| 0.3 | 2.0 | 1,1 | +0.077292-0.056659i | -0.079841+0.042763i | -0.0050974 | +5.3354 |
| 0.3 | 2.0 | 2,2 | +7.1212+0.94988i | -6.5288-1.9192i | +1.1847 | +8.5911 |
| 0.3 | 2.0 | 3,3 | +0.0013088+0.001737i | -0.0017861-0.0010733i | -0.00095462 | +2.2254 |
| 0.3 | 2.0 | 1,3 | +0.0051246+0.00016689i | -0.003642-0.00037978i | +0.0007772+0.0014626i | +0.82663-0.092698i |
| 0.3 | 2.0 | 2,3 | +0.071661-0.022075i | -0.061361+0.0095483i | +0.03684+0.022775i | +0.21337+0.18483i |
| 0.9 | 0.5 | 1,1 | +10.991+1.339i | -11.491-1.6896i | -1.0005 | +3.4413 |
| 0.9 | 0.5 | 2,2 | +129.58+4.5372i | -150.21-17.527i | -41.265 | +2.9496 |
| 0.9 | 0.5 | 3,3 | +2.4102+0.12214i | -2.5892-0.048648i | -0.35784 | +1.1081 |
| 0.9 | 0.5 | 1,3 | +4.5159+0.66551i | -4.5254-0.43729i | -0.91442+0.29158i | +0.89608-0.057062i |
| 0.9 | 0.5 | 2,3 | +3.914+5.9173i | -3.0633-5.3034i | -2.1152-1.1537i | +0.087151-0.17319i |
| 0.9 | 2.0 | 1,1 | +0.22104+0.055672i | -0.17095-0.060494i | +0.10017 | +6.8428 |
| 0.9 | 2.0 | 2,2 | +9.6518+1.0362i | -9.2852-3.2752i | +0.7331 | +8.0505 |
| 0.9 | 2.0 | 3,3 | +0.049306+0.015135i | -0.041502-0.016616i | +0.015609 | +1.8962 |
| 0.9 | 2.0 | 1,3 | +0.090275+0.027259i | -0.056902-0.022577i | +0.037572+0.012452i | +1.7889-0.17621i |
| 0.9 | 2.0 | 2,3 | +0.35167+0.098485i | -0.24732-0.12124i | +0.052134+0.12039i | +0.21385+0.027658i |
| 1.4 | 0.5 | 1,1 | +17.669+0.61657i | -18.599-0.66831i | -1.8599 | +3.6739 |
| 1.4 | 0.5 | 2,2 | +73.525+0.37829i | -80.864-3.2427i | -14.679 | +1.9935 |
| 1.4 | 0.5 | 3,3 | +3.2674+0.051023i | -3.5432-0.010716i | -0.55153 | +1.0099 |
| 1.4 | 0.5 | 1,3 | +7.0848+0.18954i | -7.1627-0.087417i | -1.375+0.10475i | +0.96768-0.021958i |
| 1.4 | 0.5 | 2,3 | +2.5458+1.7844i | -1.934-1.3934i | -1.5098-0.17546i | -0.031828-0.09275i |
| 1.4 | 2.0 | 1,1 | +1.9101+0.32102i | -1.7508-0.33099i | +0.31866 | +7.3615 |
| 1.4 | 2.0 | 2,2 | +9.3911+0.23627i | -9.7041-1.1958i | -0.62603 | +5.7362 |
| 1.4 | 2.0 | 3,3 | +0.3592+0.033655i | -0.33107-0.035858i | +0.056269 | +1.6472 |
| 1.4 | 2.0 | 1,3 | +0.78183+0.054554i | -0.67675-0.047679i | +0.11226+0.022712i | +1.8669-0.064321i |
| 1.4 | 2.0 | 2,3 | +0.36289+0.14924i | -0.23924-0.11799i | -0.0062619+0.079105i | -0.03157-0.065229i |

Resolutions: partner polar quadrature (n_r,n_th) = (6,6) and (8,8), about 6700 and 12000 partners, 224 heights. Largest relative change: G1 9e-7, G2 3e-5, h 9e-4, X 1.2e-3 (t=0.3, tau=0.5, (3,3), where X is a 2% remainder).
Height grid: 224, 280, 350, 826 points agree to 2e-11 at sample partners.
Other readings, largest relative shift: cut chi(p)chi(q) in the loss moves X by 5e-3 (same small X; elsewhere <=1.8e-3); putting the cut on h would move h by 3.7e-2 (T2: 2.9e-2).
Checks: Green operators and projector against closed forms (1e-9); trio energy balance of b (1e-17); T2 gain and loss at one partner against explicit fields with a finite-difference pressure solve (1e-3, still closing with the step).
T2 (unsmoothed, beside it): t2_table.txt, same columns; changes G1 5e-7, G2 2e-5, X 4e-4, h 9e-4. T2s with changes and shifts per row: t2s_table.txt.
Programs: t1.py, t1b.py, t1c.py, t1d.py, t1m.py (operator against sympy, x,y,z form); t2.py, t2run.py, t2tab.py, t2check.py, t2y.py, t2brute.py (run with T2S unset).
