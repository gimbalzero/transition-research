# Test lines for the three wall-layer cards

Cards: [cards.md](cards.md). Lines by an examiner who computed nothing (below, verbatim). **Rulings by Clara, committed before any number exists; they take precedence:**

1. **No solve near a row.** Channel 181 and 1000 would sit on open-channel rows. L2 uses the channels at 109 and 150 (Iwamoto et al., files kept local; ratios only) in their place. For P these are fitted, so passing earns nothing. L6 evaluates Q at Re_τ 1100 against the data at 1000 (stress differs by at most 0.4% near the wall).
2. **L5 is dropped.** Its Couette files are at scored rows' Reynolds numbers, and passing earns nothing.
3. **Card Q says nothing about low Reynolds number.** L2 and L3 are therefore *reported* for Q and don't kill it. What they show is that Q alone isn't an answer to both halves. Its killing lines are L1 (form) and L6 on the flows it wasn't fitted on: channel 1000 and the plate.
   L6 kills Q if it fails on either; on those two passing counts, though little, since the shape at 5186 was fitted.
4. **L1 kills forms as written.** P and Q are in units of the wall's own friction. That is a fair kill of the form and says nothing about the core. One repair per card may follow the examination, then the lines are run once more on the repaired form.
Unchanged: L3 for P and R, L4 as a report, the conventions tried both ways, "no decision" as defined.

---

EXAMINER REPORT  mode=LINE  commit=2ca8b91af635a995697a1033a6d36d351fe2839f

No candidate computed or compared. "Seen" marks what the formulas or brief already show.

**Common rules**
- Δ = mean over y+ 10, 15, 20, 30, 40 of ln[S(flow)/S(channel 5186)], form against its own 5186, data against LM 5186.
- Data scatter is 0.017.
- NO DECISION: miss within 0.017 of the line, sources straddling it, or an unstated convention flipping the verdict.
- Conventions, each tried both ways:
  - P's l0: raw l5186, or l5186/√τ5186(max(y,53)).
  - Q: M bounded at the wall; zero gradient at centre/edge, or bounded free-space kernel; κ, A, c varied by half their last digit.
- Two methods: algebraic root and bisection; for Q, finite difference and Green's function.

**L1 zero wall stress (f)**
- Quantity: −⟨uv⟩ at fixed physical y, S, ν and dτ/dy as τ_w → 0+. Exact, no data.
- Kill: diverges or has no limit. Alive: finite.
- Seen: P diverges (H and l0 are in wall units). Q diverges (M in u_τ units times √τ+). R stays finite.
- Model check: wall-unit van Driest would also fail, but is not known to work at separation; SST passes. Line kept.
- Hits the form only.

**L2 channel and pipe (a, b)**
- Flows: channel 181 (LM 0180) and 1000 (LM, BPO); pipe 180 (El Khoury, Pirozzoli), 361, 550, 1000 (El Khoury); all under `data/`.
- Kill: |Δform − Δdata| > max(0.034, half of |Δdata|) on any flow not fitted.
- Fitted, so no credit for passing:
  - P: channel 181 (H was fitted on 109–550). Pipes are unfitted.
  - Q: none of these.
  - R: possibly all (κ, p on channels; q on pipes; the Re values are unstated).
- Seen: P gives pipe = channel exactly, and the brief gives both rises.
- Model check: a constant-length van Driest law would fail at 181. I loosened the floor to "half the effect", but it still fails. L2 therefore tests the card's claim to carry B, not mean-flow usefulness. I know no published model verified to pass it.
- Hits the form only.

**L3 flat plate (a, c)**
- Flows: `data/bl_dns/vel_0670` and `vel_1000` (Re_τ about 252, 359; one laboratory).
- Quantity: Δ with S from S + l²S² = τ, τ from the file. For Q, M comes from the coupled equation on that τ.
- Kill: |Δform − Δdata| > 0.034. Alive: below it on both.
- Unfitted for all three.
- Model check: local-stress van Driest should pass, since τ is near 1 at y+ 10–40.
- Hits the form only.

