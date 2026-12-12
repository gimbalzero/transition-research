**Prior-art report: F27-lmL (carried fact 27, mixing length set by the dissipation length), stage BEFORE**

I read the working tree at /home/user/transition-research. I had no shell, so I could not confirm that the tree is at main 8f45d9a.

**What I read.** In full, I read Launder, Morse, Rodi & Spalding 1973, NASA SP-321 pp. 361-372, plus Tables 1-7 and Fig. 1 (scanned PDF). I also used the stored reports, which had read Menter 1993 and Shih et al. 1994. Everything else came from search snippets or memory.

**Already known?** Each part is published. I did not find the relation itself published as a constitutive law.
- **Standard parts.**
  - The stress form −uv = l_m²|dU/dy|·dU/dy is Prandtl's 1925 mixing length (Launder 1973, Table 1).
  - In the log layer, l_m = κy and k^{3/2}/ε = κy/C_μ^{3/4}, so l_m = C_μ^{3/4}k^{3/2}/ε. This is textbook (Pope 2000; unverified to the page) and holds only where P = ε.
  - The identity l_m/L = (−uv/k)^{3/2}/(P/ε) is algebra; I checked it.
- **Prandtl 1945 / Kolmogorov 1942.** These closures use −uv = C_μ k^{1/2} l dU/dy with ε = k^{3/2}/l (Launder 1973, Table 2: C_μ = 0.08, l = λ_s y_G with λ_s = 0.875 plane, 0.625 axisymmetric). Eliminating l gives the constant-C_μ relation that fact 27 found failing. Prandtl–Kolmogorov is therefore that rival relation, not the item.
- **Bradshaw, Ferriss & Atwell 1967.**
  - Dissipation length defined with stress, L_τ = (−uv)^{3/2}/ε (AGARD-AG-169 nomenclature, snippet only).
  - Stress-energy ratio: −uv = a1·q², with a1 = 0.15 and L/δ = 0.09 in the Morel–Torda–Bradshaw version (stored report).
  - Exactly, l_m = L_τ·ε/P. BFA's L is the mixing length only in equilibrium.
  - Menter 1993 eq. 18 (stored report) is the same identity.
- **Rodi 1972 (verified, read).**
  - The kε2 model sets C_μ = 0.09·g(P/ε), with P/ε a stress-weighted average across the layer, not a local value.
  - Fig. 1: g ≈ 8.7 as P/ε → 0, g = 1 at P/ε = 1, g ≈ 0.6 at P/ε ≈ 3.3. So C_μ falls as P/ε rises.
  - Its purpose was the slow wake decay that kε1 gives in weak shear.
- **Realizable k–ε (Shih et al. 1994, stored report) and SST (τ = a1 k, a1 = 0.31).** In both, C_μ falls with Sk/ε.

