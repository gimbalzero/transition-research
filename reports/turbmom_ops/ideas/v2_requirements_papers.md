# Two papers against requirements R6 and R7: what to extract, and what would contradict us

**Part 1, written 2026-12-22 before either paper was opened.** Seen so far: titles, and one search summary (Brethouwer: rotating shear, pressure-strain, two-point correlations, linear theory; Okamoto: the redistribution of the
normal stresses is weakened by streamwise rotation).

Papers: Brethouwer 2005 (homogeneous shear, spanwise rotation) and Okamoto 2014 (homogeneous shear, streamwise rotation).

## To extract, in this order
1. Anything split by wave vector, direction or size (spectra of the stresses, of pressure-strain or of transfer; structure tensors).
2. Slow and rapid pressure-strain, all components, apart. If only the sum is given: the sum, and it is marked as unable to test R6 or R7.
3. Dissipation tensor, stresses, S k/eps, Omega k/eps, Reynolds number, total shear at each value.
4. The authors' stated uncertainty, and box and resolution limits.

Figure readings are made twice, independently.

## What would contradict the structural answer

| Claim (HOM25, S k/eps 16 to 18) | Contradicted if | Weakened if |
|---|---|---|
| R7: the slow term is not coaxial with the stress | the angle between their axes in the plane of shear is below 5 degrees in developed shear (total shear 8 or more) at S k/eps 3 to 8 without rotation | 5 to 12 degrees |
| R6: shear stress goes faster than normal-stress anisotropy | the ratio of rates (definition of `turbmom_v2_requirements_hom25.py`) is between 0.7 and 1.5 there | 1.5 to 3 |
| Both belong to our range of shear | both hold only above S k/eps of about 10 | the ratio or angle falls steadily with S k/eps |
| The missing structure is "stress carriers against streaks" | with rotation, the ratio or angle grows while the streaks weaken (uu/q^2 falls towards 1/3) | no trend with uu/q^2 |

If the slow term is not given separately, or errors are larger than these margins: "not settled". Nothing is fitted. No candidate is compared.

---

# Part 2: what the papers say (written after reading)

**Read:** Brethouwer 2005: sections 2 to 5 as far as figure 14, tables 1 and figures 5 to 12 closely. Okamoto 2014: sections 3 and 4, figures 4 to 6. Data: `data/rotating_homogeneous_shear_brethouwer2005`,
`data/streamwise_rotating_shear_okamoto2014`. Comparison: `validation/turbmom_v2_requirements_rotating_shear.py` / `.log`.

## Answer: not settled, and one claim must be narrowed

| Claim | Outcome |
|---|---|
| **R7,** slow term not along the stress's axes | **Confirmed at high shear by a second simulation** in plain shear and at R = -1. *Corrected after the audit:* "at five rotation rates" was too strong; at R = 1/2 the slow term is close to the reading error, and dissipation anisotropy is not given at any rate. Smaller than in HOM25. **Not tested in our range** (S k/eps 3 to 8): neither paper has it |
| **R6,** shear stress goes faster | **Weakened, and not general.** 1.9 to 3.1 times in plain shear, not 4 to 7. Under rotation it can reverse |

Neither paper has anything split by wave vector for the slow term. Neither gives the dissipation tensor, so the rates below are for the slow term alone, HOM25's included.

| Case (St) | S k/eps | uu/q^2 | rate of shear stress over mean rate of the 11 and 22 parts | angle, degrees |
|---|---|---|---|---|
| HOM25, plain (8 to 16) | 16 to 18 | 0.76 to 0.83 | 4.6 to 6.9 | 19 to 24 |
| Brethouwer, plain (8, 10, 12) | 13 falling to 12 | 0.69, 0.70, 0.67 | 3.1, 2.7, 1.9 | 15, 13, **8.5** |
| R = -1/2, most unstable (4, 6) | at least 13 | 0.33, 0.36 | no meaning: 11 and 22 parts near zero | 14, 9 (other sense) |
| R = -1, zero absolute vorticity (8 to 14) | at least 13 to St 8 | 0.05 | **-0.9 to -1.0: the slow term slightly *feeds* the shear stress** | 14 to 16 |
| R = -3/2 and 1/2, stabilised (6, 8) | at least 9 | 0.20 to 0.23; 0.54 | no meaning: shear stress near zero | 16 to 29; 18 to 19 |

