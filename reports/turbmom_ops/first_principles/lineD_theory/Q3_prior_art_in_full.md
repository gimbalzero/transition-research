# Question 3: prior art, read in full

Line D (theory), owner sandbox, 2026-12-13. Two delegated reading reports are stored verbatim beside this file
(`agent_report_prior_art_A_weinstock_vsp_prm.md`, `agent_report_prior_art_B_cambon_edqnm.md`); this file is the
comparison drawn from them, with one point I checked on paper myself (the equivalence in section 2).

**Status of the ratings.** The project's rule is that the independent prior-art agent assigns ratings. The ratings
below are proposals from this reading, for that agent and the coordinator to confirm; nothing here is entered in
`novelty.json`. No element is to be called new on the strength of this file.

## 1. What was read, and what was not

| Source | Read | Open copy |
|---|---|---|
| Van Slooten & Pope (1997) Phys. Fluids 9, 1085-1105 | all 21 pages (text layer; p. 1092 and Table I from images) | author site |
| Van Slooten, Jayesh & Pope (1998) Phys. Fluids 10, 246-265 | all 20 pages | author site |
| Kassinos & Reynolds (1996) CTR Ann. Res. Briefs, 31-51 (PRM and interacting PRM) | all 21 pages | Stanford CTR |
| Kassinos & Reynolds (1997) CTR Ann. Res. Briefs, 179-193 | all 15 pages, text layer only (garbled) | Stanford CTR |
| Campos, Duraisamy & Iaccarino (2016) Phys. Rev. Fluids 1, 064404 | 38 of 51 pages (main text and App. A) | OSTI |
| Mons, Cambon & Sagaut (2016) J. Fluid Mech. 788, 147 | all 36 pages of the preprint | HAL |
| Zhu, Cambon, Godeferd & Salhi (2019) J. Fluid Mech. 866, 5 | all 27 pages of the preprint | HAL |
| Briard, Gomez, Mons & Sagaut (2016) J. Turbul. 17, 699 | all 27 pages of the preprint | HAL |
| Briard, Grea, Mons, Cambon, Gomez & Sagaut (2018) J. Turbul. 19, 570 | all 30 text pages | HAL |
| Yoshida, Ishihara & Kaneda (2003) Phys. Fluids 15, 2385 | pp. 2385-2396 | Tsukuba repository |
| Cambon & Rubinstein (2006), NTRS preprint of Phys. Fluids 18, 085106 | 25 of 27 pages (preprint, not the journal text) | NTRS |
| Kassinos (2026) arXiv:2605.17644, "Ray-Column IPRM" | about 10 of 51 pages | arXiv |
| **Weinstock (2013) J. Fluid Mech. 727, 256-281** | **abstract only. No lawful open copy; not in the owner's Drive** | closed |
| Weinstock (1981, 1982); Cambon, Jeandel & Mathieu (1981); Cambon & Jacquin (1989); Cambon & Scott (1999); Kassinos, Reynolds & Rogers (2001); Stanford report TF-61; Herring (1974); Clark & Zemach (1995); Malkus (1954, 1956), Busse (1970) | not read | closed or not found |

So the task's list is covered in full except for **Weinstock (2013), which is the nearest paper and remains unread**,
and the older Cambon papers, whose model is described second-hand by the four later papers of the same group.

## 2. A point that changes the reading of our element E1 (checked on paper, exact)
Whole-mode replacement at a rate `sigma` by an isotropic mode of the mean energy is, at the level of second moments,
**identical to a linear relaxation of the directional spectrum toward isotropy**:
`d Phi_ij(n)/dt = (rapid distortion) - sigma [Phi_ij(n) - (q^2/8 pi) P_ij(n)]`.
(The jump process removes `sigma Phi` and returns the removed energy isotropically; the covariance equation of a
Poisson replacement process contains nothing else.) That is a Rotta term written per wave-vector direction, and its
solution is the exponentially weighted integral over the rapid-distortion solution, which is our renewal equation.
Weinstock's abstract describes "a spectral Rotta-equation" whose "solution [is] expressed in terms of the RDT
solution", with exponential growth and "the nonlinear growth rate ... determined". On this evidence the uniform-rate
model (LOOP2, LOOP5) is very probably the direction-only form of Weinstock (2013). Mons et al. (2016, p. 27) quote
Weinstock's growth rate as 0.115, against measured 0.08 to 0.2; that is closer to the data than any of ours
(0.228, 0.253 inviscid; 0.156 with viscosity; 0.038 size-carrying).

## 3. Each model, what is fitted, what was tested

**Van Slooten & Pope (1997).** Particles carry a velocity and a unit wave vector; the linear part is exact rapid
distortion (their eq. 34). The slow part is a *diffusion*: a random walk of the wave vector on the sphere at rate
`a_e eps/k` plus Langevin terms on the velocity (eqs. 50-62); the better variants add a drift of the wave vector
down the gradient of `e.b.e` (`b` the stress anisotropy). Three or four constants per variant, fitted to the
asymptotic anisotropy of homogeneous shear ("governed by convenience ... not unique"); the time scale `k/eps` comes
from a model dissipation equation with `P/eps = 1.6` built in. Tested: homogeneous shear (Table I: `b_12` -0.156 to
-0.173 against measured -0.16), rotating shear (three rates, "quantitatively poor"), axisymmetric strain, elliptic
flow. Admitted failures: energy grows much too fast in shear; rotating shear; the isotropic-diffusion variant "not
recommended". No curved flow.

