**Henrietta, prior art, BEFORE, exact-motion forms 1b/1c.** (Stored word for word by the coordinator, 2026-12-25; the agent has no write tool.)

**Limit:** I could not read `page.md` at f5dc9c02. `wt_launch` has no `pieces/` folder and I had no `git`. I rated your in-words description, so 1b and 1c are not told apart. I did not open `requirements.md`, and the register files I read may predate the commit.

**1. Who kept realizability, and at what price**
- **Bowman, Krommes and Ottaviani 1993 (BKO)** [pp. 14-30]. Markovian closure with waves. It applies the fluctuation-dissipation relation to the correlation coefficient and clips the non-positive part of the damping (operator P). The multi-field form (eqs. 76-86) is covariant, with a sufficient condition (eq. 82) on the damping. Price: the third invariant is lost, and the three-wave tests include levels about 23% high and a drift-wave case worse than DIA.
  - My inference: eq. 82 makes the normalised response non-expanding. Shear transient growth would conflict with it.
- **Hammett and Bowman 2002** (multiple-rate closure; from the stored report and a search snippet): needs one extra realizability constraint.
- **Frederiksen and O'Kane 2023** (EDMAC) [pp. 1-10, 15-19]. Damping μ + cω²/μ, realizable for c ≥ 1/4, typical c = 1/2. Price: a chosen constant. Shown for 2-D Rossby waves, not mean shear.
  - The paper says bare-vertex DIA and QDIA are realizable, while some Markovian inhomogeneous variants are not guaranteed to be.
- **Anisotropic EDQNM** (Cambon, Sagaut and others): one-time closures with eddy-damping constants. Mons et al. 2016 [abstract] bounds the anisotropy by realizability. Cambon and Rubinstein 2006 [pp. 1-20] report that the low-order angular model can lose realizability in the rapid limit.

**2. Is G R(s) G^H ≤ R(t) known?** In substance yes; I found no turbulence paper writing it in that form.
- It is the Schur-complement condition for the joint two-time covariance to be positive when C(t,s) = G R(s). It is also R(t) = G R(s) G^H + Q with Q ≥ 0 (Langevin or Kalman propagation). Both are textbook, from memory.
- BKO eq. 80 requires positivity jointly in species and times, which implies it.

**3. Least-change map.** It is published in mathematics. Alfonsi and Jourdain 2025 [pp. 1-6] treat the quadratic Wasserstein projection of one Gaussian onto those dominated by another in convex order, which for Gaussians is the Loewner bound (that equivalence from memory).
- The projected covariance is O D O* Σμ O D O* ≤ Σν, with O orthogonal and D = diag(1 ∧ sqrt((O*ΣνO)ii/(O*ΣμO)ii)).
- With Σμ = G R(s) G^H and Σν = R(t), this is your map as described. The identification is mine. Their matrices are real; the Hermitian case is unchecked.
- Test your code against this formula. I found no use of it in a closure.
- A cruder relative is used in closures: Marston, Qi and Tobias (CE3*) delete negative eigenvalues of the second cumulant [pp. 5-8].

**4. Uniform shear**
- Mons et al. 2016 [abstract] report eventual exponential growth of energy in plane shear.
- Zhu, Cambon, Godeferd and Salhi 2019 [abstract, summarised by the fetch tool] treat the linear terms exactly. In non-rotating shear they get exponential growth only by adding Weinstock's return-to-isotropy model to EDQNM.
- Weinstock 2013 [abstract] claims exponential growth from a simplified two-point closure. The fetched page points to a 2018 erratum.
- **I obtained no predicted -uv/k or component shares from any of them.**
- Measured values from memory, unverified (Tavoularis and Corrsin): -uv/k about 0.3; uu, vv, ww about 0.53, 0.19, 0.28 of 2k.

**5. Known failures that could hit you**
- CE3* clipping breaks energy and enstrophy conservation. Any removal from survivors needs the same check.
- Markovian closures miss invariants and can miss steady levels (BKO).
- Shear closures may not sustain growth without an added return model (Zhu et al.).
- From memory: Eulerian DIA-type memory has the sweeping defect.

**Untried, as far as found (medium-low confidence):** the exact shear propagator inside the three-swirl memory, combined with this projection and no chosen constant, and tested on uniform shear shares. Exact linear motion in triad memory is already published for waves and rotation (EDQNM2/3, stored reports).

**Access:** HAL refused with a bot check and core.ac.uk returned 403; I did not work around either. The Mons, Zhu, Briard 2016 and Briard 2018 texts are therefore unread here.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 0
nearest: Bowman, Krommes & Ottaviani 1993, multi-field realizable Markovian closure (matrix memory, clipped damping)
difference: exact shear/rotation propagator with survivors bounded by a least-change (Wasserstein) projection, not by clipping damping; nearest work not excluded
would_change: Zhu et al. 2019, Mons et al. 2016 or a Cambon EDQNM3 shear paper showing the same bound or projection on the triad memory would move it to N1
```

Parts: the inequality N1; the projection formula N0/N1 as mathematics, N2 as a closure step; exact linear motion in triad memory N1.

**Sources**
- Bowman, Krommes, Ottaviani, Phys. Fluids B 5 (1993): https://www.math.ualberta.ca/~bowman/publications/rmc1.pdf
- Hammett, Bowman (2002): https://arxiv.org/abs/physics/0203031
- Frederiksen, O'Kane (2023): https://arxiv.org/abs/2306.06921
- Cambon, Rubinstein, Phys. Fluids 18 (2006): https://ntrs.nasa.gov/citations/20080015736
- Alfonsi, Jourdain (2025): https://arxiv.org/abs/2506.23981
- Marston, Qi, Tobias, "Direct statistical simulation of a jet" (2014): https://arxiv.org/abs/1412.0381
- Mons, Cambon, Sagaut, JFM 788 (2016): https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/spectral-model-for-homogeneous-sheardriven-anisotropic-turbulence-in-terms-of-spherically-averaged-descriptors/51B532EB6BC8B4B6004F3C6A1038A0A1
- Zhu et al., JFM 866 (2019): https://doi.org/10.1017/jfm.2019.101
- Weinstock, JFM 727 (2013): https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/analytical-theory-of-homogeneous-mean-shear-turbulence/7B11B133289ED53EECC4E3D032B0C512
