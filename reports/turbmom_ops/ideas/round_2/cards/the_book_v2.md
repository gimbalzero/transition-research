> **Coordinator's ruling, 2026-12-23 (note by Maya).** A law, form, control or "law minus its idea" column without a pipe term, run as a pipe at Re_tau 181, 550 or 1000, *was* the channel there: equations count, not names. For every such form on this card the smooth-channel rows near those numbers and their open-channel twins are calibration rows, for good. A term that is present but changes nothing doesn't count as a pipe term. A length chosen while looking at pipe data at those numbers gives the channel the same answer, so the channel there is no independent test of it.

GROWER REPORT  idea=the_book (second version)  commit=the commit that carries this file (branch claude/idea-round-1-r2-book)

# The book, second round: the surfaces do not make my page, and my 70 was not a height

Viktor. Screen-grade. Numbers: [the_book_v2.py](the_book_v2.py) (seconds; channel and pipe only through `starter.py`). The [first card](the_book.md) stands beside this one.

## 1. What changed

1. **The holding mechanism of my core does not come out of the geometry.** Neither non-crossing nor the conserved volume between pages passes a crease from a page at 40 or 70 down to the wall (section 2).
2. **The data do not fix a page height.** They fix, roughly, one length in g = 1 - length/h. "Page 70 with a square root" and "page 40, linear" are close to the same law (section 3).
3. **A new form in hand, F7b:** g is **linear** in the force through a page at y+ 40. It ties with the old F1b on the flows and behaves differently in the thought experiments.

## 2. Make the surfaces work (question 1)

**What is exact.** Level surfaces of u cannot cross where u rises with y, and in a steady state the volume between two of them per wall area is fixed: dV/dc = 1/S*. That volume balance is the identity E(c) = 1 - PV + Q. It contains no length that ties one page's crease to another's.

**Where pages really are creased together: at the wall, and from below.** Near the wall u = a(x,z) y, so the page u = c sits at y = c/a(x,z): ln(height) = ln c - ln a. All near-wall pages are **the same relief, shifted**. That is an exact common crease. It is set by the wall shear a, so the inner sheet sets the outer ones there, the reverse of my core. It also gives K(0) = <a><1/a>, above 1: the sorted shear at the wall is the harmonic mean of the wall shear. So my carry from K to tau/S is false at the wall itself.

**How far can a crease be passed by viscosity?** A crease of wavenumber k and frequency w imposed on one page dies as exp(-Re sqrt(k^2 + iw/nu) distance). With the usual streak spacing 100 (borrowed, not from the geometry): 16 wall units steady, about 5.5 if it changes at w = k. Passing a crease over 40 needs a spanwise wavelength of 250, over 70 of 440. **Viscous passing does not give 70 or 40.** A pressure passing would need the same wavelengths. PARKED for the holding mechanism: it needs snapshots of page heights at y+ 10 and 40.

**Is the relative crease lowered by one share?** Relative crease = u_rms/(y S), a page's height scatter over its height. ln(crease / crease at 5186):

| flow | y+ 5 | 10 | 20 | 40 | ln g of the eddy viscosity |
|---|---|---|---|---|---|
| channel 109 | -0.23 | -0.27 | -0.34 | -0.47 | -0.53 |
| pipe 181 | -0.21 | -0.23 | -0.28 | -0.37 | -0.34 |
| pipe 361 | -0.14 | -0.14 | -0.17 | -0.25 | -0.13 |
| plate 359 | -0.09 | -0.08 | -0.11 | -0.21 | +0.01 |

The pages do flatten together at low Re, but **not by one share** (a factor 2 from y+ 5 to 40), and the plate flattens too while its shear does not rise. The wall page alone (ln of the variance ratio) is -0.54, -0.49, -0.31, -0.19: it matches g at channel 109 and nowhere else. **The flat share lives in the eddy viscosity, not in the surfaces' crease.** That is against my core's claim e.

**A page fixed by a condition (question 2).**

