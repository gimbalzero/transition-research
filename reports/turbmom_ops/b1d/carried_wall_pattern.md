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

**Changed before any profile was seen (16:20 UTC).** The row guard stopped the first run: at Re_τ 150 one model came within 1.2% of the thin-annulus row (row 28); 181 lies next to the open-channel row at Re_b 2850. No profile had been printed.
So the channel is solved at **140** instead of 150, its f brought to 150 with the simulations' own trend, Re_τ^-1.6; and pipe and channel are compared at **200** instead of 181. Couette flow is driven at Re_c 2000. The limits stay. *Weakness:* the simulated ratio of C belongs to 181, not to 200.
