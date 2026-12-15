# Prior art, stage BEFORE: two scalar memories, three θ (DERIV_LRA_T 9.19), commit 2879b4f

Stored verbatim by the coordinator from the prior-art agent's hand-back. The agent had no write tool.

**Sources read.** Hammett & Bowman 2002 (HB02) was read in full, about 200k of its 208k characters through ar5iv. The
BKO93 findings come from `lra_t_rmc_before.md`; I did not repeat that check. The other sources are search results only.
Depth is shallow: one primary source read in full.

**Already known? Yes, in Markovian exponential form.** It is the multiple-rate Markovian closure (MRMC) of Hammett &
Bowman 2002.
- HB02 drop the fluctuation-dissipation ansatz (correlation proportional to response) that earlier Markovian closures
  used. They carry a response or decay rate η_k and a separate decorrelation rate η_Ck for every mode.
- Their triad time (Sec. VI, eqs. 55d-e) is ∂_tΘ_kpq + (η_k + η_Cp + η_Cq)Θ_kpq = C_p^{1/2}C_q^{1/2}. That is
  response on one leg and correlation on the other two, exactly the structure of the item's θ_k = ∫ m^G_k m_p m_q.
- The noise F_k uses Θ_kpq (eq. 55c). The damping of k uses the permuted Θ_pqk (eq. 55b). The same per-triad object
  therefore appears in the damping of one mode and the noise of another.
- HB02 say that "preserving the structure of eqs. (42)" (the DIA) keeps all the quadratic conservation properties of
  the DIA. The excerpt does not show a per-triad proof.
- MRMC reduces to the RMC when η_k = η̄_k and η_Ck = P(η̄_k).
- The DIA itself already has this structure. In its energy equation the noise term carries G_k U_p U_q and the damping
  term carries G_p U_q U_k (Kraichnan 1959; from memory, unverified). BKO93's RMC Θ_kpq, with rate η_k + P(η_p) +
  P(η_q), is already not symmetric in its legs.

**In what form.** HB02 use exponential memories with complex rates.
- η_C comes from eq. 20/33; with real coefficients, η_C = ηη_f/(η + η_f + η_C) (eq. 22).
- Realizability is kept by η_C → P(η_C).
- MRMC has extra triad times: Θ_1 (eqs. 59-61) in the response rate, and Θ_2, Θ_3 (eqs. 65-69) in the decorrelation
  rate.
- There are no fitted constants.

The item's version differs in four ways:
- its memories are tabulated time shapes, not exponentials;
- they are projections of a Lagrangian, non-normal operator response (9.17);
- legs are read at |m|τ;
- it is set in a wall-normal-inhomogeneous LRA.

**Known failures and criticisms (HB02).**
- Without P, Re η_C goes transiently negative.
- Realizability of the noise needs Re η_k ≥ Re η̄_k. The authors call this "physically reasonable" but do not prove it.
- The authors say the decorrelation equation "may [need] modification to enforce realizability in all cases".
- A single exponential misses interference effects when Re η_f ~ Re η (their Fig. 5).
- The weighting choices (R_mod for Θ-type averages, C_mod for decorrelation) are "a judgment call" that may need
  revisiting in multi-field generalisations. This parallels the item's own open choice of the weight for m^G.
- The DIA lacks random Galilean invariance. HB02 suspect that η_C = η_k in the inertial range is an artifact of this.
- A 2026 arXiv paper (2609.15641, search snippet only) reports that in the fully resolved DIA, the correlation and
  response times differ slightly but noticeably.

**What is untried** (low to medium confidence; nearest work not excluded).
- Non-exponential, operator-projected response and correlation memories inside an LRA triad, in an inhomogeneous
  wall-bounded geometry.
- A Lyapunov form A·R for the damping with three leg-specific weights, checked node by node (θ_min ≥ 0).
- No wall-flow or shear-flow MRMC application was found. Bowman & Krommes 1997 (RTFM) and Kraichnan's TFM were not read
  on this point.

**Sources**
- Hammett, G. W. & Bowman, J. C. (2002), arXiv:physics/0203031 (venue unverified). https://arxiv.org/abs/physics/0203031
  (read in full)
- Bowman, Krommes & Ottaviani (1993), Phys. Fluids B 5, 3558 (already registered)
- Bowman & Krommes (1997), Phys. Plasmas 4, 3895 (already registered; not read)
- Frederiksen, Kitsios & O'Kane (2024), arXiv:2407.10085 (already registered)
- arXiv:2609.15641 (2026), "Fluctuation-dissipation relations in isotropic turbulence from Kraichnan's fully resolved
  DIA closure" (authors and venue unverified; search snippet only). https://arxiv.org/abs/2609.15641
- Kraichnan (1959), J. Fluid Mech. 5, 497, DIA (unverified, from memory)

```
NOVELTY
stage: before
rating: N1
confidence: medium
depth: shallow
read_in_full: 1
nearest: Hammett & Bowman 2002, multiple-rate Markovian closure (separate η_k and η_Ck; Θ_kpq at η_k+η_Cp+η_Cq, permuted between noise and damping)
difference: tabulated operator-projected memories (not exponentials) in an inhomogeneous wall-turbulence LRA; nearest work not excluded
would_change: finding no per-triad conservation in MRMC's actual equations, or a structural difference in how damping is tied to Θ (check HB02 eqs. 55a-c against 9.19), would move this to N2
```

Other parts:
- Per-triad conservation with the permuted Θ: N1. It is the DIA, RMC and MRMC structure.
- θ ≥ 0 node-wise realisability as the replacement for the P operator: N2.
- The R-independent P-weighted projection for m^G: N2. HB02 call their own weighting choice open.