**Named conflict.** The item gives C_μ = c²η with η = Sk/ε. Since P/ε = C_μη², it follows that C_μ = c^{4/3}(P/ε)^{1/3}, which rises with P/ε (the caller's own algebra, checked by me). Rodi's g(P/ε), realizability and the SST limiter all go the other way. Written as −uv/k = a(P/ε)^n:
- n = 0: Bradshaw / SST
- n < 1/2: Rodi, realizable
- n = 1/2: standard k–ε (a = 0.3)
- n = 2/3: the item (a ≈ 0.27)

This is my arithmetic.

**Known failures and criticisms.**
- **Zero stress at a velocity extremum.** Any l_m² stress gives −uv = 0 where dU/dy = 0: channel or pipe centreline, jet axis, wake centre. Near a channel centre, l_m/L diverges because −uv/k ~ ξ and P/ε ~ ξ² (textbook point, unverified to the page; the divergence is my algebra).
- **Homogeneous shear.** Remembered values (all unverified) are −uv/k ≈ 0.28-0.31 and P/ε ≈ 1.4-1.8. These give l_m/L ≈ 0.09-0.12.
- **Variable C_μ in recirculation.** On the backstep it lowers the peak ν_t in the recirculation zone and moves reattachment downstream, but the recovery profiles get worse (NPARC WIND validation page, snippet).
- **Hu et al., APS DFD 2025 (abstract only).** From DNS of a backstep, a periodic hill and Couette–Poiseuille flow, ν_t rises inside the bubble but lags separation.

**What is untried (moderate confidence, about 60%; search was shallow).**
- I found no DNS a priori study that reports l_m/(k^{3/2}/ε) across attached and separated flows.
- I found no model that closes −uv = (c k^{3/2}/ε · dU/dy)² with transported k and ε, or that has C_μ rising with Sk/ε.
- Not opened: Pope 2000, Townsend 1976, BFA 1967, Hunt–Spalart–Mansour 1987 (shear-dependent dissipation length), Parneix et al. 1998 (backstep a priori), and the Kitsios APG papers.

**Sources**
- Launder, Morse, Rodi & Spalding 1973, NASA SP-321, pp. 361-415 — https://ntrs.nasa.gov/citations/19730019433 (read)
- Rodi 1972, PhD thesis, Univ. London (cited via Launder ref. 8; not seen)
- Prandtl 1945, Nachr. Akad. Wiss. Göttingen, Math.-Phys. Kl., pp. 6-19 (via Launder ref. 2; not seen)
- Kolmogorov 1942, Izv. AN SSSR Ser. Fiz. 6 (unverified)
- Bradshaw 1973, AGARD-AG-169 — https://www.sto.nato.int/publications/AGARD/AGARD-AG-169/AGARD-AG-169.pdf (snippet)
- Hu, Nair, Wadhai, Kunz, Park & Yang 2025, APS DFD K32.4 — https://meetings-archive.aps.org/dfd/2025/k32/4 (abstract)
- NPARC backstep validation — https://www.grc.nasa.gov/www/wind/valid/backstep/backstep01/backstep01.html (snippet)
- Menter 1993 and Shih 1994: as already registered.

**Papers to register**
| Key | Full citation | DOI or URL | Used for | PDF |
|---|---|---|---|---|
| Hu2025APS | Hu, X., Nair, S. S., Wadhai, V. A., Kunz, R. F., Park, G. I. & Yang, X. I. A. (2025). Turbulence characteristics of separated flows. APS DFD 78, K32.4 | https://meetings-archive.aps.org/dfd/2025/k32/4 | prior_art (F27-lmL); abstract only | none (abstract) |
| Prandtl1945 | Prandtl, L. (1945). Über ein neues Formelsystem für die ausgebildete Turbulenz. Nachr. Akad. Wiss. Göttingen, Math.-Phys. Kl., 6-19 | doi? | prior_art (F27-lmL); via Launder1973 | wanted |
| Kolmogorov1942 | Kolmogorov, A. N. (1942). Equations of turbulent motion of an incompressible fluid. Izv. Akad. Nauk SSSR Ser. Fiz. 6 (details unverified) | doi? | prior_art (F27-lmL); not seen | wanted |
| NPARCbackstep | NPARC Alliance Validation Archive, backward-facing step (WIND, variable C_μ) | https://www.grc.nasa.gov/www/wind/valid/backstep/backstep01/backstep01.html | prior_art (F27-lmL); snippet | web |

Existing rows to update:
- Rodi1972 → "Rodi, W. (1972). The prediction of free turbulent boundary layers by use of a two-equation model of turbulence. PhD thesis, Univ. London; g(P/ε) curve in Launder1973 Fig. 1".
- Launder1973 → add "Tables 1-4 and Fig. 1 read (F27-lmL)".

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 1
nearest: Rodi 1972 / Launder et al. 1973 kε2, C_mu = 0.09 g(P/eps); BFA 1967 dissipation length; textbook l_m = C_mu^{3/4} k^{3/2}/eps in equilibrium
difference: one constant l_m/(k^{3/2}/eps) claimed out of equilibrium and in separation, implying C_mu rising with Sk/eps (opposite to Rodi g, realizable, SST); nearest work not excluded
would_change: an a priori DNS paper reporting l_m/(k^{3/2}/eps) ~ const in separated flows (down to N1/N0); a standard-depth read confirming none exists plus the Rodi conflict (up to N4)
```
