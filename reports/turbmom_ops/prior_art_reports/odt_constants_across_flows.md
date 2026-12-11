# Prior-art report: backlog I8, one-dimensional turbulence constants across flows

Stored verbatim (agent report, 2026-12-11, main at 8b7bd89). Each source is marked with how much of it was read.

## Prior-art check: backlog I8 (ODT as one rule for wall and free shear flows), main at 8b7bd89

`reports/turbmom_ops/prior_art.md` and `papers.md` have no earlier entry on ODT. The scout's notes are at `/home/user/transition-research/reports/turbmom_ops/ideas/scout_2026-12-11.md` lines 79-116.

**Already known?** Yes, ODT itself is published (Kerstein 1999 onwards). In every source I read, wall flows and free flows use different constants. Most free flows also use a different large-eddy suppression (LES-supp) rule from wall flows. I found no paper that carries one set of C, Z and suppression rule from a wall flow to two free flows.

**What each source states (constants quoted from the page cited).** One caution first: the formula for the eddy rate changes between code generations. The SAND report and the chapter use λ = (Cν/l⁴)·√[(u_K l/ν)² − Z]. Lignell 2018 uses a kernel-integral form (its Eq. 19). So C values from different codes cannot be compared directly. Within a single paper they can.

1. **Kerstein, Schmidt, Wunsch, Ashurst, Nilsen & Dreeben 2001, SAND2001-8108.** Full text read, pp. 13-36.
   - It uses the vector formulation, apparently the same as JFM 447 (my inference, unverified).
   - LES-supp (§2.4, p. 16) is a "median" rule. The eddy rate is evaluated a second time on profiles linearised to the median |dv/dy| over the eddy, and the smaller rate is kept. The report calls this "parameter free". It needs no origin, no width and no elapsed time.
   - p. 28: the same rule "is ineffective" for homogeneous shear flow.
   - Temporal mixing layer and wake, p. 29, with Z = 0.02 for both: the DNS growth rates (1/ΔU)dδ_m/dt = 0.014 and (1/U₀)db/dt = 0.12 "are matched for C = 3.78 and 5.55 for the mixing layer and wake, respectively."
   - p. 31: "ODT spreading rates have been matched to the DNS spreading rates … by parameter adjustment, so these comparisons are not stringent tests."
   - Channel, p. 33: C = 12.73 and Z = 98, α = 2/3, tuned to the DNS C_f and mean profile at Re_τ = 590. C_f agrees at Re_τ = 395 and is over-predicted at Re_τ = 180. The diagonal Reynolds stresses are under-predicted.
   - Free flows: ⟨v₁'²⟩ is over-predicted and the other two components are under-predicted (p. 31).
   - So in one report, with one formulation, C spans 3.78 to 12.73 (a factor of 3.4) and Z spans 0.02 to 98.
2. **Echekki, Kerstein & Sutherland, SAND2010-5078P chapter.** Read pp. 249-260.
   - p. 254: C "controls … the spreading rate of free shear flows."
   - p. 254: LES-supp is needed "primarily in simulations of free shear flows."
   - For jets, the elapsed-time rule "τ … must be less than the elapsed flow-advancement time times an adjustable coefficient" (p. 255).
   - Mixing layers (Ashurst & Kerstein 2005) and fire plumes use "scale reduction", where each third of the eddy must have available energy.
3. **Lignell et al. 2018.** Full text read.
   - Pipe at Re_τ = 550, 1000 and 2000: C = 5, Z = 350, eddy size capped at L_max/D = 1/3 (a fraction of the domain), all "adjusted to give good agreement" (p. 15). The mean profile is "excellent". The peak u_rms is about 20% low.
   - Round jet, spatial, with the TMB triplet map: C = 5.25, β_les = 3.5, Z = 400, with C and β_les adjusted (p. 16). The elapsed-time rule needs a jet origin, and the paper places a virtual origin y₀ = 4D. With the TMA map the jet needed C = 7.
   - The centreline velocity decay is insensitive to C at fixed C/β_les; the rms is not (p. 17).
   - DLR jet flame: C = 20, β_les = 17. The non-reacting constants gave centreline decay that was too fast (Fig. 13).
   - The paper claims "a degree of robustness" between pipe and jet. However, the jet is insensitive to Z, the suppression rules differ, and the jet constants were re-tuned.
4. **Medina, Schmidt & Lignell (TCFD).** Read pp. 1-13.
   - Table 1, channel: C = 6.5 and Z = 300 (temporal); C = 3 and Z = 100 (spatial).
   - Table 2, pipe: C = 5 and Z = 350 (temporal); C = 3 and Z = 100 (spatial).
   - L_max = 1/3 of the domain is calibrated. An earlier optimum was 0.5 for channel (p. 13).
5. **Klein, Zenker & Schmidt 2019, confined planar jet.** Read pp. 1-8.
   - Table 1: C = 7, Z = 400, α = 2/3, β_LS = 0.4 (elapsed time), chosen by "pre-simulations".
   - The rms velocity is under-estimated "by an approximate factor of 1.5" (abstract).
6. **Lignell, Kerstein, Sun & Monson 2013.** Read pp. 1-2 only; it is mainly about numerics (mesh adaption).

**Not read (abstract or snippet only):**
- Kerstein 1999 (JFM 392) and Kerstein et al. 2001 (JFM 447): only paywalled or proxy copies were found.
- Schmidt et al. 2003, Ashurst & Kerstein 2005, Echekki et al. 2001.
- Medina 2025: the file exceeded the fetch limit. Its claim that the constants have "no clear relations" to physical quantities is from a search snippet only.

