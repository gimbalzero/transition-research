INVENTOR REPORT  item=roll-carried stress  commit=411233e

BOTTOM LINE
- No candidate here is shown to reach the 0.5-3% row limits, and I expect none will.
- One linear mechanism cannot cover both rotation/curvature and Couette.
- My first choice (C1, a roll equation with the straight-channel eddy viscosity) failed its own pre-written kill line (S-A), after a numerical fix made once the first numbers were out. It is dead in that form.
- What I would try next is the same roll equation using the background closure's own viscosity (C2). That is a repair after a failure and is untested.

SUMMARY
| | Candidate | Covers | Screen | Predicted | Result (screen-grade) |
|---|---|---|---|---|---|
| C1 | Mean-field roll on the channel eddy viscosity | rotation, curvature | S-A marginality; S-B onset | lambda* 0.5-2; no enhancement without supercriticality | S-A: kill line fired. S-B: not killed, but weak |
| C2 | Same roll equation on the background model's own stresses | rotation, curvature | eigenvalue on solved S-RSM profiles | supercritical on the concave side | not run |
| C3 | C1 plus a forcing from small-scale normal stresses | also Couette | growth on formula profiles | Couette grows, channel grows too | not run; D81 K2a already suggests it |
| C4 | Forced lift-up roll, finite gain, no instability | also Couette | S-C, formulas only | Couette/channel efficiency >= 2 | 20 as written (biased); 1.9-2.1 fair (post hoc) |

