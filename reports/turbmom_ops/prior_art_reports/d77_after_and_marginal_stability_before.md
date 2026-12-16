# Prior-art report (verbatim): D77 (after) and marginal stability sets the coefficients (before)

Stored as returned by the prior-art checker on 2026-12-16.

PRIOR-ART REPORT: two items, main HEAD, 2026-12-16

## Item 1: D77, stage AFTER (the negative on p, q, c, κ, A)

**Already known?** Parts of it are. The examined conditions have already been applied to this kind of form, and the general negative has already been stated.
- **Regularity at the centreline, l ∝ ζ^(−½) (D77 E3/P5).** Published. She, Chen & Hussain 2017 (arXiv:1112.6312, read in full) give a core stress length ℓ ∝ r^(−1/2), derived from W⁺ ≈ r and S⁺ ∝ r under central symmetry. Bi 2026 (arXiv:2612.06983, read about 97%) adopts it "as required by the symmetry constraint". This part is N0.
- **p = ½ from an exact log law (P4).** Published. Bi 2026 weights κy by √τ⁺ so that the log law is exact and says the ½ is fixed by the Millikan requirement, not fitted. He traces the premise to Pirozzoli 2014 and Galbraith et al. 1977 (both seen only through Bi or abstracts). This part is N0.
- **p = 0 from P = ε with a dissipation length κy (P2).** Classical equilibrium-layer reasoning. From memory: unverified.
- **Statements that the constants cannot be derived.** Bi 2026: "it is difficult, if not impossible, to derive the functional form of ℓm⁺ from first principles", and the framework "does not independently determine the Kármán constant". She et al. 2017: κ = 1/(12c), with c "postulated". Landau & Lifshitz are reported (through a secondary snippet, unverified) to say that κ cannot be calculated theoretically.
- **Far plane wake in closed form (E8).** The method is published. Schlichting's mixing-length wake takes l constant across the width and gives u/u_s = [1 − (y/b)^{3/2}]². This is partly confirmed by search snippets; the full text was not reread. D77's parabolic edge length l = κ(Y² − ξ²)/(2Y), and the result c > 1, were not found.
- **W(p) = −H_{½−p}/κ.** Not found. The nearest is Bi 2026 eq. 35, π²Π = 1/(2b²) − 1/8, which links a crossover thickness to Coles Π and which Bi says is "not a quantitative identity". That is a different form.
- **The leading-order exponent set {−1, 0, 1, …} at finite Re.** Not found.
- **Malkus 1979 (relevant to P7).** It claims a defect law, logarithmic near the walls and parabolic in the mid-region, from stability and smoothness criteria (abstract only). D77 calls exactly this "missing" (a theory of the channel wake), and it bears on P7's "no condition".

**Known failures and criticisms.** Cantwell 2019 needs five free parameters per profile, fitted to each of 26 superpipe profiles (secondary source). In Bi 2026, b depends on the flow (0.28, 0.35, 0.22), and κ and the layer parameters are taken from DNS.

**What is untried.** As far as I can tell: a systematic sweep of exact conditions over p, q and c inside one κDyτ̂^p(r/r_w)^q form, the harmonic-number wake, and c from the edge-branch far wake. My confidence in this is low to medium. Galbraith 1977, Granville 1989, Huffman & Bradshaw 1972 and Patel 1973 were not read.