## Against the criteria fixed beforehand
- *Contradicted?* No criterion was met. The first two needed S k/eps of 3 to 8.
- *Weakened:* the ratio in plain shear falls in the 1.5 to 3 band or just above it, and the last angle in the 5 to 12 band, at **higher** shear than those bands were written for.
- *"Falls steadily with S k/eps":* it looks so. Angle and ratio both drop from HOM25 to Brethouwer and within Brethouwer. Carried on, that trend could bring the angle near zero before our range. **This is the main threat to R7 in wall flows.** Three things change together, though: shear number,
  streamwise energy and Reynolds number, and the last station is close to where the box ends the run.
- *"The ratio grows while the streaks weaken":* no. Where the streaks are gone (R = -1) the shear stress is not lost faster at all. That fits the picture of stress carriers against streaks, but does not prove it.

## What is new, measured directly
- **Rotation strongly changes the slow term.** Per unit anisotropy and in units of S k, at St 6, against plain shear: 1.7 times at R = -1/2; **0.26 at R = -1; 0.35 and 0.24 at R = -3/2 and 1/2.** The author: the nonlinear effects "seem to be strongly damped by the rotation".
  *Corrected:* this was called direct evidence for a loss that depends on rotation with shear. It is not; b differs too (Part 5).
- **It is not a function of 2 Omega(S - 2 Omega) alone.** That number is zero both at R = 0 and at R = -1, where the slow term per unit anisotropy differs by a factor 3.8 (b differs too). (Requirement R3 concerns stream-invariant motion only, so it is not broken.)
- **Streamwise rotation** (Okamoto, the pipe without walls, S k/eps from about 1 upward): -b12 falls from 0.14 to 0.10 and 0.08 at N = 0, 4, 16, and b11 rises from 0.22 to 0.29 and 0.59. Shear stress is lost and energy collects in the stream. Slow and rapid are not separated, so R6 and R7 are untouched.

## The structural answer, restated
1. A slow term that is a function of the stress alone: **still excluded** at S k/eps of about 9 and above, now by two simulations. Not shown at 3 to 8.
2. One loss rate with isotropic return: excluded where streaks dominate. The size of the effect is 2 to 7, not 4 to 6.
3. **"End the stress carriers sooner" is not a general rule.** It holds with streaks and fails at R = -1. What is general is that the loss depends on what kind of eddies the mean flow makes, and on rotation.
4. Direction alone or direction and size: **still open.**

## Published simulations that split the slow term by wave vector

| Source | What | Status |
|---|---|---|
| Channel at Re_tau 5200, pressure in shear-stress transport, by the method of Lee & Moser 2019 (abstract A04.4, APS fluid dynamics meeting 2021) | a search summary says rapid pressure-strain removes about half of the shear stress made in span-wise long modes, so slow and rapid are separated by horizontal wave number | **best lead.** The abstract page refused access (404, 403). Whether data are public is not known: the group's database (turbulence.oden.utexas.edu) was down (503). To ask: the authors |
| Lee & Moser 2019, J. Fluid Mech. 860, 886: spectral budgets of channel flow | pressure-strain by horizontal wave number; slow and rapid apart: not checked | same database |
| Isaza & Collins 2009, J. Fluid Mech. 637: homogeneous shear at S k/eps-type numbers 3, 15, 27 | slow term over our range of shear, **not** by wave vector (as far as seen). Would settle R6 and R7 in our range | closed, not read; the definition of their shear number not checked |

