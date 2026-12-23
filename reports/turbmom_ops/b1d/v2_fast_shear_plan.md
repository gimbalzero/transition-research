# The test of what breaks in fast shear: my advice is not to run it

**Status:** 2026-12-23, for the coordinator and the judge. Asked for: a plan page for R1 with R2 of the [design](../discriminator/tid_misfit_design.md), or a plain "none". **It is "none", so no full plan follows.** Nothing run, no constant fitted. One estimate from linear theory: `validation/turbmom_v2_fast_shear_scatter.py` / `.log`.

## Which outcome brings us nearer to a scored version? None
"Nearer" means: it lifts the two stops that bar a refit (S1, the misfit; S3, a constant on its bound), or gives a judged derivation another form can stand on.

| Outcome | Next step it opens | Where that step ends |
|---|---|---|
| **The inputs: HOM25's box or start is at fault** | T-ID again without HOM25, by a rule on box and start fixed beforehand | the audit has that number: χ²/dof 1.29, slow-run penalty **9.1 against a limit of 7.81;** 8.0 with the known input faults corrected. **S1 still fires,** narrowly. Our own run can't replace HOM25 as data, because nothing is fitted to our runs |
| **The errors were chosen too small** | T-ID again with an error measured from our seeds | the penalty needs all errors 1.6 to 1.8 times larger. **Linear theory says the seeds give smaller ones** (below), so the misfit would get sharper |
| **The rapid part** | a rapid law with more state | that study ended today: its rate c_D can't be set from stresses. The run would give D in *fast* shear, where the eddies' own part, which c_D describes, hardly acts. And using it would be fitting to our runs. *It is also half known already:* linear theory excludes constant coefficients in fast shear from isotropy (ledger 140) |
| **The slow side** | a slow term beyond one constant | no form at hand. One quadratic term was tried: χ²/dof 1.54, penalty 38. R4 would say that a constant g1 fails, not what replaces it |
| **Neither, or not decided** | nothing | the likeliest single outcome of R2: the same reading on two papers gave "not decided", and in rehearsal it never named a fault of the slow side |

**S3 is the smaller obstacle.** By the design's exact argument (the rapid pressure can't follow a jump of P/ε), g1\* = 0 could be set by theory instead of ending on its bound. That alone lifts nothing.

## The one new number: how much random starts scatter
The design gives "errors too small" the highest odds after memory (0.4), if equal set-ups scatter by 0.05 or more. Linear theory can say how much b differs between two random starts of the same run, wave by wave, with Brethouwer's printed boxes, start length and Reynolds number:

| Standard deviation of b_11 | S t 4 | S t 8 | S t 12 |
|---|---|---|---|
| series A, start as printed | 0.004 | 0.005 | 0.006 |
| series B, start as printed | 0.002 | 0.003 | 0.003 |
| series A, eddies twice as large (a stand-in for growth or a smaller box) | 0.011 | 0.014 | 0.015 |

- b_22 and b_12 scatter less. T-ID used 0.010 for a run and 0.026 between papers; to pass it would need about 0.018 and 0.046.
- **So chance between runs isn't the reason that the two fast papers differ by 0.15 in b_11 at S t 12.** Box, start spectrum or treatment is. That speaks for the first row of the table above, and against the second.
- *Limits:* linear theory leaves out the nonlinear part, small but not zero at S k/ε of 12 to 18. The start spectrum is my assumption. HOM25's box and start weren't found in the repository, so it isn't computed.

## What it would cost
The design's 20 to 30 machine-hours look low. Brethouwer's series A grid has 74 million points, about 20 s per step by scaling from `hst_dns.md`. At 20 to 40 steps per shear time that is 1.3 to 2.6 hours to S t 12, if it fits in 15 GB of memory, which isn't checked. Two starts, two boxes and four seeds make 16 runs before the slow control and any doubled box: **about 30 to 60 machine-hours.** A larger box can't be run on these machines at that resolution.

## Odds, and the strongest argument against my advice
- That the test leads to a scored version 2 within its own next step: **2 to 3%,** through the first row, if a judged rule on box and start removed HOM25 and T-ID then passed on corrected inputs. The audit forbids choosing data by its leave-out numbers, and they already say it wouldn't pass.
- **Against me:** research rule 6 asks for the name of what broke, and this is the only planned test of it. Not running it leaves ledger 140 to 142 open, and a wrong source on the calibration list would stay there unnoticed. *That is a reason of record, not a way to a version.*
- **A cheaper piece keeps its value:** the code check on Brethouwer's runs, already allowed, would show whether our code agrees with him. If it does, HOM25 becomes the odd one out at no extra cost. It should run anyway if the code is to be used again.

## What would bring us nearer
Not this. In the judge's words a refit needs "a judged derivation that names the assumption and fixes the range of use from equations", or "a new source". **The second is the shorter way:** measured or simulated shear, not ours, at S k/ε between 5 and 15. The design lists Isaza & Collins 2009 and Yu & Girimaji 2006, neither checked. A search for their numbers costs hours, not machine-days. It decides nothing by itself either: it would show which of the two fast papers stands alone.

## Search for a new source
### How a source would be admitted (written before the search; no values opened)
A source counts if **all** hold, judged from its text, headers and figure captions only:
1. **Flow:** homogeneous plane shear without rotation, constant shear, constant density. Not on T-ID's list and not the same runs under another name.
2. **Quantities:** b_11, b_22, b_12 against S t, or in a steady state, *and* the dissipation or S k/ε at the same times. Stresses alone don't serve.
3. **Conditions given:** S k/ε, Re_λ and k at a stated start; for a simulation box, grid and start field, for an experiment the Reynolds number and the length of the tunnel.
4. **Its own validity statement:** where the authors say the box or the tunnel limits the flow. Data beyond that point are left out, by *their* limit.
5. **Numbers openly held,** as a file or table, or figures that can be read within 0.01. Terms of use stated or a lawful open copy.
6. **An error** from the source; if none, the reading error and the difference between its own runs.

**Every source that passes is admitted, all its runs within point 4,** whatever they show. The list of admitted sources, their error sizes and T-ID's rerun rule are committed and judged before a value is opened. No source already on the list leaves because of what a new one shows, unless it fails these six points itself; *the same six are then asked of every present source, HOM25 included.* T-ID's outcome is known to all of us, so this rule, not our judgement, decides.

## Seen
The design, both rulings, T-ID's output and audit with its leave-out numbers, Tests 1 and 2, all as listed on my earlier pages: rapid and slow parts of HOM25 and of Brethouwer at R = 0; of his rotating runs k, errors per rate, ratios of the slow part. Not opened: stationary-shear data, pilot records, scores, sealed files.
