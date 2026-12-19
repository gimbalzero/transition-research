# Inventor near-detachment screen: separated-layer growth rate

**No mean-flow or geometric quantity measured near detachment survives.** Two candidates are killed outright. The other two cannot be decided: the data has too few stations in the first 10% of the bubble. My frozen expectation, "no survivor" (P 0.6), held.

All numbers are screen-grade, at commit ebbcac5. I made no repository edits, used no vault, and skipped Xiao as you asked.

## What I ran
- **Frozen first:** the candidates, station rule and kill bar went into `PREDICTIONS.txt` addendum 11 at 04:14 UTC, before any script was written. The result is in addendum 12.
- **Script and log:** `/tmp/claude-0/s/755704392552/scratchpad/inventor_sep_rate/screen11.py` and `screen11.log`.
- **Command:** `OMP_NUM_THREADS=1 /home/user/transition-research/.venv/bin/python -I screen11.py /home/user/transition-research`
- **Station rule:** every committed station with 0 ≤ ξ/L_b ≤ 0.1, using the same station measures as before. A quantity needing two stations was not computed for a flow that has fewer, and no substitute station was used.
- **Growth ratio:** the ratio_l already logged for the window 0.1–0.75.
- **Kill bar:** a candidate survives only if Spearman has the predicted sign, |ρ_s| ≥ 0.7, and n ≥ 5. With n < 5 the verdict is undecidable.

## n used
Stations falling in [0, 0.1] L_b:
- **One each:** D&S α0 and α6 (the lip station only) and Krank 10595 and 5600 (the x/H 0.5 station only).
- **More than one:** curved step 3, Uzun hump 5, Gaussian bump 27, conv-div 9.

So the two-station quantities (Q1, Q2) have **n = 4** and the others (Q4, Q5) have **n = 8**. I report Coleman A–C separately; they are not in the verdict.

## Results (primary flows)

| Quantity | Source | n | Spearman with ratio_l | Verdict |
|---|---|---|---|---|
| Q1: opening angle, d(y_m − y_wall)/dξ | mean flow and wall | 4 | +0.00 | undecidable |
| Q2: early δ_ω growth from the mean profile, over the closure's own rate | mean flow | 4 | +0.60 (with Coleman: −0.57, n 7) | undecidable |
| Q4: pressure gradient just after detachment, L_b·dP/dx/ΔU² | wall C_p | 8 | +0.62, predicted sign was − | **killed** |
| Q5: wall curvature at detachment, κ_w·L_b (sharp corner = +∞) | geometry | 8 | +0.23, predicted sign was − | **killed** |

What the per-flow values show:
- **Q4 is not monotone.** The curved step (+0.16, ratio 2.29) and the Gaussian bump (+0.13, ratio 0.79) have nearly the same pressure gradient but very different growth. The D&S lips are mildly favourable (−0.15 to −0.18) at a ratio of 1.0.
- **Q5 has no usable order.** The two hills (6.6–7.5) and the Uzun hump (5.8) have the highest finite curvatures. The sharp lips (+∞) grow at 1.0 and the mildly curved walls (0.2–0.9) at 0.8–2.3.
- **Q2 is near-tautological.** It measures early growth to predict later growth. Even so it does not hold up: Coleman's early δ_ω growth is 4–12× the closure's own rate, yet its window ratio is 0.3–0.56. Early δ_ω growth from the mean profile does not carry through into the later window.
- **One implementation gap, disclosed:** Coleman's flat wall gave Q5 = nan, because I passed a two-point wall line. The true value is 0. This affects the supplementary numbers only.

## Foundation reading
The full chain of screens, all screen-grade:
1. No local mean-flow or pressure quantity tested sets the rate. Ten forms were tested, and C5 is excluded even within a single flow.
2. The layer's stress per ΔU² at 0.1–0.3 L_b predicts the rate (+0.72, n 33).
3. That level is not inherited from the upstream boundary layer (+0.34, n 12).
4. No mean-flow or geometric quantity in the first 0.1 L_b predicts it either: two killed, two undecidable at n 4.

So the controlling fact sits in the turbulence of the young separated layer, not in anything the mean state or the declared geometry exposes at detachment, at least in the forms examined. That counts against an algebraic, mean-flow-only length for separated layers. A rule that gets these flows right would most likely need to carry a turbulence quantity through the first part of the bubble. That is a change of foundation, and it must avoid the judged lag and relaxation negatives (Results 14, 15, 41, 48, 50).

The data limits this conclusion. Only 4 flows have two or more stations inside 0.1 L_b. The Xiao family, which has the cleanest dose-response, cannot be tested here without re-extracting its columns from the source.

**Decision for you:**
- **Settle the data first:** fund dense near-detachment columns, Xiao re-extracted from the source plus D&S-like sharp-lip LES. Q1 and Q2 could then be decided at n ≥ 10.
- **Or put the transported-quantity question to the owner now**, on the evidence above.