There is no BEFORE rating for D77 in novelty.md, so there is nothing to compare this rating against.

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: shallow
read_in_full: 2
nearest: Bi 2026 (arXiv:2612.06983) with She, Chen & Hussain 2017: p=1/2 from the exact log law, core exponent -1/2 from symmetry, kappa stated not derivable
difference: nearest work not excluded; not found: the multi-condition sweep within tau^p (r/R)^q, W(p) = -H_{1/2-p}/kappa, the edge-branch far wake and c > 1
would_change: Malkus 1979 or Galbraith 1977 full text deriving an outer exponent or wake from stability/consistency -> N1
```

Sub-ratings:
- E3 (regularity at the centreline): N0.
- P4 (p = ½): N0.
- E8 (far wake): N2.
- W(p): N2, nearest work not excluded.

## Item 2: marginal stability sets the coefficients, stage BEFORE

New relative to `prior_art_reports/stability.md`:
- **Malkus 1956 (abstract).** No empirical parameters. The log slope (κ) is "within experimental error", but the boundary constant (B) is smaller than observed. So κ is claimed and B fails.
- **Malkus 1979 (abstract).** Derives a defect law from stability criteria.
- **Goldshtik & Shtern 1968–1981, Doklady.** An opposite principle, "maximum stability", applied to friction in the flow core (1969), to wall turbulence (1976) and to "structural turbulence" (1981). Metadata only; the texts are in Russian.
- **Sen & Veeravalli 2000; Sen, Veeravalli, Carpenter & Joshi 2007.** Cited by Markeviciute & Kerswell (2022, read in part) as making marginality "work" with an anisotropic eddy viscosity. Not obtained.
- **Nikolaidis, Farrell & Ioannou 2018.** Malkus's conjecture holds only for the streamwise-varying mean, at Lyapunov exponent 0.
- **Kashyap, Duguet & Dauchot 2024 (read in full).** The mean flow is stable for ν_t = 0, for DNS ν_t and for Cess (κ 0.426, A 25.4). No constant is tuned towards marginality.
- **Kitsios et al. 2010.** Constants of a perturbation eddy viscosity set from unperturbed statistics. This is not a marginality condition.

**Known failures.** Reynolds & Tiederman 1967: measured profiles are stable, and the maximum-dissipation marginal profile does not match. Iyer et al. 2019 is cited as a repudiation. Kashyap 2024 finds every one-point closure stable. Markeviciute & Kerswell 2024 propose threshold transient growth instead, with inputs calibrated on simulations (abstract).

**What is untried.** No source found tunes κ, A or the outer constant of a RANS eddy viscosity until the eddy-viscosity Orr-Sommerfeld operator is neutral and then scores the result. No source found does this for jets with one condition (unless Lessen does) or for the wake. Low to medium confidence.

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 1
nearest: Malkus 1956 (marginal mean profile, kappa claimed) with Sen & Veeravalli 2000/Sen et al. 2007 (anisotropic eddy-viscosity operator)
difference: coefficients of an eddy-viscosity rule as the marginality outputs, across flows; equivalent after rearrangement for the channel
would_change: Sen et al. 2007 or Malkus 1956 full text showing no eddy-viscosity coefficient was set by marginality -> N2
```

## Papers needed (with DOI)
- Galbraith1977: 10.1017/S0001925900008003
- Malkus1956: 10.1017/S0022112056000342
- Malkus1979: 10.1017/S0022112079002317
- ReynoldsTiederman1967: 10.1017/S0022112067000308
- ReynoldsHussain1972: 10.1017/S0022112072000679
- IerleyMalkus1988: 10.1017/S0022112088000503
- Lessen1978: 10.1017/S0022112078002268
- Pirozzoli2014: 10.1017/jfm.2014.101
- Cantwell2019: 10.1017/jfm.2019.669
- Sen2000 and Sen2007: DOIs not found
- Goldshtik–Shtern papers: listed on mathnet.ru
- Granville 1989 and Huffman & Bradshaw 1972: not found
- Markeviciute & Kerswell 2024 (arXiv:2206.09681): open, but not read in full

