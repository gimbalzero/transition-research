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

**Next, on paper:** the rate. The one lead on file without a measured number is a theory (LRA) that derives how fast eddies of each size lose their memory. Clara names it too. Its chain of numbers has to be checked from the start; a sized version failed its test once (LOOP13).
