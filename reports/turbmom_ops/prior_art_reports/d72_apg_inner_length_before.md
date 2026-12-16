# Prior art: D72 APG inner length (BEFORE, main 22aedab), stored verbatim

PRIOR ART, D72 (stage BEFORE, main 22aedab; I had no shell, so the commit was not checked). I read D72 (reports/turbmom_derivations.md:8956–9087), papers.md and the three earlier reports. This report does not repeat them.

**Already known? Yes, in close form.**
- **Bi 2026** (arXiv:2604.26225, HTML read for eqs. 6–27, about 100k of 170k characters) is the nearest work.
  - In the overlap region ℓ_m = κy√τ⁺ (eqs. 7–8), with the near-wall total stress τ⁺ ≈ 1 + αp⁺y⁺ and α ≈ 0.9 taken from Granville (eq. 27).
  - The √τ⁺ factor is held to the log region, y*_log = 0.15[1+(β/β_c)⁴]^(−1/4) (eq. 17). That is 0.15δ for small β, and it shrinks as 0.15β_c/β for large β.
  - Above it, a crossover factor (eq. 15) moves the profile to half-power scaling, and an outer length λδ(1−r^m) is matched through mλ = κ√τ⁺(y_log) (eq. 16). This is a continuity condition at the cut-off, comparable to D72 freezing F at y_s.
  - At β = 0 it reduces exactly to the ZPG model. Constants: κ = 0.45, β_c ≈ 6.2, Re_c = 12 (Nickels sublayer).
  - Bi presents the √τ⁺ scaling as the alternative to Prandtl's κy, which it rejects for APG.
- **Galbraith, Sjolander & Head 1977** (abstract read this pass): "the universal law of the wall has a wider range of validity than the assumption l = ky". This is A72.1 (ℓ_U = κy, so ℓ_t = κy√τ̂) stated as an empirical finding. The √(τ/τ_w) formula itself is still secondary (Griffin & Fu).
- **Townsend (through Bi)** made the opposite choice: ℓ_m = κy with a linear total stress. That gives the half-power law.
- **Granville 1989 and Cebeci–Smith** put p⁺ into A⁺, i.e. into the damping (secondary sources only). They are not inner-length forms.
- **Glowacki & Chi 1974** (NOL report, DTIC AD0783942; summary only, PDF 403): the mixing-length slope in the fully turbulent region varies with β. Their formula is unknown.
- **McDonald 1969** (JFM 35, 311): author and content not opened, unverified.
- **Huang & Bradshaw 1995**: only the abstract was seen; it gives no length formula.
- **Nituch 1978**: see the failures list.
- **Spalart's p⁺ notes**: not found.

**What D72 has that Bi does not** (form-level differences):
- the fixed cut-off 0.15δ₉₉ with no β dependence;
- α = 1 from the model's own balance stress;
- F frozen above y_s and passed through the harmonic edge cap H instead of a half-power crossover and wake;
- max(·,1), which gives exact reduction in FPG and channels;
- the Principle's κ instead of 0.45.

**Known failures that matter here:**
- **The log-region extent shrinks as the APG grows.** This is in Huang & Bradshaw 1995 (via Bi and search summaries), Knopp et al. 2021 JFM 918 A17 (summary only: the log law is thinner and a square-root law sits above it), and Bi's eq. 17. It bears directly on A72.2's fixed 0.15.
- **Bi:** with β_c = 2, the log-region upper boundary is underestimated, with large deviations across the overlap region.
- **Bi on Ma et al.'s TSS-scaled model:** it overestimates the inner and overlap mixing length at strong APG (SK21.2, β = 21) and gives "nonphysical" velocities.
- **Johnstone, Coleman & Spalart 2010:** a correction based purely on p⁺ gave "mixed results". This is a search snippet only; the PDF returned 403 and 401.
- **Nituch 1978 (abstract):** Cebeci–Smith gives "highly inaccurate skin-friction values" in relaxing flows and strong-APG equilibrium layers.
- **From the earlier reports, still relevant:** Griffin & Fu say √τ⁺ raises the log intercept the wrong way, and Coleman 2018 Fig. 14c has ℓ_t < κy above y⁺ ≈ 60.

**Rkein 2023 and Coleman 2018 as tests.**
- No published test of a √τ⁺ inner length on either data set was found.
- Bi validates on Lee & Sung, Bobke (inferred from figure names) and Kitsios. Rkein is not mentioned, and Coleman 2018 is cited only for constants.
- arXiv:2409.00555 (authors not recorded) uses newer Coleman cases C and F to test SA and SST. These are not mixing-length models. It found C_f over-predicted in FPG and large deviations upstream of separation.
- Confidence that these sets are unused for such a model: medium-low.

**Untried, as far as found:**
- the specific cut-off and freeze inside a harmonic edge cap;
- α = 1 from the model's own balance;
- the blind frozen-stress test on Rkein and Coleman.
Confidence medium.

**Sources:**
- Bi, W. 2026, arXiv:2604.26225: https://arxiv.org/html/2604.26225
- Galbraith, Sjolander & Head 1977, Aero. Q. 28, 97–110, doi 10.1017/S0001925900008003 (abstract)
- Nituch, Sjolander & Head 1978, Aero. Q. 29, 207–225 (abstract)
- Glowacki & Chi 1974, NOL report, https://apps.dtic.mil/sti/pdfs/AD0783942.pdf (summary only)
- Knopp et al. 2021, JFM 918, A17 (summary only)
- Johnstone, Coleman & Spalart 2010, JFM 643, 163 (snippet only)
- arXiv:2409.00555: https://arxiv.org/html/2409.00555v1
- Shu & Xu 2025, arXiv:2508.07663 (abstract; no mixing length)

**Papers to register:** GlowackiChi1974, Knopp2021JFM, BradshawHuang1995, McDonald1969, ShuXu2025, Arxiv2409.00555 (rows in papers.md). Updates: Bi2026 eqs. 6–27 read (D72); Galbraith1977 abstract read; Nituch1978 abstract read; Johnstone2010 alternative URL cfd.spbstu.ru returned 401.

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 0
nearest: Bi 2026 (arXiv:2604.26225): l = kappa*y*sqrt(1+alpha p+ y+) held to y_log = 0.15 delta (beta-dependent), continuity-matched to the outer length, exact ZPG reduction; premise as in Galbraith, Sjolander & Head 1977
difference: fixed 0.15 delta99 cut-off with F frozen and passed into the harmonic edge cap; alpha = 1 from the model's own balance; max(.,1) bit-identity; blind test on Rkein/Coleman; rearrangements, not a new mechanism
would_change: a reading of Bi in full showing the outer matching is materially unlike freezing at y_s (toward N2); Galbraith 1977 full text with the same 0.15 cut-off (toward N0)
```
By part:
- √τ̂ inner length: N1 (Galbraith, Bi).
- 0.15δ cut-off: N1 (Bi eq. 17 at small β).
- No new constant / ZPG reduction: N1 (Bi at β = 0).
- Combination with the harmonic edge cap: N2.
- Held-out test on Rkein and Coleman: none found (N2; nearest work not excluded).
