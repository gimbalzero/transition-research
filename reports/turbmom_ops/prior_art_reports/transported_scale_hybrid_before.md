# Prior art: algebraic wall length plus an advected scale for free shear (D62), stage BEFORE

Stored verbatim (2026-12-15). The checker had no file tool. The commit is main 4f4dd26 (the synthesis of D55–D61).

PRIOR-ART REPORT, stage BEFORE. Item: the Principle's algebraic geometric length is kept in wall flows, and one transported length or time scale, advected by the mean flow, takes over in free shear, with parallel wall flows kept bit-identical. Commit main 4f4dd26 (synthesis of D55–D61).

**Already known?** The parts are published. The combination as stated was not found.
- **Algebraic length near the wall, transported scale elsewhere.**
  - Two-layer models (Wolfshtein 1969; Chen & Patel 1988; Rodi 1991) switch zones at Re_y. Unverified, from memory.
  - Menter's BSL/SST (NASA TM-103975, 1992) uses Wilcox k-ω in the inner layer and blends to Jones-Launder k-ε at the edge, so that "in free shear layers" it resembles k-ε. The abstract was read.
  - The nearest architecture is Menter's wall-distance blend, but its inner branch is transported, not algebraic.
- **A transported length capped by the wall distance.** k-kL (Menter's form of Rotta's kL; Abdol-Hamid 2013): L/C11 ≤ L_vk ≤ C12·κ·d, with C11 = 10, C12 = 1.3, and in the 2015 version a P/ε factor f_p. The log layer is calibrated to L = κy, ν_t = u_τκy. Read pp. 1–9.
- **A transported ν_t whose wall term reproduces a mixing length.** S-A has destruction c_w1 f_w (ν̃/d)², which gives ν̃ = κu_τd in the log layer (unverified, from memory). The term decays as 1/d² away from walls (TMR). Baldwin-Barth (NASA TM-102847, 1990) is derived from k-ε "to avoid an algebraic length scale" (abstract only; the scan was unreadable).
- **One-equation ν_t from k-ε.** Menter 1997 (J. Fluids Eng. 119, 876) derives it; I saw the abstract only.
- **Other related work.**
  - Johnson-King: ODE for the peak shear stress with an algebraic shape; already registered.
  - Smith k-kl (AIAA 90-1483): citation only.
  - Mellor-Yamada q²l uses a wall-proximity function, unverified.
  - ν_t-92 (Gulyaev, Kozlov & Sekundov 1993) claims to be "universal" for walls and free shear (abstract and secondary only).

**Published numbers (free-shear spreading, one constant set).** Measured spreads (Yoder et al. 2013, Table 2) are: mixing layer 0.103–0.120, plane jet 0.100–0.110, round jet 0.086–0.096, radial jet 0.096–0.110, far wake 0.320–0.400.

| Model | Mixing layer | Plane jet | Round jet | Radial jet | Wake | Source |
|---|---|---|---|---|---|---|
| S-A | 0.109 | 0.157 (Bardina 1997: 0.143) | 0.248 (Bardina 1997: 0.253) | 0.166 | 0.341 | Yoder Table 2 |
| SST | 0.100 | 0.112 | 0.127 | not given | 0.257 | Yoder Table 2 |
| Wilcox 2006 (W08 Table 1) | 0.096 | 0.108 | 0.094 | 0.099 | 0.326 | already in `baseline_verification.md` |
| Wilcox, Yoder's ref. 83 | 0.105 | 0.101 | 0.088 | 0.099 | 0.339 | Yoder Table 2 |
| Wilcox, Yoder's ref. 84 (thought to be the 1988 model, reference identity unverified) | 0.141 | 0.135 | 0.369 | 0.317 | 0.496 | Yoder Table 2 |

- Yoder et al. say S-A "excels in the wake flows for which it was specifically calibrated" and does poorly on jets. This is the direct published precedent: an advected one-equation scale with one constant set gets the wake right and the jets wrong.
- **k-kL.** No self-similar spreading rates were found. Its constants were calibrated on the flat plate together with the axisymmetric jet near field. That jet gives a core length of 7 D against a measured 6 D (SST and k-ε about 10 D).
- **Menter k-ν_t, Baldwin-Barth and Rotta kL.** No published free-shear tables found. A search snippet, whose source document I did not confirm, says Baldwin-Barth-type models give "significantly too low spreading rates for free shear layers" when the free-stream ν_t is small.

**(c) Wilcox 2006 (TMR equations; W08 not read by me).**
- **Cross-diffusion.** σ_d = 1/8 acts only where ∇k·∇ω > 0, which holds at free-shear edges. Its stated purpose is to remove free-stream sensitivity (Kok 2000; abstract-level). The move from the 1988 row above to the 2006 row is attributed to it and to f_β (round jet only; f_β = 1 in 2-D); the mechanism is unverified.
- **Stress limiter.** C_lim = 7/8 bounds ν_t through ω̂ = max(ω, C_lim√(2S̄S̄/β*)). Its effect on free shear is unverified.
- **Why k-ω gets the wake/jet ratio.** I found no published mechanism-level explanation. It appears to be calibration plus the edge treatment.

**(d) Known failures and criticisms.**
- The round-jet anomaly in S-A, SST and k-ε. Pope's correction is contested (Birch: lateral divergence raises the stress) and ruins the radial jet (0.040).
- Free-stream dependence:
  - k-ω 1988 (Menter 1992);
  - S-A's laminar fixed point below a free-stream threshold, and the farfield condition ν̃ = 3–5ν∞;
  - stress depending on the free-stream value or on the grid at the interface (Spalart 2000; Cazalbou et al. 1994).
- k-kL: poor steady convergence on the step (registered).

**What is untried.** I found nothing that keeps an algebraic geometric length, including an outer layer-edge length, bit-identical in every parallel wall flow while an advected scale controls only free shear. Every hybrid I found switches on wall distance, Re_y or a cap, and none was scored on wall flows and on the jets/wake ratio together. Confidence is low, because the primary papers are scanned or paywalled.

**Sources.**
- Yoder, DeBonis & Georgiadis 2013, NASA/TM-2013-218072 (AIAA 2013-2721), https://ntrs.nasa.gov/citations/20140002507 (pp. 1–17 read).
- Abdol-Hamid 2013, AIAA 2013-0341, https://ntrs.nasa.gov/citations/20130003225 (pp. 1–9 read).
- NASA TMR pages: https://tmbwg.github.io/turbmodels/kkl.html , /wilcox.html , /spalart.html
- Menter 1992 TM-103975, https://ntrs.nasa.gov/citations/19930013620 (abstract).
- Baldwin & Barth 1990, https://ntrs.nasa.gov/citations/19910000939 (abstract).

```
NOVELTY
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 1
nearest: Menter 1992 BSL/SST wall-distance blend (k-ω inner, k-ε free shear); k-kL L_vk <= C12·κ·d cap (Abdol-Hamid 2013); S-A d-destruction (1994)
difference: inner branch is an algebraic geometric length (with a layer-edge outer length), bit-identical in all parallel wall flows, no wall-distance switch; nearest work not excluded
would_change: a published hybrid that holds an algebraic mixing length exactly in wall flows and hands over to an advected scale in free shear (e.g. inside ν_t-92 or Mellor-Yamada) -> N1; a full read of Menter 1997 / Gulyaev 1993 finding none -> could support N3 at standard depth
```

Rated against the central claim. The jet failure of advected one-equation scales (S-A) is published, at N0 for that sub-statement.
