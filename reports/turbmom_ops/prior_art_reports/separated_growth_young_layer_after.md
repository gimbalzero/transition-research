# Prior art (after): separated-layer growth set by young-layer turbulence

Commit 03f1ab3. I read the four inventor reports dated 2026-12-19 (`reports/turbmom_ops/ideas/inventor/2026-12-19_separated_growth_rate*.md`) and the stored BEFORE report `prior_art_reports/detachment_origin_bound_before.md`.

**Already known?** Partly.
- **The implication is old.** Algebraic mean-flow models fail in separated flow, and the shear stress has to be carried by a non-equilibrium or transported turbulence quantity:
  - Bradshaw, Ferriss & Atwell 1967;
  - Johnson & King 1985, whose maximum-stress ODE is registered and was read earlier;
  - Simpson 1996 p. 476: Baldwin–Lomax and Cebeci–Smith "failed".
- **The direction is published.** In smooth-body separations, RANS under-predicts the shear stress in the separated layer, so the bubble is too long:
  - Rumsey 2009 TM: "under-predict turbulent shear stress in the shear layers" of some bubbles;
  - the hump workshop gives a factor of 2–3 too low (search snippet, unverified);
  - Simmons 2024 cites Rumsey et al.: the stresses are "seriously underpredicted".
- **The opposite tier is published too.** In flat-plate turbulent separation bubbles (TSBs), the models carry too much eddy viscosity. Coleman, Rumsey & Spalart 2018 §4, read:
  - SA, SST and RST put one ν_t peak "much stronger than in the DNS";
  - their bubbles are about 3Y long, against 1.85Y in the DNS.

**In what form.**
- **Rumsey 2009:** the SST ω-destruction term is multiplied by a function of P/ε, which raises ν_t in the bubble. Abstract: "not consistently accurate". The constants are not seen.
- **SST a1 = 0.31:**
  - the SST-HL outer branch lowers it to 0.28 (Matyushenko et al. 2019, secondary);
  - about 0.355 is used for shock separation (secondary);
  - Griffin et al. 2024 switch a1 with a pressure-gradient sensor that targets onset, not growth.
- **Coleman 2018:** with the DNS stresses frozen into the RANS, C_f is nearly perfect. With the DNS effective ν_t frozen instead, the result is poor. A scalar ν_t taken from the DNS is not enough.
- **The sharp step behaves like a plane mixing layer** in the first half of the bubble (Simpson 1996, stored).
- **Castro & Haque 1987 and Jovic 1996** report separated-layer stresses above plane-layer values (stored).

**Known failures and possible conflicts.** I name these but do not resolve them; each uses a different measure.
- **Wu, Meneveau & Mittal 2020** (§3.2, read through a tool): the TSB δ_ω grows linearly, dδ_ω/dx = 0.16·ΔU/(U_max+U_min), which "agrees very well" with plane layers. The inventor finds thin bubbles at 0.3–0.56 of the closure's rate in l_pk. However, the inventor's own Q2 gives the Coleman δ_ω early growth at 4–12×.
- **Simmons 2024, smooth ramp:** the embedded layer's growth is "comparable to" canonical free shear layers, with a peak −uv/U_d² of about 0.009. That bears against "smooth is 1.2–2.6× canonical".
- **Bubble errors change sign between studies:**
  - Radhakrishnan et al. (via Simmons): RANS reattaches 37% early on a rounded step.
  - Rumsey: when separation is placed right, reattachment comes too late.
  - A model that separates late can match the bubble length for the wrong reason.

**Do transported models get the bubbles right?** No.
- **Hump:** SA and SST give bubbles too long, by up to about 35% (snippet, unverified).
- **Periodic hill:** SST is "poor" (snippet).
- **TSB:** about 3Y against 1.85Y.
- **Backward-facing step:** close. The step data paper (Driver & Seegmiller 1985) was not read. For a model comparison, k-ε reattaches early and SST agrees well with C_f (NPARC archive; snippet).
- So the transported models fail in the same smooth-versus-thin pattern.

