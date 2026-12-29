# The exact flow against its random-sign twin, Re_tau 120: the one reading (Adalheid, 28 December 2026)
**JUDGED (Mechthilda, [report](../../judge/push_twin_run_audit.md), whose wordings bind): UPHELD WITH LIMITS. A real effect on these nets, no number for the flow. On 24+24 the bulk difference (.90%) is beyond the scatter (.78%) but isn't the largest split. "Has the size seen" goes too far (-.496 lies outside .5 to 2). At 7x7 motions alone move bulk speed by 4.0%, about half the gap.**
**Screen-grade, unjudged, and not converged in the net** (see below). Full printout: [reading.log.txt](reading.log.txt). Lines: [twin_lines.md](twin_lines.md); program and choices: [program.md](program.md).
84 production runs, no death, stop, blow-up or net out. Sealed files hashed before the reading ([list](sealed_hashes.txt)); they are outside the repository, so `tools/verify_logs.py` can't replay the printout.

**Controls:** E2 against E1 is nowhere the largest split (5x5, 7x7, 9x9); F5 against E1 is the largest in all five measures (7x7, 9x9). 24+24 takes 7x7's.

## Twin against exact, same net
| Measure | 7x7 | 9x9 | 7x7 at 24+24 | Word over the three |
|---|---|---|---|---|
| d (bulk speed, twin less exact) | -0.72% | -0.50% | -0.90%, can't tell (V 0.78%) | **can't tell** |
| A (mean shear by height) | 1.58% | 1.10% | 1.49% | **twin differs** |
| A_u | 4.9% | 8.6% | 5.1% | **twin differs** |
| A_v | 2.5% | 3.1% | 4.2% | **twin differs** |
| A_w | 3.7% | 3.1% | 6.1% | **twin differs** |

**May be said:** on these nets, in this small box, scrambling the trio signs changes the mean shear by height by 1.1 to 1.6% and the three energies by height by 2.5 to 9%, beyond both scatters. Nothing on which rings, a real channel, or pairs.
Bulk speed: on 7x7 (-0.72%) and 9x9 (-0.50%) the twin's differs (false in .2% of cases, up to 3.2% over measures and nets); on 7x7 with 24+24 motions it can't be told (-0.90% is beyond V but not the largest split), so no word over the three. The blind guess (.5 to 2% lower) has the sign; 9x9 lies just outside its range.
*(Wording corrected after the [audit](../../judge/push_twin_run_audit.md): upheld with limits, still provisional.)*
**Lived time:** can't tell on all three (nothing died).

## How far the nets are from converged
| Comparison | d | A | A_u, A_v, A_w | Word |
|---|---|---|---|---|
| exact 5x5, 7x7, 9x9 against fine exact (21x21, 24+24) | -6.2, -8.1, -7.3% | 9 to 16% | 12 to 32% | "on this net" |
| exact 7x7, 24+24 against 16+16 | +4.0% | 5.8% | 7 to 15% | "d moves with the motions" |
| exact 7x7, twice the width | -0.07% | 1.1% (beyond scatter) | 3.5 to 9% (beyond scatter) | "d holds at twice the width" |

**The truncation moves the exact flow several times as much as scrambling does.** So the table above is about these small nets. It doesn't say how large the difference is in the flow itself. 9x9 to 21x21 changes net and motions together, so which of them does it isn't separated.

## Reported, no words
Parts of d by band (twin less exact): the largest part is at y+ 5 to 15 on all three (-0.91, -0.45, -1.01%). The signs of the energy changes by band and the shares of -<uv> by k_x are in the printout.

## Not done
No judge or second reader of the printout; no replay of the runs; steps tested over .5 time units only; the 5x5 twin, F10 and twins on N and B were dropped before the run.

## For the lab book
- **Question:** between walls, how much and where does the true flow differ from its twin with one random sign a trio?
- **Reasoning:** the pair closure is expected to hold for random signs over many copies at a fixed time, and this twin is one copy; run both on the same waves (u_t = P[u x w], the twin with s_kpq = +-1 on every trio of swirls), compare with 6 runs against 6 and all 462 splits.
- **Outcome (screen-grade), on these nets in this small box:** mean shear differs by 1.1 to 1.6% and energies by 2.5 to 9% on 7x7, 9x9 and 24+24; bulk speed differs on the first two and narrowly misses on the third.
- **What broke:** nothing tested was broken; the premise that these nets stand for the flow does not hold (d off by 6 to 8% from the fine run, with no approach from 5x5 to 9x9).
- **What it taught:** a twin difference of about 1% in mean shear can't be carried over to the flow from nets this coarse; the planned pair test on them would probably have decided nothing.
