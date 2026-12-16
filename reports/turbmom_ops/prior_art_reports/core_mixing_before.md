# Prior art BEFORE: core mixing, Couette against channel (D80)

Stored verbatim from the prior-art checker, 2026-12-16, commit 7aaa8b8.

## Prior-art report: core mixing, Couette against channel (stage BEFORE, commit 7aaa8b8)

**Depth: shallow.** This was a 15-minute check. I read one source in full this session: Sherikar & Disimile 2020, pp. 1-13 of 16, with the figures. Everything else is from abstracts, search snippets, or earlier reports in `/home/user/transition-research/reports/turbmom_ops/prior_art_reports/` (`neg_couette_drag.md`, `nonlocal.md`, `review10.md`), which I did not repeat.

### 1. What the literature says causes the Couette-core versus channel-centre difference
- **Couette has production in its core; the channel centre has none.** Couette flow is not symmetric about the centreline, so it has strong production in the bulk, which forms streamwise structures; Poiseuille flow lacks this (Smits 2015, commentary on Orlandi, Bernardini & Pirozzoli 2015; page summary). Kawata & Tsukahara (2021, snippet) give the non-zero production at the centre as the reason the very-large-scale structure appears at moderate Re.
- **Rolls carry a large share of the core stress.** Lee & Moser (2018) report that near the centre the large-scale structures carry up to half of −uv (abstract and snippet; it was read in an earlier report). Tsukahara, Kawamura & Shingai (2006), J. Turbul. 7 N19, cover the same subject; citation confirmed, contents not read.
- **Steady RANS can resolve the rolls.** Spalart, Garbaruk & Strelets (2014, abstract): steady RANS with spanwise-periodic rolls resolved gives Cf in broad agreement with DNS. Only QCR eddy-viscosity models produce the rolls; linear models and an EARSM damp them.
- **Turbulent transport into the channel centre.** I found no source this session that ties the channel-centre excess to transport into a zero-production centre. The P > ε in the outer region of both flows (Orlandi et al. 2015) is via commentary only.
- **Outer eddy viscosity depends on the flow.** Xu & Xu (arXiv:2604.09454, 2026, abstract) find that the outer eddy viscosity differs between closed channel, open channel and pipe, so no single full-depth expression fits all three. Couette is not included. Pirozzoli (2014, JFM 745, abstract) favours a uniform Clauser outer eddy viscosity over a linear mixing length.
- **Non-local, fractional, Kolmogorov-Prandtl, elliptic relaxation, UMZ.**
  - Non-local kernels have been measured only in the channel at Re_τ 180 (Hamba; Park & Mani; Liu et al.; see `nonlocal.md`).
  - I found no measurement of a non-local or MFM kernel in plane Couette flow.
  - The variable-order fractional model (Song & Karniadakis 2018, abstract) claims one order function for channel, Couette and pipe. That function is learned from DNS, so it is fitted.
  - I found nothing on Kolmogorov-Prandtl or uniform-momentum-zone treatments of the Couette core (not checked; I did not search for these).

### 2. Closures that get both flows right
- **Sherikar & Disimile (2020), read in full.** Plane Couette at Re = 21,333, against Pirozzoli et al. (2014) DNS (Table 5):
  - Cf too low by 8.3% for standard k-ε with enhanced wall functions, and by 6.4% for both standard k-ω and SST.
  - The centre slope S = (h/u_c) dU/dy is 0.161-0.173 against the DNS 0.088 (Table 4), about twice too steep, which means too little core mixing.
  - These are the same sign and size as our −6.7 to −11.5%.
  - The comparison is complicated by the data: experiments give S of about 0.2 and DNS 0.09, and Robertson's empirical S = 0.78/ln Re lies between them.
- **Roll-resolving QCR.** Spalart et al. (2014) restore Couette Cf by resolving the rolls with QCR (c_cr1 = 0.3, unverified here). That fix is fitted, and their channel errors are not given.
- **Couette-Poiseuille.** Garbaruk et al. (2015, abstract) find that nonlinear constitutive relations improve mixing in the core.
- **Not found:** any one-point or two-point closure shown to get both Couette and channel drag or core velocity right without tuning, and any published Couette numbers for S-A or a full Reynolds-stress model.

