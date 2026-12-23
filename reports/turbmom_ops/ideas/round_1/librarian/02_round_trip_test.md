LIBRARIAN REPORT  commit=d582d75
Vera, second batch: "round-trip test". No scores or score files. Couette-type and rotating flows are in words only.

## Short answers
1. **No forced-channel response is held or computed here.** Russo & Luchini 2016 is not in `papers.md` or any prior-art report; in the repo it appears only in this round's card.
2. **Extremum, bound, marginality and linear-response forms: yes. Reciprocity of the stress response: I found none before this round.**
3. **No symmetry check in y and y' found.** Measured kernels are published and registered; none of their data is held here.
4. **No set on a closed loop of the card's design.** The most with both drivings varying independently is three flows.
5. **Partly.** One change from wall-stress to local-stress damping is on record. But version 1's length still contains the wall stress through `tau_hat^p`.

## 1. Response to a body force
- **Data:** nothing in `data/` holds a forced channel or pipe response. I searched the folder names and grepped for body force and forced channel. The periodic-hill "body force" is only that flow's drive.
- **Computed:** apart from the card's own a priori numbers (screen-grade, not saved), I found no added-force solve of a channel.
- **Paper:** no entry for Russo & Luchini (JFM 790) or for the letter arXiv 1811.11877. `papers.md` has Luchini 1991, 2017 and 2018, which are other work.
  - "Russo & Luchini 2017" in `b1d/bands.json` is cited for a statistical-uncertainty method, not for forced response.
- **Not checked:** the owner's Drive. I found no matching file under `data/sources/`. The card's statement about the sign of the flow-rate change is unchecked by me.

## 2. Variational, extremum, potential or reciprocity principles

| Record | Form | What came out |
|---|---|---|
| `first_principles/EXTREMUM_from_equations.md` | upper bound on dissipation between moving plates, derived | an inequality only; the simulated friction lies far below it. It states that any extremum used as a closure is a hypothesis |
| Backlog I14 (`ideas/backlog.md`, `prior_art_reports/exact_nonlinear_constraints.md`) | bounds, exact identities, extremum closures (Malkus; Camassa-Holm) | not admitted: the bounds miss Couette friction by a large factor, identities need the stress as input, the closures are published or fitted |
| `first_principles/` loops (LOOP2 onward, `NOTES.md`) | one rate chosen by maximum growth, no fitted number | screen-grade: LOOP2 came closest of the first three; in later tests the choice sat at the grid edge for destabilising curvature. The notes conclude that maximum growth cannot be what sets the rate |
| D78, ledger 105 | the eddy viscosity is the least that makes the mean flow neutral | energy roots gave kappa 0.624 and 0.564 in the log layer against 0.38 to 0.41; modal roots near 0.005 to 0.018. Ledger marks D78 pending judge |
| D83, ledger 106 to 108 | robust marginality with the nonlinear term's constraints | equals energy theory (kappa 0.624 and 0.564). Judged SOUND WITH LIMITS |
| `ideas/v2_ten_ideas.md`, idea 3 (Green-Kubo, Onsager) | viscosity as a time integral of the equilibrium's correlations | on paper: by symmetry the shear stress is the same for both senses of rotation, which simulation contradicts. The only Onsager-labelled response idea I found |
| Backlog I10 (from scout I9) | stress as the forced linear response of the mean, energy-neutral forcing | read, not run. With the molecular operator, published work shows white forcing cannot reproduce the simulated covariances (`prior_art_reports/forced_linear_response_I10.md`) |
| `ideas/cross_field_2026-12-16.md`, S5 | calculus of variations and optimal transport | a proposal; I found no run |

The origin of the present idea is seed 1 in `ideas/round_1/seeds/invented_method.md`.

## 3. Symmetry of a nonlocal kernel
- **Published measured kernels**, channel Re_tau 180 only per our prior-art reports: Park & Mani (arXiv 2108.10898), Liu et al. 2024 (arXiv 2310.08763), Hamba 2025 (JFM 1012, A21). Hamba 2005 is listed as wanted, not read. See `prior_art_reports/nonlocal.md`.
- **What our notes say about them:** widths only (narrow near the wall, wide at the centre; one reading finds the channel stress nearly local). I found no statement about y against y'.
- **In-house kernels** (the Hilbert and window sketches in `lines/nonlocal/STATE.md`): symmetry of the stress response was not examined in what I read. I did not read `src/turbmom/nonlocal_stress.py`.

## 4. Two-driving flows on a closed loop
- **Closed loop of the card's design (8, or 4+4, flows):** none.
- **Both drivings varying independently:** one simulation set of 3 flows (KKH, `data/couette_poiseuille_kkh`), with both wall stresses and profiles. Three points can close only a triangle.
- **Other sets:** the zero-friction families run along a single line in the driving plane, so they enclose nothing. The other two sets are a developing experiment and a source of which we hold only plotted maxima.
- I did not check whether any of these is a reserved final-check row. The coordinator should decide that before anyone uses them.

## 5. Wall-stress damping against local-stress damping
- **Result 16** (`turbmom_results/R16.md`): damping changed from `y+` to `y+ sqrt(tau_hat)`.
  - What separated them was adverse-pressure-gradient boundary layers: with the local stress above the wall value, the data's near-wall length was longer than the wall-stress form gave.
  - Equilibrium channel, open channel and Couette at Re_tau 550 and above were unchanged; zero-pressure-gradient layers nearly so; low-Re channel moved.
  - Caveat from `audit_2026-12-10.md`: the form was chosen after seeing those layers, so they are not blind.
- **Result 73:** the near-wall length under adverse gradient was still short with local-stress damping.
- **Exact identity** (E85.2): `d+ sqrt(tau_hat) = d sqrt|tau|/nu`, so the local-stress damping contains no wall stress.
- **Low Re** (condition 16): channel and Couette at equal `y+` differ, which a damping in wall-stress `y+` alone cannot give. The local-stress form accounts for only a small part of the difference.
- **For the card's classes** (my reading, not judged): version 1 is `l = kappa D d tau_hat^p ...` with `tau_hat = |tau|/tau_w` of the owning wall. `D` is free of `tau_w`; the factor `tau_hat^p` is not. So by the card's row "damping or length set by the flow's wall stress", version 1 appears to fall on the no-potential side. The tester should check this.
- **Reciprocity as the separator:** I found no earlier use.

## Search record

| Question | Terms | Main hits |
|---|---|---|
| 1 | Russo; Luchini; 1811.11877; body force; volume force; forced channel; linear response | the card; `bands.json` (another paper); `papers.md` Luchini entries |
| 2 | variational; extremum; Onsager; reciprocity; Malkus; upper bound; marginal; maximum growth; Camassa | table above |
| 3 | kernel with symmetry/reciprocity; nonlocal eddy viscosity; macroscopic forcing; Mani; Hamba; Green's function | `nonlocal.md`, `papers.md`, `lines/nonlocal/STATE.md`, R78 |
| 4 | Couette-Poiseuille; two-driving; closed loop; wall speed with pressure gradient | `data/couette_poiseuille*` headers and READMEs |
| 5 | wall-stress damping; local-stress damping; semi-local; `sqrt(tau_hat)`; van Driest | R16, R73, audit 2026-12-10, E85.2, `versions.md` |

**Not searched or not read:** score and run files, sealed or injection files, the PDFs, other branches, the web, most source code, and the long lines my searches truncated. I24's prior-art report (stochastic linear response) was not opened; I found no run of that idea.
