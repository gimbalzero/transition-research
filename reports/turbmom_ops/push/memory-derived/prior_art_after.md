Rainer, prior art, stage AFTER. Read the working tree (commit 0af7e9d not separately checked). Nothing committed; no score, run, sealed or vault file opened. zeta = real-space l=2 exponent of the second moment; relative size k^-(zeta - 2/3).

**Finding 1 (slow unforced l=2 answer). The kind of thing is published; this number for these closures was not found.**
- Name: l=2 (j=2) "zero mode" of a linearised closure, SO(3) sector, anomalous anisotropic exponent.
- [L'vov, Procaccia, Tiberkevich](https://arxiv.org/abs/nlin/0207011), PRE 67, 026312 (2003), read in full: linearised DIA with prescribed decay times (rate ~ k^(5/2) sqrt(F_aa)), a close relative of the eddy-damped closure. Zero modes lie below the forced solutions and so lead. zeta(2) = 1.351 (exponential memory) and 1.366 (Gaussian).
- **Tension to test:** their mode falls as k^-0.69, slightly FASTER than the shear answer k^(-2/3). Yours (zeta 1.22 to 1.28) falls slower. Different closure, so not yet a named conflict.
- [Yoshida, Ishihara, Kaneda](https://tsukuba.repo.nii.ac.jp/record/17368/files/PF_15-8.pdf), Phys. Fluids 15, 2385 (2003), read in full: for the LRA they "cannot at present exclude" a zero mode (their eqs. 50-52), do not compute it, and judge it "not very significant" because k^(-13/3) agrees with DNS and experiment. Sec. VI: constants at finite range converge only as (k_b/k)^(2/3) and need k_b/k < 0.05.
- Exactly solved relative, linear pressure model: zeta(2) = 1.25226 (quoted in both L'vov and the review).

Measured and simulated zeta(2), l=2 (no consensus):
- Atmosphere, 1.38 +- 0.10; channel DNS (R_lambda 70), about 4/3; homogeneous-shear tunnel, 1.1(1). All from [Biferale & Procaccia](https://arxiv.org/abs/nlin/0404014), Phys. Rep. 414, 43 (2005), read in part (pp. 1-3, 80-89, 98-114).
- Random Kolmogorov flow DNS, R_lambda up to 450, [Iyer et al.](https://arxiv.org/abs/1707.00778), PRF 2, 052602 (2017), main text read: about 1.5 to 1.8, read by eye from Fig. 5, so rough. They say few-direction fits that drop l >= 4 (the 1.1) are contaminated.
- [Grossmann, von der Heydt, Lohse](https://doi.org/10.1017/S0022112001004852), JFM 440, 381 (2001), search summary only: forced solutions, l + 2/3 (L'vov adds 4/3 for non-analytic forcing).
- Nelkin & Nakano (1983), search snippet only, unverified. Herring (1974), not seen.

**Finding 2a (thin-triad split (7+s):(-1-s)). Published as the rapid-distortion early answer.**
- [Cambon & Rubinstein](https://ntrs.nasa.gov/citations/20080015736), Phys. Fluids 18, 085106 (2006), preprint pp. 5-14 read, eqs. 48-51: from isotropy, directional H(e) = -(St/15)(kE'/E - 1), polarisation H(z) = -(2/5)St.
- My translation: with R ~ k^s, E ~ k^(s+2), so total = -(St/15)(s+7) and directional = -(St/15)(s+1). That is your C1 : C2 = (7+s) : (-1-s), with 4/5 at s = -11/3.
- Same paper, eqs. 52-57: the long-time closure answer has the same tensor form with other scalars (LRA constants), and a one-tensor model "cannot be consistent with both the short- and the long-time results". Caution: their quoted theory and measured values of A, B look swapped against YIK eqs. 63-64.

**Finding 2b (long swirl and mean flow must agree).**
- Not found stated as a test on product-of-memories closures.
- Relatives, not read in full: Kraichnan & Herring's [strain-based closure](https://doi.org/10.1017/S0022112078002116) (JFM 88, 1978; DOI from memory, abstract via search); stochastic distortion of small scales by large strain ([Dubrulle et al.](https://arxiv.org/abs/physics/0304035), abstract level); cosmology [response / consistency relations](https://arxiv.org/abs/1701.03375) (search summary; the tidal-response analogy is from memory, unverified).
- Criticism: your own report finds the closures non-local in size, so the uniform-gradient answer may not be a fair partner. No published "contradiction" verdict found.

**Untried (moderately sure):** the l=2 zero mode of the LRA with its response correction, or of form 1c. Not searched: Rubinstein, Yoshizawa and Kaneda-group work after 2006 beyond web summaries. HAL and core.ac.uk refused access, so Mons-Cambon-Sagaut was not read.

```
NOVELTY  (finding 1)
stage: after
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: L'vov, Procaccia & Tiberkevich 2003, l=2 zero mode of linearised DIA, zeta=1.35-1.37
difference: LRA / form 1c closures, and a mode slower than the shear-forced k^(-7/3) answer
would_change: run L'vov's closure in the same program: getting 1.36 keeps N2; getting about 1.25 makes it a conflict (N4). A published LRA zero-mode value would make it N0/N1.

NOVELTY  (finding 2, central: the thin-triad split)
stage: after
rating: N1
confidence: high
depth: standard
read_in_full: 3
nearest: Cambon & Rubinstein 2006, eqs. 48-51 (rapid-distortion directional and polarisation parts)
difference: written as C1, C2 and carried to thin triads of any closure with multiplied scalar memories (that carry-over alone: N2)
would_change: a nonlocal expansion of EDQNM/LRA under weak shear stating the memory-independent split would confirm N1 for the carry-over too.

NOVELTY  (finding 2, part: consistency demand used as a closure test)
stage: after
rating: N2
confidence: low
depth: shallow
read_in_full: 0
nearest: Kraichnan & Herring 1978 (strain-based closure); Cambon & Rubinstein 2006 short/long-time consistency
difference: same-gradient equality of long swirl and mean flow as a test; nearest work not excluded
would_change: Kraichnan 1964 or 1978 stating this requirement would make it N1.
```

Papers to register (`reports/turbmom_ops/papers.md`; YoshidaIshiharaKaneda2003 and CambonRubinstein2006 are already listed, add this use):
| LvovProcacciaTiberkevich2003 | L'vov, V. S., Procaccia, I. & Tiberkevich, V. (2003). Scaling exponents in anisotropic hydrodynamic turbulence. Phys. Rev. E 67, 026312 | https://arxiv.org/abs/nlin/0207011 | prior_art (l=2 zero mode); read in full | open |
| BiferaleProcaccia2005 | Biferale, L. & Procaccia, I. (2005). Anisotropy in turbulent flows and in turbulent transport. Phys. Rep. 414, 43-164 | https://arxiv.org/abs/nlin/0404014 | prior_art; sec. 5.4, 6, 7 in part | open |
| Iyer2017 | Iyer, K. P., Bonaccorso, F., Biferale, L. & Toschi, F. (2017). Multiscale anisotropic fluctuations in sheared turbulence with multiple states. Phys. Rev. Fluids 2, 052602(R) | https://arxiv.org/abs/1707.00778 | prior_art; main text read | open |
| GrossmannHeydtLohse2001 | Grossmann, S., von der Heydt, A. & Lohse, D. (2001). Scaling exponents in weakly anisotropic turbulence from the Navier-Stokes equation. J. Fluid Mech. 440, 381-390 | doi 10.1017/S0022112001004852 | prior_art; search summary only | wanted |
