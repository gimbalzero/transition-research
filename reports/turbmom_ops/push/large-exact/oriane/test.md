EXAMINER REPORT  mode=EXAMINE  commit=5fbfe3b3b8599f1f08a647010f875c0d1ddd71e2
# Lucasta's card against lines.md (Oriane, 2026-12-26). Solves: 0. Quadrature, small matrices, random vectors only. Lines not moved.

## Verdicts
| Item | Verdict |
|---|---|
| Q1, the account as an explanation (L7) | **not a pass; fails the made-to-fit clause as it stands.** No wrong sign, so the bill itself is not killed: PARKED |
| Q1, the step "settles at the cheapest length" | **assumed, and as stated contradicted by the card's own fact. DEAD as an argument** |
| Q2, the limit on every split | points 1 to 3 right under its premises; **point 4 and "only exact or borderless" wrong** |
| Form 1 (thin slices) | **FORM DEAD for wall flow** (L5: unclosed; and from its own start it stays laminar) |
| Form 2 (stage rule) | **NO DECISION** (box 2.1 between; L2 not passed). The card's reason for parking it is wrong |
| Form 3 (bands) | NO DECISION |
| Idea (core "larger exact, rest averaged, every size both parts") | **PARKED**, not dead: no exact result against it |

## 1. Question 1
- Exact and confirmed: take - viscous = bill per length, bills add to zero; without N every living length has bill 0; one kept |kx| has N = 0. The card's scripts reproduce.
- **Selection does not follow.** It is exact-competition logic only if the mean has ONE free parameter. Then exactly one length can live. The card says free restricted waves keep the five longest alive at Re_tau 180.
  select.py (shear on H heights, fixed wave shapes; active-set solve and time stepping agree): H=1, one length never has less shear than all; H=2 it does at some height in 60% of 3000 cases, H=5 in 90%. Only an overall norm stays ordered.
