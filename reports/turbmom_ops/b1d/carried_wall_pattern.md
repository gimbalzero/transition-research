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

**Row guard, checked again after the audit of the friction split:** no searches here. Bulk Reynolds numbers are compared after each solve, as they are outcomes. For version 1's Couette flow the guard was first shown another plate speed than its own; the right one was compared afterwards and was clear. Corrected; no number changed. (The line naming the nearest row could print either of two equal entries from run to run; that is fixed too.)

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

## 5. Outcome of the second reading

[Script](screens/shear_rise.py), [output](screens/shear_rise_output.txt). Line at 8ffaa55. The two references agree within 0.001 in every g.

| Flow, Re_τ | p⁺ | g | sources |
|---|---|---|---|
| channel 182 to 186 | 0.0054 | +0.050 to +0.064, mean **+0.057** | 3 |
| pipe 180 to 182 | 0.0110 | +0.099 to +0.116, mean **+0.110** | 3 |
| pipe 361 | 0.0055 | **+0.034** | 1 |
| channel 543 to 550 | 0.0018 | -0.002 to +0.005 | 3 |
| pipe 495 to 550 | 0.0036 to 0.0040 | +0.016 to +0.021 | 3 |
| Couette 170, 258 | 0 | -0.021, -0.017 | 1 |
| flat plate 252, 359 | 0 | -0.004, -0.018 | 1 |

**P. The idea is dead by its line, narrowly.**
- **P1:** at equal p⁺ the pipe's shear has risen by 0.034 and the channel's by 0.057. The difference, 0.023, exceeds the error of 0.017. The pipe at 361 is one simulation.
- **P3:** broken as written: Couette flow at 170 lies at -0.021. **But in the other direction:** nothing rises there, as Clara said. Flows without a pressure gradient lie up to 0.02 below the channel at 5186, so the zero of g is uncertain by about that much. P3 was a badly chosen line; it isn't what kills the idea. P1 doesn't depend on the zero.
- P2: at half the pipe's Re_τ the channel gives 0.019 to 0.025, the pipes 0.016 to 0.021. They agree within the error, but g is as small as the error there, so this supports nothing.

**What stands of her observation**
- With one reference the pipe's shear rises **1.9 times** as much as the channel's at Re_τ 182, far outside the scatter. That is firmer than before: six simulations.
- **p⁺ goes in the right direction but too far,** as for the length. The pipe at 361 matches a channel at about 220 to 250, so the factor on Re_τ is 1.4 to 1.6 and not 2.
- *My own check by powers is no good:* the power m of the channel alone is 2.8 with the zero as defined and 1.2 with the zero moved to -0.018. No ratio can be demanded from it.

**M. Carried models:** S⁺ rises in all, in channel and pipe.

| Re_τ 200 | channel | pipe | ratio | by the line |
|---|---|---|---|---|
| *simulations, brought to 200* | +0.045 | | 1.9 at 182 | |
| **k-ω** | +0.035 | +0.068 | 1.96 | **shows it** |
| **version 1** | +0.031 | +0.070 | 2.23 | **shows it** |
| SSG/LRR-ω | +0.026 | +0.063 | 2.37 | no, channel too small |
| SST | +0.077 | +0.103 | 1.34 | no |
| S-A | +0.129 | +0.170 | 1.31 | no, far too much |
| k-ε | +0.141 | +0.182 | 1.29 | no, far too much |

- **Again carrying isn't what decides:** version 1 shows it too, by its radius factor. k-ω and SSG/LRR-ω get a ratio near 2 with nothing put in for the pipe.
- This averages over height. Section 2 says that none of them has the right distribution over height.
- The channel's value is brought to 200 with the uncertain power m; with m = 1.2 it would be +0.050, and version 1 (+0.031) would fall just outside the range. The other verdicts stay.

**What would settle p⁺ better:** the channels at 109 and 150 (Iwamoto), whose files aren't in the repository. A law in p⁺ alone needs the pipe at 181 to lie above the channel at 109, and the pipe at 300 to equal the channel at 150.

**Count:** one idea on four flows, 18 profiles and two references; the models are 18 solves of section 2 repeated (channel 200, pipe 200, channel 5186).

### Added after the fact, on Clara's three points (no new data; same script)

