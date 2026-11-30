# Software landscape for hypersonic boundary-layer stability, receptivity, nonlinear evolution and DNS

Scope: an inventory of open and controlled tools, with capabilities, license, language, maintenance status and fit as building blocks for a new open-source transition-prediction framework. Research date: 2026-11-22. GitHub metadata (license, language, last push, stars) comes from the GitHub REST API on 2026-11-22/23 unless another source is given.

## Q1. HYMOR (Antón-Álvarez & Lozano-Durán, Comput. Phys. Commun. 2026): capabilities, license, repo, languages, gas models

### Takeaway
Verified. HYMOR is real and MIT-licensed, written in MATLAB and Julia, and published in CPC (DOI 10.1016/j.cpc.2026.110340). It is a 2D/axisymmetric shock-fitting, finite-volume base-flow solver with global modal, transient-growth and freestream-receptivity (optimal forcing) analysis. It has five thermochemical models. It is a global linear-stability tool, not a DNS, PSE/LST, or nonlinear code.

### Cited Findings
- Title (arXiv): "HYMOR: An open-source package for global modal, non-modal, and receptivity analysis in high-enthalpy hypersonic vehicles". Authors are Adrián Antón-Álvarez and Adrián Lozano-Durán. v1 was posted 4 Apr 2026 and v2 on 23 Jun 2026. The abstract says the code "is released under the MIT license" and gives MATLAB and Julia implementations — [arXiv:2604.03824](https://arxiv.org/abs/2604.03824)
- Journal DOI 10.1016/j.cpc.2026.110340 (Computer Physics Communications), cited in the repository README badge — [GitHub AdrianAA00/HYMOR](https://github.com/AdrianAA00/HYMOR); [doi.org/10.1016/j.cpc.2026.110340](https://doi.org/10.1016/j.cpc.2026.110340)
- Canonical repo: github.com/AdrianAA00/HYMOR (MIT; GitHub lists Julia as the main language; created 2026-03-12; last push 2026-11-20; about 19 stars). Read-only mirror: github.com/ALD-Lab/HYMOR. Issues and PRs go to the AdrianAA00 repo — [AdrianAA00/HYMOR](https://github.com/AdrianAA00/HYMOR); [ALD-Lab/HYMOR](https://github.com/ALD-Lab/HYMOR)
- Flow solver (README): 2D and 3D-axisymmetric compressible Navier–Stokes; second-order finite volume; RK4 explicit time stepping or implicit backward Euler with dual time stepping. The bow shock is fitted as a freely moving cubic spline with Rankine–Hugoniot jump conditions, which avoids carbuncle. Geometries: blunt wedge/cone, cylinder/sphere, wedge/cone, plus custom curvilinear mappings. NRCBC, slip and Navier-slip BCs are included — [HYMOR README](https://github.com/AdrianAA00/HYMOR)
- Thermochemistry (README): CPG, Frozen-RTV, Chemical-RTV, Chemical-RTVE (equilibrium) and NonEq-RTVE (chemical non-equilibrium). Equilibrium properties come from Cantera and are stored as RBF fits (README claims about a 1000x speedup). Atmospheres: Earth, Mars, pure CO2. Transport: Sutherland, or collision integrals with Wilke / Mathur–Saxena mixing. Note that "NonEq-RTVE" is chemical non-equilibrium with thermal equilibrium, so there is no two-temperature model — [HYMOR README](https://github.com/AdrianAA00/HYMOR)
- Analyses (README): (i) global modal analysis by ARPACK IRAM with a GPU-accelerated exponential spectral transformation (no shift-invert LU); (ii) transient growth in the Chu energy norm (Lanczos + matrix exponentials); (iii) freestream receptivity, the optimal freestream disturbance coupled through linearized Rankine–Hugoniot conditions, with Fourier decomposition in the streamwise direction; (iv) a MATLAB option for non-axisymmetric disturbances (azimuthal wavenumber m) on axisymmetric base flows. Linearization of the discrete operators, shock perturbations included, is automatic — [HYMOR README](https://github.com/AdrianAA00/HYMOR)
- Tutorials: channel flow, pipe flow, hypersonic cylinder, hypersonic blunt cone / entry capsule with real-gas effects — [HYMOR README](https://github.com/AdrianAA00/HYMOR)
- Follow-on application: "Global modal/non-modal analysis of high-enthalpy Martian entry vehicles" (Antón-Álvarez & Lozano-Durán, arXiv 24 Sep 2026). It covers a Mach 26 capsule. Axisymmetric global modes are stable; transient growth in the shear-entropy layer is the proposed pathway — [arXiv:2609.28885](https://arxiv.org/abs/2609.28885)

### Inferences
- HYMOR is the most complete open, permissively licensed code found for shock-fitted global stability and receptivity with real gas. That makes it a strong building block for the blunt-body, entropy-layer and freestream-receptivity parts of a framework. Its second-order FV, 2D/axisymmetric scope and MATLAB/Julia stack limit it for 3D geometries and for high-order wave-packet propagation. It has no spatial marching (PSE/OWNS) and no nonlinear transition.
- MIT licensing means HYMOR code can be absorbed into a framework under any license (GPL or permissive).

### Gaps
- I could not read the CPC version of record (paywalled), so volume and page numbers are not confirmed. The publication month comes from a search snippet (August 2026) and is unverified.
- No independent cross-validation of HYMOR results by other groups was found. That is expected for a 2026 release.

## Q2. NASA LASTRAC 3.0 availability and export restrictions; FUN3D/OVERFLOW coupling (Vogel et al.)

### Takeaway
LASTRAC 3.0 (LAR-19464-1) is a "U.S. Government Purpose Release": only federal employees and contractors working on federal projects can get it. The older LASTRAC (LAR-16260-1) is "U.S. Release Only". Neither is open source. The CFD coupling is real, but the attribution is split. The FUN3D–LASTRAC coupling is Paredes/Hildebrand/Choudhari et al. (AIAA 2022-1952; MDPI Mathematics 2025). The OVERFLOW–LASTRAC coupling is Venkatachari et al. (AIAA 2022-3682), extended to high speed in AIAA 2023-0438. Vogel & Choudhari wrote the 2024 high-speed enhancement paper (AIAA 2024-1159). Crediting the coupling to "Vogel et al." alone is incomplete.

### Cited Findings
- LASTRAC 3.0 (LAR-19464-1) is the first U.S. release of LASTRAC for chemically reacting flows and is backward compatible with the 2004 release. Gas models: perfect, equilibrium, chemical non-equilibrium, thermal non-equilibrium (two-temperature). The default is a 5-species air model; users can supply chemistry as tables or a DLL. Methods: LST and linear/nonlinear PSE for 2D, axisymmetric, infinite swept-wing, and full 3D boundary layers. **Nonlinear PSE supports perfect gas only**; reacting NPSE is planned. Python utility scripts are included. Requires fftw and MKL. Runs on Linux and macOS (Intel only) — [NASA Software Catalog LAR-19464-1](https://software.nasa.gov/software/LAR-19464-1)
- Release type: "U.S. Government Purpose Release", "only available for use by federal employees and contractors", for federal projects only. The catalog page has no explicit ITAR/EAR statement — [NASA Software Catalog LAR-19464-1](https://software.nasa.gov/software/LAR-19464-1)
- Original LASTRAC (LAR-16260-1): LST/PSE compressible boundary-layer stability and transition prediction. Release type "U.S. Release Only" — [NASA Software Catalog LAR-16260-1](https://software.nasa.gov/software/LAR-16260-1)
- Foundational documentation: Chang, "The Langley Stability and Transition Analysis Code (LASTRAC): LST, Linear and Nonlinear PSE for 2-D, Axisymmetric, and Infinite Swept Wing Boundary Layers", NASA/TM-2004-213233 — [NASA TM-2004-213233](https://www.cs.odu.edu/~mln/ltrs-pdfs/NASA-2004-tm213233.pdf)
- Reacting-flow extension: "Hypersonic Chemically Reacting Boundary-Layer Stability using LASTRAC" (NTRS 20190000994) — [NTRS PDF](https://ntrs.nasa.gov/api/citations/20190000994/downloads/20190000994.pdf?attachment=true)
- FUN3D–LASTRAC: "Coupling of the FUN3D Unstructured Flow Solver and the LASTRAC Stability Code to Model Transition", AIAA 2022-1952 (SciTech 2022). It is an automated iterative loop that needs no user action between iterations, tested on a flat plate and an NLF(1)-0416 airfoil. A reference list credits Hildebrand, Chang, Choudhari, Li, Venkatachari and Paredes. I did not confirm the author list on the AIAA page — [AIAA 2022-1952](https://arc.aiaa.org/doi/abs/10.2514/6.2022-1952)
- "PSE-Based Aerodynamic Flow Transition Prediction Using Automated Unstructured CFD Integration": Hildebrand, Choudhari, Li, Paredes, Venkatachari et al., Mathematics 13(7):1034 (2025). It compares FUN3D–LASTRAC against OVERFLOW–LASTRAC — [MDPI](https://www.mdpi.com/2227-7390/13/7/1034); [NTRS PDF](https://ntrs.nasa.gov/api/citations/20250000698/downloads/Hildebrand_Coupling_MDPI_final.pdf)
- OVERFLOW–LASTRAC: "Boundary-Layer Transition Prediction Through Loose Coupling of OVERFLOW and LASTRAC", AIAA 2022-3682 (Aviation 2022). The slides are filed under B. Venkatachari — [AIAA 2022-3682](https://arc.aiaa.org/doi/10.2514/6.2022-3682); [NTRS slides](https://ntrs.nasa.gov/api/citations/20220006649/downloads/Aviation2022_overflow_lastrac_bvenkatachari%20_slides.pdf)
- High-speed extension: "CFD Integrated Transition Modeling for High-Speed Flows via Coupled OVERFLOW-LASTRAC Analysis", AIAA 2023-0438. It targets first-mode, second-mode and crossflow transition. Per search snippets, low-speed intermittency parameters suit only some high-speed cases. Author list not confirmed — [doi:10.2514/6.2023-0438](https://dx.doi.org/10.2514/6.2023-0438)
- Vogel & Choudhari, "Enhancements to Linear Stability(-Solver)-Based, CFD-integrated Transition Prediction for High-Speed Flows", cited as AIAA 2024-1159 (SciTech 2024). The NTRS PDF outline covers hypersonic transition correlations, freestream disturbance characterization, receptivity coefficient, and determination of A_tr — [NTRS 20230015955 PDF](https://ntrs.nasa.gov/api/citations/20230015955/downloads/Vogel_SciTech_0124_v2pt0.pdf); [ICAS 2024 overview paper](https://www.icas.org/icas_archive/icas2024/data/papers/icas2024_0081_paper.pdf)
- NASA's own overview of integrated transition prediction (Choudhari, CFD workshop 2025) — [NTRS PDF](https://ntrs.nasa.gov/api/citations/20250004462/downloads/Choudhari_CFD_Workshop_0525_Rev1.pdf)

### Inferences
- LASTRAC is not usable as an open building block. A new framework could reproduce its interface pattern (CFD profile extraction, trajectory definition, LST/PSE N-factor, intermittency feed-back) and use the published NASA FUN3D/OVERFLOW coupling papers as the reference design and benchmark set.
- The A_tr / receptivity-coefficient approach in Vogel & Choudhari 2024 is the closest NASA analogue to an amplitude-method transition criterion. It is a natural point to bring in receptivity tools such as HYMOR, LASTFit or HLNS.
- FUN3D and OVERFLOW are themselves NASA-controlled software (not researched in depth here). The coupled workflow is therefore unavailable to non-U.S. users.

### Gaps
- No public ECCN/ITAR classification for LASTRAC was found. The catalog only states the release category.
- I could not read the full text of AIAA 2024-1159 (the PDF text was not extractable), so its specific enhancements are not verified beyond the section headings.
- The exact author lists of AIAA 2022-1952 and 2023-0438 were not confirmed on the publisher pages.

## Q3. Nonlinear One-Way Navier–Stokes (NOWNS): is any implementation public?

### Takeaway
I found no public NOWNS implementation. The arXiv paper has no code-availability statement or repo link, and GitHub searches for OWNS/one-way Navier–Stokes returned nothing relevant. The attribution "Colonius group, Towne, Rigas, Sleeman et al. 2024" is partly wrong. The NOWNS papers are by **Sleeman, Lakebrink & Colonius**. Towne and Rigas authored the earlier *linear* OWNS work, not NOWNS.

### Cited Findings
- Sleeman, Lakebrink & Colonius, "The Nonlinear One-Way Navier-Stokes (NOWNS) Approach for Boundary-Layer Transition", AIAA 2024-3530 (Aviation 2024). Per search snippets, it matches NPSE accuracy against DNS and handles an oblique-wave breakdown case where NPSE fails — [doi:10.2514/6.2024-3530](https://doi.org/10.2514/6.2024-3530)
- Journal version: "Boundary-Layer Stability Analysis Using the Nonlinear One-Way Navier–Stokes Approach", AIAA Journal, DOI 10.2514/1.J064909. arXiv 2409.17274: submitted 25 Sep 2024, v3 21 Jan 2025, by Sleeman, Lakebrink, Colonius. **The arXiv page has no code/data availability statement or repository link** — [arXiv:2409.17274](https://arxiv.org/abs/2409.17274); [AIAA J](https://arc.aiaa.org/doi/10.2514/1.J064909)
- The validation in the NOWNS preprint is low-speed (Blasius, against NPSE and DNS). Hypersonic NOWNS was not shown in the material I found — [arXiv:2409.17274](https://arxiv.org/abs/2409.17274)
- A K-/H-type transition application with NOWNS appears as a Springer book chapter — [Springer chapter](https://link.springer.com/chapter/10.1007/978-981-96-9829-5_19)
- Linear OWNS lineage: Towne, Rigas, Kamal, Pickering & Colonius, "Efficient global resolvent analysis via the one-way Navier–Stokes equations", JFM 948 (2022). It refers to Kamal et al. (2021) for code details. No repository is given — [JFM](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/efficient-global-resolvent-analysis-via-the-oneway-navierstokes-equations/279B603FEEB9A10F3C463221A86D03D4); OWNS-R: [arXiv:2111.10040](https://arxiv.org/pdf/2111.10040)
- Hypersonic linear OWNS application: "Linear Analysis of Boundary-Layer Instabilities on a Finned-Cone at Mach 6" — [arXiv:2303.10747](https://arxiv.org/pdf/2303.10747)
- Newer OWNS variants, none with released code: M-OWNS, a carrier-wave-factored OWNS-R (Badcock & Mughal, arXiv Nov 2025, v2 Jul 2026, journal DOI 10.1007/s00162-026-00790-4), with no repo link — [arXiv:2511.12605](https://arxiv.org/abs/2511.12605). OWNS-Summation (arXiv 2608.01155) — [arXiv:2608.01155](https://arxiv.org/pdf/2608.01155). Greedy recursion-parameter selection — [arXiv:2506.02320](https://arxiv.org/pdf/2506.02320)

### Inferences
- An open (N)OWNS solver for compressible or hypersonic flow would fill a real gap. The method papers (OWNS-P/OWNS-R/NOWNS/M-OWNS) are detailed enough to reimplement. Sparse LU (MUMPS/PETSc, as in linstabpy) or AD-generated operators (as in BROADCAST/LASTFit) could be reused.

### Gaps
- I did not email the authors or check the AIAA J supplemental material, so a "code available on request" policy cannot be ruled out.

## Q4. Open (and controlled) LST/PSE/linear codes: pyMack, VESTA, NOLOT, STABL, GitHub PSE codes, others

### Takeaway
Open, maintained compressible local LST/PSE codes for hypersonic flow are rare and mostly very new (2026). pyMack (Python LST, MIT) is real but at v0.0.1 with almost no adoption. The mature hypersonic LST/PSE codes are all closed or controlled: VESTA (VKI, **not DTU**), NOLOT (DLR/FOI), STABL (commercial, VirtusAero), LASTRAC (NASA), and EPIC (Texas A&M; license unknown). Open global and harmonic tools are more mature: LinStab2D/linstabpy, BROADCAST, DeHNSSo, HYMOR and LASTFit.

### Cited Findings
**pyMack**
- Python local LST using Chebyshev collocation, temporal and spatial, with growth rates, neutral curves and N-factors. Covers first and second (Mack) modes, 2D and oblique waves. Built-in base flows: Blasius, compressible self-similar, Özgen; sharp cone via Mangler transformation. Depends only on numpy, scipy and matplotlib. Validated against Orszag 1971, Mack 1984, Malik 1990 TC6, Ma & Zhong 2003 and others. The README states that the first mode is "systematically under-amplified" at low-to-moderate Mach — [GitHub BARDAK1995/pyMack](https://github.com/BARDAK1995/pyMack)
- MIT. Created 2026-03-16, last push 2026-09-10, 0 stars. Zenodo record by Mert Senkardesler, DOI 10.5281/zenodo.20588214, release v0.0.1 — [Zenodo](https://zenodo.org/records/20588214); [GitHub](https://github.com/BARDAK1995/pyMack)
- The README's claim that "no open-source Python compressible LST solver existed before" is questionable. Krypton (Python linear/nonlinear PSE for compressible quasi-3D boundary layers, GPL-2.0, 2022) predates it — [SoftwareX Krypton](https://www.sciencedirect.com/science/article/pii/S2352711022001248); [GitHub ElsevierSoftwareX/SOFTX-D-22-00069](https://github.com/ElsevierSoftwareX/SOFTX-D-22-00069)
- Another small 2026 Python hypersonic LST repo exists (tomas-schmieder/hypersonic-boundary-layer-stability, MIT, 0 stars) — [GitHub](https://github.com/tomas-schmieder/hypersonic-boundary-layer-stability)

**VESTA**
- The VESTA toolkit (Pinna, AIAA 2013-2616) is a von Karman Institute (VKI) suite in MATLAB/Octave, Maxima and Fortran for boundary-layer stability and transition — [AIAA 2013-2616](https://arc.aiaa.org/doi/10.2514/6.2013-2616); [Semantic Scholar](https://www.semanticscholar.org/paper/VESTA-toolkit:-a-Software-to-Compute-Transition-and-Pinna/ce479c262cfeb96269b9621382dc119ee4a96366)
- Used in multi-tool hypersonic non-equilibrium LST comparisons — [OSTI 1634292](https://www.osti.gov/servlets/purl/1634292); [EUCASS 2013 Pinna & Rambaud](https://www.eucass-proceedings.eu/articles/eucass/pdf/2013/02/eucass5p93.pdf)
- DEKAF, a spectral multi-regime base-flow solver with thermochemistry (AIAA 2018-3380; Miró Miró, Groot, Beyak et al.), is paired with VESTA in hypersonic studies — [doi:10.2514/6.2018-3380](https://doi.org/10.2514/6.2018-3380)
- **Flag:** I found no source linking VESTA to DTU. All sources tie it to VKI. No public repository or license was found for VESTA or DEKAF.

**NOLOT**
- NOLOT (NOnLOcal Transition analysis) is a DLR–FOI compressible PSE/LST code in curvilinear orthogonal coordinates. Origin: Hein et al., DLR-IB 223-94 A56 (1994). Extended to rotating frames (Dechamps & Hein, 2016) and to harmonic LNS (NOLOT-LNS) — [DLR elib 105042](https://elib.dlr.de/105042/); [ResearchGate NOLOT-LNS](https://www.researchgate.net/publication/321705757_NOLOT-LNS_Boundary-layer_instability_analysis_for_surfaces_with_perturbations_using_harmonic-LNS)
- No public release or license was found. "Proprietary/institutional" is consistent with the evidence, but no explicit statement was found.

**STABL**
- STABL2D, the original University of Minnesota STABL, is sold commercially by VirtusAero ("contact to purchase"). It has a 2D/axisymmetric CFD solver, LST and PSE, with thermochemical non-equilibrium in both mean flow and stability. The page states no license terms or export classification — [VirtusAero STABL2D](https://virtusaero.com/stabl2d/)
- STABL's PSE-Chem was used for second-mode growth in NASA-hosted work (2010) — [NTRS 20100026467](https://ntrs.nasa.gov/api/citations/20100026467/downloads/20100026467.pdf)
- Unverified secondhand item: a search snippet cites a DDTC commodity-jurisdiction newsletter listing "STABL3D, Version 1.0, VirtusAero" as EAR99 (10/7/2026). I did not see the primary document — no primary URL obtained.

**EPIC (Texas A&M)**
- Linear and nonlinear PSE solver from the Computational Stability & Transition lab at Texas A&M, verified on the NASA Langley 93-10 flared cone and the Purdue compression cone. No license or distribution terms were found. It is **not** Purdue code; Purdue appears only as a test geometry — [TAMU thesis](https://oaktrust.library.tamu.edu/items/77b2a113-aff6-4f94-aa59-c111d92f3a55); [TAMU V&V thesis](https://oaktrust.library.tamu.edu/items/1b431f5f-8572-4fa2-9539-042a66667fa1)

**Open PSE / LST / global / harmonic codes**
- Krypton: Python linear/nonlinear PSE for transonic compressible flow in curvilinear coordinates (SoftwareX 2022). GPL-2.0, v1.0, no activity since 2023-01, only a README for documentation — [SoftwareX](https://www.sciencedirect.com/science/article/pii/S2352711022001248); [GitHub](https://github.com/ElsevierSoftwareX/SOFTX-D-22-00069)
- glimPSE: open-source *incompressible* Python linear/nonlinear PSE (CTR Annual Research Briefs 2024, Gonzalez et al.). Repository not located — [CTR brief](https://web.stanford.edu/group/ctr/ResBriefs/2024/22_Gonzalez.pdf)
- sscollis/pse: incompressible PSE, small — [GitHub](https://github.com/sscollis/pse)
- LinStab2D (Martini & Schmidt, Theor. Comput. Fluid Dyn. 2024, DOI 10.1007/s00162-024-00706-0): MATLAB, finite-difference sparse linearized compressible NS. Temporal, spatial, global and resolvent analysis on Cartesian or axisymmetric grids. GPL-3.0, last push 2026-10-24, 39 stars — [GitHub LinStab2D/LinStab2D](https://github.com/LinStab2D/LinStab2D); [TCFD](https://link.springer.com/article/10.1007/s00162-024-00706-0)
- linstabpy: Python/PETSc/SLEPc/MUMPS port for sparse stability and resolvent analysis of compressible viscous flows. GPL-3.0, created 2026-02, active (pushed 2026-11-16), 1 star — [GitHub openfluids/linstabpy](https://github.com/openfluids/linstabpy)
- BROADCAST (ONERA): high-order compressible FV code. Linearized operators via algorithmic differentiation; base flow plus global eigen/resolvent analysis for 2D/axisymmetric flows. Validated on a hypersonic flat plate. Fortran, MPL-2.0, last push 2023-10 — [GitHub onera/Broadcast](https://github.com/onera/Broadcast); [arXiv:2206.05493](https://arxiv.org/pdf/2206.05493)
- BROADCAST is used in hypersonic studies: Mach 6 cone-cylinder-flare global stability (3AF 2023) — [arXiv:2303.16325](https://arxiv.org/html/2303.16325); Mach 6 nozzle global stability — [arXiv:2504.16679](https://arxiv.org/html/2504.16679). The 2026 Mach 6 blunt-cone resolvent/receptivity paper (d'Eprémesnil, Caillaud, Lehnasch, Olazabal, Jordan) appeared in BROADCAST search results, but its abstract does not name the code — [arXiv:2601.02341](https://arxiv.org/abs/2601.02341)
- DeHNSSo / DeHNSSo-v2 (Delft Harmonic Navier–Stokes Solver, Boldini et al.): linear and nonlinear harmonic NS. v2 adds compressible flow and curvilinear grids for receptivity, nonlinear modal interaction, and localized surface features. MATLAB (and C per arXiv), GPL-3.0, active (pushed 2026-11-18). No hypersonic validation was seen — [GitHub pcboldini/DeHNSSo](https://github.com/pcboldini/DeHNSSo); [arXiv:2610.27906](https://arxiv.org/html/2610.27906)
- LASTFit Part I (LAST group, Tsinghua; Zhichao Zhu & Youcheng Xi): MPI 3D high-order finite-difference shock-fitting solver for hypersonic base flows and receptivity. Nonlinear NS plus AD-generated linearized NS on a shared moving-shock framework. Examples: cylinder, parabolic leading edge, blunt cone at AoA, HIFiRE-5-type elliptic cone. **Perfect gas only**; 5- and 11-species models are planned for Part II. Fortran, BSD-3-Clause, published 2026-11-10 (brand new, 0 stars). The README points issues to zzc-thu/LASTFit, but the visible repo is zzc-thu/LastFit2 — [GitHub zzc-thu/LastFit2](https://github.com/zzc-thu/LastFit2)
- Method precedent for shock-fitting HLNS receptivity: "Excitation of non-modal perturbations in hypersonic boundary layers by freestream forcing: shock-fitting harmonic linearised Navier-Stokes approach" (arXiv 2503.08431), which builds on Zhong (1998). No released code was found — [arXiv:2503.08431](https://arxiv.org/html/2503.08431)
- HYPERGRID (a-ceci): "modular computational tools for high speed compressible flows". Python, GPL-3.0, last push 2025-07. Its contents were not examined — [GitHub a-ceci/HYPERGRID](https://github.com/a-ceci/HYPERGRID)

### Inferences
- An open framework could combine: pyMack/Krypton-style local LST/PSE (or a rewrite) for fast N-factors; LinStab2D/linstabpy/BROADCAST for global and resolvent analysis; HYMOR/LASTFit for shock-fitted receptivity; DeHNSSo for harmonic linear/nonlinear analysis. Licenses mix MIT, BSD-3, MPL-2.0 and GPL-3.0. A GPL-3.0 framework could include all of them. A permissive framework could include only MIT, BSD and MPL components (MPL at file level).
- No open local LST/PSE code was found with validated thermochemical non-equilibrium. All codes with that capability (LASTRAC 3.0, STABL, VESTA, EPIC?) are closed or controlled. That is the biggest gap.

### Gaps
- The glimPSE repo URL and license were not found (the PDF text could not be extracted in this session).
- No open-source status was found for EPIC, VESTA, DEKAF or NOLOT. All are presumed closed.
- The export classification of STABL/STABL3D was not confirmed from a primary source.

## Q5. Open (and controlled) compressible DNS codes for hypersonic transition

### Takeaway
Several open, actively maintained, GPU-capable DNS codes exist. OpenSBLI (GPL-3.0, Python code generation to OPS, thermochemistry in v3.0) and STREAmS-2 (GPL-3.0, Fortran, perfect gas, curvilinear 2D grids) are the most active structured-grid options. HTR (Stanford, BSD-style, Regent/C++, finite-rate air chemistry) is capable but has been dormant since Oct 2022. PyFR (BSD-3, high-order FR, very active) and Exasim (MIT, DG) cover unstructured grids. No open shock-fitting *DNS* code with real gas was found. LASTFit (perfect gas) and HYMOR (2nd-order, 2D/axisymmetric) are the open shock-fitting codes. Zhong's UCLA shock-fitting DNS code is not public. US3D and CharLES are commercial/controlled.

### Cited Findings
- STREAmS (v1): GPU-accelerated Fortran DNS of canonical wall-bounded compressible flows (channel, ZPG BL, oblique SBLI). GPL-3.0. CPC 2021. Scales to 2048 GPUs — [arXiv:2004.02276](https://arxiv.org/abs/2004.02276); [CPC](https://www.sciencedirect.com/science/article/abs/pii/S0010465521000473). The v1 repo was last pushed 2022-12 — [GitHub matteobernardini/STREAmS](https://github.com/matteobernardini/STREAmS)
- STREAmS-2: GPL-3.0, Fortran. Backends: MPI, CUDA Fortran, OpenMP, OpenMP-offload, HIP. Cartesian plus 2D curvilinear grids (curved walls, compression corners, C-meshes). "Perfect gas" only. Active (pushed 2026-11-07, 108 stars). STREAmS-2.0 is in CPC 285, 108644 (2023) and STREAmS-2.1 (merged with curvilinear FLEW) in CPC 314, 109652 (2025) — [GitHub STREAmS-CFD/STREAmS-2](https://github.com/STREAmS-CFD/STREAmS-2); [Mendeley Data STREAmS-2.1](https://data.mendeley.com/datasets/hdcgjpzr3y/3); [Bernardini publications](https://matteobernardini.site.uniroma1.it/publications)
- OpenSBLI: Python/SymPy framework that generates finite-difference solvers in the OPS DSL (CPU/GPU). GPL-3.0, active (pushed 2026-10-12, 115 stars). The CPC 2021 paper includes a Mach 6 roughness-induced transition case — [GitHub opensbli/opensbli](https://github.com/opensbli/opensbli); [arXiv:2007.14933](https://arxiv.org/abs/2007.14933)
- OpenSBLI v3.0 (CPC 307, 109406, 2024): GPU-oriented, for DNS of transitional and turbulent high-enthalpy hypersonic flows with vibrational excitation and dissociation, per search snippets. I did not verify the author list — [ResearchGate OpenSBLI v3.0](https://www.researchgate.net/publication/385230232_OpenSBLI_v30_High-Fidelity_Multi-Block_Transonic_Aerofoil_CFD_Simulations_using_Domain_Specific_Languages_on_GPUs). Imperial thesis on chemical non-equilibrium hypersonic simulation — [Spiral](https://spiral.imperial.ac.uk/entities/publication/6dbcbb4c-989f-4aad-ab50-cd47bb00824b)
- HTR solver (Di Renzo, Lin & Urzay, CPC 255, 107262, 2020): task-based multi-GPU high-order code on the Legion runtime (Regent/C++), with finite-rate chemistry for dissociating air and multicomponent transport. The license file is a Stanford copyright with a BSD-style text (GitHub reports NOASSERTION; search snippets call it BSD-2). Last push 2022-10-08, 99 stars — [GitHub stanfordhpccenter/HTR-solver](https://github.com/stanfordhpccenter/HTR-solver); [doi:10.1016/j.cpc.2020.107262](https://doi.org/10.1016/j.cpc.2020.107262)
- PyFR: high-order flux reconstruction on mixed unstructured grids for CPU/GPU, Python with runtime code generation. BSD-3-style license (Imperial College London). Very active (pushed 2026-11-23, 585 stars). PyFR v2.0.3 is in CPC 2025 ("Towards industrial adoption of scale-resolving simulations") — [GitHub PyFR/PyFR](https://github.com/PyFR/PyFR); [CPC 2025 PDF](http://aero-comlab.stanford.edu/Papers/witherden_vincent_jameson_pyfr_scale_resolving_simulations_cpc_2025.pdf). Shock capturing exists (forum discussions), but I found no PyFR hypersonic-transition publication — [PyFR forum](https://pyfr.discourse.group/t/how-pyfr-handle-shock-capture-problem/664)
- Exasim (MIT/Nguyen): DG code generator for GPUs. MIT license, active (pushed 2026-09). Used for ILES/DNS of the Purdue flared cone at Mach 6 with freestream turbulence — [GitHub exapde/Exasim](https://github.com/exapde/Exasim); [MIT ILES paper](https://www.mit.edu/~cuongng/publication/pub105/pub105.pdf); [arXiv:2312.17619 DG for hypersonics](https://arxiv.org/pdf/2312.17619)
- ASTR: high-order finite-difference solver for turbulence and combustion. Fortran, Apache-2.0. An ARCHER2 eCSE project added non-equilibrium hypersonic DNS capability — [GitHub astr-code/astr](https://github.com/astr-code/astr); [ARCHER2 eCSE report](https://www.archer2.ac.uk/ecse/reports/eCSE07-08/)
- Zhong (UCLA) high-order shock-fitting DNS: perfect gas (JCP 1998) and a thermochemical non-equilibrium version (Mortensen & Zhong; 5- and 11-species). Widely used for receptivity. No public release found — [Zhong JCP 1998](http://cfdhost.seas.ucla.edu/papers/1998/Zhong-JCP-1998.pdf); [JCP 2011 shock-fitting non-equilibrium](https://www.sciencedirect.com/science/article/abs/pii/S0021999111004591); [Varma AIAA 2023-3445](http://cfdhost.seas.ucla.edu/papers/2023/Varma-AIAA-2023-3445.pdf)
- CRoCCo (UMD): "shock-location-independent" DNS used for SBLI. Public release not confirmed (search snippet only; no URL to a repository).
- US3D: hypersonic unstructured solver from the University of Minnesota / NASA, successor to DPLR — [NTRS 20180002133](https://ntrs.nasa.gov/api/citations/20180002133/downloads/20180002133.pdf). Licensed commercially, e.g. a Navy annual license for "US3D Cluster Version" — [GovChime N0017326Q5821](https://www.govchime.com/opportunities/n0017326q5821-annual-software-license). No public export-classification document was found. Hypersonics generally became an EAR "emerging technology" control category in 2018 — [National Defense Magazine](https://www.nationaldefensemagazine.org/articles/2021/1/7/hypersonics-illustrate-supply-chain-vulnerabilities)
- CharLES: formerly Cascade Technologies, now part of Cadence's Fidelity suite (commercial) — [Cadence Fidelity CharLES brief](https://www.cadence.com/en_US/home/resources/technical-briefs/fidelity-les-solver-tb.html). Used for Mach 6 BOLT transition simulations compared with BAM6QT data — [arXiv:2010.10571](https://arxiv.org/pdf/2010.10571)

### Inferences
- For a framework's nonlinear and DNS verification layer: OpenSBLI (thermochemistry, GPL), STREAmS-2 (fast, perfect gas, GPL) and PyFR/Exasim (complex geometry, permissive) are the best open options. HTR has the most complete open thermochemistry, but its dormancy and Legion dependency are risks.
- Perturbation-injection interfaces (blowing/suction, freestream acoustic forcing) exist in some of these codes, but no "stability-mode inflow" interface to LST/PSE outputs was documented in the sources reviewed. The framework would have to build that coupling itself.

### Gaps
- I did not check per-code features for inflow forcing with eigenfunctions, or for documented hypersonic transition validation (except OpenSBLI's Mach 6 roughness case and Exasim's flared cone).
- OpenSBLI v3.0 authorship and the exact thermochemistry scope were not verified from the primary paper.
- The export status of US3D was not found.

## Q6. Base-flow solvers (SU2, Eilmer, others) with documented interfaces to stability tools

### Takeaway
SU2 (including SU2-NEMO) and Eilmer (GDTk) are mature, open hypersonic base-flow solvers with thermochemistry. **Neither has a documented interface to an LST/PSE tool.** I found only ad hoc use of SU2 mean flows for later stability analysis. Documented CFD-to-stability couplings exist only in controlled stacks (FUN3D/OVERFLOW–LASTRAC; STABL's built-in CFD; US3D/DPLR–STABL) and in self-contained open tools that compute their own base flow (HYMOR, BROADCAST, LASTFit, LinStab2D via user data, pyMack's similarity solver). DEKAF is a dedicated stability base-flow solver, but no public availability was found.

### Cited Findings
- SU2: open-source multiphysics suite (C++), very active (pushed 2026-11-23, about 1.9k stars). GitHub reports the license as NOASSERTION; the license file header was not parsed here — [GitHub su2code/SU2](https://github.com/su2code/SU2)
- SU2-NEMO: open framework for high-Mach thermochemical non-equilibrium multispecies flow, coupled with the Mutation++ library — [ResearchGate SU2-NEMO](https://www.researchgate.net/publication/353299771_SU2-NEMO_An_Open-Source_Framework_for_High-Mach_Nonequilibrium_Multi-Species_Flows); [METU thesis, SU2-NEMO glide vehicle](https://open.metu.edu.tr/bitstream/handle/11511/118298/INVESTIGATION%20OF%20NONEQUILIBRIUM%20HYPERSONIC%20FLOWS%20OVER%20A%20HIGH%20SPEED%20GLIDE%20VEHICLE%20USING%20SU2-NEMO.pdf)
- SU2 used as mean-flow solver before a separate stability analysis: SAE 2024-26-0457, sharp and blunt flat plates. The stability tool is not identified in the snippet — [SAE 2024-26-0457](https://saemobilus.sae.org/papers/stability-hypersonic-boundary-layers-flat-plates-sharp-blunt-leading-edges-2024-26-0457)
- Eilmer (GDTk, Univ. Queensland / Univ. Southern Queensland): finite-volume compressible solver with finite-rate chemistry and two-temperature relaxation. Written in D. GPLv3 (CPC 2023; user guide). Very active (pushed 2026-11-23). No stability-analysis interface was found — [arXiv:2206.01386](https://arxiv.org/abs/2206.01386); [GitHub gdtk-uq/gdtk](https://github.com/gdtk-uq/gdtk); [Eilmer user guide](https://gdtk.uqcloud.net/pdfs/eilmer-user-guide.pdf)
- DEKAF: spectral (Chebyshev) multi-regime base-flow solver for boundary-layer stability with thermochemistry, plus marching and Euler extensions (AIAA 2018-3380) — [doi:10.2514/6.2018-3380](https://doi.org/10.2514/6.2018-3380)
- Other open hypersonic base-flow tools seen: hypersonicFoam (OpenFOAM-based, v0.1.0 June 2025) — [GitHub ivanZanardi/hypersonicfoam](https://github.com/ivanZanardi/hypersonicfoam). Cart3D is a NASA inviscid Euler solver (NASA-distributed, not open source; equilibrium-gas update Feb 2025) — [NAS Cart3D news](https://www.nas.nasa.gov/publications/software/docs/cart3d/pages/cart3d_news.html)
- Commercial: CFD++ (Metacomp) has new non-equilibrium hypersonic capability (AIAA 2025-0213). No stability interface was found — [AIAA 2025-0213](https://arc.aiaa.org/doi/10.2514/6.2025-0213)
- Combustion Toolbox: open thermochemical equilibrium code, useful for shock-jump and gas properties — [arXiv:2409.15086](https://arxiv.org/pdf/2409.15086)

### Inferences
- A key deliverable for a new framework is a documented, solver-agnostic profile-extraction and trajectory layer that reads SU2/Eilmer/OpenFOAM outputs (CGNS/VTK) and feeds LST/PSE/OWNS. NASA's FUN3D–LASTRAC automation (surface detection, wall-normal profile extraction, trajectory definition) is a published reference design.
- High-order derivatives of the base flow (needed for PSE/second-mode accuracy) are a known weakness of second-order FV base flows. A DEKAF-like spectral boundary-layer re-solve, or high-order re-interpolation, would probably be needed. This is an inference, not checked against a source in this session.

### Gaps
- I did not confirm the SU2 license text (LGPL-2.1 is commonly cited, but not verified here).
- No published SU2–LST or Eilmer–LST coupling paper was found. Absence of evidence is not proof that none exists.

## Flags on claims in the user's draft review (verification summary)
- HYMOR, Antón-Álvarez & Lozano-Durán, CPC 2026: **verified** (DOI 10.1016/j.cpc.2026.110340; MIT; MATLAB + Julia) — [GitHub](https://github.com/AdrianAA00/HYMOR); [arXiv](https://arxiv.org/abs/2604.03824). Note that the title differs slightly between versions ("modal" vs "global modal").
- "VESTA (DTU)": **appears wrong**. VESTA is from the von Karman Institute (Pinna, AIAA 2013-2616) — [AIAA](https://arc.aiaa.org/doi/10.2514/6.2013-2616)
- "Nonlinear OWNS (Colonius group, Towne, Rigas, Sleeman et al. 2024)": **partly wrong**. The NOWNS authors are Sleeman, Lakebrink & Colonius (AIAA 2024-3530; AIAA J 10.2514/1.J064909). Towne and Rigas are authors of the linear OWNS papers — [arXiv:2409.17274](https://arxiv.org/abs/2409.17274); [JFM 2022](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/efficient-global-resolvent-analysis-via-the-oneway-navierstokes-equations/279B603FEEB9A10F3C463221A86D03D4)
- "FUN3D/OVERFLOW coupling (Vogel et al.)": **incomplete attribution**. FUN3D–LASTRAC is Paredes/Hildebrand/Choudhari et al. (AIAA 2022-1952; MDPI 2025). OVERFLOW–LASTRAC is AIAA 2022-3682 (Venkatachari et al.). Vogel & Choudhari wrote the 2024 high-speed enhancements paper (AIAA 2024-1159) — sources above.
- "NOLOT (proprietary?)": consistent with the evidence (DLR/FOI internal code, no public release found), but no explicit license statement was found.
- "STABL (commercial/controlled)": **commercial verified** (VirtusAero). Export control is unverified; one secondhand EAR99 listing exists for STABL3D only.
- "US3D (controlled)": **commercially licensed verified**. Its export classification was not found.
- "CharLES (commercial)": **verified** (Cadence Fidelity CharLES).
- "pyMack": **exists** (MIT, Python, v0.0.1, 2026), but it is an early-stage single-author project. Its "first open Python compressible LST" claim is questionable given Krypton (2022).
- "EPIC" (if attributed to Purdue anywhere): it is Texas A&M code.
- STREAmS-2 publication year: CPC 2023 (v2.0) and CPC 2025 (v2.1), not 2024 — [Bernardini publications](https://matteobernardini.site.uniroma1.it/publications)