| condition | where it is | pipe against channel | plate |
|---|---|---|---|
| highest relative crease | 39 to 47 at low Re, 61 at 5186 | 41 in pipe 181, 40 in channel 109: no difference | 37, 42: does not help by moving; the stress is flat there |
| first islands (relative crease reaches 1) | 41 at 5186; **never** below Re_tau 1000 | - | never |
| K stops growing like a square | the damping length, universal in these forms | none | none |

No condition moves the right way. The pipe needs something that is not a height. What the crest does give is a **name for the number 40**: the page where the pages are most creased, in every low-Re flow. It is read from u_rms, so the law takes it as a constant.

## 3. One length (the round's numbers)

h x (-ln g) from the data: channel 109: 58; channel 150: 48; pipe 181: 62; pipe 361: 45; pipe 550: 39; pipe 1000: 31 (that file's momentum balance is the worst).

| flow | ln g, data | 1/2 ln tau(70) | ln tau(40) |
|---|---|---|---|
| channel 109 | -0.530 | -0.510 | -0.455 |
| channel 150 | -0.322 | -0.313 | -0.309 |
| pipe 181 | -0.343 | -0.244 | -0.250 |
| pipe 361 | -0.126 | -0.108 | -0.117 |
| pipe 550 | -0.071 | -0.068 | -0.075 |

To first order every reading "at a distance" is **1 + length x (stress slope)**: a page (length = exponent x height), a kernel or birth average (the mean height of its weight), or the slope at the wall itself. Free data give length near 40 to 60 and cannot tell these apart in a channel. This is what I would tell Noemi and Mateo (question 4): for a linear stress an average is a point reading at the mean height, so my F2 (reach 50) is a page near y + 50. F2 at reach 70 failed because at h = 109 its weight runs out to where the stress is zero. Integral and page forms separate only in pipe, plate and E1, E2.

## 4. The pressure loop (question 3)

int E dc loses -int Pi_uu/2 to the pressure, and that equals the viscous destruction of the v and w motions, int (eps_vv + eps_ww)/2: 0.080 and 0.080 at channel 109, 0.114 and 0.113 at 150 (as shares of the first term). **It closes and fixes nothing:** it says what the creasing motions dissipate is what the pages lose, with neither side known from the geometry. It is a check on snapshots, not a second equation.

## 5. The complete law, second version (F7b)

Inputs: tau(y), nu, h, a(y) (1 flat, 1 - y/R in a pipe).

1. y_o+ = 40, or h if smaller. (General: y_o sqrt(max over [0, y_o] of |tau|)/nu = 40.)
2. g(y) = tau(y_o) a(y_o) / a(min(y, y_o)), tau over the largest stress up to y_o. **The crease is held in proportion to the force through the page, per unit area of the page that receives it.** Linear, as the seed said; no square root.
3. e = max(y - y_o, 0)/h, F = (2 - e)(3 - 4e + 2e^2)/6, D = 1 - exp(-y+/26).
   K - 1 = g [ sqrt(1 + 4 (kappa y+ F D)^2) - 1 ] / 2;  dU+/dy+ = tau/K.

**Count, honestly.** Fitted on channel 5186: kappa = 0.4185 (1). Borrowed from publications: damping 26 and its square-root form, the core polynomial F (2). Numbers chosen after sight: page height 40, exponent 1 (2). Structures chosen after sight: area per receiving page, F counted from y_o, the square-root form over D^2 (3).

**Flows.** Rise of S at y+ 10 to 40 over 5186 (mean ln), bulk velocity error in %.

| flow | data | F7b rise, U_b | F1b (first card) | **law minus its idea** (g = 1, y_o 40) | Cess (no idea) |
|---|---|---|---|---|---|
| channel 109 | +0.145 | +0.087, -4.0 | +0.128, -3.3 | -0.260, -17.8 | +0.124, -4.7 |
| channel 150 | +0.073 | +0.058, -2.1 | +0.061, -3.7 | -0.179, -12.9 | +0.097, -1.2 |
| pipe 181 | +0.117 | +0.115, -1.3 | +0.167, -0.7 | -0.145, -13.4 | +0.082, -4.9 |
| pipe 361 | +0.031 | +0.053, -0.6 | +0.068, -1.6 | -0.067, -7.0 | +0.042, -1.3 |
| pipe 550 | +0.014 | +0.034, -0.7 | +0.042, -1.8 | -0.042, -4.9 | +0.027, -0.9 |
| pipe 1000 | +0.003 | +0.018, -1.1 | +0.022, -2.0 | -0.021, -3.4 | +0.014, -1.1 |
| plate 252 | -0.008 | +0.021 | +0.035 | -0.025 | +0.135 |
| plate 359 | -0.021 | +0.011 | +0.016 | -0.012 | +0.097 |
| rms rise / U_b | | **0.029 / 2.0** | 0.033 / 2.4 | 0.197 / 11.2 | 0.068 / 2.9 |

Channel 150 is now solved (starter, guard clear). F7b and F1b are a tie against a scatter of 0.017; F7b loses channel 109 and gains in the pipes.

**Evenness (question 3).** -ln(l/l_5186) at y+ 5, 7, 10, 15, 20, 30, 40:

| flow | F7b | measured |
|---|---|---|
| channel 109 | .22 .24 .27 .30 .29 .26 .20 | .34 .33 .33 .34 .34 .33 .36 |
| channel 150 | .15 .16 .18 .20 .20 .17 .14 | .22 .21 .20 .20 .20 .19 .22 |
| pipe 181 (F1b) | .24 .26 .29 .32 .32 .28 .22 | .26 .25 .25 .25 .24 .22 .23 |

**Where it breaks and why:** above y+ 30, and in level at channel 109. F7b's share there is -0.455 where the data's is -0.50 to -0.61, so the length is too long throughout. And the data's own share is not perfectly flat: -0.55, -0.50, -0.52, -0.61 at y+ 10, 20, 30, 40, and -0.91 at 60. A constant g misses that bend. The assumption that fails is "every page under y_o gets the whole share and no other": the share starts to grow before the page is reached.

**Pipe against channel, plate (question 4).** Pipe: only the area ratio a(y_o)/a(min(y, y_o)) (without it the pipe equals the channel: F7 rise +0.046 at 181 against +0.117). Plate: the stress at y+ 40 is 0.94 to 0.97, so g is near 1; F counted from y_o leaves nothing else.

## 6. The common thought experiments (question 1 to all)

| law | E1 | E2 | E3 y+ 15 | E3 y+ 25 |
|---|---|---|---|---|
| **F7b** (= F7 in a channel) | -0.001 | +0.166 | +0.055 | +0.068 |
| F1b | -0.001 | +1.261 | +0.127 | +0.159 |
| F2 (lean, reach 50) | +0.160 | +0.356 | +0.033 | +0.050 |
| minus its idea (g = 1) | +0.005 | -0.457 | 0 | 0 |
| Cess | +0.302 | -0.160 | 0 | 0 |
| starter's control | +0.017 | -0.237 | 0 | 0 |

- **E1** (stress flat to h/2): the page forms say nothing changes. A y/h length says +0.3.
- **E2** (stress gone at h/2 = 70): F1b's page sits on zero stress and the layer goes laminar (+1.26). That is a failure of the old form on its face; F7b gives +0.17.
- **Surprising prediction, restated for F7b:** in E3 the shear at y+ 15 rises by ln 0.055 (0.03 to 0.13 over the forms of mine that give any rise), with the stress there unchanged.

## 7. Zero wall stress, thin cylinder, rising stress (question 6)

- **Zero wall stress:** y_o = (40^2 nu^2/P)^(1/3), u_b = sqrt of the largest stress up to max(y, y_o), g = 1, Stratford's U = 2 sqrt(P y)/kappa beyond y_o. No new number.
- **Stress rising outward:** g = 1 and y+ is taken with u_b, larger than the wall's: the near-wall length is **longer**, more so with a stronger pressure rise. The sign agrees with the archive fact.
- **Thin cylinder** (stress R/(R+y), area 1 + y/R; pointwise, nothing set on it). F7b: g = R/(R+y). -ln(l/l_5186) at y+ 15, 20, 30: R 21: 0.17, 0.24, 0.37; R 43: 0.09, 0.14, 0.22. F1b: -0.05 to -0.02, no shortening. The judged reading (about the channel at 182, probably 0.1 to 0.15 shorter than high Re) sits nearer F7b, with R 21 at y+ 30 too short. I had seen these in the same run in which I chose F7b over F1b; the choice rests on the flow table and the linearity, but it was not made blind.

## 8. Forms and fates, both rounds

| form | share | fate |
|---|---|---|
| F1 page 70, sqrt | sqrt(tau(70)) | kept; pipes' rise low |
| F1a per wall area | | kept; pipes' rise about twice |
| F1b per receiving area | | kept; E2 goes laminar |
| F1s page 70, linear | | poor |
| F2 lean integral, reach 50 | | kept; channel rise high (+0.208 at 109 in this version's run, starter) |
| F3 spine, both ways | | fails channel 109 |
| F1b-D2, C1, F1m, F1b-x | | dropped (first card) |
| F4 sorted | | sketch |
| F7 page 40, linear | tau(40) | kept; pipes' rise low |
| **F7b** per receiving area | | **handed in** |
| F8, F8b: **borrowed from Kwame**, the wall's stress slope | 1 + 40 tau'(0), with and without area | best rms (F8b: 0.026, 2.0%; plate -0.03, -0.02), but no page, E3 gives 0, and g = 0 on a cylinder thinner than 40: kept beside, not handed in |

Count: 15 forms (the 11 of the first card, F7, F7b, F8, F8b), of which 4 dropped and 1 sketch; controls C0, F0, F0b.

## 9. What would kill what

- **F7b:** E3 with a rise at y+ 15 below 0.02 or above 0.10; E1 with a change above 0.03; a pipe and channel at equal stress near 181 whose eddy viscosities at y+ 20 differ by less than 5% (F7b: 13%).
- **F1b:** E2 not going towards laminar.
- **The core (crease held from outside):** snapshots with no correlation between page heights at y+ 10 and 40 at low Re; or correlation that does not fall when the outer page's stress is cut. My own table in section 2 already counts against "one share" for the surfaces.
- **The one-length reading:** a flow where 1 + length x slope(at the wall) and a reading at y+ 40 differ (E3) coming out at zero rise kills every "at a distance" law in this round, mine included.

## 10. Register, files, slips

- **Formula x condition comparisons with data:** this round 112 in the committed run, about 270 with the earlier run and the exploratory crease tables; first round about 700 (reconstructed, not counted then). Nearly all of the first round's choices were made after sight.
- **Solves this round:** through `starter.py` only, as printed by it; the two plates are pointwise evaluations outside it (22 in the run), since the starter has no plate.
- **Read:** second_round.md, starter.py, the added packet text, librarian batches 4 and 5, parts of the lent-from-above and deductible cards, a few lines of the passengers and rest-places cards found by search.
- **Slips:** none new that I know of. No data-only or closed condition was evaluated. The thin-cylinder comparison used only the packet's own wording.

## Questions

- **Librarian:** any snapshot set or two-point correlation of u at y+ 10 and 40 below Re_tau 200?
- **Kwame:** your key and my page agree on every free flow to first order. E3 separates us (yours 0, mine +0.055). Do you agree that is the test?
- **Noemi, Mateo:** what length does your weight's mean height give? If it is 40 to 60 we are, in a channel, one law.
- **Maya:** I would stop asking each card for its number and ask the round for the one length, with E3 as the thing to simulate first.
