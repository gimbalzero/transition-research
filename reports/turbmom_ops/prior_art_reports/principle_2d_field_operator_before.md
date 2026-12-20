## Prior art: D87 new pieces of the Principle field operator (BEFORE, origin/main 2026-12-20, standard depth)

Stored verbatim from the turbmom-prior-art agent's report (the agent had no write tool; the D87 session saved it).

**Already known?**
1. **Singular-gap identity and the cross-layer direction.** The kinematics are published as Kolář's triple decomposition of 2-D motion (Kolář 2004, read in full).
   - In principal axes ∇u = [[s, −ω], [ω, −s]] (his eq. 10). The shear part is the min of |s| and |ω|; the residual strain or residual vorticity is the excess of the larger (eqs 17–26).
   - In his normalisation |S| = 2s and |ω_total| = 2ω. The singular values of [[s, −ω], [ω, −s]] are |s ± ω|. So σ1 − σ2 = 2·min and σ1 + σ2 = 2·max, and g = min(W_k, 1/W_k) follows in one line.
   - Kolář's "basic reference frame" for 2-D shear lies at 45° to the principal strain axes. That is where the right singular vectors of this matrix lie, so the σ1 direction is one of his frame axes (my algebra, not his statement).
   - Truesdell's W_k = |W|/|D| is standard. The ratio S/Ω is used in S-A rotation corrections: SARC r* = S/ω, and Dacles-Mariani C_rot·min(0, S − Ω) with C_rot = 2 (TMR page).
   - Not found: the right singular vector used as a cross-layer or wall-normal direction in a turbulence model; the g* threshold with "roots" and borrowing; the 3-D bound g ≤ 1/3 for irrotational strain.
   - Nearest direction fields: Lag-EB uses n = ∇α/|∇α| (elliptic_blocking_field.md). Shur et al. 2015 use the vorticity direction and a dimensionless shear-layer detector, the vortex-tilting measure VTM (secondary sources only).
2. **Stream detection by kinematics.** Bounding the search by irrotationality is published. Mavriplis (1990, read) limits the Baldwin–Lomax F_max search to "the region between the wall (or wake centerline) and the first point of vanishing vorticity". Vorticity-threshold turbulent/non-turbulent detectors are standard. Griffin, Fu & Moin 2021 and the failure of vorticity edges in channels are already in edge_lobe_anchor_before.md. Not found: a scale-free shear-dominance ratio (g < g*) used as the core or stream test in ducts.
3. **Turbulent region from line searches.** Published by Mavriplis 1990 (ICASE 90-61, pp. 6–7, read):
   - wall-normal lines are built from hyperbolic meshes;
   - a line is "terminated if [it] intersect[s] a neighboring geometry component";
   - the search is bounded at the first zero of vorticity;
   - where line sets overlap, eddy viscosities are weighted by inverse wall distance.

   Not found: lines oriented by the flow (singular vector) rather than by the wall, and borrowing a direction from the nearest well-conditioned point.
4. **Sharp convex corners.** TMR (S-A page, read) states that when the nearest wall point is a sharp convex corner, d is the distance to the corner, not a wall normal. It also says grid-line searches give grid-dependent results. Transverse-curvature mixing lengths exist (Cebeci 1970; Patel 1973; Boersma & Breugem 2011, all PENDING in novelty_audit_principle.md). Not found: a traction integral along the ray weighted by the area Jacobian, a fillet-radius-to-zero limit, or a min(J, 1) cap.
5. **Ownership by the wall whose stress has not changed sign.**
   - Splitting at the zero-stress radius is classical annulus practice (principle_after_r115.md). Quarmby 1968 and Kays & Leung 1963 are recalled from memory as two-region models; their content is unverified.
   - Hanjalić & Launder 1972 (JFM 52, abstract) note that in asymmetric flows the stress "does not vanish where the mean rate of strain goes to zero".

**Known failures**
- Baldwin–Lomax line searches give several peaks in separation, and Degani–Schiff needed a cutoff for crossflow vortices (unverified, already stored).
- Mavriplis 1990 says separated flows need "refining the current algebraic model or ... an alternate field equation model".
- VTM "oscillates strongly" in inviscid regions where vorticity is near zero, so Shur et al. deactivate F_KH there (secondary). The same 0/0 ill-conditioning arises for g wherever |∇U| → 0.
- Rehme 1974: zero stress and maximum velocity do not coincide. Eggels-type DNS dispute this.
- TMR: approximate wall distances give grid-dependent results.

**Untried, as far as found (medium-low confidence):** the singular-vector direction and the g* root/borrow conditioning in a closure; g as a duct core detector; the corner fillet limit with min(J, 1).

