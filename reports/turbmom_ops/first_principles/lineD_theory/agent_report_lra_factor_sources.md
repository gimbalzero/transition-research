# Subagent report, stored verbatim: primary sources for the coefficient of the LRA response equation

Line D, 2026-12-13. Delegated literature task; the text below is the subagent's report, unedited. It arrived after
LOOPD1 had been frozen, run and committed (862bb24). Local paths are in the session scratchpad (outside the
repository); the PDFs are not committed. The quotation from Gotoh & Kaneda (2023), p. 7, was re-read by the lead in
the PDF text and is as given; note that it concerns Kaneda's 1987 two-dimensional paper, not Yoshida et al. (2003).

---

## LRA response-function coefficient: the factor 2 is real (c = 2)

Your suspicion is right: the true equation has c = 2. One primary source by Kaneda himself says so directly, its isotropic kernel is exactly twice the older printed one, and three numerical checks I ran agree. I could not open the 1981 JFM, 1986 Phys. Fluids, Kida & Goto 1997 JFM, Kaneda 2007 FDR or Kaneda, Ishihara & Gotoh 1999 papers. Lawful open copies were not found in a quick search: RIMS, the Kyoto repository, NTRS and arXiv.

### Source 1 (primary, decisive): Gotoh & Kaneda 2023, Atmosphere 14, 1053 (open access, CC-BY)
(a) https://www.mdpi.com/2073-4433/14/6/1053/pdf. I read all 11 pages.

(b) Conventions, all in d dimensions:
- Eq. (7): Q_ij(k) = P_ij Q(k)/(d−1).
- Eq. (8): u(r) = ∫ û(k) e^{ik·r} d^dk.
- Eq. (10): E(k) = (1/2) S_d k^{d−1} Q(k). For d = 3 this gives Q_ij = (1/2) P_ij Q and E = 2πk²Q, so their Q is twice yours.

The response equation, quoted from Gotoh et al., PRE 2007:
- Eq. (36): (∂_t + νk² + μ_d) G_d = 0, with G_d(k,s,s) = 1.
- Eq. (37): μ_d(k,t,s) = ∫_0^∞ dp k p J_d(p/k) ∫_s^t G(p,t,s′) E(p,s′) ds′.
- Eq. (38): J_d = M_d Ĵ_d.
- Eq. (39): Ĵ_d(x) = x F(1, −d/2; d/2+2; x²) for x ≤ 1, and Ĵ_d(x) = Ĵ_d(1/x).
- Eq. (40): M_d = 4 S_{d−1} B((d+3)/2, 1/2) / ((d−1)² S_d). For d = 3, M_3 = (1/2)·B(3, 1/2) = 8/15.

(c) Inertial range:
- Eq. (42): E = K ε^{2/3} k^{−5/3}, G = g(σ), σ = γ ε^{1/3} k^{2/3} τ, γ = √(M_d K_d).
- Eq. (43): dg/dσ + [∫_0^∞ dx x^{−2/3} Ĵ_d(x) ∫_0^σ dξ g(x^{2/3} ξ)] g = 0. There is no free constant.
- Results: K_3 = 1.73, compared with the older 1.72 (Kaneda 1986; Kida & Goto 1997); K_2 = 7.43, compared with 7.41.

**Key statement, p. 7 of 11 (Section 4):** "Note that Expression (9) in Ref. [18] for a damping factor η is too small by a factor of 2; thus, some factors must be corrected. For example, C (K2 in the present notation) is too small by a factor of 2^{1/3}, and, thus, should be C = 7.41." Ref. [18] is Kaneda, "Inertial range of two-dimensional turbulence in a Lagrangian renormalized approximation", Phys. Fluids 30 (1987). So the author confirms that this same factor-of-2 slip has appeared in print before.

