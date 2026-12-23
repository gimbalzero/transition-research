# Does carrying turbulence across the layer give the low-Reynolds-number wall pattern by itself?

*Nadia, for Clara, 2026-12-23. Diagnosis of published models; no form, no fit.* Question: row E4 of [direction_two_walls.md](direction_two_walls.md).

## 1. The line, written before the models' profiles were read

`f(y⁺) = -ln(l/l_ref)`, `l = √(-uv)/(dU/dy)` in wall units, `l_ref` the **same model's** channel at Re_τ 5186 (for the simulations: Lee & Moser's). Simulation values: [buffer_layer_uniform_fall.md](../ideas/buffer_layer_uniform_fall.md).

| | Quantity | Simulations | A model shows it if |
|---|---|---|---|
| **A size** | mean f over y⁺ 5, 10, 20, 30, 40, channel at Re_τ 109 / 150 | 0.34 / 0.20 | 0.26 to 0.42 / 0.15 to 0.25 (the tolerances of line 16b) |
| **B evenness** | (largest - smallest f)/mean over those heights, channel at 109 and 150 | 0.10 to 0.19; up to 0.20 with another reference | at most 0.40 at both: twice the worst value seen. A power of the local stress gives about 2 |
| **C pipe over channel** | ratio of mean f at Re_τ 181 | 1.35 to 1.7 | 1.15 to 1.9: that range widened by the 4.7% by which codes differ, on a fall of about 0.2 |
| **D Couette** | mean f over y⁺ 5 to 15, near Re_τ 125 | -0.02 | between -0.05 and +0.05 |

- **"Shows the pattern":** all four. A model that meets B, C and D and misses A "has the shape, not the size".
- **The control is version 1.** It carries nothing. If it meets as many as the carried models, carrying isn't what makes the pattern, whatever they score.
- **What decides Clara's question.** *Transport is the missing part:* at least one carried model shows the pattern and version 1 doesn't. *It isn't:* no carried model shows it. *Undecided:* anything else, "shape, not size" included.

**Not blind.** I had read f_omega_result.md: at y⁺ 5 to 15 the channel's fall is 0.20/0.14 (SSG/LRR-ω), 0.41/0.30 (S-A), 0.21/0.15 (k-ω), 0.28/0.21 (SST), 0.45/0.33 (k-ε), 0.22/0.15 (version 1), and all six hold the Couette line at 250 and the pipe-channel lines. So A and D are half known, and C can be guessed. **B, and everything above y⁺ 15, is new to me.**
*My guess:* none shows all four; SST comes nearest; version 1 fails on B.

**Changed before any profile was seen (commit 14c4b33, after the line at b9cbb05 and before the outcome at 81db1c1).** The row guard stopped the first run: at Re_τ 150 one model came within 1.2% of the thin-annulus row (row 28); 181 lies next to the open-channel row at Re_b 2850. No profile had been printed.
So the channel is solved at **140** instead of 150, its f brought to 150 with the simulations' own trend, Re_τ^-1.6; and pipe and channel are compared at **200** instead of 181. Couette flow is driven at Re_c 2000. The limits stay. *Weakness:* the simulated ratio of C belongs to 181, not to 200.

## 2. Outcome: no model shows the pattern

[Script](screens/carried_wall_pattern.py), [output](screens/carried_wall_pattern_output.txt). Published constants, 200 and 400 cells (the means move by at most 0.007 in channel and pipe, 0.010 in Couette flow), 72 solves through the row guard, none within 2% of a row.

| | A size, 109 / 150 | B evenness, 109 / 140 | C pipe over channel | D Couette | Met |
|---|---|---|---|---|---|
| *simulations* | 0.34 / 0.20 | 0.10 to 0.19 | 1.35 to 1.7 | -0.02 | |
| SSG/LRR-ω | 0.19 / 0.13 no | 0.95 / 0.97 no | 1.40 yes | 0.00 yes | 2 |
| S-A | 0.36 / 0.25 no (0.252, limit 0.25) | 1.47 / 1.50 no | 1.21 yes | +0.03 yes | 2 |
| k-ω | 0.20 / 0.14 no | 0.84 / 0.88 no | 1.34 yes | 0.00 yes | 2 |
| **SST** | 0.27 / 0.19 **yes** | 0.81 / 0.87 no | 1.20 yes | 0.00 yes | **3** |
| **k-ε** | 0.45 / 0.32 no, too much | **0.38 / 0.41** no, by 0.01 | 1.29 yes | -0.01 yes | 2 |
| *version 1, carries nothing* | 0.20 / 0.14 no | 1.66 / 1.61 no | 1.40 yes | 0.00 yes | 2 |

**By the line: transport of this kind isn't the reason.** No carried model shows all four.

**What the control adds**
- **C and D don't need transport.** Version 1 meets both. D follows from the stress alone: where it doesn't fall, neither does the length. In version 1 the pipe's extra fall comes from its fitted radius factor.
- **B is where all fail,** and it is what makes the pattern special. In the simulations the length falls by the same share at y⁺ 5 as at 40. In five of six models it falls about 2 to 11 times as much at 40 as at 5.
- **Carrying helps with B, but not by itself.** Four of the five carried models are more even than version 1 (0.4 to 1.0 against 1.6); S-A isn't.

**The one worth a second look is k-ε.** It misses B by 0.01 and is the only model whose fall reaches the wall at full size (0.40 at y⁺ 5; simulations 0.33). It overdoes the mean, by a third at 109 and by 60% at 150. *My reading, not tested:* its near-wall damping depends on its own carried `k` and `ε`, not on the wall distance or the local stress.
The ω models have no such damping and S-A's uses the wall distance. If that is the reason, the useful question isn't "is turbulence carried?" but "what does the viscous damping listen to?"

## 3. What may not be concluded

- That transport plays no part: five published forms were read, no other.
- That a model with the right mean fall has the right friction. In the committed F-omega output SST's friction in the channel at 109 is 12.6% high although it meets A; S-A's is right within 0.3% although its fall is the most uneven of the carried models.
- Anything about annuli: none was solved.
- *Weak points:* C is read at 200 against simulations at 181. Couette flow lies at Re_τ 109 to 125, by model. The limits of A are older ones and were chosen. No second code was run, and no judge has seen this.
- *A slip, corrected:* the first complete run had a wrong rescaling in Couette flow, for all models but version 1. The total stress missed by 13%, which showed it. Only the Couette rows changed; D went from no to yes for SSG/LRR-ω and k-ε. No other verdict moved.

**Count, model x flow:** 36 (six models; channel at 109, 140, 200, 5186; pipe 200; Couette). The stopped first run solved some of the same at channel 150 and channel and pipe 172, at most 18 more.
**Seen by me on the way:** version 1's errors against Wang's channel and annulus (Clara's message and page), the family counts in the roster and map. I had seen no row scores before and opened none.