The JFM 2001 constants are taken to equal the SAND report's: unverified.

**Known failures and criticisms**
- Spreading rates are fitted, not predicted (SAND p. 31).
- Component anisotropy is wrong in both free and wall flows.
- The median rule fails for homogeneous shear.
- Cylindrical maps cause a centreline anomaly.
- Variable-density jets need a different C/β ratio.
- The rms is 20-50% low in pipe and confined jet.
- I found no published von Kármán constant in the sources I read.

**What is untried, as far as I can tell.** One C, one Z and one origin-free suppression rule (for example the median rule) applied together to a channel and two free flows, with spreading rates predicted rather than fitted. The SAND report came closest: it used the same rule for all three flows, but C differed. Confidence is moderate, because the two JFM papers, Schmidt 2003 and Ashurst 2005 were not read.

**Sources**
- SAND2001-8108, OSTI 781975: https://www.osti.gov/servlets/purl/781975
- SAND2010-5078P chapter: https://www.osti.gov/servlets/purl/1677586
- Lignell et al. 2018: https://ignite.byu.edu/public/Lignell_2018.pdf (also https://scholarsarchive.byu.edu/facpub/8047)
- Medina et al.: https://ignite.byu.edu/public/Medina_2018.pdf
- Klein et al. 2019: https://arxiv.org/abs/1904.08464
- Lignell et al. 2013: https://ignite.byu.edu/public/ODTmethod.pdf
- Medina 2025: https://ignite.byu.edu/public/Medina_2025.pdf (not read)

## Papers to register

| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| Kerstein1999 | Kerstein, A.R. (1999). One-dimensional turbulence: model formulation and application to homogeneous turbulence, shear flows, and buoyant stratified flows. J. Fluid Mech. 392, 277-334 | 10.1017/S0022112099005376 | prior art I8 (not read) | wanted |
| Kerstein2001JFM | Kerstein, A.R., Ashurst, W.T., Wunsch, S., Nilsen, V. (2001). One-dimensional turbulence: vector formulation and application to free shear flows. J. Fluid Mech. 447, 85-109 | 10.1017/S0022112001005778 | prior art I8 (not read) | wanted |
| Kerstein2001SAND | Kerstein, A.R., Schmidt, R.C., Wunsch, S., Ashurst, W.T., Nilsen, V., Dreeben, T.D. (2001). High-resolution modeling of multiscale transient phenomena in turbulent boundary layers. Sandia report SAND2001-8108 | https://www.osti.gov/servlets/purl/781975 | prior art I8: C per flow | open (OSTI) |
| Echekki2011ODT | Echekki, T., Kerstein, A.R., Sutherland, J.C. (2011). The one-dimensional-turbulence model. Ch. 11 in Turbulent Combustion Modeling, Springer, pp. 249-276 (SAND2010-5078P); book details unverified | https://www.osti.gov/servlets/purl/1677586 | prior art I8: LES-supp rules | open (OSTI preprint) |
| Lignell2018 | Lignell, D.O., Lansinger, V.B., Medina, J., Klein, M., Kerstein, A.R., Schmidt, H., Fistler, M., Oevermann, M. (2018). One-dimensional turbulence modeling for cylindrical and spherical flows: model formulation and application. Theor. Comput. Fluid Dyn. 32, 495-520 | 10.1007/s00162-018-0465-1; https://ignite.byu.edu/public/Lignell_2018.pdf | prior art I8: pipe and round-jet constants | open (author copy) |
| Medina2019 | Medina M., J.A., Schmidt, H., Lignell, D.O. Application of the one-dimensional turbulence model to incompressible channel and pipe flow. Theor. Comput. Fluid Dyn. (year, volume and pages unverified) | https://ignite.byu.edu/public/Medina_2018.pdf | prior art I8: channel and pipe constants | open (author copy) |
| Klein2019 | Klein, M., Zenker, C., Schmidt, H. (2019). Small-scale resolving simulations of the turbulent mixing in confined planar jets using one-dimensional turbulence. Chem. Eng. Sci. (volume and pages unverified) | arXiv:1904.08464 | prior art I8: confined-jet constants | open (arXiv) |
| Lignell2013 | Lignell, D.O., Kerstein, A.R., Sun, G., Monson, E.I. (2013). Mesh adaption for efficient multiscale implementation of one-dimensional turbulence. Theor. Comput. Fluid Dyn. (volume and pages unverified) | https://ignite.byu.edu/public/ODTmethod.pdf | prior art I8 (numerics) | open (author copy) |
| Medina2025 | Medina M., J.A. et al. (2025). An improved one-dimensional turbulence model formulation for pipe and channel flows (venue unverified) | https://ignite.byu.edu/public/Medina_2025.pdf | prior art I8 (not read) | open (author copy) |
| AshurstKerstein2005 | Ashurst, W.T., Kerstein, A.R. (2005). One-dimensional turbulence: variable-density formulation and application to mixing layers. Phys. Fluids 17, 025107 | 10.1063/1.1847413 | prior art I8 (not read) | wanted |
| Schmidt2003 | Schmidt, R.C., Kerstein, A.R., Wunsch, S., Nilsen, V. (2003). Near-wall LES closure based on one-dimensional turbulence modeling. J. Comput. Phys. 186, 317-355 | DOI unverified | prior art I8 (not read) | wanted |
