# Prior-art re-check: the Principle (AFTER), main 2d8033a

Verbatim report of the turbmom-prior-art agent, 2026-12-16. The commissioning note is in principle_after_r115.md (coordinator note). Local file paths in the original report are omitted.

I read principle_after_r115.md, including the coordinator note. I had no shell, so I did not confirm the commit.

**Read in full in this pass (3):**
- Pomeau & Le Berre, arXiv:2012.12057v1: main text pp. 1–11 and Appendices A–B; the later appendices were not read.
- Pomeau & Le Berre, arXiv:2105.07218v1: all 13 pages.
- Labarre et al., arXiv:2501.03706v1: all 10 pages.

**Abstract or snippet only:** Hutchinson et al. 2021; Subrahmanyam et al. 2022; and the published EPJ Plus version of Pomeau & Le Berre, which is not on arXiv.

### Answers to (1)–(4)

**(1) Pomeau & Le Berre 2021, PRF 6, 074603 (mixing layer).**
- There is no mixing length in this paper, and no edge distance.
- The stress is a nonlocal integral of vorticity, eqs. (3)–(4): σ̃ = γ̃ρ|∇×U|^(1−α) ∫ dX′ |∇×U′|^α (1/|X−X′| − 1/|X′|)(U_i,j+U_j,i).
- The kernel is the free-space one. Turbulent edges are not boundaries. The authors write that it is "not obvious to see if a strictly bounded turbulent wedge is predicted" (p. 6).
- They solve the case of small velocity difference η and obtain a spreading angle δθ ~ η^(1/2). There are three free constants: α, γ̃ and γ.
- **Conflict with the Principle: none on edges-as-surfaces.**

**(2) Pomeau & Le Berre 2021, EPJ Plus 136, 1114 (plane Poiseuille).**
- The kernel K(z,z′) is the Dirichlet Green's function between the walls, eq. (7): K = ½(|z−z′| + 2zz′/h − h/2).
- Its diagonal is K(z,z) = −(h/2−z)(h/2+z)/h. This is the parabolic length that Sun quotes.
- In arXiv v1 that length is implicit only. The explicit statement ℓ = κ(h/2−z)(h/2+z)/h does not appear in v1. Sun's wording may come from the journal version, which I did not read (unverified).
- With α = 0, eq. (23) gives σ = γ|u′|L(z), and L(z) is an integral of u. It is not an algebraic length.
- The paper covers the channel only. It mentions pipes of arbitrary cross-section and blunt bodies, but not free shear and not boundary layers.

**(3) Labarre et al. 2025.**
- ℓ_m comes from a PDE, eq. (9): −α²Δ²ℓ + β²Δℓ − γ²ℓ + 1 = 0, with ℓ = 0 and ∂_nℓ = 0 on solid boundaries only.
- ℓ saturates at 1/γ² ≡ C ≈ 0.18 far from the walls. It is not the harmonic form.
- The constants are (A, κ, C) = (12, 0.43, 0.18) for the channel and (12√2, 0.43, 0.18) or (13√2, 0.41, 0.2) for the pipe, so they are re-tuned between flows.
- It tests channel and pipe only. Open flows (wakes, jets) are named as future work (p. 9). No turbulent edge is used as a surface.
- It cites Sun 2023 as "a symmetric version" for the channel.

**(4) Other papers using κd₁d₂/(d₁+d₂) with a turbulent edge as the second surface.** Two web searches and one extended search found none.
- The nearest classical free-shear practice is l ∝ width, constant across the layer: Prandtl; Rudy & Bushnell 1973 (read earlier); Hutchinson et al. 2021, which keeps "proportional to wake width" (abstract only).
- Mellor–Yamada use the harmonic form only between physical surfaces.

### Ratings by part

| Part | Rating | Basis |
|---|---|---|
| Harmonic wall form plus two-wall damping, channel | N0 in form (N1 with constants) | Sun 2023: κ 0.4, A⁺ 26 against the Principle's 0.401 and 25.2. Its origin is the Pomeau–Le Berre Dirichlet kernel diagonal. Prandtl 1925 for the pipe (unverified, via Sun). |
| Turbulent edges as surfaces (BL at 1.118δ99, jets, wakes, mixing layers) | N3, low–medium confidence | Nearest: Rudy & Bushnell (constant l/δ) and Mellor–Yamada (physical surfaces only). My search of the 1960s–70s free-shear literature was not systematic. |
| τ^p with τ from the laminar forcing | N2 | Stress-ratio power: Galbraith 1977 (secondary). Laminar-forcing input: not found. |
| (r/R)^q | N3, low confidence | Not found in any pass. |
| One constant set across families | N2 | Labarre re-tunes between channel and pipe. Rudy & Bushnell use a planar/axisymmetric switch. |

**Whole rule: N2, unchanged from the R115 AFTER rating.** The wall part now has an exact published form, which strengthens "the parts are published". The combination is still not found.

### Sources
- Pomeau & Le Berre 2021, Phys. Rev. Fluids 6, 074603. https://arxiv.org/abs/2012.12057
- Pomeau & Le Berre 2021, Eur. Phys. J. Plus 136, 1114, doi 10.1140/epjp/s13360-021-02118-z. https://arxiv.org/abs/2105.07218
- Labarre et al. 2025, EPL, doi 10.1209/0295-5075/adea91. https://arxiv.org/abs/2501.03706
- Hutchinson et al. 2021, Proc. R. Soc. A 477, 20200875. https://arxiv.org/abs/2101.08550 (abstract only)
- Sun 2023 and Rudy & Bushnell 1973: as already registered.

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: standard
read_in_full: 3
nearest: Sun 2023 (kappa*y*(1-y/2h), two-wall van Driest, channel) from the Pomeau & Le Berre 2021 Dirichlet kernel; free shear: Rudy & Bushnell 1973 (constant l/delta)
difference: turbulent edges (BL at 1.118 delta99, jet/wake/mixing-layer edges) used as surfaces in the harmonic length, laminar-forcing tau^p, (r/R)^q, one constant set across walls, BLs and free shear; not found
would_change: an algebraic mixing length vanishing harmonically at a free-shear or BL turbulent edge, used with one constant set across wall and free-shear flows (to N1); EPJ Plus published text stating free-shear use of the parabolic form (edges part to N1)
```

Rating compared with novelty.md: the whole rule stays N2 with no change of letter. The wall harmonic part moves from "N1 in form, different role" (Mellor–Yamada) to N0/N1 (Sun 2023, Pomeau–Le Berre). The edges-as-surfaces part survives this check: Pomeau–Le Berre's mixing-layer paper does not use it.
