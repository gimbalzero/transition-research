# R110 reservation (line cleanslate, draft for GATE, 2026-12-13): a code-to-code floor for torque jumps on one hill

Screen-grade. Nothing has run. Scripts: `r110/q1_truncation.py` and `r110/q2_code_to_code.py`, committed with this
file. Each runs once, after the GATE, in the order Q1 then Q2. R110 replaces stage 1 after R108 closed as a null
(R108_reservation.md, "Result 108: NULL").

## 1. Question

Two DNS codes computed the same standard hill at Re_H 5600: Xiao alph10-9-3036 and Krank, Kronbichler & Wall.
Between x/H 1 and 4, how far apart are the stress jumps that enter the cell-integrated torque? And is the tool's own
truncation on that column layout smaller than that gap? The answer is a floor
F = max(E_cc, T_s) per region (shear, recirc), classified with R108's lines from §2, which are unchanged:
- **gradeable:** F ≤ 0.15;
- **gross errors only:** 0.15 < F < 0.30;
- **not gradeable:** F ≥ 0.30.

R108's identity floor E_noise is dropped: R1 showed that the identity does not close at this column spacing. Nothing in
R110 is compared with E_noise.

## 2. Runs

**Q1, the tool's own truncation T_s** (`q1_truncation.py`). The stress route of torque_score (fact 37, frozen) is run
against the exact cell integral of T on the R108 E1 manufactured field, a = 3 and a = 8. Only the alph10-9-3036 column
layout is used, with 0.2 H cells and R108's region rule. The code is R108's `route_errors`, reused unchanged.

T_s = max over a of rms(I_T,stress − I_T,exact)/rms(I_T,exact), per region. A region with fewer than 5 cells is not
evaluated; F is then E_cc alone, and the log says so. The x/H 0.9-4.1 subset is printed and reported only.

**This is semi-blind.** R108 R1's C3 diagnostic already printed the medians of this quantity over all 29 layouts:

| a | Region | Median |
|---|---|---|
| 3 | shear | 0.005 |
| 3 | recirc | 0.009 |
| 8 | shear (2 cases) | 0.058 |
| 8 | recirc | 0.010 |

The value for this one layout has not been seen. The expectation is T_s ≤ 0.06. Q1 can therefore confirm a number
already in view, but it cannot produce a surprise that supports the floor.

**Q2, code-to-code E_cc** (`q2_code_to_code.py`). This is R108 R3, unchanged in method (R108 §4 and §9), with three
edits:
- no E_noise;
- E_cc is also reported per station;
- F is formed from E_cc and Q1's T_s.

The method:
- Cells are 0.2 H, on the Krank geometry, at x/H 1-4.
- Xiao is interpolated to the same absolute y, and linearly in x between columns.
- The jumps are J_R = [R12,y] and J_N = [N]. They involve no x-derivative.
- E_cc = max(E_cc,R, E_cc,N) per region.
- Stop rule (unchanged): if the median uv has opposite signs in the two datasets, Q2 stops and writes
  {"stopped": true}. R110 is then "consistency only".
- A region with fewer than 3 cells is not evaluated.
- Flag: E_cc at x/H 4 more than twice the mean of x/H 1-3. Xiao reattaches at 4.39 and Krank at 5.03, so a flagged
  station points to the physical difference rather than code noise.
- Discriminator's prior (R108): E_cc 0.1-0.3. Not a prediction of R110.

**Predictions.** Each is stated so that it can fail.
- P1: T_s ≤ 0.06 in both regions (semi-blind, as above).
- P2: E_cc > T_s in both regions, so that the floor is set by the codes and not by the tool.
- P3 (null if false): F < 0.30 in at least one region.

## 3. What one geometry at x/H 1-4 may support

- A code-to-code bound on stress-jump differences for the standard hill at Re_H 5600, x/H 1-4, per region, on 0.2 H
  cells defined on the Krank geometry.
- The statement "on these cells, a closure whose jump error exceeds 2F differs from the DNS by more than the two DNS
  differ from each other". This holds only if F < 0.30.
- That the tool's truncation is (or is not) small beside that gap on this layout.

## 4. What it may not support

- Any other hill (other slopes, lengths or Re). CREST, the Coleman bubbles and the 29-case set are excluded.
- x/H < 1 or > 4, and cells other than those Q2 builds.
- The full torque. The jumps omit the x-derivative terms ∂xy N and ∂xx R12, so E_cc is a proxy, not the torque's
  code-to-code error.
- That E_cc is code or sampling noise. It includes the physical difference in reattachment between the two DNS (4.39
  against 5.03), and R110 cannot separate the two. The x/H 4 flag is a hint, not a separation.
- Anything about a closure. No closure is scored in R110.
- A converged physical quantity. The DNS statistics are used as committed; the 2% rule does not apply (R108 §9).
- Any comparison with E_noise, any statement about the vorticity route, and any novelty rating.

## 5. Nulls

- **Q2 stops on the sign rule:** "consistency only", nothing is classified.
- **F ≥ 0.30 in both regions:** "the two DNS of the standard hill differ in torque jumps by more than the tool's screen
  line at x/H 1-4; stage 1 cannot give a gradeable floor from code-to-code comparison on committed data." Reported as
  a null.
- **T_s ≥ E_cc in a region:** the tool's truncation sets the floor there. This is reported and is not a code-to-code
  bound.

## 6. Constants and choices

All are inherited from R108 and none is physical:
- the 0.15 and 0.30 lines and the factor 2;
- 0.2 H cells, wall + 0.05 H, the U-maximum top;
- the 5- and 3-cell minima;
- a = 3, 8 and the manufactured field.

New in R110 and none physical:
- the x/H 4 flag factor 2;
- the x/H 0.9-4.1 subset (reported only).
