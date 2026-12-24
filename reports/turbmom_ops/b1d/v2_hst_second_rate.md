# After R = -1: is there a second rate worth running? (paper study, revision 2)

**Status:** 2026-12-23, for the coordinator and the judge. Nothing run, no sealed file read. Frame: conditions 1 to 8 of the [fifth check](../judge/v2_hst_pilot_rm1.md). Numbers: `validation/turbmom_v2_hst_second_rate.py`, `turbmom_v2_hst_pilot_causes.py`, each with its log.

## 1. Rates between 0 and -1: no
**No box and no Reynolds number I can find damps the runaway while the turbulence lives.** It dies only below S Lz²/ν = 79 at R = -0.5 (91 at -0.25). At R = 0 the lowest value with steady turbulence in a sheared box is about 500 (Sekimoto et al. 2016). Below 79 every wave uniform along the stream is damped too, so the instability that would feed turbulence at these rates is gone as well. *That isn't a proof* that nothing could live there; no source shows it.

**Nor is it one mode that could be left out.** *Every* single wave uniform along the stream is an exact growing solution: its velocity is at right angles to its wave vector, so it can't act on itself, and the shear doesn't tilt it. The next one, with one period across the gradient, still grows at 0.40 S at our size. One trick leaves the eddies' equations untouched: requiring symmetry under a half turn about the span. It removes the uniform mode only, leaves the others, and ties every eddy to a mirrored partner. I found no published way out; convection in a periodic box has the same trouble ([Calzavarini et al. 2006](https://arxiv.org/abs/nlin/0602040), read in part). **In the balances R = -0.5 would do** (same checks, slightly better power), so the obstacle is the box alone. I stop here.

## 2. R = -1 at a higher Reynolds number
**This overrides the plan's "no second try", openly.** No coefficient was seen.

**Source:** [Lesur & Longaretti 2005](https://arxiv.org/abs/astro-ph/0509541); sections 3, 4.3 to 4.5 read in full, the rest in part. Sheared periodic box, **a cube of side d,** Fourier code with remeshing like ours.
- *Threshold* S d²/ν: about **4600 at R = -1** (their printed fits, taken from R = -1.004 to -1), 1500 at R = 0 (figure 4, by eye). Rincon et al. 2007 quote 1500 at R = -1 from the same work; that contradicts the figure.
- *Direct evidence at R = -1 itself:* one run at 12000, 200 shear times, then 1200 more at slightly stronger rotation (figure 6).
- *Start:* the ten largest modes, velocity of order S d, **roughly 10 to 30 times the energy of ours.** They report that lifetimes depend strongly on amplitude, and that other shapes of start made no difference after 20 shear times.
- *Lifetime test:* 200 shear times. Our pilots' 400 covers it.

**Choice on paper:**
- *Box:* the cube, at both rates. It is the only one with evidence at R = -1. **Against it:** at R = 0 a cube lies outside the region Sekimoto et al. call acceptable (length over span between 2 and 5), so there the box holds the flow more.
- *Reynolds number:* S d²/ν = 9200, twice the threshold, or 12000, where it was seen. 6000 is too close.
- *Two starts* at each rate, seeds and the source's amplitude fixed beforehand; all must pass.

| S d²/ν | Over threshold | Grid | Campaign, machine-days | Wall time, runs in four pieces on separate machines | My odds that all four pilots pass |
|---|---|---|---|---|---|
| 6000 | 1.3 | 136³ | 14 | 2 days | 45% |
| **9200** | 2.0 | 188³ | **51** | 7 days | 65% |
| 12000 | 2.6 | 228³ | **109** | 14 days | 75% |

Rough: k and dissipation by eye from their figure 6, the rest scaled from our speeds, perhaps right within a factor of two. **All exceed the cap of 10.** That reads "too costly", not "not stationary". *Reuse of the R = 0 pilot or runs: none,* since box and Reynolds number change.

**First, before any pilot:** check 5; then a developed rotating run against Brethouwer (R = -1, up to S t 14 from a fast start; roughly 1 to 2 hours if his 512 × 320 × 256 fits in memory). *His flow is a short transient, so a long-lived rotating state would still be unchecked.*

## 3. What the answer would buy
Rehearsed at R = -1: a rapid part changed by the full LRR to SSG gap is named in 78% of campaigns, by half of it in 48%; g1 changed by 60% in 81%, by 30% in 41%.
- It would choose which term is derived first. By the coordinator's order that is the rapid part, unless only L is seen to vary (my odds before the pilots: 8%) or both read constant (3%). **So about one chance in ten of changing the next step,** times 65% that the pilots pass.
- It sets no constant and moves no benchmark row.

## 4. Recommendation: (c), derive now; no simulation campaign
1. **Derive the rapid coefficients as functions of the state,** on what was known before this pilot, and name their change with rotation as **untested.**
2. **Later, and only with a new judged plan:** R = 0 runs at the present size (about 3 machine-days) as a blind test of that law's three rapid numbers. The judge calls such runs not worth it now. I agree: they need a frozen prediction first.
3. **Let the R = 0 pilot and check 5 finish.** The code stays useful.

**The strongest argument against:** without a second rate, a law of the state can be tested in slow, balanced shear at one point only, and three numbers there can't tell a right law from a lucky one. If a derivation comes out whose prediction differs clearly between R = 0 and R = -1, the 51 machine-days buy a test of *that law,* no longer a choice between terms. **That would be the moment to ask for them.**

## 5. Not checked
Whether thresholds carry over between boxes; the figure readings against data; the memory for Brethouwer's grid; Lesur & Longaretti's sections 2, 4.1 and 4.2 beyond excerpts; other sources at R = -1.
