# What a swirl's memory looks like across flows (owner's question, 2026-12-25)

**Definition and comparison pushed before the numbers.** Exploration, screen-grade: it may suggest a principle, it is no evidence for one.

**The memory time, from measurements only.** The main flow (shear S) feeds momentum-carrying motion at the exact rate <vv> S. What is there is -<uv>. If it is kept for a time T, then -<uv> = T <vv> S in a steady flow. In a growing
flow the growth is taken off: 1/T = <vv> S / (-<uv>) - d ln(-<uv>)/dt. T lumps together everything that ends or feeds the stress besides the main flow's direct supply: pressure (its fast part too), viscosity, transport.

**Which clock does it follow?** T is compared with four clocks: 1/S (the main flow's own), k/eps (energy over loss), <vv>/eps, and L/sqrt(<vv>) with L the distance to the wall where there is one.
The best clock is the one whose ratio varies least between flows (spread = standard deviation of ln over flows, one median per flow and region). Said beforehand: with a handful of flows this ranks clocks, it proves nothing.

**Flows used: only those open for choosing** (SPEC section 9, calibration list): plain channel, plain pipe, uniform shear without rotation (Tavoularis & Corrsin 1981, Tavoularis & Karnik 1989, Rogers & Moin 1987, Sarkar 1995).
**Not used: jets, plane wake, mixing layers, Couette, annulus, rotating and curved flows.** They are scored rows. They stay the test of whatever comes out. The round wake is allowed, but its stresses aren't on file.
Regions in channel and pipe: wall layer y+ 15 to 30, middle y+ > 100 with y/h < 0.3, core y/h 0.4 to 0.7.

---
## Numbers

Script and log: `validation/turbmom_v2_memory_across_flows.py`. Two reading errors were corrected after the first run (Sarkar's b_ij doubled wrongly; only one of the three Rogers & Moin runs read).

| Flow | T x S | **T x eps/k** | T x eps/vv |
|---|---|---|---|
| channel, wall layer (Re 550, 950, 2000) | 1.43 to 1.46 | **0.16 to 0.19** | 1.5 to 1.6 |
| channel, middle | 0.73 to 0.75 | **0.17 to 0.22** | 0.50 to 0.57 |
| channel, core | 0.62 to 0.67 | **0.18 to 0.20** | 0.43 to 0.48 |
| uniform shear, experiments (4) | 0.57 to 0.87 | **0.16 to 0.26** | 0.33 to 0.53 |
| uniform shear, simulations (4) | 1.07 to 1.21 | **0.17 to 0.21** | 0.56 to 0.63 |

Pipe: the loss isn't on file; T x S is as in the channel. Spread of ln over the flows with a known loss: **k/eps 0.13**, 1/S and vv/eps larger, both with and without the wall layer.

**In words.** Near a wall or far from any, *the flow keeps its momentum-carrying motion for about a fifth of the time it would take to lose all its energy.* The main flow's own clock doesn't do it.

**Not new.** -<uv> = C <vv> (k/eps) S with C about 0.22 is Durbin's v2-f law (from memory; to be checked). There C is fitted. Here 0.2 is measured and may **not** go into version 2; it has to come out.

**Can it come out? A rough estimate, made after seeing the number.** Kaneda's theory with weak shear in an endless range (Yoshida et al. 2003: A1 = -0.120, A2 = 0.009; Ko 1.72), spectrum k^(-5/3) cut sharply at the largest swirls:
-<uv> = 0.53 against k/eps = 2.58 and k = 2.58 in the same units gives -<uv> eps/(k² S) = 0.080, with no fitted number. Measured in the channel's middle: about 0.07. The sharp cut and the round state are assumptions, not results.

## Prediction for flows not used, fixed before their files are opened for this
Temporal plane jet, plane wake, mixing layer (simulations on file), where the shear stress is largest: **T x eps/k between 0.15 and 0.26.** Growth and transport are left in T, so it can fail for that reason too; no excuse will be made from it.
These flows are scored rows (their spreading rate). They may refute the idea. They may not choose, adjust or support a number in it.

---
## Result of the prediction: FAILS

Script and log: `validation/turbmom_v2_memory_free_flows.py`. The loss isn't on file for the wake and mixing layer. It was taken from the energy balance of the whole layer and used at the peak: a weak point of this test, on both sides.

| Flow | T x eps/k, asked 0.15 to 0.26 |
|---|---|
| wake: unforced; experiment; weakly forced | 0.22; 0.19; **0.11** |
| plane jet | 0.16 |
| mixing layer: unforced; weakly forced; strongly forced | **0.13; 0.13; 0.05** |

**Reading.** "A fifth of the energy's life" isn't a law for every flow. It fits walls, uniform shear, the jet and two wakes; free layers keep their momentum-carrying motion for a shorter time. Noticed only afterwards: the two worst
cases are flows forced with big two-dimensional rolls, which hold energy but may carry little lasting stress. That is a remark, not a finding, and by the rule above it may not shape the idea.

## A first principle of our own, tried by hand
*A swirl keeps its grip as long as its energy lasts:* rate of loss = energy handed down per time over the energy in swirls of that size and smaller. No walls or sweeping problem: only energy that really leaves counts.
In an endless range, round turbulence, triad time 1/(sum of three rates), it gives a number without fitting. The rate must be the amplitude's, half the energy's, because it has to become nu k² when viscosity alone acts:
Ko³ = 1/(3 x 0.190), **Ko = 1.21. Measured 1.5 to 1.7: a miss.** Without the half it would be 1.52, and with the energy at that size alone 1.74. Picking one of these by its result would be a fit in disguise, so none is picked.
