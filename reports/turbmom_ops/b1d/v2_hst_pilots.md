# Pilots of the stationary-shear simulation: R = -1 is not stationary, R = 0 misses two lines of the plan

**Status:** 2026-12-23. PROVISIONAL, one run. [Judge](../judge/v2_hst_pilot_rm1.md): upheld with limits; text corrected accordingly. [Plan](v2_hst_plan.md); printout: [hst_pilot_rm1.txt](screens/hst_pilot_rm1.txt); arithmetic from printed lines: `validation/turbmom_v2_hst_pilot_causes.py` / `.log`. **The record and its checkpoints stay sealed.** The R = 0 pilot ended at 15:13 UTC: section 6.

## 1. Finding
- **Line 11 fails:** drift test in ln k, p = 0.0024 (limit 0.01). By the plan there is no production at R = -1, no second start, no extension.
- **The turbulence died out, by inference from three printed lines:**
  - the time step reached the largest value allowed soon after S t 103 and stayed there to the end, so velocities were small;
  - k_max η is 8.1 where about 2 was expected. That is a mean dissipation of 3.6e-5 S³Lz², about 500 times below the start's;
  - the drift test fails.
- **Most of the decay came before S t 100** *(an estimate, not a reading: the judge's, reproduced in the log).* If the dissipation fell exponentially over the record, its printed mean and fluctuation give a decay time near 16 shear times and about 4% of the start's dissipation left at S t 100. By the judge's estimate k was then about a tenth of its start. **That it was ever sustained is not shown.**
- *A coincidence to name:* the first pause was at S t 102.8, and the steps fell from 47 to 20 per shear time around it. The pause is unlikely as a cause, since the flow was already weak and a resume refuses another rotation, size or viscosity. But the check that a resume changes nothing was run at R = 0 only.
- Budgets close to 2e-15. The solver did what its equations say.

## 2. Our own possible causes

| Cause | What speaks for or against | Ruling |
|---|---|---|
| wrong sign of rotation | the run was started with `--R -1`; the one conversion gives Ω = +S/2 and zero absolute vorticity, and the code's tests assert it. The wrong sign would be R = +1, strongly stabilised | **ruled out** as far as the code's text and tests go; the stored configuration wasn't opened |
| rotation terms wrong | check 1 covers exactly Ω/S = +0.5, stresses and rapid pressure, to 1e-9 against linear theory; the budget at every sample closes, Coriolis terms included | **very unlikely** |
| box shape | 3:2:1 was chosen for R = 0; at R = -1 the other velocity component is the driven one | **open** |
| nonlinear terms with rotation | no check of a developed nonlinear flow at R = -1 exists yet; the comparison with Brethouwer's run is planned, not done; check 5 isn't finished either, so no developed shear flow is validated yet | **open, low odds** |
| start too weak | k = 0.05 (S Lz)² equals the published stationary k at R = 0 (0.047 to 0.053, *if the code page's figures are in units with Lz = 2, as I read them*); S k/ε 2.8, Re_λ 30 | **not weak for R = 0; open for R = -1.** The published study at R = -1 used a much stronger start and reports that lifetimes depend on it. A start too weak is a serious rival to a Reynolds number too low. ([ruling](../judge/v2_direction4_supplement.md)) |
| start unlucky | near a threshold lifetimes scatter; one seed can't tell | **open** |
| too coarse, step too large | k_max η above 1.5 while it lived is likely but wasn't printed apart; 47 to 60 steps per shear time then | unlikely |
| **Reynolds number too low** | see below | **the likeliest, not shown** |

**Published:** Lesur & Longaretti 2005 (periodic shearing box, cubic, side d; read in part) followed turbulence at and beyond R = -1, counting it as sustained if it lasts 200 shear times. *Corrected after reading their figures:* the lowest S d²/ν with sustained turbulence is **about 4600 at R = -1** (their printed fits, figure 7, taken to R = -1) and **about 1500 at R = 0** (figure 4, by eye). My first version quoted 3000 and 1250, which are constants of their stress fit, not thresholds. A later paper (Rincon et al. 2007) quotes about 1500 at R = -1 from the same work; that doesn't match the figure.
- Ours is 1000 by the span, 4000 by the gradient side, 3300 by the volume: **below their value at R = -1 by any of these.** Their box has another shape, so this supports the explanation and doesn't prove it.
- The first gate had said from memory that sustained turbulence near R = -1 is a matter of the Reynolds number. I fixed the size from the cost at R = 0 and didn't check R = -1 against a source. **That was my omission.**

## 3. What it may and may not mean
"It decays" means: **at S Lz²/ν = 1000, in a 3:2:1 box, from this one start, the turbulence at zero absolute vorticity had largely died by about 100 shear times.** It doesn't say that turbulence can't be sustained at R = -1: a published study in another box found it at higher Reynolds number. It doesn't contradict the growth to S t 14 seen in open space, which is a short time from a fast start. It says nothing on whether the pressure coefficients are constant, so neither reading is answered and no part is "shown to vary" or "not shown to vary". A model that has no stationary state at R = -1 gets no support from it. It says nothing about any benchmark row.

*By the coordinator's decision before the runs:* no production at R = -1; an R = 0 split would be data only.

## 4. What could replace it
See the [paper study](v2_hst_second_rate.md): its costs replace the rough ones first given here.

## 5. Not checked
The sealed record; whether a mean decay or a sudden loss; the lifetime's scatter; Brethouwer's comparison; the rest of the cited paper.

## 6. The R = 0 pilot (information only; no production is planned)
Printout: [hst_pilot_r0.txt](screens/hst_pilot_r0.txt); arithmetic in the same log, part 11. Sealed files not opened.

| Line of the plan | Measured | |
|---|---|---|
| 11 drift in ln k | p = 0.30 | pass |
| 10 k_max η at least 1.5 | 1.72 | met |
| 10 uniform mode at most 20% of k / of -uv | 8% / **22.7%** | **not met** |
| 8 length at most 4000 shear times | **about 41 000** by section 5's rule | **not met** |
| 9 cost at most 10 machine-days | about 4.2 at 3000, 5.5 at 4000 | met |
| remeshing loss at most 0.002 S k; budgets | 4e-6; 8e-16 | met |

- **So R = 0 production would have been barred too, by its own lines.** They are not changed.
- *Why line 8 fails:* the rapid parts 11-22 and 12 fluctuate by 0.25 and 0.16 S k. I had assumed 0.03 from memory, five to eight times too little. The rule counts one independent sample per 20 shear times at best. These two decorrelate within about one, and with that time the length would be about 1800. *Information only:* the floor of 20 was my own caution, and lowering it after seeing this would be a change made to pass. A later plan could set it from this pilot, openly.
- *Assumed and measured fluctuations otherwise:* b_11 0.05 and 0.063, b_22 0.03 and 0.043, b_12 0.02 and 0.033.
- The mode carries more of -uv than of k. That is its nature at R = 0, where one component drives the other. It is one more reason to doubt this box for such a reading.
