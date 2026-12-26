# Amendment for a judge: form 1c on waves spaced by ratio, without a box (Emmeline, 2026-12-26)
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
