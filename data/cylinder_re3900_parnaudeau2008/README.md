# Circular cylinder at Re_D = 3900: near-wake recirculation length and drag

Sources:
- P. Parnaudeau, J. Carlier, D. Heitz & E. Lamballais, "Experimental and numerical studies of the flow over a circular
  cylinder at Reynolds number 3900", Phys. Fluids 20, 085101 (2008). Not read directly (HAL
  copy is bot-protected); its PIV value is taken from the two secondary sources below.
- F. S. Pereira, F. F. Grinstein & D. M. Israel, "Verification and validation: the path
  to predictive scale-resolving simulations of turbulence", arXiv:2103.09899, Table 1, row "Exp." (open, read
  2026-12-11): experimental values with uncertainties, citing Norberg 2002, Norberg 2003 and Parnaudeau et al. 2008.
- H. Ali, N. B. Khan, M. Jameel et al. (PLoS ONE 17(4), e0266065, 2022, doi:10.1371/journal.pone.0266065, open at PMC8993024), Table 3:
  literature compilation (read 2026-12-11; bracket numbers mapped with the article's reference list).
No PDF or data files committed.

Definitions: Re_D = U_inf D / nu. L_r = distance from the cylinder base (rear stagnation point, x = D/2 from the
centre) to the point on the wake centreline where the time-mean streamwise velocity is zero, over D. C_d = mean drag
/ (0.5 rho U_inf^2 D). C_pb = mean base-pressure coefficient.

| Source (type) | L_r / D | C_d | other |
|---|---|---|---|
| Pereira et al. Table 1 "Exp." (Parnaudeau 2008 PIV for L_r; Norberg for C_d, C_pb) | **1.51 +- 0.02** | **0.98 +- 0.01** | -C_pb 0.88 +- 0.01 |
| Ali et al. Table 3: Norberg (ref. 47), experiment | 1.33 +- 0.2 | 0.98 +- 0.005 | St 0.215 +- 0.005 |
| Ali et al. Table 3: Parnaudeau et al. (ref. 14), labelled experiment | 1.56 +- 0.21 (printed "1.560.21") | | St 0.21 |
| Ali et al. Table 3: Lourenco & Shih, experiment | 1.19 | 0.99 | St 0.22 |
| Ali et al. Table 3: Ong & Wallace (ref. 48), experiment | | 0.98 +- 0.005 | St 0.21 |
| Ali et al. Table 3: Dong et al. (ref. 16), DNS | 1.47 | | St 0.203 |
| Ali et al. Table 3: LES compilation (refs. 7, 12, 13, 40, 50) | 1.02-1.73 | 0.97-1.15 | |

The Parnaudeau entry differs between the two secondary sources (1.51 +- 0.02 versus 1.56 +- 0.21); the original
paper should be checked before freezing the band (on the wanted list). Pereira et al. also note that unmeasured inflow
disturbances shorten L_r ("the input error decreases Lr"), and their own compilation of Re 3900 simulations spans
C_d 0.6-1.8.

Spread: experiments give L_r/D = 1.19-1.56; the two modern PIV values with stated uncertainty give 1.33-1.56.
C_d = 0.98 +- 0.01 in every experiment listed.

Consequence for scoring: proposed bands L_r/D = 1.3-1.6 (modern experiments; Lourenco & Shih 1.19 lies outside
and is listed for the parent's decision) and C_d = 0.96-1.00 (0.98 +- 0.01 widened by 1%). This is the "behind a
body" row. The mean near wake here is the average of vortex shedding over a transitional shear layer, so a steady
2-D RANS solution is not the same quantity; scoring needs unsteady (at least 2-D URANS, properly 3-D) computation.
Dropped: the square cylinder (Lyn et al. 1995): no open source was read this session.
