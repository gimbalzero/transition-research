JUDGE REPORT  mode=AUDIT  item=test F-omega  commit=2a2b27d

VERDICT: **UPHELD WITH LIMITS**

All numbers reproduce exactly, and the misses of 15a are real. Independent plane-channel codes, Couette flow and boundary layers confirm the data behind the line; one group's newer code disagrees. The budget attribution is an identity, not a shown cause. My own test finds that transport is only part of the gap.

## FINDINGS

**1. decides. Reproduction is exact.**
- I ran `f_omega.py lines` in my own worktree. Its output is identical to `f_omega_output.txt`, second codes included.
- I also recomputed 15a and line 14 in a separate short script that calls both codes:

| Model | 15a at Re_τ 1000 / 5186, first code (200 cells) | Second code | 14a |
|---|---|---|---|
| SSG/LRR-ω | -11.79 / -11.20 | -11.81 / -11.22 | 4.39 |
| S-A | -0.59 / +2.66 | -0.60 / +2.63 | 4.82 |
| k-ω | -16.44 / -15.24 | -16.43 / -15.22 | 4.08 |
| SST | -15.58 / -13.87 | -15.57 / -13.86 | 3.31 |
| k-ε | -11.39 / -5.18 | -11.47 / -5.31 | 6.51 |
| version 1 | -5.23 / -4.76 | none | 4.61 |

- 14b is positive for all six.

**2. decides. The data behind 15a hold in all independent plane-channel codes. One code family disagrees.**

Mean of l/(κy τ^0.639) - 1 over y+ 60 to 100, κ 0.401, from committed profiles, dU/dy by spline:

| Source | Re_τ | 15a, % |
|---|---|---|
| Lee & Moser channel | 543, 1001, 1995, 5186 | 5.7, 6.6, 6.5, 5.8 |
| Hoyas & Jiménez | 547, 934, 2004 | 5.4, 6.7, 6.3 |
| Lozano-Durán & Jiménez | 4179 | 5.8 |
| Bernardini et al. (finite differences) | 550 to 4107 | 6.5, 7.1, 6.5, 5.6 |
| Couette: Lee & Moser; Hoyas & Oberlack; Pirozzoli 2014 | 500 to 2000 | 4.0 to 4.2; 5.3, 5.8; 5.6, 6.2 |
| Boundary layers: Schlatter & Örlü (Re_θ 2000, 3030, 4060); Sillero | up to 1989 | 3.4, 6.3, 7.4; 7.0 |
| Pipe, El Khoury | 550, 999 | 2.1, 4.3 |
| **Open channel, Pirozzoli 2023** | 541 to 6010 | **2.3, 2.6, 1.8, 1.5, 1.1** |
| **Pipe, Pirozzoli 2024** | 1132 to 12055 | **0.6, 0.8, 0.6, 0.4, 0.2** (-2.7 at 496) |

- *Spread.* Plane channels above Re_τ 900, stress from momentum: 5.7 to 7.9, mean 6.6, standard deviation 0.7 (nine sets, four sources). Without Lee & Moser the mean is 6.7.
- *The outlier.*
  - It is lower by 4 to 5 points in the open channel, and by about 3.7 points against El Khoury's pipe at similar Re_τ.
  - It persists at Re_τ 6000 and 12000, where y/h is below 0.02. A free surface or curvature is therefore an unlikely cause.
  - I can't prove that it is the code. The same group's older channel and Couette data agree with the others.
- *Experiments, weaker.*
  - Superpipe, integral fit over y+ 50 to 120, ten profiles at Re_τ up to 6617: about +8 on average, scatter ±4. This rests on Pitot corrections. The same fit gives +5.4 to +6.2 for Lee & Moser at Re_τ 1000 to 5186.
  - Boundary-layer PIV (Knoop): +6.3 to +9.7, with few points.
- `channel_spectra_shape` comes from the Hoyas and del Álamo runs and is not an independent check. The Yao pipe and Yao open-channel directories hold no profiles.

**3. limits. What the 4 to 8% depends on.**

| Choice | Effect on the simulated value |
|---|---|
| κ | about 2.5 points per 0.01. With 0.384: 11.4 / 10.5. With 0.41: 4.3 / 3.4. With 0.421: 1.6 / 0.7 |
| Power | 0.5 gives 5.4 / 5.5; no factor gives 1.1 / 4.7 |
| Range | 50-90: 6.3 / 5.2. 70-110: 6.1 / 5.4. 50-120: 5.5 / 4.7. 40-60: about 0. 100-150: 2 to 3 |
| dU/dy: spline, tabulated or momentum | below 0.1 point for the spectral codes, up to 0.8 for Bernardini |
| dU/dy from total stress minus published -uv | not usable (5186 falls to 2.4; Bernardini fails), because small stress errors are divided by a small gradient |

