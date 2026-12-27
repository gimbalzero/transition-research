# The missing fading rate, candidate: a swirl fades as fast as its size is changed (2026-12-24, screen-grade)

Idea and forms: Rafael ([full report, unchanged](../judge/version2_fading_operator_inventor.md), with two further candidates). Tested by someone else, below. Fits into [the second form](v2_equation_2.md), whose energy part holds for any positive fading rate. Not judged. No data used.

**In words.** Carrying or turning a swirl leaves its size alone; tearing changes it. So the memory fades at the rate the surroundings change its size.
**Form.** C = [ln Λ, M_a], M_a u = P(curl u × a), Λ = (Stokes operator with no slip)^(1/2), H = <C^T C> × time. It uses no distance to the wall, no cut and no number from data. "Size" is what viscosity itself measures in the given walls.

**Without walls** (Rafael's numbers; the 2.07 confirmed by a second formula, `turbmom_v2_streaks_passive`): Kolmogorov constant 2.07 if the time is the joint memory of the three swirls, 2.89 if it is the life of the stirring swirl alone, 5.08 frozen (fails physically). Measured: about 1.5 to 1.7, known beforehand.
The equation already uses the joint memory of three swirls everywhere else, so consistency picks 2.07. That it is also the closest value is noted, and is not the reason.

**Between walls** (`validation/turbmom_v2_size_change`, demands written first; one wave stirred by another)

| Demand | Result |
|---|---|
| Uniform carrying gives nothing | holds |
| The rate settles: 80 to 160 modes, below 2% | **missed**: 0.7%, 7.6%, 0.0% for three swirls |
| The fading itself, C^T C u, settles likewise | holds, 0.1% or better |
| Small stirring swirls don't make it blow up (slower than l^(4/3)) | holds, l^0.87 |

After the miss, a diagnosis without a demand: the share of the m-th mode falls as about m^−1.7, faster than the m^−1 at which the sum would never end. So the rate looks finite and slow to settle, not infinite. The demand stays missed. First run discarded: incomplete set of functions, caught by the accuracy check; demands unchanged.

**Choices it brings:** size means length (area would double H); the logarithm; how the surroundings carry a swirl (Kelvin's circulation); which time; mean shear acts in L and not in the fading.

**Open:** symmetry turning about the wall-normal axis and rigid turning by a large swirl checked by argument only; Kolmogorov constant 20 to 40% above the measured range; strong shear; the y² law at the wall. Rafael argues that law is too strong a demand, because breaking it changes only a higher-order coefficient at the wall and not −uv ~ y³: for a judge.

**Next:** put this rate into the second form with the repaired sign, state it as one equation, test strong shear without walls, then a judge.

**Note, 2026-12-26.** The test swirl "mode 4 + half mode 5" has a free relative sign. With the other sign the change from 80 to 160 modes is within 2% instead of 7.6%: held instead of missed. The sign is now fixed in the script; the word hangs on that choice (`nightly_drift.md`).
