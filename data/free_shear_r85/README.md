# Free-shear stress and energy peaks for Result 85 (M2 = max|uv| / (U_ex sqrt(k_max)))

Gathered after the Result 85 rule commit (8714eda). Used by `validation/turbmom_r85_m2_band.py`.
U_ex: jet centre excess, wake centre deficit, mixing layer (U1 - U2)/2. k = (u'^2 + v'^2 + w'^2)/2.

| Directory / file | Flow | Source | What it holds | Treatment |
|---|---|---|---|---|
| `oster1982_shl03/` | spatial mixing layer, unforced, U2/U1 = 0.6 | Oster & Wygnanski 1982, JFM 123, 91-130; AGARD AR-345 ch. 6 case SHL03 (torroja.dmt.upm.es/turbdata/agard/chapter6/SHL03), digitised by AGARD from the printed figures | c29 U; c30/c31 u'/dU (x = 200 mm / other stations); c155-c161 v'/dU at x = 300-1500 mm; c162/c163 w'/dU upper/lower curve; c164/c165 u'v'/dU^2 upper/lower curve; c16 momentum thickness | unmodified downloads |
| `delville_shl04/` | spatial mixing layer, r = Ub/Ua = 0.539 (gen.dat) | Delville, Garem & Bonnet (CEAT Poitiers), AGARD SHL04 | kuv.800: k/dU^2 and uv/dU^2 at x = 650, 800, 950 mm (y/delta_omega); 0X00.m2: u2, v2, uv, w2 (w' from X-wires in the xz plane) | unmodified; k checked = (u2 + v2 + w2)/2 from 0800.m2 |
| `wygnanski_fiedler1970_shl00/` | single-stream mixing layer (out of scope) | Wygnanski & Fiedler 1970, JFM 41, 327-361; AGARD SHL00 (digitised figures) | c62-c64 u', c65-c67 v', c68-c70 w' (/U1) at x = 15.9, 19.85, 23.725 in; c71-c73 u'v' | c71-c73 peak at 0.89-0.92: read as 100 x uv/U1^2 (gives 0.009, the paper's order of magnitude; unit not stated in SHL00) |
| `rogers_moser1994_shl05/` | temporal mixing layer DNS (check only; R83 used fig. 14 + momentum balance) | Rogers & Moser 1994, Phys. Fluids 6, 903; AGARD SHL05 (case1 unforced, case2 weakly forced, case3 strongly forced) | profiles uvw.N: U, u'^2, v'^2, w'^2, u'v' (/dU^2) at the stated times; tevol | unmodified downloads (case2 has 9 profiles on the server) |
| `lusher2026_jaxa_timeseries.csv` | temporal mixing layer DNS that rolls up into two vortices | Lusher, Sansica, Coleman & Spalart 2026, Theor. Comput. Fluid Dyn. 40, 21, doi:10.1007/s00162-026-00788-y; statistics from jaxa-dns-database.jaxa.jp/vortex.html (Vortex_DNS_Statistics_OpenSBLI.dat) | columns t_hat, delta_omega, delta_theta (/initial), Max_uv, Max_TKE (/dU^2; freestreams +-dU/2) | 5 of 21 columns extracted. The maxima are over the z-averaged (x, y) field, not peaks of an x-mean profile |
| `wygnanski1986_readings.json` | plane wakes (airfoil, solid strip), small deficit | Wygnanski, Champagne & Marasli 1986, JFM 168, 31-71 (PDF supplied by the owner on Drive; not redistributed) | peak uv/u0^2 (figs 10, 11) and u'max/u0 (fig 9), read by eye | no v', w': k = c u'^2 with c from Weygandt & Mehta (repo), interval 1.1-1.4 |
| `cafiero2019_readings.json` | still-air plane jet (out of scope) | Cafiero & Vassilicos 2019, Proc. R. Soc. A 475, 20190038 (arXiv:1803.10488) | peak Rxy/u0^2 per station (fig 19a) and Kmax/Rxy,max (fig 18), read by eye | K is the paper's (u'^2 + 2v'^2)/2 |

Readings by eye (Wygnanski, Cafiero): page rendered at 120-300 dpi, axis ticks used for calibration.
- Wygnanski fig 11 (250 dpi): 5.6 px per 0.001. Airfoil points +0.0485/-0.047 (x/theta 733), strip +0.038/-0.0355
  (x/theta 614). Fig 10: airfoil, 8 stations, 0.046-0.053. Fig 9: (u'^2max)^1/2/u0, airfoil 0.40-0.41 (x/theta
  650-950), strip 0.305-0.32.
- Cafiero fig 19a (300 dpi): about 18 px per 0.001, reading error +-0.0003. Fig 18 (110 dpi), +-0.05.

Not found open, so missing (for the owner): Pantano & Sarkar 2002 (JFM 451); Almagro, Garcia-Villalba & Flores 2017
(JFM 818); Baltzer & Livescu 2020 (JFM 900); Heskestad 1965 (J. Appl. Mech. 32); Bradbury 1965 (JFM 23);
Ramaprian & Chandrasekhara 1985 (J. Fluids Eng. 107); Klein, Sadiki & Janicka 2003; Stanley, Sarkar & Mellado
2002 (JFM 450; the 1999 LBNL preprint on eScholarship has normal stresses only, no uv); Deo 2005 PhD thesis
(Adelaide; host not reachable from the cloud container); Browne, Antonia et al. 1983/84; Thomas & Chu 1989;
Marasli, Champagne & Wygnanski 1989.

Consequence for scoring: see reports/turbmom_results/R85.md. M2 band test INCONCLUSIVE; spatial mixing layers sit at
0.126-0.129, above the band; the plane wakes are in band only with a k/u'^2 closure.
