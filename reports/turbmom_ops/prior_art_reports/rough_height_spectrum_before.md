# Prior art, stage BEFORE: rough walls from their height spectrum (version 2, piece 4), 2026-12-25

Report of the prior-art checker on [pieces/rough/page.md](../pieces/rough/page.md) at 342d8b64, shortened by Flora; ratings and tags unchanged. Depth **shallow**, nothing read in full.
[S] sections read, [A] abstract or snippet, [M] memory, unverified. No closed source opened.

| Item | Rating | Nearest work | What it means |
|---|---|---|---|
| 1. Spectrum times one kernel, slow flow | **N0** | Kamrin, Bazant & Stone 2010 [S]: slip matrix with entries sum of (2kx² + kz²)/\|k\| \|h_k\|², additive over waves; needs small slope and curvature. Ponomarev & Meyerovich 2002 [S]: random 1-D surfaces | published |
| 1. The same, turbulent, kernel from the smooth-wall flow alone | N1 to N2 | Beljaars, Brown & Wood 2004 [S], after Wood & Mason 1993: drag as an integral of k² F(k) U², with fitted constants, form drag only; they say adding waves may hold only at small amplitude. Belcher, Newley & Hunt 1993 [A]. Luchini & Charru [A]: eddy-viscosity closures fail for the wavy-wall response | the idea is known, a kernel without fitted numbers was not found |
| 2. Flow-rate identity weighted with slow flow | N1 | Sbragaglia & Sugiyama 2007 [S], flat walls with slip patterns; Modesti et al. 2018 [S], ducts of any cross-section; Peet & Sagaut 2009, Bannier et al. 2015 [A] | same algebra; use on 3-D rough walls not found |
| 3. k_s alone doesn't settle the transition | N1 | Chung et al. 2021 [S] say so from data | known conclusion; the turned-element argument was not found |
| 3. c is not zero | N0 | Ibrahim et al. 2021 [S] and the works it cites: between about 0.66 and 1, by definition and data; the linear law degrades once l_z+ is about 1 | settled |
| 4. Moving a steady flow between U and R | N2, nearest work not excluded | random Galilean invariance (Kraichnan 1965 [M]) covers a uniform velocity only; quasilinear results depend on the cut (Marston et al. 2016 [A]); Frederiksen's closure puts the topography's flow into the mean [A] | not found for wall closures |
| 5. Rigorous bounds | N1 | Kerswell 2016 [S], rough channel, eps <= c U³/h; for flat walls more than 1000 times the measured value (the checker's arithmetic). Best smooth-pipe bound lambda <= 0.27 (Plasting & Kerswell 2005 [A]) | no optimised rough-wall bound found |

**Known failures of a spectrum alone** (Chung et al. 2021 [S]): clustering may escape it; skewness of either sign changes drag strongly at modest slope. No range in k+ and slope was found for a turbulent second-order expansion.
**Would change the rating:** a paper that computes the second-order mean drag over small random roughness as spectrum times linear response of the smooth-wall flow.