**L4 cylinder, r_w+ = 22, τ = 22/(22+y) (d)**
- Quantity: G = ln(l_cyl/l_flat, constant stress) at y+ 10, 20, 40.
- P: G = ½ ln[22/(22+max(y,53))]. It shortens, evenly below 53.
- R: G = (q−p) ln(1+y*/22) plus the log ratio of the damping factors. The power term shortens.
- Q: its operator does not say y or r on a cylinder. NO DECISION.
- Source: Neves, Moin & Moser 1994, JFM 272. This is from memory, unread and not in `data/`; its radius and error are unchecked.
- Kill, only once the source is read: sign opposite to it with |G| > 0.10, or l not finite and positive. Until then report only.

**L5 Couette (e), may only refute**
- Quantity: mean ln[l/l5186] over y+ 5–15, at Re_τ 171 and 260 (`data/couette_dns/coue171`, `coue260`).
- Kill: the form's value lies more than 0.10 below the data's (half the smallest low-Re shortening at issue).
- Seen: P and R give exactly zero at τ = 1, so passing earns nothing. Q is evaluated from the measured S.
- These files are scored-row conditions. Drop the line if data-only use is not allowed.

**L6 shape at constant stress (A), Q only**
- Quantity: ln[max of l/y over y+ 60–100 divided by l/y at 200].
- Flows: channel 1000; plate Re_θ 4000 (`data/bl_zpg_sillero2013`).
- Kill: less than half the data's value. Fitted on the same information at 5186, so passing earns little.
- Report only for P and R. As a kill it would remove Prandtl–van Driest, which works.

**Most likely form killer:** P, L1 then L2 pipe. Q, L1 then L2 at 181. R, L3.

**Core lines** (none is an exact result, so none can by itself declare CORE DEAD)
- **P:** a simulation changing stress only below y+ 40 with τ(53) held. Hit: |Δln l| > 0.05 at y+ 10–30. No allowed data, so NO DECISION. R does not promise this; Q predicts change if S changes.
- **Q:** an imposed abrupt change of S. Hit: l changes by less than 0.05 in ln on the unchanged side, within a reach where the card's kernel gives more than 0.10. No data, so NO DECISION. P and R are local in stress, not shear.
- **R:** one foot eddy implies even shortening. Data only: range of ln(l/l5186) over y+ 5–40 in pipe 180 and channel 181. Hit: range > 0.10 in two sources. Unfitted as a shape test. P claims the same; Q does not. The brief says "nearly the same", so a hit is unlikely.

**Cannot be decided**
- R's "below Re_τ 65" and pipe-more-than-channel (q forces the latter).
- P's and Q's "surprise" claims.
- Which card is the control.
- Behaviour far from any wall.
- Coupled behaviour outside L2/L3 flows.

**Guard**
- Any channel or pipe evaluation enters `tools/b1d_row_guard.py` first.
- Channel 181 and 1000 will likely be stopped after the solve on bulk Re against open-channel rows 17 and 19 (my estimate). They need a declared twin, ruled by the coordinator beforehand; otherwise they are NOT RUN.
- Channel 550, BPO 180, HJ files, pipe 500 (Pirozzoli) and Couette solves are excluded.

**Count**
- 3 formulas × 13 conditions = 39 cells: channel 181, 1000, 5186; pipe 180, 361, 550, 1000; plate 252, 359; Couette 171, 260; cylinder; zero stress.
- 7 are settled by inspection and 1 (Q cylinder) cannot run, leaving 31 numerical.
- 21 are guarded channel/pipe solves, before convergence repeats.
- L6's plate Re_θ 4000 adds one Q cell, so 40 in all.

**Not checked**
- Pipe file Re values and bulk Re (taken from the README and memory).
- The Neves source.
- Whether any script runs.

**Exposure**
- A search of `b1d/SPEC.md` showed passages quoting some known reference-model and earlier-rule results.
- I read the row inputs in `frozen_inputs.json` (no targets).
- I opened no closed file, edited nothing and created no scratch files.