**Van Slooten, Jayesh & Pope (1998).** The same model with a stochastic frequency for the time scale and a fitted
pressure-transport term, on a temporal mixing layer only (growth rate 0.0114-0.0128 against 0.014). "Expected
benefits ... have not been demonstrated."

**Kassinos & Reynolds (1996, 1997), particle representation model and its interacting extension; Campos et al.
(2016).** Linear part exact (their eqs. 17-29). Slow part: an "effective gradient" `G + (C/tau) r.d` acting on the
wave vector and the velocity (constants 2.2 and 1), plus a *rotational randomisation* of the velocity about the wave
vector at a rate `(8.5/tau) Omega* n.f.n` (`f` the circulicity tensor; 8.5 fitted); `tau` tied to a model dissipation
equation. Tested: homogeneous shear (`r_12` -0.16, `P/eps` 1.86 against 1.47), rotating shear (growth too low), strain
flows. No curved flow. Campos et al. is the same physics as a field equation on the sphere; it becomes unstable at
large strain.

**Cambon school: Mons, Cambon & Sagaut (2016); Briard et al. (2016, 2018); Zhu et al. (2019).** A two-point
spectral model: exact linear terms, nonlinear transfer by EDQNM with an *isotropic* eddy damping
`eta(k) = A [int_0^k p^2 E dp]^(1/2)`, `A = 0.36` fixed by the Kolmogorov constant, expanded in spherical harmonics
to degree 2 (4 in 2018). No constant fitted to shear data. Tested: successive strains, a straining cycle,
shear release, sustained shear, rotating shear (2019). Sustained shear: growth rate 0.33 (0.28 at degree 4) and
`2SK/eps -> 20`, against measured 0.11 and 17: "two to three times higher". Zhu et al.: with exact (untruncated)
linear terms the model *saturates* in pure shear; exponential growth returns only when Weinstock's return-to-isotropy
term (a scalar rate `phi(k)` computed from EDQNM) is added. The 2016 paper states that LRA-type closures were judged
too involved to supply an anisotropic damping. No curved flow.

**Yoshida, Ishihara & Kaneda (2003).** The LRA with a mean shear, solved perturbatively in the inertial range only:
anisotropic spectrum constants with no adjustable number (and not in good agreement with the DNS). No energy growth,
no `P/eps`, no stresses. The response correction depends on direction through the *mean strain*, not the stress.

**Kassinos (2026), partly read.** A particle model that carries wavenumber bands as well as direction; slow terms
from band-wise structure tensors; "cascade modeling is left outside". Tested on homogeneous shear among others.

## 4. Element by element

| Element of ours | Found in the sources read? | Nearest | Proposed rating |
|---|---|---|---|
| **E1a. Uniform-rate whole-mode replacement, renewal equation** | Not as a jump process. But it is moment-equivalent to a per-direction Rotta relaxation (section 2), which is what Weinstock's abstract describes. | Weinstock (2013), unread; Van Slooten-Pope isotropic diffusion (continuous, not equivalent) | **N1, low confidence** until Weinstock is read. The jump formulation itself: N2, nearest work not excluded |
| **E1b. Renewal form with a direction-dependent hazard (LOOP4, LOOP11)** | No | same | N2, nearest work not excluded |
| **E2. Rate chosen by maximum growth** | No, in eight papers read in full. Every constant there is fitted, or fixed by the Kolmogorov constant. Briard et al. (2018) take the growth rate from the largest eigenvalue of a linear operator: selection among modes, not of a closure rate. | Malkus-Busse maximum-transport ideas (not read). Q1 shows E2 is exactly "maximise the shear-stress fraction", which is that family. | **N2, nearest work not excluded.** And Q1 shows it is not a derived principle |
| **E3. Stress-projected rate `3 s (n.R.n)/q^2`** | No. Kassinos-Reynolds have a direction-dependent slow rate `n.f.n`; since `f = 1 - r - d` in homogeneous turbulence, their rate *falls* where `n.R.n` is large, the opposite trend, and it randomises polarisation, not direction. Van Slooten-Pope have a drift along the gradient of `n.b.n`. The LRA has `k.Q(q).k` with a geometric weight (Q1). EDQNM damping is isotropic. | Kassinos & Reynolds (1996) eq. 37 | **N2** (a direction-dependent slow rate built from a one-point tensor is published; this tensor and this use were not found) |
| **E4. Rate carried through a change of mean flow; curved shear and S-bend tests** | Keeping all constants fixed through a changing mean flow is what every one of these models does (strain cycles, shear release, rotation). No paper read tests any model on the Holloway-Tavoularis or Chebbi flows. | Mons et al. (2016) history tests | Carried constants: **N0/N1** (standard practice). The test on these two data sets: **N2**, with the experimental papers' own model comparisons not read |
| **E5. Size-carrying version with LRA constants, no fitted number** | No such mechanism. But parameter-free predictions of homogeneous shear exist (EDQNM: growth rate 0.33), an LRA treatment of shear exists (inertial range only), a size-carrying particle model exists (Kassinos 2026), and Weinstock's model is wavenumber-resolved with a closure-derived rate. | Weinstock (2013), unread; Briard et al. (2016) | **N2, nearest work not excluded.** It failed its frozen test (LOOP13), so there is nothing to claim |
| The LOOP6 negative (maximum growth fails under destabilising curvature) | Not found | - | N2, nearest work not excluded |
| LOOPD1 (the factor 2) | Published: the correct kernel is in Gotoh & Kaneda (2023), who also note the same slip in a 1987 paper | Gotoh & Kaneda (2023) | **N0/N1.** At most an unreported misprint in one paper; not a result |