**The cheapest next evidence** is Isaza & Collins (range), then the Re_tau 5200 split (wave vector). Asking authors is the owner's decision; nobody was contacted.

**Corrections after the judge's audit of the requirements page.** "2 to 7" above mixes two bases; the angles are for the slow term without dissipation anisotropy, which this paper does not give and which halves the angle in HOM25. "Stress carriers against
streaks" is a picture, not a finding.

---

# Part 3: plane channels. Criteria, written before opening the papers

**Sources to open** (lawful free copies): Gerolymos, Senechal & Vallet 2013 (arXiv 1101.1876): slow and rapid redistribution, wall echo apart, low Reynolds number; Kim 1989 as NASA TM 101084. Not found free so far: Chang, Piomelli & Blake 1999.
Seen: their abstracts only.

**Where:** stations with S k/eps between 3 and 6 and production within 20% of dissipation; with Re_tau about 180 that is the short range from about y+ 40 to y/h 0.6. Stresses, eps and its anisotropy at the same Reynolds number come from the paper, else from a simulation we hold.

**Two definitions, both tested:** (a) the slow term; (b) the slow term minus 2 eps times dissipation anisotropy. Each with and without the slow wall echo. Axes: 1 stream, 2 wall-normal.

| | Confirms the effect in our range | Removes it |
|---|---|---|
| angle between -(term) and b, median over the stations | at least 8 degrees in the sense of HOM25 (negative), for **both** (a) and (b) | below 4 degrees in size for both |
| rate of b_12 over rate of b_11 (HOM25's definition, slow plus dissipation) | at least 2 | between 0.7 and 1.5 |

Anything else, or the two measures disagreeing, or reading errors larger than the margins: **undecided**. The wall echo is a separate mechanism: if the answer changes with it, that is reported as such. No candidate is compared.

---

# Part 4: plane channel, result

**Read:** Gerolymos, Senechal & Vallet 2013, the part on pressure-strain and figure 12. Data: `data/channel_slow_rapid_gerolymos2013`; stresses, dissipation tensor and shear from the held Re_tau 186 simulation (`data/channel_dns`).
Numbers: `validation/turbmom_v2_requirements_channel.py` / `.log`. The criteria of Part 3 were not changed.

## Verdict by the fixed criteria: undecided

Eight stations qualify: y+ 28 to 55, S k/eps 5.4 falling to 3.0.

| Measure | Median (range) | To confirm | To remove |
|---|---|---|---|
| angle (a), slow term | **-11.4** (-19.5 to -4.9) | -8 or beyond: met | |
| angle (b), with dissipation anisotropy | **-4.2** (-7.9 to -0.8) | -8 or beyond: **not met** | below 4 in size: just not met |
| rate of b_12 over rate of b_11 | **2.1** (1.2 to 5.1) | at least 2: just met | |

- **Wall echo does not matter here:** with it, -10.9, -3.8 and 2.0.
- **Neither do the known errors:** pressure-strain raised 9% to match the second simulation, or the 4% difference in Reynolds number taken either way, moves the medians by at most 0.6 degrees and 0.2. Always undecided.

**From the audit:** the window matters far more than the reading errors. With a floor of 2.7 instead of 3 for S k/eps there are 18 stations, with medians -3.0 and +0.2 degrees and 1.05, which would meet "removes". The medians summarise a trend; they are not a property of the channel.
By definition (b) the angle is only 4 to 8 degrees even close to the wall.

## What the medians hide (seen after the reading; description, not a test)

| y+ | S k/eps | angle (a) | angle (b) | rate ratio, b_12 over b_11 |
|---|---|---|---|---|
| 28 | 5.4 | -19.5 | -7.9 | 5.1 |
| 35 | 4.1 | -14.8 | -5.8 | 3.0 |
| 42 | 3.5 | -10.3 | -3.6 | 1.9 |
| 55 | 3.0 | -4.9 | -0.8 | 1.2 |
| 73, outside the window | 2.9 | -0.1 | +1.7 | 0.85 |
| 98, outside the window | 2.8 | +4.4 | +4.0 | 0.6 |

1. **The effect is strong in the buffer layer and gone by about y+ 60.** There the slow term is along the stress, and all of b_11, b_12 and b_22 go at about the same rate (1.04, 1.27, 1.26 at y+ 55).
2. **Farther out it changes sign:** shear stress then goes *more slowly* than streamwise anisotropy.
3. **S k/eps does not set it.** From y+ 55 to 98 that number stays at 2.8 to 3.0 while the ratio halves. Distance from the wall, turbulent transport and age are all candidates; these data can't tell them apart.

## What this means for R6 and R7

- **R7 near the wall:** the slow term is not along the stress at y+ 28 to 42. A slow term that depends on the stress alone misses that. In the short stretch near y+ 55 to 80, nothing here contradicts it.
- **R6 as a general demand on our flows is not supported.** "Shear stress goes faster" holds in strongly sheared streaky turbulence and in the buffer layer, not in the core of this channel. It should not be used to reject a form for the core or the log layer.
- **What is left for a rule to answer** is a ratio that runs from about 5 to below 1 across one channel.

## Limits
- One simulation, at a Reynolds number with no real log layer; the buffer layer and the core meet. **Nothing here speaks for high Reynolds number.**
- Slow pressure comes from the whole depth of the channel, so a value at one height is not a local property.
- Stresses and pressure-strain come from two different simulations. The parts of the 12 component miss their total by 5% at y+ 28; giving all of it to the slow term changes no verdict (medians -11.5, -4.3, 2.2).
- The window is narrow: outside y+ 28 to 55, production falls more than 20% below dissipation or S k/eps leaves 3 to 6.

## Other sources
- **Kim 1989:** no slow and rapid pressure-strain profiles taken from it. **Chang, Piomelli & Blake 1999:** no free copy found; not read.
- **Higher Reynolds number:** no published slow and rapid profiles found in two searches. The Re_tau 5200 split (Part 2) remains the lead; its data would test whether point 1 is a buffer-layer effect or a low-Reynolds-number one.
- The other open question, S k/eps 3 to 6 without a wall, still needs Isaza & Collins 2009.

---

# Part 5: two follow-ups asked for by the coordinator

## 5.1 The channel figure, read a second time

Script and log: `data/channel_slow_rapid_gerolymos2013/second_reading.py` / `.log`. The second reading uses the pixels of the page with its own calibration; the first used the vector curves. The same person wrote both.

- **The readings agree.** Slow term, y+ 28 to 55: within 2% (11, 12), 3% (22) and 7% (33, which is small). Total: within 1%.
- **The gap is in the published figure, not in the reading.** It is smooth in height, appears in every component and has no trace. In the 12 component it is largest at y+ 13, where the parts miss 0.011 of 0.069 (about 16%), and gone by y+ 50.
- **Cause: not settled.** The total is computed with the pressure of the compressible flow solver; the parts come from the incompressible equation solved again from stored fields. So the two need not agree. The paper calls the pressure fluctuations of the two in good agreement and does not mention
  the gap in this figure. No single part scaled up explains it (at best 59% is left).
- **It does not matter for the verdict.** With the whole gap given to the slow term the medians are -11.5 and -4.3 degrees and 2.2: undecided, as before.

## 5.2 Brethouwer 2005: every state, and what can be told apart

Table of all 42 states (R, run, St, k, S k/eps, b, slow, rapid): `validation/turbmom_v2_requirements_rotation_table.py` / `.log`; data in `data/rotating_homogeneous_shear_brethouwer2005`.

**Dissipation is published for R = 0 and -1 only** (figure 13; it gives the text's 11.8 at the end of R = 0). Elsewhere S k/eps follows from the energy balance as a range. Tried where the answer is known it is off by up to 30% early and 20% late. For R = -3/2 and 1/2 its late values fall
below the text's minimum of 8.9, so it is too low there. The dissipation *tensor* is not given for any state.

C = part of the slow term along b, per unit of b.

| St 6, run B | S k/eps | size of b | C, in S k | C, in eps | angle |
|---|---|---|---|---|---|
| R = 0 | 13.6 | 0.46 | 0.28 | 3.8 | -12 |
| R = -1/2 | 16 to 30 | 0.44 | 0.50 | 8 to 15 | +9 |
| R = -1 | 14.5 | 0.38 | 0.05 | 0.7 | -22 |
| R = -3/2 | about 9 | 0.20 | 0.04 | 0.4 | -29 |
| R = 1/2 | about 9 | 0.33 | 0.06 | 0.5 | -19 |

**Can dependence on R, S k/eps and b be told apart?** Only in part.

| Question | Answer |
|---|---|
| on S k/eps, R fixed | **No.** It moves by 15 to 25% only, and time and b change with it. At R = 0, C nearly doubles (0.29 to 0.51) from St 8 to 12 while S k/eps falls from 13.7 to 11.8 |
| on R at the same S k/eps (R = 0 and -1, St 4: 13.3 and 13.1) | the slow term is 2.7 times smaller at R = -1, and C 9 times. **But b differs** (size 0.41 and 0.35, and det b has the other sign), so b alone could explain the size |
| on R at the same b | **Two cases only.** R = 0 and -1/2: at **St 6**, C is 1.6 to 1.8 times larger with rotation; but k has grown three times more and S k/eps differs. At **St 4** the sizes of b also agree (0.41; det b less closely) and C is **equal** within the scatter of the runs (0.23 to 0.26). R = -1 and 1/2: the slow term differs 1.5 to 2.6 times; time and S k/eps differ |
| a function of b alone, any size | **excluded by direction** in plain shear and at R = -1 (St 6: 12 and 22 degrees off). At the other rates the angles are 9 to 29 degrees, but the slow term is small or, at R = 1/2, near the reading error. This needs no matched pair |

**Is this a direct measurement that the nonlinear part is not blind to rotation? No.**
1. *Exact:* the slow pressure follows from the velocity field alone; Omega is not in its equation. Rotation can change it only through the eddies it makes.
2. *Shown:* at one time or another the slow term differs widely between rotation rates, and b and S k/eps alone do not obviously account for it.
3. *Not shown:* that a rule needs Omega in its loss. A rule that carries the right eddy structure could give these numbers without it. A rule that has only b, k and eps, with a slow term along b, can't give the directions.
4. All runs start isotropic and the slow term builds up from zero, so age is mixed into every comparison.

**What would separate them:** runs at different R started from the *same* sheared state, or forced to the same b. This paper has neither.

**Correction to the earlier reading:** the triangle markers (R = -1 and 1/2) were read 0.65 page units off-centre. Values move by at most 0.004; the sum b_11 + b_22 + b_33 now closes to 0.0003 (before: 0.008). The ratios and angles above and in Part 2 are the corrected ones.

**From the audit of Part 2, and one step further:**
- Use ratios inside this paper only: the plain-shear level (size of the slow term per unit b, in S k) is about 0.3 here (St 6) and 0.11 to 0.15 in HOM25.
- The slow term is weaker or stronger *per unit of shear time*. S k/eps is 13 to 18 at R = 0, -1/2 and -1, so neither it nor the amount of anisotropy explains the factor at R = -1.
- **The energy level explains part of the rest.** Divided also by k^(1/2), the factors at St 6 become 0.96, 0.34, 0.83, 0.50 for R = -1/2, -1, -3/2, 1/2 (eddy size taken as equal, not checked; `v2_triads.md`, section 3).