## Papers to register
```
| Bi2026b | Bi, W.-T. (2026). A mixing-length perspective on the logarithmic law of mean velocity in canonical wall-bounded turbulence. arXiv:2612.06983 | https://arxiv.org/abs/2612.06983 | prior_art (D77 AFTER): read ~97% | open (upload) |
| She2017 | She, Z.-S., Chen, X. & Hussain, F. (2017). Quantifying wall turbulence via a symmetry approach: a Lie group theory. J. Fluid Mech. 827, 322-356 | doi?; arXiv:1112.6312 | prior_art (D77 AFTER): arXiv read in full; core l ∝ r^-1/2 | open (upload) |
| Malkus1979 | Malkus, W. V. R. (1979). Turbulent velocity profiles from stability criteria. J. Fluid Mech. 90(3), 401-414 | 10.1017/S0022112079002317 | prior_art (D77; stability-coefficients): abstract only | wanted |
| Malkus1956 | (complete row) J. Fluid Mech. 1(5), 521-539 | 10.1017/S0022112056000342 | abstract only | wanted |
| Goldshtik1969 | Goldshtik, M. A. & Shtern, V. N. (1969). Law of turbulent friction in the flow core, as determined on the principle of maximum steadiness. Dokl. Akad. Nauk SSSR 188(4), 772-775 | https://mathnet.ru/eng/dan34931 | prior_art (stability-coefficients): metadata only | wanted |
| Goldshtik1976 | Goldshtik, M. A. & Shtern, V. N. (1976). Approximate theory of wall turbulence. Dokl. Akad. Nauk SSSR 227(1), 67-70 | https://mathnet.ru/eng/dan40204 | metadata only | wanted |
| Goldshtik1981 | Goldshtik, M. A. & Shtern, V. N. (1981). Theory of structural turbulence. Dokl. Akad. Nauk SSSR 257(6), 1319-1322 | https://mathnet.ru/eng/dan44403 | metadata only | wanted |
| Sen2000 | Sen, P. K. & Veeravalli, S. V. (2000). anisotropic eddy viscosity, channel stability (details?) | doi? | cited by Markeviciute2022 | wanted |
| Sen2007 | Sen, P. K., Veeravalli, S. V., Carpenter, P. W. & Joshi, G. (2007). (details?) | doi? | cited by Markeviciute2022 | wanted |
| Nikolaidis2018 | Nikolaidis, M.-A., Farrell, B. F. & Ioannou, P. J. (2018). The mechanism by which nonlinearity sustains turbulence in plane Couette flow. J. Phys. Conf. Ser. 1001, 012014 | arXiv:1801.02093 | abstract | open |
| Kitsios2010 | Kitsios, V., Cordier, L., Bonnet, J.-P., Ooi, A. & Soria, J. (2010). J. Fluid Mech. 664, 74-107 | 10.1017/S0022112010003617 | abstract | wanted |
| Cantwell2019 | Cantwell, B. J. (2019). A universal velocity profile for smooth wall pipe flow. J. Fluid Mech. 878, 834-874 | 10.1017/jfm.2019.669 | secondary | wanted |
| Pirozzoli2014 | Pirozzoli, S. (2014). Revisiting the mixing-length hypothesis in the outer part of turbulent wall layers. J. Fluid Mech. 745, 378-397 | 10.1017/jfm.2014.101 | abstract | wanted |
```
Updates to existing rows:
- Kashyap2024: change "abstract only" to "read in full".
- Markeviciute2024: add DOI 10.1017/jfm.2024.671.
- Iyer2019: add J. Fluid Mech. 875, 758-780.
- Reynolds1967 and ReynoldsTiederman1967 are duplicate rows.
- The DOI for Nikolaidis2018 is from memory and unverified.

Sources: https://arxiv.org/abs/1112.6312 ; https://arxiv.org/abs/2612.06983 ; https://arxiv.org/abs/2406.13446 ; https://arxiv.org/abs/2201.01540 ; https://arxiv.org/abs/2206.09681 ; https://arxiv.org/abs/1801.02093 ; Cambridge abstract pages for Malkus 1956, Malkus 1979, Reynolds & Tiederman 1967 and Kitsios 2010 (DOIs above); mathnet.ru records.
