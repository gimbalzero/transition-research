# First-order change of the memory under weak shear S (symmetric, traceless part; turning drops out by reflection symmetry)
Round state: R = r(p) P_p, leg memory G(k,tau) P_k. Lopsided stirrers: dR = r (2 yA PSP + yB s P), s = n.S.n, P = P_p (program's y).
Leg memory to first order: G (P - Lambda), Lambda = U1 PSP + U2 (khat.S.khat) P.

Stirrers' integral: dSig = int_0^tau G_p r [2yA PSP + yB s_p P - Lambda_p]; with p = p n, mu = n.khat,
 k.dSig.k = r [alpha f1 + beta f2],  alpha = 2 yA I - I1,  beta = yB I - I2,  I = int G_p, I1 = int G_p U1_p, I2 = int G_p U2_p,
 f1 = k.P_p S P_p.k,  f2 = k^2 (1 - mu^2) n.S.n.
Loss change: dh = int d3p w (k.dSig.k) M = H1 PSP + H2 (khat.S.khat) P.
 seventh form / Kaneda: w = 2/|k+p|^2, M = (P_k p)(P_k p)^T.   Form W: w = p^4/(2|k+p|^4), M = 1.
Angle around k, khat = z:
 S = diag(1,-1,0):   f1 = k^2 mu^2 (1-mu^2) cos2phi, f2 = k^2 (1-mu^2)^2 cos2phi, so
     H1 = <w k^2 (1-mu^2)(alpha mu^2 + beta (1-mu^2)) p^2 (1-mu^2)/4> (seventh);  H1 = 0 (W: scalar M, the average of cos2phi).
 S = diag(-1/2,-1/2,1):  n.S.n = P2 = (3mu^2-1)/2, f1 = k^2 (mu^2-1)(3mu^2-2)/2, f2 = k^2 (1-mu^2) P2, and
     H2 - H1/2 = <w (alpha f1 + beta f2) m>,  m = p^2 (1-mu^2)/2 (seventh), m = 1 (W).
Memory: U = int_0^tau dh  [+ tau PSP on U1 for Kaneda].  dh(tau) uses U at earlier lags only, so it closes.
Exchange: each leg's G (P - Lambda) once; for triad product j and leg m,
 d(exchange) = - sum prod_j [ int GGG U1_m X1(j,m) + int GGG U2_m s_m Z(j) ],
 Z = round exchange, X1(j,m) = the same with PSP put on leg m.
The present y is used at every lag (the same Markov step as the program's).

## What each rule contains
| | lopsided stirrers | memory a matrix | shear's own linear action -PSP on the memory |
| Kaneda (Yoshida, Ishihara & Kaneda 2003, eqs. 16, 23, 24) | yes | yes | yes |
| seventh form | yes (a_p has the statistics R_p) | yes | no ("mean flow left out of the memory") |
| form W | yes | only a scalar (C acts on each component alike): H1 = 0 | no |

## "Exact linear motion in the triad correlation" (the tests' definition of line C)
None of the three rules' equations has it: the paper's eqs. 14-19 carry the shear only in the single-time linear term and in G; the seventh form's triads are white in time.
So two readings are run: T = as the tests define (with that term), OWN = the rule's equations (without it). The published -0.120, 0.009 belong to OWN.

## Added after the control run: the paper's strength of dJ
Eqs. 23 and A14 of the paper are printed with half the strength (no factor 2) that its own K_o = 1.72 needs (Gotoh & Kaneda 2023; the same note is in lineD_theory/agent_report_lra_factor_sources.md).
With H1, H2 halved ("printed" in shear.py) the program returns the paper's eq. 62 and 63; with the consistent strength it does not.
