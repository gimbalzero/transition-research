# Amendment for a judge: form 1c on waves spaced by ratio, without a box (Emmeline, 2026-12-26)
> **Judge: FROZEN WITH CONDITIONS** (Aldous, `judge/push_bench_ratio_gate.md`). The nine conditions at the end stand word for word and replace what they name. Fitzwilliam writes the program (condition 2) and makes E1 to E3 on their machine; this page and its lines stay with me.
Adds runs to [plan.md](plan.md); changes none of its runs, words, printing or clock. **No form 1c solve has been made on this net.** A1 is under way on the even net; its word isn't known to me as I write.
**Why.** The box is a choice; an endless channel has none. The partner sum, the fading and the renewal are Fitzwilliam's (`claude/push-fast-sum`, 994e9d2f, `push/fast-sum/for_the_bench.md`), tested by them on made-up averages only and unjudged. The equation is the same: sums over waves become integrals, R a density in (kx, kz).

| Run | Waves (kx, kz), points | Up to | Modes, ages, border | Start |
|---|---|---|---|---|
| E1 | 16 on scale 0.5; 14 on scale 1; 32 | 50 | 28; as A1; 1e-6 | strong, energy 6 |
| E2 | 20 on 0.5; 18 on 1; 40 | 50 | same | E1's end state |
| E3 | 18 on 0.5; 16 on 1; 36 | 75 | same | E1's end state |

**Which net for what.** A1 to A4, B1, B2, N, W, R stay on the even net as frozen. E1 to E3 come after A4; E1 goes before B2 if the clock allows only one.
**Renewal:** `renew_together`, pseudo step at most 0.5, mixing of eight states, at most 100 evaluations. Convergence as on [arrival.md](arrival.md).

**Lines that change, for this net only**
1. **Energy (C2).** 1e-12 can't hold: averages between the waves are interpolated. Source of the new line: Fitzwilliam's tests, 0.3% of the energy moved with 14 waves, 0.1% with 27. *Before E1:* on made-up averages the leftover over the energy moved is at most 0.5%, and smaller on E2's net. *In a run:* the leftover over the work of the driving is at most 0.25%, half the line of the budget; above it the run "didn't count". It is printed.
2. **C1, C3, C4 and C8 are repeated** on this net's program: sums and fading against the even net's program through made-up averages that are smooth functions of (kx, kz), on an even net of spacing 0.25 (kx) and 0.5 (kz): exchange and h at six waves, all heights, within 1%; C3 and C8 as before; C4 to 0.5% of the gain.
3. **Box (row B2)** has no meaning here. In its place E2 and E3: bulk velocity, energy, largest <uv> within 2% of E1.
4. **The two nets on one flow:** the first user of [first_user.md](first_user.md) has a box, so it can't be the check. Instead B2 against E1, reported as a difference with no line: a box of finite length needn't agree.
5. **Wave (0, 0):** its cell is filled from the nearest nodes; E1's end state with that cell empty must stay within 2%, else the word is "depends on the plane-average cell".

**What each outcome means**
| Outcome | Reading |
|---|---|
| E1 to E3 converged, no negative average, within 2% | "form 1c has a steady state with swirls at Re_tau 150 without a box, settled in waves, found by one program" once A3 and A4's tests of ages and border are repeated here; before that, screen-grade |
| E1 dies while A1 lives, or the other way | the box or the net decides; nothing about the equation |
| Leftover above its line, or no convergence | didn't count; no answer |

**Cost,** from their timings: about 1 to 2 minutes an evaluation with renewal, so E1 about 1 to 3 hours. Not timed at this size.
**Open to the judge:** is 0.25% of the work a fair line, given that the swirls' own budget is only part of the work; is filling the (0, 0) cell sound; is a 1% check on made-up averages enough for a sum nobody but its author has tested.

---
# Second point for the judge: one frozen line can't be met at 28 modes (written with A1 at round 39, no word known)
**Fault.** Plan.md, condition 3, asks nu U' - <uv> + y below 0.005 at all heights and then ten times smaller, 0.0005. The mean flow is held in as many wall-normal modes as the swirls, too few to follow <uv>, a product, point by point.
**Shown on made-up averages** with the mean flow put exactly at its steady state (`momentum_floor.log`, script beside it): the miss is still 7e-4 to 1.4e-3 with 28 modes, 0.9e-4 to 1.8e-4 with 36, below 1e-6 with 48. So 0.005 can be met by A1 to A4, W and N, and 0.0005 can't, however well they settle: they would be called "didn't settle" for a reason of resolution.
The same shows in the first user (12 modes): 1.9e-2 with every rate of change at rounding level.
**Proposed wording, for the tenfold step only:** "the mean flow's own residual, the largest over y of the integral from the wall of the rate of change of U in the program's modes, below 0.0005; the point-by-point miss stays below 0.005 and is printed." The first step stays as it is. Nothing else changes, and the resolution itself is tested by B1.
**Until this is ruled on** A1 runs on under the frozen words. If it ends as "didn't settle" with only this line missed, that is reported as it stands, and its saved state can be read again under a new wording.
The same applies to [arrival.md](arrival.md), which uses a tenth of the lines.

