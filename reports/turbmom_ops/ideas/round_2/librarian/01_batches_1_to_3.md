LIBRARIAN REPORT  commit=d99bcdb143071578c15c5c4539f7f68704c176dd  (branch claude/idea-round-1; Bea; batches 1 to 3)

Paths are under /home/user/transition-research/reports/. "Not found" means not found by the searches listed at the end.

**One point to check first (my algebra).** The batch 1 formula P = -nu^2 U''(0)/u_tau^3 does not give 2/Re_tau in a pipe.
- S - uv = 1 - y+/Re_tau, and -uv grows as y^3 at the wall. So U''(0) = -1/Re_tau in both channel and pipe.
- 2/Re_tau in a pipe is the pressure gradient (Kays's p+), which equals the wall vorticity flux with its curvature term.
- Result 37 writes the wall stress slope as -1/Re_tau in channel and pipe. `turbmom_ops/ideas/v2_low_re_damping.md` E3 writes p+ as -1/Re_tau and -2/Re_tau.
- "Wall U''" and "wall pressure gradient" are therefore two different keys in a pipe.

# BATCH 1 (passengers and residents)

## 1. Low-Re term on wall pressure gradient or wall U''
The form asked about, length x exp(-(T chi P)^(3/2)), was not found.

| Tested form | Key | How it differs | What came out |
|---|---|---|---|
| **R37** (`turbmom_results/R37.md`): A_eff = A/(1 + B dtau/dy+), falling stress only | wall slope, i.e. your U''(0) | changes the damping length only; linear in the slope; pipe counts once | see below |
| R37 comparison: the same in Kays-Crawford's pressure-gradient parameter | p+ (pipe twice) | as above | see below |
| **R73, R81** (`R73.md`, `R81.md`): Kays-Crawford, Cebeci-Smith, Nickels, lag forms | p+ | adverse branch only; by construction no change in channel, pipe, zero-gradient plate | says nothing about your case |
| **Kays 1971 eq. 21**, on paper (`ideas/v2_low_re_damping.md` section 13) | p+ | damping constant; near-wall length only, no line set beforehand | see below |

- **R37, length fitted to simulations over y+ 5 to 30.**
  - Fitted A goes from 29.6 to 26.9 in the plane channel (Re_tau 186 to 4179).
  - It goes from 27.9 to 25.9 in the pipe (496 to 12055).
  - It is flat in plane Couette flow.
  - A = 26.3/(1 + 23.9 dtau/dy+) gathered all profiles (open channel included) more tightly than the p+ version did.
- **R37 on friction.** The entry has errors on benchmark rows, so the coordinator must decide. In words: it was not adopted as default, and it moved thin inner annular walls the wrong way. I found no line for it in `verification.md`.
- **R37 data note.** The Hoyas-Jimenez "180" channel is really Re_tau 186.3; its header value had been used before.
- **Kays on paper**, extra fall of the near-wall length (predicted / left over after version 1's own factors):
  - channel 109: 0.27 / 0.23
  - channel 150: 0.18 / 0.13
  - pipe 181: 0.33 / 0.17
  - pipe 361: 0.15 / 0.06
- **Stress slope or p+ as the key, pipe against channel** (judged UPHELD WITH LIMITS, `judge/v2_low_re_audit.md`). Let f be the factor by which the pipe's Re_tau must be divided to match the channel's fall. p+ alone implies f = 2 and the slope alone f = 1.
  - At 181, f came out 1.13 to 1.33 depending on the sources.
  - f = 2 is out at 181 and 361. f = 1 is "disfavoured, not cleanly out".
  - No constant f may be claimed.
- **Plate.** No low-Re fall of the near-wall length is seen at Re_tau 252 and above, except 0.06 at y+ 40 at 252. Nothing below 252 was tested.
- **Also on paper** (`ideas/inventor_low_re_density_2026-12-23.md`, candidate 2): l x (1 - c Lambda), with Lambda the wall stress slope.
  - On a thin cylinder the slope comes from geometry alone, and the form would cut the length very strongly there.
  - With the pressure gradient as key, the pipe gets twice the channel's effect.
  - Not solved.

## 2. Vortex-ring, stretching or converging-wall weight for pipe against channel
I found no earlier use of a vortex-line length ratio such as chi = 2/3. Relatives:
- **Version 1:** (r/r_w)^q with q fitted. It grows with height (about 1% at y+ 5, 4% at y+ 20), while the measured pipe-channel difference does not.
- **Ring geometry in a transport equation** (`ideas/v2_p2_frame.md`): see batch 2, question 4.
- **Vortex-stretching factor exp(-C chi)** on the stress length (assumption #72, D58): a different quantity, used on a free jet, screen-grade.
- **Converging energy import towards the pipe axis** (assumption #10, D37): a sign only, listed as "no supporting evidence".
- **Whole eddies around a circumference** (`ideas/v2_ten_ideas_b.md` 19): the implied shift changes sign with Re_tau, while the pipe stays shorter.

## 3. Channel with non-uniform body force
- **None held or run.** `data/` has no forced-channel response (`ideas/round_1/librarian/02_round_trip_test.md`).
- **Cited only:** Russo & Luchini 2016 (JFM 790, 104). No open copy was found (`librarian/03_petra_open_copy.md`). A later open preprint reuses only the flow-rate time history.
- I found no core-driven or wall-driven low-Re channel of your kind.

## 4. How the shortening varies with height and Re_tau
f = -ln(l/l at channel 5200), same y+ (`ideas/buffer_layer_uniform_fall.md`):

| y+ | 5 | 10 | 20 | 30 | 40 |
|---|---|---|---|---|---|
| channel 109 | .33 | .33 | .34 | .33 | .36 |
| channel 150 | .21 | .20 | .19 | .19 | .22 |
| pipe 181 | .26 | .25 | .24 | .22 | .23 |
| pipe 361 | .11 | .10 | .08 | .07 | .08 |
| pipe 550 | .07 | .06 | .05 | .04 | .04 |
| pipe 1000 | .04 | .03 | .02 | .01 | .01 |
| channel 1000 | .03 | .02 | .01 | .01 | .01 |

- **Judged claim:** at Re_tau of about 180 and below, the factor is nearly the same from y+ 5 to 40. No power of the local stress gives this.
- **Above 180** neither "uniform" nor "fading with height" is established. The tilt depends on the reference profile.
- **Evenness, pipe against channel** (judged): near 181 the pipe is 4 to 8% shorter at equal stress.

## 5. Power near 3/2, or linear plus quadratic
- **Not found derived** for the length, the wall-normal stress or the friction.
- **Readings on record:**
  - The early pages quote the fall as linear: 24 to 31 over Re_tau (channel), 30 to 40 (pipe). The judge says these coefficients are not firm.
  - `b1d/screens/pipe_channel_factor.py` takes the channel fall as Re_tau^-1.6 between 109 and 150. The judge used the same power to scale other channels.
- **My arithmetic on the table above:** about Re^-1.7 for channel 109 to 150 and Re^-1.5 for pipe 181 to 361. At 361 and above the sizes depend on the reference.
- **Superlinear forms on record** are only the p+ damping laws of the 1/(1 + B p+) type, through their curvature. None was derived as a power.
- I found no low-Re power for vv or for friction.

# BATCH 2 (rest places)

## 1. Intermittency share born at the wall, or damping keyed on wall slope
- **Wall-born share decaying outward:** not found before this round.
- **Relatives:**
  - Klebanoff's intermittency at the outer edge (derivations D-series).
  - Einstein-Li / Higbie surface renewal as a sublayer size (`ideas/scout_2026-12-16_wall_offset.md`). Renewal at a linear-instability threshold gave a period of about 520 wall units against about 100, far too thick.
  - "Two-state composition" is listed without a test (`ideas/scout_2026-12-11.md`, `v2_ten_ideas.md`).
- **Damping keyed on the wall slope:** yes, R37 (batch 1, question 1). It has the same key as your g (channel and pipe 1/Re_tau, Couette and plate 0). It differs because it lengthens one damping length instead of mixing in a viscous state.
- A slope taken at the wall also contains the geometric slope on a thin inner cylinder. That is where R37's form and the inventor's paper screen ran into difficulty.

## 2. Conditional (quiet and active) statistics
- **None found** for low-Re channel or pipe in the `data/` READMEs or in the papers read. I did not open data files.
- **Intermittency data held** are for free shear layers and a plate's outer edge only.
- **"Active and inactive"** entries (Deshpande et al. 2021, read) split motions by whether they carry stress (Townsend). That is not a quiet or busy sampling.
- **Uniform momentum zones** (Heisel et al. 2020): abstract only.

## 3. Non-uniform body force
Same as batch 1, question 3.

## 4. Pipe against channel at equal stress
- **Measured** (judged): mixing length over y+ 5 to 40 is about 4 to 8% shorter in the pipe near 181. Which part of the geometry acts is **not shown**. A rule using both slope and pressure gradient is not excluded.
- **Ring geometry plus transport** (`ideas/v2_p2_frame.md`: elliptic-blending stress model, (1/r) d(rF)/dr; audit `judge/v2_p2_audit.md`):

| Set | mean shortening (line 3 to 9%) | at y+ 5, 10, 20, 30, 40 |
|---|---|---|
| fitted | 2.7% | 5.2, 4.8, 3.2, 1.5, -0.2 |
| published | 3.1% | 5.5, 5.4, 3.6, 1.7, -0.1 |

  - The audit found that friction can't tell the values of the diffusion constant A1 apart. At A1 = 0.10 both pipe lines are met and the log-law line is narrowly outside.
  - The same run gave a channel fall of 0.46 / 0.35 (fitted) and 0.42 / 0.32 (published) at 109 / 150, against 0.34 / 0.20 measured.
- **Rival on paper** (Luchini 2017 rearranged): l_pipe/l_channel - 1 = -0.39 y/R. It gives -4.4% against -6.2% for the ring law's first-order form. The page says neither "explains" it.
- **Energy transport alone** (`ideas/v2_wall_layer_shape.md`, paper, not judged): right sign below about y+ 12, wrong sign above.

# BATCH 3 (power ration)

## 5. A length or factor set by an integral energy condition
I found no rule that sets a damping length or wall-length factor from a production integral over a band. Relatives:
- **D12** (`turbmom_derivations.md`): an outer width l_s = integral(tau s)/integral(s^2). It is an integral condition, but not an energy balance. Status PARTIAL: exact in ducts and plane Couette; on the plate l_s is about 0.49 delta99.
- **D3a:** an energy integral with a closure, for a free jet. The derivation page is headed negative.
- **D78:** the integral energy (Reynolds-Orr type) neutrality of disturbances, used to set the constants of a damping and eddy-viscosity family. Energy roots gave kappa 0.76 to 1.06 in the channel families and 0.56 to 0.62 for the log layer, against 0.38 to 0.41. Judge: SOUND WITH LIMITS on the revised derivation's predecessor. The assumption table still says "pending judge".

## 6. A law that prescribes production
- **Not found** before this round.
- **On record, exact:**
  - P <= tau^2/4 (`ideas/v2_low_re_damping.md` E4).
  - At constant stress, production peaks at S = 1/2, where l = sqrt(2) for any model (`v2_wall_layer_shape.md` X2).
- **This round:** `ideas/round_2/cards/power_ration.md` F1 and F1b did meet the ceiling (screen-grade, unjudged). F1 has no real solution near y+ 9 to 15 at Re_tau 109 to 181.

## 7. Outer part (Nikuradse or other) at low Re, and the rise at y+ 10 to 40
- **In the archive:** Nikuradse plus van Driest is in `src/turbmom/closures.py` and was run in **R01** on channel, pipe and Couette flow. Those errors are not quoted here. In words, it gives too little mixing in Couette flow. I found no reading of the rise there.
- **Same-round screens only** (unjudged; `cards/power_ration.md` F2n, factor held at 1):

| | ch 109 | ch 150 | pipe 181 | pipe 361 |
|---|---|---|---|---|
| rise, Nikuradse + van Driest (A = 23.19) | 0.079 | 0.063 | 0.054 | 0.028 |
| data as the card quotes it | 0.140 | 0.073 | 0.110 | 0.034 |

  - The card gives pipe friction with this length as 7% low at 181 (U_b+ 13.59 against 14.64).
  - `cards/rest_places.md` F1s-N used the Nikuradse outer shape with rests added. It reports 0.067 "even without rests" (flow not named).
- **Version 1's own outer factor** (a different length, tau^p):
  - At pipe 181 its local factors give a fall in length of 0.04 to 0.30 over y+ 5 to 40 (judge), against 0.22 to 0.26 measured and nearly flat.
  - Rise in shear: not measured.

## 8. Near-wall length where the stress rises outward (attached plate layers, pressure rising)
Words only, because the numbers here are a rule's errors on benchmark flows.
- **Longer** than van Driest damped with the wall stress, at y+ 5 to 50 (R16).
- **Still longer** in the buffer layer than a length damped with the local stress, and more so as p+ grows (D38; assumption #14).
- In the overlap, y+ 30 to 50, a transport-based factor roughly matched it (D38).
- The measured stress length lies above the zero-gradient shape in the inner and middle layer, and the excess grows with the gradient's strength.
- The outer length relative to the layer thickness is **shorter** than at zero gradient.
- **For the sign of the shear change** (published, relayed in assumption #86): u_tau/(dU/dy) stays close to its zero-gradient value for y+ >= 30 and y <= 0.15 delta99 (Coleman et al. 2018). That means shear about unchanged there, not lower. I found no reading at y+ 10 to 30 in shear terms.
- **A case the other way:** in one low-Re layer of Coleman 2018 the stress length lies below kappa y above y+ about 60 (prior-art report; not measured here).

# Searches and limits
**Terms:**
- p+, pressure gradient with damping or length, U''(0), wall vorticity flux, Lighthill, Eyink
- vortex ring, stretching, converging wall, (r/r_w)^q, 1 - y/R
- body force, forced channel, Russo, Tuerke, core-driven, wall-driven
- superlinear, 3/2, Re^-1.x, 1/Re^2
- intermittency, surface renewal, two-state, quiescent, conditional, quadrant, inactive
- integral energy, FIK, Malkus, marginal, tau^2/4, prescribed production
- Nikuradse, outer length, adverse, APG, rising stress, half-power

**Hits** are the files cited above. No hit for Tuerke, for a vortex-line weight, or for a derived 3/2 power.

**Not searched or not read:**
- Most of `turbmom_derivations.md` and the long ledger lines.
- `prior_art.md` beyond keyword lines.
- Data files.
- The web.
- Couette-Poiseuille and annular near-wall readings for question 8.
- The very long line of `round_1/cards/round_trip_test_v2.md`.

**Not opened:** score and run files, sealed or injection material, `b1d/*hst_*` pages, `ideas/wall_layer*`, `direction_two_walls.md`.

**Exposures:**
- Two content searches printed a few lines of `ideas/round_2/seeds/measurements.md`, which I was told not to open. I did not open the file or use those lines.
- Some search output showed rule errors on benchmark flows (R16, R37, R61, R73). None is repeated here.