### 3. Kernels derived from the Navier-Stokes equations
- **The method exists but has not been run on Couette.** MFM (Mani & Park 2021) computes the exact eddy-viscosity operator by solving forced Navier-Stokes equations. It has been run on the channel only.
- **Channel kernel width.** It is O(h) at mid-height (Liu et al. 2024) and about ±0.5h at the centre (Hamba 2025).
- **Couette not found.** I found no Couette kernel, so the question "is the width set by the gap, by the wall distance, or by a length the flow computes" has no published answer for Couette, and no published channel scaling law either.

### 4. Untried, as far as I can tell (low confidence)
- A derivation from the governing equations of core mixing that is required to pass the opposite-sign test, with Couette under-mixed and channel/pipe over-mixed.
- An MFM or Green's-function kernel in plane Couette flow.
- Any constant-free closure tested on both families.

### Papers I could not obtain that could change the rating
- Tsukahara, Kawamura & Shingai (2006), "DNS of turbulent Couette flow with emphasis on the large-scale structure in the core region", J. Turbul. 7, N19 (DOI not retrieved).
- Spalart, Garbaruk & Strelets (2014), IJHFF 49, 128-134 (DOI not retrieved).
- Pirozzoli (2014), JFM 745, 378-397, DOI 10.1017/jfm.2014.101.
- Hamba (2005), Phys. Fluids 17, 115102.
- Kawata & Tsukahara (2021, JFM; title and volume not retrieved).

If any of these derives the core eddy viscosity of both flows from one statement, the rating falls to N1.

### Papers to register
```
| SherikarDisimile2020 | Sherikar, A. & Disimile, P. J. (2020). RANS study of very high Reynolds-number plane turbulent Couette flow. J. Mech. Eng. Sci. 14(2), 6663-6678 (CC BY) | 10.15282/jmes.14.2.2020.10.0522 ; https://journal.ump.edu.my/jmes/article/view/2672 | prior_art (core mixing BEFORE): Table 5 Cf −8.3% k-ε, −6.4% k-ω/SST vs Pirozzoli 2014 at Re 21,333; Table 4 centre slope ×2; pp. 1-13 read | open (CC BY), upload |
| Smits2015 | Smits, A. J. (2015). Canonical wall-bounded flows: how do they differ? J. Fluid Mech. 774, 1-4 | 10.1017/jfm.2015.228 | prior_art (core mixing BEFORE): Couette bulk production, Cf 23% below Poiseuille; page summary only | ? |
| PirozzoliBO2014 | Pirozzoli, S., Bernardini, M. & Orlandi, P. (2014). Turbulence statistics in Couette flow at high Reynolds number. J. Fluid Mech. 758, 327-343 | doi? | prior_art (core mixing BEFORE): catalogue record only | ? |
| Tsukahara2006 | Tsukahara, T., Kawamura, H. & Shingai, K. (2006). DNS of turbulent Couette flow with emphasis on the large-scale structure in the core region. J. Turbul. 7, N19 | doi? | prior_art (core mixing BEFORE): citation only | wanted |
| XuXu2026 | Xu, B.-R. & Xu, A. (2026). Revisit eddy viscosity in pressure-driven wall turbulence at high Reynolds number. arXiv:2604.09454 | https://arxiv.org/abs/2604.09454 | prior_art (core mixing BEFORE): outer ν_t differs between channel, open channel and pipe; abstract only | open arXiv |
```
Update the existing Spalart2014 row: abstract re-read; DOI still not retrieved. Song2018 already exists; add the note that the abstract claims one order function for channel, Couette and pipe, learned from DNS.

```
NOVELTY
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 1
nearest: Sherikar & Disimile 2020 (Couette Cf −6 to −8% for k-ε/k-ω/SST) with Lee & Moser 2018 / Spalart et al. 2014 (rolls carry the missing core stress); Song & Karniadakis 2018 (one fractional order for channel, Couette, pipe, fitted)
difference: nearest work not excluded; no published derivation found that must reproduce both signs (Couette under-mixed, channel/pipe over-mixed) with no fitted number, and no Couette non-local kernel found
would_change: a published Couette MFM/Green's-function kernel, or a constant-free core closure validated on both flows, would lower it to N1
```