WHY ONE LINEAR MECHANISM CANNOT COVER BOTH
Take the streamwise-invariant part (kx = 0), velocities u (streamwise), v (wall-normal), w, about a mean U, with a positive eddy viscosity nu_b for the other scales.
- The (v,w) energy equation has no term containing U. With no rotation or curvature it only has dissipation, so rolls decay whatever the shear. u gets transient growth only.
- Rotation and curvature add one linear term that feeds v from u. That gives a true instability.
- Plane flows with rotation, kx = 0 and constant viscosity map exactly onto Rayleigh-Benard convection, with Ra = Re^2 R_Om (1 - R_Om) ([Eckhardt, Doering & Whitehead 2020](https://arxiv.org/abs/2006.09642)). At zero rotation Ra = 0.
- So Couette rolls need a source that the kx = 0 linear equations do not have: fluctuations with kx != 0 (the self-sustaining process, Waleffe 1997) or anisotropy of the modelled stress (C3).
- One set of equations with two source terms can hold both (C3). One instability cannot.

----------------------------------------------------------------------
CANDIDATE 1: mean-field roll (quasi-linear, kx = 0)

Mechanism. Where angular momentum (or absolute vorticity) is distributed unstably, streamwise rolls grow until the momentum they carry has flattened the mean enough to stop them.

Equations, from the momentum equation (kx = 0 perturbation, span wavenumber k). Om_s = -Om for system rotation, U/r for curvature. g = U' (plane) or dU/dr - U/r. D = d/dy.
- streak: D(nu_b D u) - k^2 nu_b u = (g + 2 Om_s) v
- roll: V[v] = 2 k^2 Om_s u, where V[v] = nu_b (D^2-k^2)^2 v + 2 nu_b' (D^3 - k^2 D) v + nu_b'' (D^2+k^2) v
- mean: (nu + nu_b) g + stress_roll = total stress, with stress_roll = -sum over modes of A_k^2 u_k v_k / 2
- amplitudes: the smallest A_k^2 >= 0 such that no k is unstable about the resulting mean. So k is not chosen.

In curvature, D*U = dU/dr + U/r = g + 2 Om_s, so instability needs (U/r) D*U < 0 (Rayleigh). The viscous curvature terms are dropped, which is good for r_c/H >= 6 only.

Exact / assumed / constants.
- Exact: the Coriolis and curvature coupling, the momentum balance, and zero roll stress when there is no unstable region.
- Assumed: eddy viscosity acting on the roll with turbulent Prandtl number 1; quasi-linearity (no roll-roll interaction); kx = 0 only; marginal saturation.
- New constants: 0.

Field form. In 2-D/3-D the rolls are solutions of the same momentum equations with the same closure, so no new law is needed. The 1-D rule is the quasi-linear reduction, ODEs in y. Two things need a ruling: (i) whether this is "one-dimensional" under SPEC section 2; (ii) section 4, because A = 0 is always a solution (unstable when supercritical), so the two starts need a roll seed or rows will read "not unique".

Families.
- F1 channel, pipe: exactly zero.
- F2 Couette, Couette-Poiseuille: exactly zero, so no help.
- F3 rotating channel (12) and curved channel (10): active. The roll modes span the gap, so they also reach the stable or convex side, which is physical. They vanish everywhere only when no region is unstable.
- F3 rotating pipe: exactly zero for axisymmetric modes (Rayleigh-stable).
- F4 (on paper only), F5, F6, F7, F8: zero, no rotation or curvature. No harm by construction.

Ceiling. At large Ra this tends to the neutral core. R28 already imposed U' >= 2 Om on a mixing-length base and got unstable-wall errors of -6% to +19% (corrected 2026-12-27: -1% to +19% where the solve converges, 8 of 14 cells) in Re_tau (roughly twice that in C_f) for Ro <= 0.9. A perfect roll model does not remove the wall-layer error.

Differences from ledger negatives.
- #105/#106: there, marginality set the whole nu_t from Tollmien-Schlichting or energy modes. Here it only sets the roll amplitude. But S-A below shows the same weakness: observed means are not marginal under the assumed operator.
- R21/R38/R46 (local Richardson factors): this is non-local, with no fitted function.
- D80 (two-field class): adds a mode outside the class, but does nothing for Couette.
- D81: no constitutive nonlinearity here.

Precedent. The ingredients are published: the Rayleigh-Benard map above; mean-field convection (Herring 1963); the triple decomposition with eddy viscosity (Reynolds & Hussain 1972); eddy-viscosity linear operators on turbulent channel flow ([Hwang & Cossu 2010](https://www.cambridge.org/core/product/915E5F08F0462D1161D1B4E9745AE29D)). One search found no mean-field or quasi-linear momentum closure for Dean or Gortler rolls. That is shallow; I claim no novelty.

Screen S-A, lines written before running. Data: Porpora curved channel Re_b 20000 and 40000, r_c/H 6, 10, 20, 40.5 (rows are Re_b 87000). nu_b = Cess channel form (kappa 0.426, A 25.4, del Alamo & Jimenez 2006). Mean = DNS. lambda* = factor on the coupling that makes the least stable mode neutral (1 = marginal, below 1 = still unstable). A saturated single-mode state must have lambda* = 1. Kill: lambda* > 3 or < 1/3 at two or more of r_c/H 6, 10, 20 at Re_b 40000.

| r_c/H | 6 | 10 | 20 | 40.5 |
|---|---|---|---|---|
| lambda*, 20000 | 0.256 | 0.333 | 0.479 | 0.637 |
| lambda*, 40000 | 0.243 | 0.307 | 0.444 | 0.616 |

The line fires (6 and 10 are below 1/3; 10 only just). Disclosure: my first script made nu_b jump at mid-gap, which gave grid-dependent lambda* near 1e-3. I replaced it with a continuous blend of the two walls' u_tau after seeing those numbers. The check case gives Ra_c = 1708.8 (exact 1707.8, coarser k grid).

The assumption that broke: the eddy viscosity acting on the roll is the straight-channel one. Since lambda* scales about as nu_b^2, marginality needs nu_b larger by about 2.0, 1.8, 1.5 and 1.3 at r_c/H 6, 10, 20, 40.5 (arithmetic on the table). A fitted multiplier would be a rescue and I do not propose it.

Screen S-B. Mean = straight-channel Cess profile (no rolls); lambda0 is its lambda*. E = median DNS nu_t / Cess nu_t over 0.7 <= y/H <= 0.9. Prediction: E >= 1.2 only where lambda0 < 1, and E rises as lambda0 falls. Kill: E >= 1.2 with lambda0 > 1.5.

| r_c/H (20000 / 40000) | 6 | 10 | 20 | 40.5 |
|---|---|---|---|---|
| lambda0 | 0.066 / 0.060 | 0.089 / 0.080 | 0.149 / 0.132 | 0.275 / 0.243 |
| E | 2.88 / 2.99 | 3.23 / 3.64 | 2.58 / 3.16 | 1.84 / 2.36 |

Not killed, but no case is subcritical, so onset is untested. The monotonic prediction fails between 6 and 10. Post hoc: (1/lambda0)^(1/3), the convective flux scaling, gives 2.5, 2.3, 2.0, 1.6 at 40000 against E of 3.0, 3.6, 3.2, 2.4. Same order; not evidence.

----------------------------------------------------------------------
CANDIDATE 2: roll equations on the background closure's own stresses (repair of the S-A failure)

Mechanism. Rotation also energises the small scales on the destabilised side. The viscosity felt by a roll is therefore the local rotated one, not the straight-channel one. Take nu_b from the stress-carrying background closure (for example the published EB-RSM, nu_b = C_mu <vv> T), and solve C1's roll equations on it.

Why it might help. S-RSM is 8% to 3% low on the concave wall, and its velocity peak sits near mid-gap (0.50-0.51) where the DNS has 0.63-0.67. Roll transport would move it the right way.

Exact / assumed / constants. As C1; no new constant beyond the background closure's. It inherits EB-RSM's constants, part of which were informed by rotating homogeneous shear, and S-PHI's result that the closure is not adopted.

Families. Zero rolls in straight flows, so those rows equal the background model's. Couette stays 5% low. The rotating pipe is unchanged.

Risk. Double counting: the stress model's Coriolis response may already stand for part of the roll stress. In the curved channel the convex error could worsen.

Screen (not run). lambda0 on the already solved S-RSM curved profiles (screen solves, not rows), with nu_b = the model's own eddy-viscosity equivalent.
- Predicted: lambda0 < 1 at r_c/H 10-40.5.
- Kill: lambda0 >= 1 (no roll exists, so it changes nothing), or lambda0 < 0.1 (rolls would swamp an error of only 3-8%).
It applies a candidate's operator to a model solution, so the coordinator should decide whether that is within "data-only".

----------------------------------------------------------------------
CANDIDATE 3: one roll equation with two sources (covers Couette)

Mechanism. A streak changes the direction of the mean shear and so the small-scale normal stresses. Their cross-plane gradients push v and w, which lift more streak. The streamwise-vorticity equation is then forced by d2(vv-ww)/dydz + (d2/dy2 - d2/dz2) vw, in addition to C1's Coriolis term.

Field form. A quadratic stress-strain term, such as QCR, in the background closure. 1-D form: C1's mode equations plus a v-w source linear in Du and ku.

Constants. One coefficient. It can be measured on channel log-layer <ww>-<vv>, a calibration flow (measured). D81 gets it from rapid-distortion theory instead (derived, with the truncation order chosen).

Families. F2 is active. F3 as C1, plus forcing. F1 channel is NOT zero: D81 K2a found growth in the channel too. So "vanishes by itself" fails, and the channel would have to be refitted as a calibration flow. F5, F6 and F8 inherit whatever happens in wall flows. F7 free layers have shear, so streamwise modes can in principle be forced: unchecked.

Precedent. QCR sustains Couette rolls ([Coleman, Garbaruk & Spalart 2014](https://ntrs.nasa.gov/citations/20140016390); Spalart, Garbaruk & Strelets 2014). The momentum they carry depends strongly on the spanwise period. D81 K2c and K2d gave NO VERDICT and D81 is parked; reopening it is not my call. The minimal-k form of C1's amplitude rule is my answer to the period problem. It is untested.

Screen (not run). Linear growth on Cess Couette and Cess channel formula profiles. Kill: the channel's growth rate is at least Couette's, or Couette has none with a coefficient up to twice the measured one. Predicted: both grow.

----------------------------------------------------------------------
CANDIDATE 4: forced lift-up roll (finite gain)

Mechanism. Roll motions are ordinary turbulence at the layer's largest scale. Momentum carried per unit roll <vv> is the streak they lift from the whole velocity difference they span. A Couette roll spans wall to wall, while channel rolls span half. Rotation enters the same operator and raises the gain continuously up to C1's onset.

Field form. Stationary response of the kx = 0 operator to a forcing of local intensity (two-point, or a representative mode). Constants: one forcing intensity, fitted on the channel.

Families. Nonzero in channel and pipe (it fails "vanishes"; refit needed). Couette and CP active. F7 and F8 undefined until the forcing is specified.

Precedent. [Hwang & Cossu 2010](https://www.cambridge.org/core/product/915E5F08F0462D1161D1B4E9745AE29D), del Alamo & Jimenez 2006; ledger I10 and I24, rated N2.

Screen S-C (formulas only, no data). G = integral of roll flux / integral of v^2, with the same Cess nu for both flows. Prediction: G_Couette/G_channel >= 2; kill below 1.3.
- As written (least damped v in both, k scan from 0.5): the ratio is 21-22, with both maxima at the scan edge. This is biased, because the channel's natural roll is the second, antisymmetric v mode.
- Post hoc, fixed k 1.26, 2.5, 5 (gap = 1): 4.6-16 with the first mode; 1.89-2.05 with the channel's second mode, at Re_tau 500 and 2000.
So the fair value is about 2, which is just the roll height ratio. That information is already in the owned-width lengths (#59, D37, D41). The open quantity is the roll intensity, which this does not supply. I rank it last.

----------------------------------------------------------------------
RANKING AND WHAT I WOULD TRY FIRST
1. C2. Zero new constants, cannot disturb straight flows, addresses the named broken assumption, and could move 22 rows (rotating and curved channel). One cheap eigenvalue screen. Main doubt: double counting, and it inherits a closure that is not adopted.
2. C3. The only route to Couette and Couette-Poiseuille (up to 24 rows), with a high risk of harming channel and pipe, and a history of no verdict.
3. C1. Killed as specified. Keep its equations and its exact vanishing property.
4. C4. Adds little beyond the geometry already tried.
None reaches 0.5-3% on any evidence here.

SEPARATE: STABLE WALL (Ro 0.15) AND ROTATING PIPE (N = 1); S-RSM numbers provisional
- Rotating channel, Ro 0.15: both walls are low (-6% unstable, -31% stable). From the S-RSM table the summed wall stress, and so the pressure gradient, is about 15% low. So it is not only a stable-wall fault.
  - I suspect partly another blocker. S-PHI and the budgets show a near-cancellation of production and Coriolis in uv, where a small anisotropy error moves uv a lot.
  - Roll penetration from the unstable side could add stable-side stress. C2 would test that; I have not.
- Rotating pipe, N = 1: a different blocker. The axisymmetric mode is Rayleigh-stable, so C1 and C2 give exactly zero. The model loses its turbulence through its own stabilisation response.
  - One untested lead: a rapidly rotating pipe is linearly unstable to helical disturbances even in laminar flow (Pedley 1969). A kx != 0, m != 0 version of the roll equation on the DNS mean at a non-row Re_tau (500 or 1140) would kill or keep it. I did not run it.

SCREENS: REGISTER LINES (all screen-grade; no solver run of a flow; nothing on rows, F4 or vault)
| Count | Candidate | Flow and data | Compared | Result |
|---|---|---|---|---|
| 8 | C1, S-A | curved channel, Porpora R6/10/20/40, Re_b 20000 and 40000 | lambda* of the DNS mean under Cess nu_b | kill line fired |
| 3 | C1, S-A first script (defective nu_b) | R6 20000 and 40000, R10 20000 | same | artefact, discarded |
| 8 | C1, S-B | same 8 cases | lambda0 of the formula profile; DNS/Cess nu_t | not killed, weak |
| 4 | C4, S-C | Couette and channel, formulas, Re_tau 500 and 2000 | roll flux efficiency | as written 21-22, biased |
| 8 | C4, S-C post hoc (fixed k; second mode) | same | same | 1.9-2.1 fair |
Total to add: 31 (M 30 to 61, if formula-only work counts, as SPEC's "paper work included" suggests).

NOT CHECKED
- Curvature terms in the viscous operator, and grid effects beyond the two resolutions used (lambda* agreed to 0.001).
- The multi-mode amplitude rule of C1 was never solved; S-A tests only the single-mode consequence.
- No novelty search beyond four web searches, read from snippets only.
- R29, R38 and R46 curved numbers are pending and I did not rely on them.
- Herring 1963, Reynolds & Hussain 1972, Waleffe 1997, del Alamo & Jimenez 2006, Pedley 1969 and Spalart et al 2014 are cited from memory or from the repository's prior-art notes, not read now.

PAPERS
- Eckhardt, Doering & Whitehead 2020, JFM 903 R4, https://arxiv.org/abs/2006.09642
- Hwang & Cossu 2010, JFM 664, 51, https://www.cambridge.org/core/product/915E5F08F0462D1161D1B4E9745AE29D
- Coleman, Garbaruk & Spalart 2014, https://ntrs.nasa.gov/citations/20140016390
- Brethouwer 2017, https://arxiv.org/abs/1612.00254
- del Alamo & Jimenez 2006, JFM 559, 205
- Herring 1963, J. Atmos. Sci. 20, 325
- Reynolds & Hussain 1972, JFM 54, 263
- Waleffe 1997, Phys. Fluids 9, 883
- Pedley 1969, JFM 35, 97
- Spalart, Garbaruk & Strelets 2014, IJHFF 49, 128

FILES AND SCRIPTS
I added a detached worktree (registered in the repository's git metadata; `git worktree remove` clears it). `git status` in the main checkout is clean. Scripts are in /tmp/claude-0/s/755704392552/scratchpad/inventor_rolls/scratch/: predictions.txt, predictions3.txt, rolls_v1.py, rolls.py, couette.py, couette_posthoc.py, couette_posthoc2.py. Run with OMP_NUM_THREADS=1 and /home/user/transition-research/.venv/bin/python. I stopped one of my own runs (the first script, too slow with threading).

rolls.py (S-A, S-B), core:
```python
def cheb(N):
    x=np.cos(np.pi*np.arange(N+1)/N); c=np.r_[2,np.ones(N-1),2]*(-1)**np.arange(N+1)
    X=np.tile(x,(N+1,1)).T; D=np.outer(c,1/c)/(X-X.T+np.eye(N+1)); D-=np.diag(D.sum(1))
    return (x+1)/2, 2*D
def lam(y,D,nu,dnu,d2nu,two_Om,shear,k):   # two_Om = 2U/r, shear = dU/dr + U/r
    n=len(y); I=np.eye(n); D2=D@D; L=D2-k*k*I
    Op=np.diag(nu)@L@L + np.diag(2*dnu)@(D2@D-k*k*D) + np.diag(d2nu)@(D2+k*k*I)
    Au=D@np.diag(nu)@D - k*k*np.diag(nu); Au[0]=I[0]; Au[-1]=I[-1]
    R=np.diag(shear); R[0]=0; R[-1]=0
    M=k*k*np.diag(two_Om)@np.linalg.solve(Au,R)
    for row,bc in ((0,I[0]),(1,D[0]),(n-2,D[-1]),(n-1,I[-1])): Op[row]=bc; M[row]=0
    mu=sl.eigvals(M,Op); mu=mu[np.isfinite(mu)]
    mu=mu[(np.abs(mu.imag)<1e-8*np.abs(mu)+1e-14)&(mu.real>1e-12)]
    return 1/mu.real.max() if len(mu) else np.inf
# minimised over k: 18 points geomspace(1,30), then 9 around the best
def cess(d,h,Ret,nu):
    eta=np.clip(d/h,0,1); yp=Ret*eta
    return nu*(0.5*np.sqrt(1+(0.426*Ret)**2/9*(2*eta-eta**2)**2*(3-4*eta+2*eta**2)**2*(1-np.exp(-yp/25.4))**2)+0.5)
def nub(y,nu,ut_i,ut_o):
    ut=np.sqrt((1-y)*ut_i**2+y*ut_o**2)
    return cess(np.minimum(y,1-y),0.5,ut*0.5/nu,nu)
# Data columns (0-based): 1 y, 2 U, 8 -<u'v'>, 9 dU/dr-U/r, 10 dU/dr. nu=1/Re_b; u_tau=Re_tau*nu/0.5 (README table).
# S-A: mean = DNS U (zero at walls), nu_b=nub(y,nu,ut_i,ut_o). S-B: U from dU/dy=ut^2(1-d/0.5)/cess, ut found
# for bulk velocity 1, nu_b symmetric. E=median(uv/g / nub) on 0.7<=y<=0.9. N = 100 and 130.
```
couette.py (S-C): same cheb and cess, h = 0.5, u_tau = 1. tau = 1 (Couette) or 1-2y (channel); nu = cess of the distance to the nearer wall. v = least damped eigenvector of (Op, D^2-k^2) with clamped walls; u solves D(nu D u) - k^2 nu u = (tau/nu) v with u = 0 at walls; G = integral(-u v sign(tau)) / integral(v^2) / h. Post hoc: k in (1.26, 2.5, 5), and for the channel the second least damped mode.

Output (final runs):
```
check RB N 120 1708.780 3.054 | N 160 1708.756 3.054
R  6 Re 20000 S-A 0.256 k 4.34 | S-B 0.0662 k 3.72 E 2.88 (own-utau 2.71)
R  6 Re 40000 S-A 0.243 k 4.34 | S-B 0.0604 k 3.56 E 2.99 (2.79)
R 10 Re 20000 S-A 0.333 k 4.34 | S-B 0.0885 k 3.39 E 3.23 (3.00)
R 10 Re 40000 S-A 0.307 k 4.34 | S-B 0.0795 k 3.39 E 3.64 (3.39)
R 20 Re 20000 S-A 0.479 k 4.14 | S-B 0.149  k 3.22 E 2.58 (2.43)
R 20 Re 40000 S-A 0.444 k 4.14 | S-B 0.132  k 3.22 E 3.16 (2.97)
R 40.5 Re 20000 S-A 0.637 k 3.93 | S-B 0.275 k 3.22 E 1.84 (1.76)
R 40.5 Re 40000 S-A 0.616 k 3.93 | S-B 0.243 k 3.05 E 2.36 (2.25)
S-C as written: Re 500 ratio 20.9; Re 2000 ratio 22.0 (both maxima at k 0.5)
S-C post hoc, first mode, k 1.26/2.5/5: 15.6/9.2/4.7 (500), 15.9/9.0/4.6 (2000)
S-C post hoc, channel second mode: 2.05/2.02/1.91 (500), 2.01/1.98/1.89 (2000)
```