- κ and the power move model and simulation almost together, so they hardly change the gap between them. The words "above the log law" do depend on κ.
- The band therefore belongs to κ 0.401 only. The printed κ 0.384 and 0.41 lines must not be read against 4 to 8%.
- The line reads a local peak near y+ 70, not a plateau.
- The excess over the data's own log layer is sturdier. It is positive in every set that reaches far enough, the outlier included: about 7 to 13%.

**4. limits. The preprint arXiv:2612.35970 (Schlatter et al.) was opened and read. It agrees.**
- It reports a dip of y+ dU+/dy+ to 2.30 at y+ 72, the same within 0.04 in pipe, channel, Couette flow and boundary layer. The Couette value is 2.31.
- My values from the committed data are 2.30 to 2.31 for Lee & Moser from Re_τ 1000, 2.29 to 2.34 for Couette flow, 2.40 to 2.41 for Pirozzoli's open channel and 2.42 to 2.43 for his pipe above Re_τ 1000.
- *Same definition.* "4% above κy" is eddy viscosity with κ 0.406.
  - Length is √(-uv)/S and eddy viscosity is (-uv)/S. With -uv near 0.97 and an indicator of 2.30, 4% in viscosity becomes about 5.5% in length, and about 6.8% with κ 0.401.
  - That is the peak. The band mean is 5.8 to 6.6. The two agree.
- **Couette flow should show it, and does** (4.0 to 6.2%). No stress factor enters there, so the effect is not made by the 0.639.
- The authors exclude Pirozzoli 2021 for a dip 0.12 higher. I find the same offset in the group's open channel and 2024 pipe.
- They say in terms that the budget identity "does not fix the direction of cause". It is a preprint, and it shares Lee & Moser and Pirozzoli's Couette data with this repository.

**5. limits. Is the band sound?**
- *For closing a frame that misses by many points at both Reynolds numbers: yes.* SSG/LRR-ω, k-ω and SST lie 12 points or more below even the outlier. k-ε and version 1 lie 5 or more below it.
- *For passing a frame, or closing one near the edge: no.*
  - Under the project's own rule 8 the band should cover the difference between sources. It was drawn around two values from one source.
  - With the outlier in, the low edge would be near +1.
- *S-A.* Its +2.6 at 5186 lies above the outlier and 3 points below the other channels: not distinguishable there. Its -0.6 at 1000 is below every plane or open channel, by 3 points against the lowest.
- "All six miss" is true of the line as frozen. For S-A it is a narrow miss.

**6. decides (for P2). The closure stands.**
- P2 has -6.4% at Re_τ 1000. That is 9 points below the lowest channel source of any kind.
- Its change of 7.8 points between the two Reynolds numbers compares with 0.8 to 1.5 within each code family, the outlier included.
- Its +1.3 at 5186 can't carry a closure, because the outlier gives the same.
- The stop rule was frozen. That no scored model meets the line does not make the line wrong.
- *What changes is only what may be said.*
  - 15a doesn't rank P2 below the published models. P2 is nearer to the line than five of the six at 5186, and nearer than four of the six at 1000.
  - By the same rule all six would be closed, so 15a can't justify swapping P2's frame for the ω frame.
- *Line 14.*
  - All six hold it, so the miss is particular to P2's constant set. It is not shown to belong to "P2's elliptic-blending frame", as answer 3 says. The P2 audit showed 14a and 14b passing with A1 at 0.10, and the published set holds 14a.
  - Holding 14 is no distinction for the ω frame, since every standard model holds it.

**7. decides (for the attribution). "P/ε off first" is an identity, and the causal reading is only partly supported.**
- S = (P/ε)·ε/(-uv) holds by definition. With -uv fixed by momentum, P contains S, so a gradient that is too steep raises P by itself. "First" is an order of size, not of cause.
- *The simulated fact is general.* Mean ε/P - 1 over y+ 60 to 100:

| Flow | Excess of dissipation |
|---|---|
| Lee & Moser channel | 0.10, 0.09 |
| Hoyas & Jiménez, 550 to 2000 | 0.11 to 0.10 |
| El Khoury pipe, 360 / 550 / 1000 | 0.16 / 0.14 / 0.13 |
| Couette: Lee & Moser; Hoyas & Oberlack (source caveats) | 0.06; 0.08 |
| Boundary layers | 0.10 to 0.13 |

  - Pirozzoli's 2021 pipe (digitised) is again lower: +0.06, +0.01, -0.04 at y+ 60, 80, 100 for Re_τ 1140.
- *Counter-example already in committed models.*
  - P2's elliptic-blending set has the right sign of transport: ε/P - 1 is +0.04 to +0.05 at Re_τ 1000 and +0.07 to +0.08 at 5186.
  - It still misses 15a at 1000. There its gradient error of 12.8 is 7.2 from ε and 5.1 from P/ε. The published set gives 8.9 and 2.4.
  - Right-signed transport is not sufficient.
- *Smallest test that could refute it:* put the simulation's measured transport into the k budget, change nothing else, and see whether the length follows. I ran it with SSG/LRR-ω at Re_τ 5186, on 200 cells, adding the source over y+ 40 to 150:

| Added transport, × simulation | P/ε | 15a, % |
|---|---|---|
| 0 | 1.01 | -11.2 |
| 1.0 | 0.95 | -6.6 |
| 1.7 (gives the simulation's P/ε) | 0.91 | -3.4 |

  - The direction is right. The full simulated transport closes about 5 of the 17 points. Even with P/ε matched, about 9 points remain.
  - *Limits of this test:* one model, one Reynolds number, one grid. A source over the whole layer (from y+ 3) did not converge.
- The page's own caveat ("an identity here, not a test") is correct. The heading "What is off first" and the commit subject are stronger than it.

**8. limits. Friction: this miss is largely compensated.**
- In SSG/LRR-ω at 5186, model U+ minus simulation is -0.70 at y+ 30, -0.41 at 60, -0.18 at 100 and -0.06 at 200. The steep gradient at y+ 60 to 100 wins back a deficit from below.
- The later loss, -0.45 at y+ 2500, builds up outside the region that 15a reads.
- At 5186, k-ω has the worst 15a (-15.2) and a friction error of only -1.0%. Version 1 misses 15a and is the only model that holds F.
- So nothing here shows that the miss matters for friction on scored rows. It also isn't shown to be harmless elsewhere. I used no sizes of errors on scored rows.

**9. minor. Process is clean, with one wrong sentence.**
- *Order.* Design 65d21d00 (07:57), runner and register b10d7194 (08:04), result 2a2b27d (08:19). The design was changed in b10d7194, before the run and disclosed: grid wording and section 9.
- *Limits.* They are really imported. Only `solve` is replaced; `report`, `passes`, `GRID`, `data` and `friction` are P2's. Line 9's limit is changed to 1e-3, as the design says. Line 10 is κ alone for two models, also declared.
- *The second run.* The diff shows four printing lines, a shadowed variable. No number could have changed. That the first run stopped where he says rests on his word.
- *Solves near rows.* They were found afterwards and disclosed in the register and on the page. The design's sentence that no Couette or pipe input lies near a row was wrong, and the page says so.
- *Wrong sentence:* "The same holds for P2's runs". It holds only in part; see below.

## CORRECTIONS TO P2'S REGISTER ENTRY AND PAGE
I replayed P2's solves with both constant sets on 200 cells, without the fit's steps.
1. Channel 1000.5 is the open-channel row at 19999.5. **Already corrected** in both places at 71ee2a0.
2. **Missing in both:** the open-channel row at Re_b 2850.
   - Both sets meet it in the friction search for pipe-channel line L (channel 150, tried at Re_τ 177.6): +0.0% and -1.3%.
   - The published set's channel at Re_τ 181, a flow of line 14, also meets it: +0.9%.
3. **Missing in both:** the open-channel row at Re_b 148000, at a search end point (Re_τ 6119): +1.3% and +1.9%.
4. **Not needed for P2:** Couette 4800 and pipe 17000 and 44000. P2's Couette flow at Re_τ 250 has Re_c 4623 and 4628, which is 3.6% away. No pipe solve came within 2%.
5. F-omega's page should limit "The same holds for P2's runs" to the three open-channel rows.

## WHAT THE RESULT MAY CLAIM
- "None of the six published or scored models meets line 15a as frozen; five miss by 5 points or more at both Reynolds numbers against every source held, S-A narrowly."
- "SSG/LRR-ω's mixing length at y+ 60 to 100 is 11 to 12% below κy(1-y/h)^0.639 with κ 0.401. That is 16 to 17% below Lee & Moser." **"About 11% too short" is measured from the κ 0.401 law, not from the simulation.**
- "It hardly changes between the two Reynolds numbers, so it doesn't have P2's fault."
- "The model lacks the energy gain that simulations show there in channel, pipe, Couette flow and boundary layer."
- For version 2: "The ω frame has not passed 15a. It enters only with this miss declared and an assumption to derive anew."

## WHAT IT MAY NOT CLAIM
- That the ω frame is better than P2's, or cleared, because it holds line 14.
- That wrong energy transport is the cause, or that correcting it would meet the line.
- That no standard closure can give the excess. Six models were tried, and P2's set shows +8.9% over its own log layer at 5186.
- That the 4 to 8% is a universal band, or independent of κ.
- That the miss explains any friction error, or that meeting 15a would improve friction.
- That the simulations agree without exception.

## NOT CHECKED
- Why Pirozzoli's newer data differ (resolution, averaging or scheme).
- The transport test at Re_τ 1000, on 400 cells, or in other models.
- Line 14 and line 16b against further sources.
- The preprint's supplement and its data that are not held here.
- P2's fit steps for near-row solves.
- *Exposure:* I opened no injection/suction data, sealed file or scores file. The two Kasagi files were fetched only into my worktree.
- *Housekeeping:* the worktree is removed; nothing was committed or pushed. My scripts, the run output and the preprint remain in /tmp/claude-0/s/755704392552/scratchpad/judge.n7qw.
