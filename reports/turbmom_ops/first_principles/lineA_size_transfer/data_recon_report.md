# Data reconnaissance for the blind test, stored (subagent general-purpose, model opus, effort medium, 2026-12-13)

The agent was told to quote no values of the target quantities. Its report, condensed only by removing the
download-verification details of sources that were not used; wording otherwise the agent's.

**Ranked for a high-Re blind test**
1. AGARD AR-345 HOM22 (Tavoularis & Karnik 1989 JFM 204:457; Ferchichi & Tavoularis 1997, unpublished). Experiment, hot
   wires, Taylor hypothesis. Data: https://torroja.dmt.upm.es/turbdata/agard/chapter3/HOM22/ . `HOM22KT/HOM22KTA`-`KTD.DAT`,
   one file per shear rate; columns Tau (=St), q2, K11, K22, K33, -K12, L11,1 [mm] (KTD has no L11). `HOM22FT/HOM22FTW.DAT`
   streamwise spectrum in Kolmogorov form at Re_lambda = 212. Gap: no eps column for the TK89 cases.
2. AR-345 HOM21 (Tavoularis & Corrsin 1981 JFM 104:311). Experiment, moderate Re. `.../chapter3/HOM21/`, 9 ASCII files.
   `HOM21A` (Fig. 5) x1/h, <ui2>/Uc2, -u1u2/u1'u2'. `HOM21D` (Fig. 18) L11,1 in mm against x1/h, from autocorrelations with
   Taylor's hypothesis. `HOM21E` (Fig. 19) Taylor microscale. `HOM21F` (Fig. 23) eps. `HOM21BA/BB` (Fig. 8) R(r,0,0),
   R(0,r,0), R(0,0,r). `HOM21CA/CB/CC` (Fig. 9) R11, R22, R33 against r1. Flow parameters: data sheet, printed p.87.
3. AR-345 report: https://torroja.dmt.upm.es/turbdata/agard/docs/AGARD-AR-345.pdf (207 pp.). Blinding hazard: the HOM22
   sheet (p.90) states an integral scale, the HOM23 sheet (p.91) ranges of S q2/eps, and Fig. 7 (p.17) plots S q2/eps
   and P/eps against St.
4. Jacob, Biferale, Iuso & Casciola 2004, arXiv nlin/0402054: Table I, one station of a wind-tunnel shear flow.
5. AR-345 HOM25 (Lee, Kim & Moin 1990), DNS at high shear: `moonlee.dat` with Lij;k and budgets.
6. AR-345 HOM23 (Rogers & Moin; Rogers, Moin & Reynolds 1986), DNS 128^3, low Re: `hom23{u,w,x}L.dat` list St, L_11;1,
   L_11;2, L_11;3, L_22;2, L_33;3; `hom23{u,w,x}U.dat` list St, <uiuj>, eps. (Already committed in
   `data/homogeneous_shear_rogers_moin1987`.)
7. AR-345 HOM24 (Sarkar 1995), DNS low Re: `length.dat`, `velocity.dat`.
8. Rogers, Moin & Reynolds 1986 TF-25 (scan); 9. Rogallo 1981 NASA TM-81315.
Not obtainable openly: the original JFM papers (TC81, TK89, CHC70, HGC77, RM87, LKM90), Rohr et al. 1988, De Souza et al.
1995, Ferchichi & Tavoularis 2000, Garg & Warhaft 1998, Shen & Warhaft 2000, Isaza & Collins 2009, Nedic & Tavoularis 2016.