(d) Energy equation:
- Eq. (30): (∂_t + 2νk²) Q = T_Q + W_Q.
- Eq. (31): T_Q = 2 N_d k^{4−d} ∬_Δ dp dq (pq)^{d−2} (1−x²)^{(d−3)/2} b^{(d)}_{kpq} ∫_{−∞}^t G(k)G(p)G(q) Q(q,s)[Q(p,s) − Q(k,s)] ds.
- Eq. (33): b^{(d)} = d(p/k)²(1−x²) + (p/k)(2z³ − 3z − xy).
- Eq. (34): N_d = S_{d−1}/(d−1)².
- Eq. (35), fluctuation-dissipation relation: Q(k,t,s) = G(k,t,s) Q(k,s,s).
- Eqs. (41)–(48): the flux and the triple time Θ = ∫ g g g.

### Source 2: Gotoh & Kaneda 1988, RIMS Kokyuroku 661, 231–241 ("A comment on the distant interaction algorithm")
(a) https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0661-18.pdf. This is a scan; I read pp. 231–236 as images.

(b) Equations as printed:
- Eq. (11): P_ij Q = ⟨u_i(k) u_j(−k)⟩, which gives E = 4πk²Q (your convention).
- Eq. (13a): (∂_t + νk² + k²η) G = 0.
- Eq. (14): η(k,t,s) = k ∫_0^∞ dq q³ J(q/k) ∫_s^t ds G(q,t,s). The integrand is garbled; it should presumably be ds′ Q(q,t,s′).
- Eq. (15): J(x) = π[(a²−1)² log((1+a)/|1−a|) − 2a + (10/3)a³](2a⁴)^{−1}, with a = 2x/(1+x²). It is printed as "~16π/15 for x ≪ 1", which is also wrong: it is actually ~16πx/15.

The eq. (14) integral has the dimensions of a rate, so the "k²" in (13a) is inconsistent.

I checked numerically that J(x) = π x ∫_{−1}^{1} (1−μ²)²/(1+x²−2xμ) dμ exactly, at ratio 1.000000. That is precisely the c = 1 kernel, the same as YIK 2003 eq. (23).

(c) Values on p. 236:
- K_0 = 1.72.
- θ_LRA = ε^{−1/3} k^{−2/3} γ I′_2, with γ = √(2π/K) and I′_2 = ∫G̃ = 1.49.
- I could not reproduce 1.49 with either c, so its definition or value is unclear.

### Conversion arithmetic (your convention: Q_ij = Q P_ij, E = 4πk²Q, ∫d³q)
Start from your form, η = c ∫d³q ∫ds′ (k·P(q)·k) Q(q,t,s′) · ½|P(k)p|²/p², with p = k − q.
- k·P(q)·k = k² sin²θ, and |P(k)p|² = |P(k)q|² = q² sin²θ.
- So η = c π ∫dq q⁴ Q ∫_{−1}^{1} dμ (1−μ²)²/(1+x²−2xμ), with x = q/k.
- That equals c ∫dq k q³ J_GK(q/k) Q.

GK2023 at d = 3:
- μ_3 = ∫dq k q J_3 · G E = ∫dq k q J_3 · 4π q² Q_yours = 4π ∫dq k q³ J_3 Q.
- I checked numerically, at x = 0.01, 0.3, 0.7 and 0.95, that M_3 Ĵ_3(x) = 2 J_GK(x)/(4π), at ratio 2.0000000000.
- Small-x check: (8/15)x against 2·(16πx/15)/(4π) = (8/15)x.
- Hence μ_3 = 2 ∫dq k q³ J_GK Q, so **c = 2**.

The printed YIK 2003 eq. (23) and GK1988 eq. (14) both correspond to c = 1, so both omit the factor 2 (or would need Q defined as twice yours, which neither does).