> *(Judge: that 28 modes can't meet the line is overstated as a general fact; the floor belongs to the state. The changed line stands in plan.md.)*

---
## Conditions (replacement wording)
**1. Line 1, "In a run", and "Convergence":** "On this net the budget line, in both steps, is read for work - loss + total of the exchange. The leftover (total of the exchange, all ages) is read by itself: at most 0.25% of the work and at most 1% of the production in the last evaluation; above either the run 'didn't count'. Converged: as on arrival.md with this budget and the momentum line changed on 26 December, within 100 evaluations. The line on the linear solver isn't used; the residuals, taken afresh from the state, replace it. Certificates and the negative line stay as in plan.md. Before E1: on made-up averages the leftover is at most 0.5% of the energy moved on both nets."
**2. Before E1, added:** "The drift in `evaluate`, a carry between ratio nets for densities, the word program and the log of these checks are committed before E1. The carry is tested on made-up averages: energy and largest <uv> within 0.5% after E1's net to E2's. E2 and E3 run in double precision, or one evaluation in both precisions agrees to 0.1%. A stop and resume is bit-identical."
**3. Line 2, "on an even net of spacing ... within 1%":** "against even nets of spacing 0.25 x 0.5 and 0.125 x 0.25, all with cell (0, 0) empty, up to a common largest wave and with as few modes as needed: traces of exchange and h at six waves named beforehand, over the largest of all waves, within 1% of the finer even net, if the two even nets agree to 3%. With the drift taken out."
**4. Row E2 and item 3:** "E2: 22 waves on scale 0.25 in kx, 18 on scale 1 in kz, 44 points." "In place of the box row E2 and E3 test the waves: bulk velocity, energy, largest <uv> within 2% of E1. The share of energy and of <uv> at kx = 0 is printed."
**5. "Which net for what":** "A1 to A4, B1, B2, N, W, R stay as frozen, in their frozen order. E1 to E3 run in a session of their own, or after the last run of plan.md; they delay or replace none. The clock and the printing rules of plan.md hold."
**6. Item 4:** "B2 against E1 is reported in per cent, with no line and no cause named: box, largest wave and spacing differ together."
**7. Item 5:** "its cell is filled from the nearest nodes in sums and fading; it is left out of <uv> and the energy. E1's end state, carried on to 'converged' with that cell empty, must stay within 2%, else the word is 'depends on the plane-average cell'."
**8. Outcome table:** "*E1 to E3 converged, no negative average, within 2%, cell test held:* screen-grade; with A3's and A4's tests repeated on this net: 'form 1c has a steady state with swirls at Re_tau 150 on waves without a box, settled in waves, ages and border, at 28 wall-normal modes, found from one start by one program'. *Converged, one over 2%:* 'a coarse answer', screen-grade, with the size. *Negative beyond plan.md's lines:* said of form 1c only if found again on E2 and E3, with border 1e-7, A4's added energy and A3's ages. *One of E1 and A1 dies:* net, box or search decides; nothing about the equation. *Both die:* 'dies from the strong start on both nets in this search'. *Else:* no answer."
**9. arrival.md:** "q the ratio of the last two, as it is; a quantity whose last change is below 0.002% passes whatever q is." "A1's word stays in the table. Every sentence of plan.md that needs 'A1 settled' needs 'arrived' as well; 'not arrived' and 'no answer' make A1 screen-grade. Comparisons between runs use the carried-on states of both. After 'died' it isn't run. A second attempt that ends 'converged' is screen-grade."

## May and may not be said
*May:* the sentences in condition 8; for A1, "settled and arrived" or both words side by side. *May not:* that the box doesn't matter, or how much it matters; that form 1c is right or wrong; that a state lasts (W runs on the even net only); friction, slope, version 1 or any row; "settled in wall-normal modes" from E runs; that arrival tests memory, cap or sums, which both ways share.
