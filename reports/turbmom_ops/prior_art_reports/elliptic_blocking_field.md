**Prior-art check: the elliptic wall-blocking field (wildcard "next foundation"), main 689afe3**

What I read in full: the Gajetti et al. 2024 Lag-EB paper (pp. 104-111), the NASA TMR ζ-f page, the code_saturne BL-v²/k theory section and the OpenFOAM v2f header. For everything else I saw only abstracts or catalogue records. Primary PDFs on HAL, AIAA and WUSTL were blocked (403/Anubis), and the NTRS scans gave no readable text.

**Already known?** Yes. The proposed field, L²∇²φ − φ = −1 with φ = 0 at walls and L built from k^{3/2}/ε, is exactly the published **elliptic-blending (EB) parameter α**:
- Manceau & Hanjalić 2002 (EB-RSM), from Durbin's elliptic relaxation (1991, 1993). Verified by the code_saturne form α − L²∇²α = 1, α_wall = 0, and by Gajetti eq. 10.
- It is also used in eddy-viscosity models: BL-v²/k (Billard & Laurence 2012) and Lag-EB k-ε (Lardeau & Billard 2016; Tunstall et al.).

It is already used as a wall-proximity gate on terms that are not wall terms:
- In BL-v²/k, α³ switches C_ε2 towards C_ε4.
- In Lag-EB, (1−α)³ gates an extra ε source, and n = ∇α/|∇α| replaces the wall-normal vector.

**In what form** (verified unless marked):
- **BL-v²/k:** L = C_L[k³/ε² + C_η²(ν³/ε)^{1/2}]^{1/2}; C_L 0.164, C_η 75, C_μ 0.22, C_T 4, C_ε1 1.44, C_ε2 1.83, C_ε4 0.4, C1 1.7, C2 0.9, σ_ε 1.5.
- **Lag-EB:** same L form, C_L 0.164, C_η 75; C_μ 0.22, C_ε2 1.9, C_k 2.3. The realisability limiter ν_t = k/(√3 S̃) was "practically always" the active branch on the step.
- **v2f (Lien-Kalitzin; OpenFOAM defaults):** C_μ 0.22, C1 1.4, C2 0.3, C_L 0.23, C_η 70, C_ε2 1.9, σ_ε 1.3. The ε-equation C_ε1 formula is unverified.
- **ζ-f (2004, TMR):** C_L 0.36, C_η 85, C_T 6, C1 1.4, C2′ 0.65. Here L is also capped by k^{1/2}/(√6 C_μ|S|ζ), a shear limit that is active in shear layers. CFD-Wiki and Altair give C_L 0.25 instead.
- **EB-RSM:** constants not obtained.

**Known failures and criticisms**
- **Log layer:** the elliptic operator spuriously amplifies redistribution in the log layer (Manceau, Carlson & Gatski 2002, abstract; Manceau & Hanjalić 2000). So its reach is not limited to the viscous sublayer.
- **Kernel assumptions:** the isotropic kernel is questioned by DNS (Manceau, Wang & Laurence 2001, abstract).
- **Hump:** EB-SMC reattaches at x/c ≈ 1.30 against 1.11 measured. This is a figure reading from Thiele & Jakirlić 2007 and is still flagged unverified in wildcard STATE.
- **Step:** slow recovery after reattachment, with v2f ν_t too low there (Michelassi, Durbin & Mansour 1996, already in prior_art.md). The elliptic-relaxation SMC under-predicts the step backflow (Parneix et al. 1996, abstract).
- **Reattachment lengths:** no published v2f or EB reattachment length on Driver-Seegmiller, Le-Moin-Kim or the periodic hill was obtained. Durbin 1995 (AIAA J 33, 659) computes the step but is not open. One secondary summary says EB-RSM "performed overall well" on the hill and NACA 4412; I did not verify this.
- **Rows with no source found:** Coleman-Rumsey-Spalart bubbles, free shear flows (jets, mixing layer), and plain channel or boundary-layer scores for EB/v2f.
- **Away from walls (unverified):** the models are said to revert to their homogeneous k-ε or SMC form, so the round-jet anomaly should persist.
- **Confinement to the near-wall region:** not quantified in any source I read. I found no published α profile across a detached shear layer one layer-thickness from the wall.