### Checks I ran (scripts in /tmp/claude-0/s/089091506907/scratchpad/work/)
- **Kolmogorov constant.** I solved the similarity response equation, then imposed flux = ε using the standard DIA/EDQNM-form transfer with θ_kpq = ∫GGG. Result: c = 2 gives K = 1.721 (1.7196 on a coarser grid). c = 1 gives K = 1.366. In general K scales as c^{1/3}.
- **Short-time coefficient.** In the LRA, G = 1 − (c/2)(A/4π) K ε^{2/3} k^{4/3} τ², where A = ∫x^{−2/3} J_GK dx = 6.6393. So c = 2 gives 0.528 C_K, and c = 1 gives 0.264. The "LRA result in Kaneda et al. (1999)" is 0.530 C_K. That figure is secondary: I took it from Matsumoto, Otsuki, Ooshida & Goto, arXiv:2204.13435, p. 40, eq. (D 9) and surrounding text.
- **GK2023 Fig. 1a, d = 3 curve.** Read off the plot: G ≈ 0.83, 0.53 and 0.14 at ε^{1/3}k^{2/3}τ = 0.5, 1 and 2. My c = 2 solution gives 0.827, 0.523 and 0.137. c = 1 would give 0.92, 0.75 and 0.39.
- **One-point identity.** The exact quasi-normal curvature C2 of the one-point Lagrangian correlation equals (c/2) × C2 from the LRA, as an analytic identity for any isotropic spectrum. So only c = 2 makes the LRA exact at O(τ²) for Gaussian statistics, which fits the "linearised quadratic pressure term gives 2" argument.
  - Supporting evidence: Gotoh, Rogallo & Herring, RIMS Kokyuroku 800 (1992), Table 2, p. 143, gives C2 as Gaussian 3.17 vs MLRA 2.69, and Gaussian 7.11 vs MLRA 6.61. With c = 1 the MLRA values would be about half the Gaussian ones.
- **Integral time.** With c = 2 and K = 1.72, ∫G dτ = 1.19 ε^{−1/3} k^{−2/3}, and ∫g dσ in GK2023 variables is 1.14. With c = 1 it would be 1.88.

**Conclusion:** the decay rate is η = 2 ∫d³q ∫_s^t ds′ [k·Q(q,t,s′)·k] · ½|P(k)p|²/p². Equivalently, in Kaneda's isotropic form with E(k), μ = ∫dp k p J_3(p/k) ∫ G E ds′, with J_3 = (8/15) x F(1, −3/2; 7/2; x²). The sources do disagree: YIK 2003 eq. (23) and GK1988 eq. (14) as printed are both a factor 2 too small. The corrected (×2) form is the only one consistent with K = 1.72 and the 0.530 short-time coefficient.

### Other sources opened
- **Gotoh, Rogallo & Herring 1992, RIMS Kokyuroku 800, 129–146** (all 18 pages, as images). It gives no MLRA equations, only Table 2 and figures.
- **Matsumoto et al., arXiv:2204.13435** (relevant sections). It does not restate the LRA equations.
- **Rubinstein & Zhou, ICASE report 98-49** (NTRS 19990008891, skimmed). It covers the quasi-normal pressure spectrum with a factor 2 (its eq. 10) but not the LRA.
- **Gotoh 2000, RIMS Kokyuroku 1134, 89–100** (Japanese renormalization-group review, skimmed). It only quotes the LRA's K = 1.72.

### PDFs saved
- /tmp/claude-0/s/089091506907/scratchpad/papers/lra/gotoh_kaneda_2023_atmos.pdf — https://www.mdpi.com/2073-4433/14/6/1053/pdf
- /tmp/claude-0/s/089091506907/scratchpad/papers/lra/kokyu_0661-18.pdf — https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0661-18.pdf
- /tmp/claude-0/s/089091506907/scratchpad/papers/lra/kokyu_0800-14.pdf — https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0800-14.pdf
- /tmp/claude-0/s/089091506907/scratchpad/papers/lra/kokyu_1134-10.pdf — https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1134-10.pdf
- /tmp/claude-0/s/089091506907/scratchpad/papers/lra/arxiv_2204.13435.pdf — https://arxiv.org/pdf/2204.13435
- /tmp/claude-0/s/089091506907/scratchpad/papers/lra/ntrs_19990008891.pdf — https://ntrs.nasa.gov/api/citations/19990008891/downloads/19990008891.pdf

For the paper register: Gotoh & Kaneda 2023 (open access) is the citable primary source for the factor 2 and is worth uploading to Drive. Kaneda 1981/1986, Kaneda 1987 (2D LRA, the paper the 2023 erratum refers to), Kida & Goto 1997, Kaneda 2007 and Kaneda, Ishihara & Gotoh 1999 should go on the wanted list.