**What is untried, as far as I can tell (low–medium confidence).**
- One growth statistic placed across sharp, smooth-deep and thin-TSB separations.
- A falsification of ten mean-flow, geometric and upstream forms against it.
- The young-layer −uv/ΔU² at 0.1–0.3 L_b ordering growth across flows (+0.72, n 33).
- A test showing that this level is not inherited from the incoming layer.

Bradshaw & Wong's "overwhelming perturbation" (memory lost at a step) is from memory, unverified. It would partly cover the "not inherited" point.

**Sources**
- Coleman, Rumsey & Spalart 2018, JFM 847, 28–70. https://ntrs.nasa.gov/citations/20190026476 (pp. 28–29 and 56–62 read)
- Rumsey 2009, NASA/TM-2009-215952. https://ntrs.nasa.gov/citations/20090042511 (abstract only)
- Wu, Meneveau & Mittal 2020, JFM 883 A45. https://arxiv.org/abs/1908.10473 (§3.2 read through a tool)
- Simmons, Thomas, Corke & Gluzman 2024, JFM 1000 A12. https://doi.org/10.1017/jfm.2024.824 (first half read through a tool)
- Griffin et al. 2024, CTR Summer Program, 53–. https://web.stanford.edu/group/ctr/ctrsp24/i06_GRIFFIN.pdf (pp. 53–55 read)
- Simpson 1996, Johnson & King 1985, Castro & Haque 1987, Jovic 1996: stored, already registered.
- Unverified (snippets or memory): Radhakrishnan et al. rounded step; Matyushenko & Garbaruk 2016 and Matyushenko et al. 2019; NPARC archive https://www.grc.nasa.gov/www/wind/valid/backstep/backstep01/backstep01.html; Na & Moin 1998; Kiya & Sasaki 1983 (not checked).

**Papers to register**
```
| Griffin2024ctr | Griffin, K. P., Lee, B., Vijayakumar, G., Bornhoft, B., Shende, O. B. & Whitmore, M. P. (2024). Pressure-gradient-based RANS model for separation in transitional and turbulent flows. CTR Proc. Summer Program 2024, 53- | https://web.stanford.edu/group/ctr/ctrsp24/i06_GRIFFIN.pdf | prior_art (separated growth after): pp. 53-55 read | open (upload) |
| Matyushenko2016 | Matyushenko, A. A. & Garbaruk, A. V. (2016). Adjustment of the k-omega SST turbulence model for prediction of airfoil characteristics near stall (title unverified) | none checked | prior_art (separated growth after): secondary only | wanted |
| Radhakrishnan2006 | Radhakrishnan, S., Piomelli, U., Keating, A. & Lopes, A. S. rounded-step RANS/WMLES (citation unverified, via Simmons 2024) | none checked | prior_art (separated growth after): secondary only | wanted |
```
Update existing rows:
- **Coleman2018:** add "sep growth after: pp. 28-29, 56-62 read".
- **WuMeneveauMittal2020:** add "§3.2, C_δω = 0.16".
- **Simmons2024:** add "growth comparable to canonical; −uv/U_d² ≈ 0.009".
- **Rumsey2009sf:** add "sep growth after: abstract".

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: shallow
read_in_full: 0
nearest: Coleman, Rumsey & Spalart 2018 (TSB models over-viscous) with Rumsey 2009 (smooth-separation shear stress under-predicted) and Johnson & King 1985 (stress must be carried, algebraic fails)
difference: one cross-flow growth statistic with three tiers, ten mean-flow forms falsified, young-layer -uv/dU^2 ordering growth and shown not inherited; nearest work not excluded
would_change: confirming WMM 2020 / Simmons 2024 plane-layer growth on the same measure would contradict the tiers (toward N4 if real, or an artefact of the measure); a published cross-flow ordering by early stress would move it to N1
```
**Parts:**
- "An algebraic mean-flow length cannot close separated layers; a turbulence quantity must be carried" is **N1** (Johnson & King 1985; Simpson 1996). Do not claim it as ours.
- The three-tier direction is **N1** in its parts (Rumsey; Coleman 2018).
- The ordering and "not inherited" screens are **N2**.

**Compared with BEFORE** (detachment-origin-bound, N2): the rating is unchanged, but it now rests on different works. The implication, which the BEFORE item lacked, is lower (N1).