1. *Three Reynolds numbers per flow against one reference:* met (channel 183, 547, 1000; pipe 181, 361, 495 to 550, 999).
2. **The rival beside it:** the rise follows the stress slope, 1/Re_τ, with a free pipe-to-channel ratio r. In brackets: both flows off by e in the worst way.

   | Zero of g | r at 182 | r at 361 | p⁺ alone asks for |
   |---|---|---|---|
   | as defined | 1.9 (1.2 to 3.0) | 3.8 (1.5 to 8.0) | 6.8 |
   | moved to -0.018 | 1.7 (1.2 to 2.4) | 1.5 (0.8 to 2.6) | 2.3 |

   - **These simulations can't tell a ratio of 2 from 1.5.** So they can't confirm p⁺, whatever they show.
   - **The refutation is fragile too.** With the zero moved, the value p⁺ asks for (2.3) lies inside both worst-case ranges. P1 allowed only one error of size e.
   - **So: dead by the line as committed; in substance undecided, leaning against p⁺ alone.** Both sets of numbers ask for less than p⁺ gives.
3. **Couette flow is no independent evidence for S⁺:** at constant stress "S⁺ unchanged" says the same as "length unchanged". P3 repeats the earlier reading.

## 6. Low Reynolds numbers: line, written before the files were opened

Clara's request. Two more channels, Iwamoto's at Re_τ about 110 and 150 (thtlab.jp, kept local; only g and ratios are printed). g and the reference (5186) as in section 4.

**Error:** 0.024 on a difference between two flows, the scatter 0.017 of section 5 for each, in quadrature. *Iwamoto's channels are one laboratory's, so their own scatter isn't known.*

- **Q1, decides:** p⁺ is 0.0110 in the pipe at 181 (three sources, mean) and about 0.0091 in the channel at 110. A rise set by p⁺ alone, growing with it, puts the pipe above. **Dead if the pipe lies more than 0.024 below the channel.**
- **Q2:** the pipe at 300 (p⁺ of the channel at 150) by interpolation between 181 and 361: ln(g - z) linear in ln Re_τ, for z = 0 and z = -0.018. **Dead if it differs from the channel at 150 by more than 0.024 for both z.**
- Either one kills. If neither does, the verdict is *undecided*, not alive.
- **Description only, no verdict:** the single factor F for which the pipes at 181, 361 and 495 to 550 at Re_τ/F fall on the channel's curve through 110, 150, 183 and 547 (piecewise linear in ln(g - z)), and what misses remain. F is fitted; nothing may be built on it.

*Known before:* the fall of the length in these two channels (0.34 and 0.20), from which g could be worked out; I haven't. My guess: Q1 kills it, 75%.

### Outcome: p⁺ alone is closed

[Script](screens/shear_rise_low.py), [output](screens/shear_rise_low_output.txt). Line at 58a1cb5. The files' checksums are the ones already committed in `p2_lines.py`; their total stress is straight within 0.0001.

| | pipe | channel | pipe less channel | dead beyond | |
|---|---|---|---|---|---|
| **Q1** p⁺ 0.0110 against 0.0091 | 181: +0.110 | 109: **+0.140** | **-0.030** | -0.024 | **dead** |
| **Q2** p⁺ 0.0066 both | 301, interpolated: +0.046 / +0.048 | 150: +0.073 | **-0.027 / -0.026** | ±0.024 | **dead** |

- The pipe has the larger pressure gradient in Q1 and the smaller rise.
- **Q1 doesn't lean on the single pipe at 361;** it has three pipes on its side and one laboratory's channel on the other. Q2 leans on both single sources.
- With P1 (-0.023) that is three comparisons at equal or larger p⁺, all with the pipe too low by about the same amount. They share sources, so they aren't three independent proofs.
- *Margins are small.* If both flows were off by the full 0.017 in the worst way (0.034), neither line would have fired.
- **Closed is: a rise set by p⁺ alone.** Not closed: p⁺ together with something else.

**Description only, fitted, one factor on three pipes; nothing may be built on it.** At Re_τ/F the pipes fall on the channel's curve with **F = 1.46 to 1.49,** left over at most 0.009 (0.002 with the zero moved). Taken one by one the pipes give 1.47, 1.43 to 1.62 and 1.52 to 1.86, the last two depending on the zero.
For the length the older page has 1.25 to 1.33 near 181, from the same channels.

**Count:** the same idea on two flows more (channel 110 and 150, with the pipes read before), and one description on two flows.