**Elliptic or Poisson fields as a wall-distance substitute**
- **Geometry-only (no turbulence length):** Poisson or eikonal wall distance (Fares & Schröder 2002; Tucker 2003). Citations verified via secondary sources.
- **One-equation setting:** a wall-distance-free WA2018-EB (Han, Rahman & Agarwal 2018) and a wall-distance-free SA (Rahman et al. 2015) exist, both abstract only. How they replace d is unverified.
- **Two-equation setting:** wall-distance-free Lag-EB SST (Shang 2020, thesis abstract).

**What is untried** (about 60% confident; only open sources searched):
- α evaluated on the project's DNS (d/L or α at the stress peak) to separate crest separations from flat-plate bubbles.
- α as the sole gate between attached and free-shear behaviour in a one-equation or algebraic closure, scored on jets, wakes and walls together.
- α profiles in detached shear layers.

**Sources**
- Gajetti et al. 2024, OpenFOAM J. 4, 104-116 (read, open): https://iris.polito.it/bitstream/11583/2992960/1/18thOpenFOAMWorkshop_lagEB.pdf
- TMR ζ-f page (read): https://tmbwg.github.io/turbmodels/k-e-zeta-f.html
- code_saturne theory, turbul.tex (read): https://sources.debian.org/src/code-saturne/6.0.2-2/docs/theory/turbul.tex
- OpenFOAM v2f.H (read): https://cpp.openfoam.org/v8/v2f_8H_source.html
- Manceau, Carlson & Gatski 2002, Phys. Fluids 14, 3868 (abstract): https://hal.archives-ouvertes.fr/hal-02990484
- Han, Rahman & Agarwal 2018, AIAA 2018-4044 (abstract): https://profiles.wustl.edu/en/publications/wall-distance-free-wray-agarwal-turbulence-model-with-elliptic-bl/
- Shang 2020, MS thesis, WUSTL (abstract): https://repository.library.washu.edu/eng_etds/527

**Papers to register** (format: Key | citation | URL or DOI | use | PDF)
- ManceauHanjalic2002 | Manceau & Hanjalić (2002) Phys. Fluids 14, 744-754 (pages unverified) | https://hal.archives-ouvertes.fr/hal-02990466 | prior_art (EB field); not read | open (HAL, blocked to agent)
- ManceauCarlsonGatski2002 | Phys. Fluids 14, 3868-3879 | 10.1063/1.1511547; hal-02990484 | prior_art; abstract | open (HAL)
- Manceau2015 | IJHFF 51, 195-220 | hal-01092931 (unverified) | prior_art; not read | wanted
- BillardLaurence2012 | IJHFF 33, 45-58 (pages unverified) | doi? | prior_art; constants via code_saturne | wanted
- LienKalitzin2001 | IJHFF 22, 53-61 | doi? | prior_art; constants via OpenFOAM | wanted
- Hanjalic2004zf | Hanjalić, Popovac & Hadžiabdić, IJHFF 25, 1047-1051 | 10.1016/j.ijheatfluidflow.2004.07.005 | prior_art; via TMR | wanted
- Durbin1993 | JFM 249, 465-498 (unverified) | doi? | prior_art; not read | wanted
- Durbin1995AIAA | AIAA J. 33(4), 659-664 | 10.2514/3.12628 | prior_art; not read | wanted
- LardeauBillard2016 | AIAA 2016-1600 | 10.2514/6.2016-1600 | prior_art; not read | wanted
- Gajetti2024 | OpenFOAM J. 4, 104-116 | 10.51560/ofj.v4.133 | prior_art; read | open (CC BY-SA)
- HanRahmanAgarwal2018 | AIAA 2018-4044 | 10.2514/6.2018-4044 | prior_art; abstract | wanted
- Rahman2015SA | wall-distance-free SA, AIAA J. (details unverified) | 10.2514/1.J053865 (unverified) | prior_art; not read | wanted
- FaresSchroder2002 | IJNMF 39, 743-762 | doi? | prior_art; not read | wanted
- Tucker2003 | JCP 190, 229-248 | doi? | prior_art; not read | wanted
- Shang2020 | MS thesis, WUSTL | 10.7936/3p8w-nm39 | prior_art; abstract | open (blocked to agent)
