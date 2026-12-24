# The one assumption, first candidate: the pieces of a broken eddy start round (version 2, screen-grade, 2026-12-24)

Script and log `validation/turbmom_v2_round_pieces_spin.*`. Paper only: **no data were read or compared.** Exploration, never evidence.

**In words.** Mean shear stretches, tilts and turns every eddy, rotation turns it, pressure acts: all exact, from the linear equations. The gap is how eddies break each other up. *Assumption:* the pieces keep the energy and forget the direction.
It isn't new: the same assumption was worked on without rotation on 13 December ([line D](../first_principles/lineD_theory/REPORT.md); rated N1, close to known work), which ended with "a flow with strong rotation is needed". This is that test.

**Demands written before the run, at every break-up rate from slow to fast**

| | Result |
|---|---|
| Rotation without shear leaves a round state round, energy unchanged (exact) | holds |
| Energy balance of the numbers (exact) | holds, 0.02% |
| Rotation that helps (R = −1/2): more stress than without | holds |
| Rotation that hinders (R = +1/2, −3/2): less | holds |

Rotation enters nowhere by hand: no coefficient, no switch. R = −2 × rotation / shear. Largest change with a finer grid or shorter window: 0.004 in stress over energy.
*Disclosed:* the first run printed two misses at the slowest rate. There the case without rotation had not converged and the script counted "no number" as a miss; a longer window gave the number. The demands weren't changed.

**What it doesn't settle**
1. **The rate at which eddies break up is not known**, and the stress depends on it (without rotation 0.043 to 0.113 of the energy over the range shown). Everything hinges on this.
2. The rule used in December for the rate, "whichever gives the most stress", finds no maximum of its own between R = −1/4 and −3/4: it runs to the edge. That confirms a proof made then. It is out as a principle for all flows.
3. The demands are signs, and any model with exact linear terms may meet them. Passing isn't support for the assumption; failing would have killed it.
4. One rate for all eddies, one size, no viscosity, no wall. The missing level of the stress and the wall layer are untouched.

## Second check: small eddies in weak shear (same night; **not blind**, the measured values were read first)

Script and log `validation/turbmom_v2_round_pieces_small.*`. Small eddies feel the shear weakly, so the answer follows by hand (first order). How lopsided they become is given by two numbers: A1 (stretching) and A2 (energy by direction). Measured in a simulation and a wind tunnel, as quoted by Yoshida, Ishihara & Kaneda (2003).
**Correction, same night:** the first version of this section used only the smaller simulation. Against the larger one A1 is off by 1.3 stated errors, A2 by 5.8 (24% too large), the ratio by 1.9, and the small-eddy stress is only 5% low, so the "quarter too low" below doesn't stand as an explanation of LOOP13. The full theory's bad A2 holds only for an endless range of sizes; for realistic ranges its authors estimate about −0.1 and −0.3.

Exact: the forcing. Assumed: round pieces, one break-up rate per size, **and** that an eddy's life equals the memory time of the published theory (LRA; I = 1.187, Ko = 1.722, both derived there, not measured).

| | A1 | A2 | A2/A1 |
|---|---|---|---|
| Round pieces, nothing fitted | −0.163 | −0.596 | 3.67 |
| Simulation | −0.16 ± 0.03 | −0.40 ± 0.06 | 2.5 |
| Wind tunnel | −0.17 | −0.45 | 2.65 |
| Larger simulation (their eq. 78; read later the same night) | −0.15 ± 0.01 | −0.48 ± 0.02 | 3.2 |
| The published theory in full | −0.120 | 0.009 | −0.07 |

- **A1 agrees** (2% from the simulation's value, whose own error is 19%). **A2 misses** by 3.3 of the simulation's stated errors.
- The ratio 11/3 depends on neither the life nor any constant, only on round pieces and one rate. It is 1.9 stated errors from the simulation: strained, not excluded by this alone.
- The two parts would need different lives: the stretching part 0.98 and 1.05 of the theory's memory time, the direction part 0.55 and 0.65. **So what gives way is "one rate for both kinds of lopsidedness", or the round start of the pieces.** This check can't tell which.
- The stress from small eddies comes out about a quarter low (−0.036 against −0.048 and −0.049): the same direction as the older sized version's miss (LOOP13, 39% low). A possible cause of it, not shown to be the cause.
- The value 0.55 to 0.65 was seen after the fact. It may not be put in as a number.

**Then:** a rate that depends on size and dissipation alone can't feel spin in a round state, while the exact three-wave equations can. The candidate moved to [the equation page](v2_equation.md).