- Published fits disagree with "one shear orders them": U+ at y+ 100 is all-waves 20.0, full 16.6, one wave 15.3; log slope is ordered the other way (one-wave offset 6.6 is the card's, not in the repo).
- **L7.** A: follows only with the family AND a sign (the longest waves pay). The only evidence for the sign is the Couette row, set aside; nothing on the card fixes it, and random fields give none. B: follows from the family alone, the bill is not used.
  C, D: not reproduced; D is read off friction afterwards, not traced to a published setting. Count: 2 assumed inputs (ordering, sign) for 2 clear facts (A, B). By L7: "admissible inputs allow either sign" and "as many elements as facts". "For one wave N is zero" is right but hits no rival: the rivals explain 0.77 against 0.40.
- **Can B and C be run?** Yes. |a w| <= |N| (Schwarz), so the force never blows up (misc.py: |a w|/|N| 0.04 to 0.08 as the wave shrinks 1e4). But B turns a weak wave at a rate ~1/|w| (1, 1e2, 1e4): the run must show each length's bill stays zero after the step.
  C is well posed: a w keeps the direction, so C is the restricted flow with each length's strength set by the bills.
- **Do f_B, f_C separate?** f_B high with f_C low would contradict "pressure exchange inside a length" (B keeps it). They do NOT separate "long waves pay" from "short waves starve without income": B cancels both halves of the bill.
  Trivial routes: in B any length that lives on income must die exactly (d|w|^2 = 2(take - viscous)), so f_B high needs no long-wave account. If only one length lives (low Re, small box) N = 0, all runs agree and D0 - DA is noise; at Re_tau 180 the window y+ 50 to 90 is thin.
  The "longest wave only, K >= 0.70" run is the sharper test of the selection step.

## 2. The limit
- 1 (no border matters: the averages alone were right) is a telescoping identity; 2 is right read as "the change in the fault"; 3 is a correct upper bound.
- 4 ("honest only on a plateau where the replacement is idle") is false. An exact replacement passes and is not idle (the card's next line). So does an inexact one whose fault is the same across borders: Smagorinsky drain on an inertial spectrum is independent of the width
  ((C d)^2 S^3 with S^2 ~ d^-4/3) while carrying all the dissipation. Analytic, one way only. "Met by construction by having no border (form 2)" is also wrong: form 2 has a ratio, section 4.

## 3. Form 1
- Counted once: pass (a trio enters when its largest member joins). Second order: pass by argument (slice share ~ dl; the card's check reproduces), conditional on its premises; I did not prove it. L6: pass (label is the wall-parallel wave; shear does not move it).
- L3, L4: exact in principle, not evaluable: no answer.
- **L5 kill:** Gamma, Phi hold four swirls, then six: unwritten objects. The card concedes it.
- **The named closing step is not the first one.** The chain closes at its start. Old motion with horizontal wavenumber l+ > 0.707 (wavelength under 8.9 wall units) is exactly laminar: dE/dt <= (max|U'| - 2 nu l^2) E, and U' <= 1 in wall units.
  So Phi = 0, the joining slice gets no noise, decays if linearly stable, and nothing changes down to l = 0: Couette and pipe stay laminar at every Re. Channel above linear onset (Re_tau near 107, from memory): a slice wave grows and has no average.
  The premise "the old motion lives, or is kept alive by a source" is false there, and A(l) jumps where turbulence is born. A source would be a choice.
- Worth another look if: the chain starts from a living old motion, or carries the birth of turbulence in l; and like sizes get a closed answer.

## 4. Form 2
**The equation as written** says m = min(j,p,q) > l. Read literally the largest member of every trio never forgets. I computed the evident intent (>=) and the literal text: 1.852 and 1.823.
**It is not Runa's stage rule.** There each leg forgets by pairs smaller than itself; here all legs use the trio's level, so the small legs also feel the in-between sizes. 1.41 and 1.19 are not this form's numbers.

| Line 2.1, box constant (pass 1.45 to 1.79, kill outside 1.28 to 1.96) | Found | Second code | Verdict |
|---|---|---|---|
| Form 2, time memory | **1.852** (coarse 1.853) | 1.856 (coarser 1.868) | **between**: 0.06 over pass, 0.11 under kill |
| Same, a trio ended by swirls up to 1.5 times its smallest wave's size | **2.192** | 2.185 | beyond kill |
| Same, only swirls 1.5 times smaller | no finite value: trios within 1.5 never forget (analytic; Markov code diverges) | - | not defined |
| Controls: EDQNM, Runa S-M, Runa S | 1.389, 1.409, 1.190 | known 1.389, 1.41, 1.19 | reproduced |
| Exponential-memory cousin of form 2 (not the form) | 2.55 | - | shows the curve's shape matters |

- **L1: between, open to the one reply.** The ratio 1 in "smaller than all its members" is a border. It is stated as assumption (i), not listed as a number, and not derived ("frozen at entry" is the closure itself).
- **L2: not a pass.** Down-move lowers the flux at a fixed spectrum by 22% (0.3967 to 0.3081), uniform over probes; kill is 11% but asks for two spectra and I did only the isotropic one: between. Up-move: undefined, never a pass.
  marks section 2: a pass or between is "real" only if moved choices stay out of the kill zone. They do not. The anisotropy a was not tested.
- L3, L4: pass by identity (one common memory for the three legs; energy checked by the card, reproduced). 1.3: pass; trios with smallest wave under 1/30 and 1/300 carry 0.53% and 0.015% of the flux (ratio 35, line 10; exponential memories). L5: closed. L6: pass.
- 1.5: no answer (needs 1c's cap, the card says). **L8: between.** 20 to 26 core hours at 180 against 2.4 for growth 1, inside a factor 3 of the stop line 30. The card takes 1c's count; a memory level per trio (24 tables) in the sum is not timed.
- Worth another look if: the ratio 1 is derived, or the answer stops depending on it.

## 5. Form 3
- L3: a payer is named by construction for the band total at each height. Per size group across the border: not evaluable without statistics. L4: no answer for the same reason.
- L1: no kill (gradient-only is a stated closing assumption); like-sized partners across the border are not carried (severin.md 0.86, not rerun). 1.5: lam is a ratio whose denominator <(C:grad v):grad v> has no sign or lower bound on the card: open.
- **Cost, the card's own mismatch:** the form states band ratio r = 4; count.py uses 2. With r = 2: 44 core hours (the card). With r = 4: **22** at 180, 44 at 700, 73 at 5000. So "over the stop line" does not hold: between.
- 3.3 cannot be met by construction (card agrees): untested. PARKED, missing like-sized partners across the border. Worth another look if they are carried and lam is shown to exist.

## Not checked
Papers behind 0.77/0.53/0.41/Couette; whether published restricted flow at high Re keeps one length or several; form 2 on walls, 1.4 to 1.10 for it, a second spectrum for L2; a proof of form 1's slice step; Thorvald's count; any random-field test of form 3; any motion in time of a flow.
Files: ko.py, run_markov.py, run_time.py (run_time_fine.py), second.py, select.py, misc.py, their logs (f_*.log, second.log), card/ (rerun of the card's scripts). No repo edit, no scored or closed file.