**Sources**
- Kolář, V. (2004). 2D velocity-field analysis using triple decomposition of motion. 15th AFMC, Sydney. Read in full. https://people.eng.unimelb.edu.au/imarusic/proceedings/15/AFMC00017.pdf
- Mavriplis, D. J. (1990). Turbulent flow calculations using unstructured and adaptive meshes. ICASE 90-61, NASA CR-182102. Text pp. 1–10 read. https://ntrs.nasa.gov/citations/19910000697
- NASA TMR, Spalart-Allmaras page. Read. https://tmbwg.github.io/turbmodels/spalart.html
- Shur, Spalart, Strelets & Travin (2015). Flow Turb. Combust. 95, 709–737. Secondary only.
- Hanjalić & Launder (1972). JFM 52, 609–638. Abstract only.
- Arun & Colonius (2024). JFM 1000 R5 (arXiv:2407.08955). Abstract only. It partitions ∇u into normal straining, pure shearing and rotation.
- Unverified from memory: Truesdell 1953; Quarmby 1968 (Appl. Sci. Res. 19, 250); Kays & Leung 1963.

**Papers to register**
```
| Kolar2004 | Kolář, V. (2004). 2D velocity-field analysis using triple decomposition of motion. Proc. 15th Australasian Fluid Mech. Conf., Sydney | https://people.eng.unimelb.edu.au/imarusic/proceedings/15/AFMC00017.pdf | prior_art (D87 BEFORE): read in full; shear part = min(|s|,|ω|) in 2-D | open (upload) |
| Mavriplis1990 | Mavriplis, D. J. (1990). Turbulent flow calculations using unstructured and adaptive meshes. ICASE Rep. 90-61, NASA CR-182102 | https://ntrs.nasa.gov/citations/19910000697 | prior_art (D87 BEFORE): read; BL normal lines, search bounded at first vanishing vorticity | open NTRS (upload) |
| Mavriplis1990AIAA | Mavriplis, D. J. (1990). Algebraic turbulence modeling for unstructured and adaptive meshes. AIAA Paper 90-1653 | doi? | prior_art (D87 BEFORE): cited by Mavriplis1990; not read | wanted |
| TMR_SA | NASA Turbulence Modeling Resource, Spalart-Allmaras page | https://tmbwg.github.io/turbmodels/spalart.html | prior_art (D87 BEFORE): d at sharp convex corners; SARC, SA-R constants | open web |
| Shur2015SLA | Shur, M. L., Spalart, P. R., Strelets, M. Kh. & Travin, A. K. (2015). An enhanced version of DES with rapid transition from RANS to LES in separated flows. Flow Turb. Combust. 95, 709-737 | doi? | prior_art (D87 BEFORE): VTM shear-layer sensor; secondary only | wanted |
| HanjalicLaunder1972RSM | Hanjalić, K. & Launder, B. E. (1972). A Reynolds stress model of turbulence and its application to thin shear flows. JFM 52, 609-638 | 10.1017/S002211207200268X | prior_art (D87 BEFORE): abstract | wanted |
| ArunColonius2024 | Arun, R. & Colonius, T. (2024). Velocity gradient partitioning in turbulent flows. JFM 1000, R5 | https://arxiv.org/abs/2407.08955 | prior_art (D87 BEFORE): abstract | open arXiv (upload) |
| Quarmby1968 | Quarmby, A. (1968). An analysis of turbulent flow in concentric annuli. Appl. Sci. Res. 19, 250-273 | doi? | prior_art (D87 BEFORE): two-region annulus model, content unverified | wanted |
```

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Kolář 2004 (2-D triple decomposition: shear part = min(|s|,|ω|), shear frame) with Mavriplis 1990 (Baldwin-Lomax lines bounded at first vanishing vorticity)
difference: singular-vector cross-layer direction with g*-conditioned roots and direction borrowing inside a closure; not found
would_change: a turbulence model or wall-distance-free method that uses the dominant singular vector or Kolář's shear frame as its normal direction (toward N1)
```

Sub-ratings:
- (1) Identity: N1 (Kolář 2004, rearranged). Its use as a conditioned direction: N2.
- (2) Kinematic stream test: N2. Bounding by irrotationality is N1 (Mavriplis 1990); the scale-free g < g* form in ducts was not found.
- (3) Line-search turbulent region: N1 (Mavriplis 1990). The borrowing rule was not found.
- (4) Sharp corners: N2. The corner-distance convention is N0 (TMR); the fillet limit and min(J, 1) were not found.
- (5) Ownership by the wall whose stress has not changed sign: N1, low confidence (annulus split at the zero-stress radius; primary unread).

Overall: N2.
