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

---
# Second reading: the rise of the shear, and Clara's pressure-gradient idea

## 4. The line, written before any profile was read for it (Clara's question: [direction_two_walls.md](direction_two_walls.md), "The target for E4, restated")

`g = mean of ln(S⁺/S⁺_ref)` at y⁺ 10, 15, 20, 30, 40, with one reference for every flow: Lee & Moser's channel at 5186. Repeated with Hoyas & Jiménez's at 2003.
**Error e:** the largest difference in g between two sources of the same flow at Re_τ of about 180 (three channels; three pipes); not below 0.01.

**P. The idea: g depends on p⁺ alone** (1/Re_τ in a channel, 2/Re_τ in a pipe, 0 in Couette flow and the flat plate). *The equations then ask for this:* pipe and channel at **equal p⁺** have equal g. No form and no constant enters.

| | Pair | Dead if |
|---|---|---|
| **P1, decides** | pipe 361 (p⁺ 0.0055) against the mean of the channels at 182 to 186 (0.0054) | they differ by more than e |
| P2 | pipes at 495 to 550 against the channel at half their Re_τ, between 186 and 547 (ln g linear in ln Re_τ) | *printed,* small numbers |
| P3 | Couette 171 and 260; flat plate at 252 and 359 | any abs(g) above e at the two lowest: "nothing without a pressure gradient" is wrong |

- *Alive* needs P1 and P3 to hold **and** pipe and channel at equal Re_τ (181) to differ by more than e; otherwise Re_τ alone does as well and the reading says nothing.
- **A ratio near 2 at equal Re_τ is not evidence by itself.** If g goes as p⁺ to the power m, the ratio is 2^m, and m can be read from the channel alone. It is printed.
- *Known before:* the length at 361 was found not to follow p⁺ alone ([page](../ideas/buffer_layer_uniform_fall.md)). At equal p⁺ the exact stress part differs between the two flows, so that finding doesn't settle g. **I still expect P1 to kill it** (70%).
- Couette flow may refute the idea; nothing is chosen from it.

**M. The carried models:** does their S⁺ rise at Re_τ 200 against their own channel at 5186, and more in the pipe? A model shows it if the channel's rise is within a factor 1.5 of the simulations' (the channel's g at about 183, brought to 200 with the channel's own power m) and pipe over channel lies between 1.5 and 2.8.
*Half known:* the lengths of section 2 fix S⁺ through the exact balance, so I could work these out; I haven't.
