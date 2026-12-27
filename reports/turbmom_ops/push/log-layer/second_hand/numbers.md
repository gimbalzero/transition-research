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
## T3 memory part (form 1c with cap), s=1. Level b (N=20 per component, 24 ages for h, 956 partners), steps extrapolated to zero. Y NOT computed.
Method: rational-Jacobi basis in x=py; h_1(t,sigma) by partner sum and fixed point in sigma; G stepped; cap at each step by ADMM on the linearised nearest-W' problem.
| t | tau | G R G^H 11 | 22 | 33 | 55 | 13 | 23 |
|---|---|---|---|---|---|---|---|
| 0.1 | 0.5 | +0.1778 | +19.121 | +0.030923 | +1.3847 | +0.013726+0.00836i | +0.10094+0.108i |
| 0.1 | 1.0 | +0.018445 | +4.7595 | +0.0029492 | +0.21066 | +0.0019098+0.000866i | +0.028377+0.00746i |
| 0.1 | 2.0 | +0.00020651 | +0.17601 | +1.9261e-05 | +0.0035388 | +2.2269e-05+7.24e-06i | +0.00061297-0.000144i |
| 0.8 | 0.5 | +0.49911 | +21.285 | +0.11781 | +1.641 | +0.20246+0.0395i | +0.51998+0.741i |
| 0.8 | 1.0 | +0.084688 | +5.8366 | +0.021914 | +0.3313 | +0.038699+0.00635i | +0.2046+0.129i |
| 0.8 | 2.0 | +0.0019532 | +0.25681 | +0.00054545 | +0.0091853 | +0.00098825+0.000105i | +0.0094886-8.53e-05i |
| 1.5 | 0.5 | +0.91161 | +15.181 | +0.16167 | +1.6069 | +0.35262+0.00531i | +0.38915+0.107i |
| 1.5 | 1.0 | +0.21134 | +4.8438 | +0.04288 | +0.38777 | +0.090913+0.00124i | +0.17786+0.0325i |
| 1.5 | 2.0 | +0.012217 | +0.30368 | +0.0031197 | +0.018154 | +0.0061082+4.85e-05i | +0.018223+0.00171i |
Without the cap:
| t | tau | 11 | 22 | 33 | 55 | 13 | 23 |
|---|---|---|---|---|---|---|---|
| 0.1 | 0.5 | +0.17866 | +19.284 | +0.031685 | +1.401 | +0.014767+0.00833i | +0.10995+0.102i |
| 0.1 | 1.0 | +0.018519 | +4.7783 | +0.0029815 | +0.21285 | +0.0020168+0.000867i | +0.029732+0.00628i |
| 0.1 | 2.0 | +0.0002074 | +0.17517 | +1.9399e-05 | +0.0035667 | +2.3499e-05+7.76e-06i | +0.00064571-0.000162i |
| 0.8 | 0.5 | +0.55648 | +21.716 | +0.13488 | +1.7535 | +0.23426+0.0374i | +0.60296+0.723i |
| 0.8 | 1.0 | +0.095881 | +5.9624 | +0.025839 | +0.35594 | +0.045426+0.00614i | +0.23011+0.12i |
| 0.8 | 2.0 | +0.0021895 | +0.26148 | +0.0006336 | +0.0098443 | +0.0011307+0.000129i | +0.010295-0.000208i |
| 1.5 | 0.5 | +1.1305 | +15.376 | +0.21243 | +1.7971 | +0.4585+0.0042i | +0.47034+0.11i |
| 1.5 | 1.0 | +0.28466 | +4.9074 | +0.062881 | +0.44556 | +0.12944+0.00104i | +0.21851+0.0347i |
| 1.5 | 2.0 | +0.017944 | +0.30576 | +0.0050018 | +0.022289 | +0.0094067+6.1e-05i | +0.022215+0.00206i |
| t | tau | <1,h 1> | <2,h 2> | <3,h 3> | <5,h 5> | cap share (accumulated) | tr(GRG^H)/trR left |
|---|---|---|---|---|---|---|---|
| 0.1 | 0.5 | 2.3996 | 5.8678 | 1.0392 | 2.9174 | 0.0211 | 0.395 |
| 0.1 | 1.0 | 2.7658 | 9.0889 | 1.2471 | 3.8658 | 0.0211 | 0.106 |
| 0.1 | 2.0 | 2.9967 | 12.014 | 1.4013 | 4.5328 | 0.0211 | 0.00596 |
| 0.8 | 0.5 | 3.0846 | 6.1707 | 0.94347 | 2.7013 | 0.0409 | 0.41 |
| 0.8 | 1.0 | 3.6508 | 9.4978 | 1.1032 | 3.5768 | 0.0449 | 0.117 |
| 0.8 | 2.0 | 4.0114 | 12.544 | 1.2148 | 4.1737 | 0.0452 | 0.008 |
| 1.5 | 0.5 | 3.4967 | 4.8165 | 0.8379 | 2.4972 | 0.0516 | 0.423 |
| 1.5 | 1.0 | 4.1421 | 7.5373 | 0.95038 | 3.3068 | 0.0554 | 0.133 |
| 1.5 | 2.0 | 4.528 | 10.081 | 1.021 | 3.8459 | 0.0557 | 0.0117 |
**Reached, level a (N=16, 17 ages) against b, largest over t** (the pass line is 1%, the asked accuracy 0.5%):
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
Programs: t3_base.py, t3_h.py (fixed point, usage in head), t3_d.py, t3_g.py (march and cap), t3cmp.py, t3_split.py, t3_rad*.py and t3_sens.py (quadrature). t3_badquad/ holds a first run with a wrong radial rule: do not use.
