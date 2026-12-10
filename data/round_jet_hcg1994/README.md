# Hussein, Capp & George 1994: round jet, LDA / flying and stationary hot wires

Source: H. J. Hussein, S. P. Capp & W. K. George, "Velocity measurements in a high-Reynolds-number,
momentum-conserving, axisymmetric, turbulent jet", J. Fluid Mech. 258, 31-75 (1994),
doi:10.1017/S002211209400323X. The PDF was supplied by the owner and is kept in data/sources/ (gitignored).
The curve-fit coefficients of tables 4-5 were read from the page image (page 52). `make_profiles.py`
evaluates them. Re_D = 9.55e4, virtual origin x0 = 4D, profiles taken at x/D = 30-120.

Scalars (section 3), eta = r/(x - x0):
| Quantity | LDA / flying hot wire | Stationary hot wire | Wygnanski & Fiedler 1969 |
|---|---|---|---|
| Half-width S = d r_1/2 / dx | 0.094 | 0.102 | 0.086 |
| Centreline decay B (Uc/Uj = B D/(x-x0)) | 5.8 (LDA, x < 100D); 5.9 | | |
| Entrainment coefficient alpha (MTT top-hat) | 0.081 | 0.097 | |
| Momentum integral recovered (table 3) | 0.97 | 1.07 | |

The paper's conclusion is that LDA/FHW are reliable. SHW profiles are broadened by cross-flow errors, and
earlier jets with S of about 0.086 were confined by their enclosures, so they did not model a free jet. The
LDA set (profiles_lda.csv) is the reference here.

Derived from the LDA fits (profiles_lda.csv): the half-width eta is about 0.095 (consistent); peak -uv/Uc^2
is 0.0209 at eta 0.065. The eddy viscosity -uv/(dU/dr) normalised by Uc (x-x0) averages 0.0029 over
0.02 < eta < 0.1; this is the measured nu_t profile. Fits are valid to about eta 0.2-0.25 (paper:
integrals reach >90% of their value by eta 0.2). Beyond that, and near eta 0 for nu_t, the ratio is
ill-conditioned.

Derived shape checks, from the LDA fits only (no model):
- nu_t/nu_t,max against the stress fraction tau/tau_max on the outer side (eta 0.11-0.185) follows
  (tau/tau_max)^n with n about 0.37-0.45. Result 58 found n about 0.25 in boundary layers, so the stress-fraction
  fall-off is not universal across these two flows.
- nu_t/(sqrt(k) r_1/2) rises only from 0.10 (axis) to 0.125 (eta 0.11-0.14) and is 0.115 at eta 0.185. A
  sqrt(k) times region-size form is nearly flat across the jet.
