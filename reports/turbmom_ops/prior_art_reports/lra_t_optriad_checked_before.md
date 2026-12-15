# Prior art: full-operator one-time LRA triad, realisability checked rather than constructed (DERIV_LRA_T 9.18, 9.21, 9.22), stage BEFORE

Stored verbatim (2026-12-15). The checker had no file tool. Commit: main 8eb555a.

**Prior-art check, stage BEFORE, for DERIV_LRA_T 9.18 and 9.21 (main 8eb555a): full-operator one-time LRA triad, realisability checked rather than constructed**

Files read: `AGENTS.md`, `requirements.md` (R6), DERIV_LRA_T 9.18 and 9.21.1–9.21.8, and the earlier reports `lra_t_rmc_before.md` and `lra_t_twomem_before.md`. I did not repeat their checks.

**P6: is the trilemma known?** I found no paper that states it as one statement. The parts are published separately:
- **Lagrangian closures are not guaranteed realisable.** Frederiksen, Kitsios & O'Kane (2024, review), Sec. 5.1, p. 19 (read): "The Eulerian DIA is also guaranteed to be realizable which is not the case for the quasi-Lagrangian closures." The LRA is in that class. I found no proof either way for the stationary LRA or the one-time reduced (MLRA) LRA.
- **Realisability comes from a stochastic model.** The DIA is realisable because it is the exact statistics of a generalised Langevin equation whenever the noise kernel F is PSD (Bowman 2003 talk, slide 10, read). The RMC gets realisability from the correlation-FDT and Markovian legs (BKO93; earlier report).
- **Our reading:** the trilemma is a combination of published facts. I found no statement of it. I did not read Krommes 2002 (Phys. Rep.).

**P5: memory bias and a realisable Lagrangian Markovian closure.**
- The Eulerian DIA's memory is cut short by sweeping by the large eddies (Kraichnan; review p. 4, read). The published fix is the regularised DIA, a cut-off α ≈ 3–6 (Kraichnan 1964; Frederiksen & Davies 2004), which is empirical.
- Lagrangian Markovian closures exist: Kitamura 2020 (an exponential Lagrangian response, abstract only) and Bos & Bertoglio 2013 (LMFA, abstract only). Neither abstract mentions realisability.
- With a scalar θ ≥ 0 they are EDQNM-type, so they are realisable in the wave-free sense. That is my inference, unverified.
- I found no realisable **operator** Lagrangian Markovian closure.

**P7: realisable closures with a non-exponential memory.**
- **HB02 (MRMC):** scalar rates only. The exact correlation of its coloured-noise model is a sum of two exponentials (eq. 13), but the closure fits a single exponential. The authors say interference effects "would probably require a more elaborate two-exponential model" (ar5iv, read in part).
- **EDMAC and MAC^X (Frederiksen & O'Kane 2023/24):** the memory sits in auxiliary Markov equations for the triad relaxation functions. The legs are still exponential, and the rates are scalar per mode (pp. 1–12 read).
- **Outside turbulence:** matrix generalised-Langevin embeddings with auxiliary OU variables are realisable by Lyapunov construction (Ceriotti, Bussi & Parrinello 2010; Bockius et al. 2025).
  - Conditions (Ceriotti 2010): A_p + A_pᵀ > 0, and A_p C_p + C_p A_pᵀ = B_p B_pᵀ.
  - The kernel is restricted to exponentially damped oscillations.
  - I found no turbulence closure that uses this embedding. Untried, medium confidence.

**Known failures when realisability is checked rather than constructed.**
- **Quasi-normal closure:** negative energies (Ogura 1963; Orszag 1977, cited on Bowman's slide 7).
- **EDQNM with waves:** realisable in the absence of waves, but the proof breaks down with them, and BKO93 report negative or divergent energies.
- **DIA:** a realisability violation in passive-scalar advection with a random sweep is reported by Kramer, Majda & Vanden-Eijnden 2003, cited on Bowman's slide 11. I have not read the paper (unverified).
- **Mitigating precedent:** Frederiksen & O'Kane's MIC variants with X = 0 and X = 1 are not guaranteed realisable, yet "performed remarkably well" against DNS ensembles at low Reynolds number (EDMAC paper, p. 7). The authors still built a realisable variant (EDMIC) because of that gap.

**P1–P3:** BKO93 Appendices A–C, RMC II and Bowman's thesis were not read in this check. I cannot confirm 9.21.1's reading, the index carrying the unclipped η, or whether the clip is active at the reported steady states. They stay open.

**P4:** I found no RMC or EDQNM application with a non-normal lift-up operator. EDMAC includes a large-scale flow U(t) only as a Doppler shift (review p. 14 and p. 23).

**P8:** Kraichnan's TFM is realisable and has an exponential, Galilean-invariant memory. Bowman & Krommes 1997 give a realisable variant (RTFM). Both statements are from memory and unverified. The inhomogeneous TFM (1972) was not read.

```
NOVELTY
stage: before
rating: N2
confidence: medium
depth: shallow
read_in_full: 0
nearest: Frederiksen & O'Kane MIC (X=0,1) variants, 2019-2023: inhomogeneous Markovian closures not guaranteed realisable, used and checked against DNS
difference: operator (non-normal, lift-up) LRA response legs in a one-time wall-turbulence triad with per-iteration realisability check; nearest work not excluded
would_change: a Krommes 2002 or LRA/LHDIA paper stating the trilemma, or an operator one-time LRA in shear flow (Yoshida-Ishihara-Kaneda line), would move to N1
```

Other parts:
- The trilemma as a single statement: N2 (no statement found, but only a shallow search).
- A realisable auxiliary-OU embedding of the LRA memory (option 2): N2. It is published outside turbulence; the combination was not found.
- Realisability checked rather than constructed: N1 as a practice (EDQNM with waves, the MIC variants).

Sources:
- https://arxiv.org/abs/2407.10085
- https://arxiv.org/abs/2306.06921
- https://www.math.ualberta.ca/~bowman/talks/ncar03.pdf
- https://ar5iv.labs.arxiv.org/html/physics/0203031
- https://arxiv.org/abs/1204.0822
- https://arxiv.org/abs/2511.09214
- https://arxiv.org/abs/1301.5519
- Kitamura 2020, J. Fluid Mech. (abstract): https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/singletime-markovianized-spectral-closure-in-fluid-turbulence/D024F77061E079F3E655834E2A616B89