Search depth for this table: standard (more than three primary sources read in full), except that the nearest paper
for E1, E2 and E5 is unread. Under the project's rules that caps every row at "N2, nearest work not excluded".

## 5. What must not be claimed
1. That the model is new. Its linear core is standard (N1); its uniform-rate closure is, at the moment level, a
   spectral Rotta term, probably Weinstock's.
2. That replacement is a different physical mechanism from relaxation. At second moments it is the same equation.
3. That "no fitted constant" is a distinction. The Cambon-school models have none either, and Weinstock's reportedly
   gets the growth rate (0.115) closer than ours.
4. That maximum growth is a principle, or that it is derived. It was not found in the literature read, but Q1 shows it
   is a maximum-shear-stress rule whose stated justification (competition between sizes) does not hold on the time
   scale of any of the data.
5. That `3 n.R.n/q^2` follows from the Navier-Stokes equations or from any closure. See Q1(b).
6. That the S-bend pass shows the model is right for curved flow: one flow, weak curvature, shear stress 13.7% low
   against a 15% limit; and no published model was run on the same data for comparison.
7. Any novelty rating above N2 for any element until Weinstock (2013) has been read and a second check made.

## 6. Wanted (for the owner's list)
Weinstock (2013) J. Fluid Mech. 727, 256 (decisive for E1, E2, E5); Weinstock (1981, 1982); Kassinos, Reynolds &
Rogers (2001) J. Fluid Mech. 428, 213; Cambon, Jeandel & Mathieu (1981); Cambon & Jacquin (1989); Holloway &
Tavoularis (1992) and Chebbi, Holloway & Tavoularis (1998) full texts (their own model comparisons); Malkus (1956).

## Corrections after the independent check (`agent_report_check_Q3_prior_art.md`, stored verbatim)
Verdict of the check: PASS WITH CORRECTIONS (24 of 31 claims supported by the reading reports). Accepted:
1. "Weinstock's 0.115 is closer to the data than any of ours" depends on the target: against the 0.142 used in NOTES
   it is not (ours 0.156 is nearer). Withdrawn.
2. "No published model was run on the same data" (section 5) is scoped to the papers read; the experimental papers
   and the work citing them were not read.
3. LOOPD1 row: the factor is missing in two printed sources of the group (2003 eq. 23 and the 1988 RIMS eq. 14 as read
   from a scan), plus the 1987 paper the author corrected; not "one paper". Rating unchanged (N0/N1).
4. The N2 cap is my own stricter choice, not the rule of `novelty.md` (which caps at N2 only below standard depth).
5. "Very probably the direction-only form of Weinstock (2013)" is stronger than the evidence (an abstract and two
   second-hand lines; Weinstock is wavenumber-resolved, and Zhu et al. 2019 report that his term alone saturates in
   pure shear). Read instead: structurally close, unread.
6. Nearer work for E1a and E5 that Q3 omitted: Zhu et al. (2019) eqs. 2.13-2.15, a per-wave-vector relaxation at a
   direction-independent rate added to exact linear terms (read in full by report B; its target `E^(2)` not defined
   there); Mann (1994), isotropic eddies sheared by RDT over a size-dependent lifetime (abstract only); Townsend
   (1970, 1976), finite shearing of isotropic turbulence; Maxey (1982), an equation for the effective distortion
   strain. With these, E1a is N1 at the moment level on read sources, and E5 is closer to N1 than N2 (moot: it failed).
7. Sections 2's equivalence (replacement = per-direction Rotta at second moments) has not been independently checked.
8. VSP97 constants: the isotropic variant has two (plus `C_eps1`, `C_eps2`), not "three or four". The earlier NOTES
   rating of LOOP2/5/7 as N1 on VSP97 and Q3's "continuous, not equivalent" disagree; unreconciled.
Unsearched families named by the checker: extremum-principle closures (Malkus, Busse; maximum entropy production;
Tao's maximum-information closure, arXiv:1408.0376), the eddy-lifetime RDT literature after Mann, and curved-shear
modelling. No rating above N2 for any element.
