> **Coordinator's ruling, 2026-12-23 (note by Maya).** A law, form, control or "law minus its idea" column without a pipe term, run as a pipe at Re_tau 181, 550 or 1000, *was* the channel there: equations count, not names. For every such form on this card the smooth-channel rows near those numbers and their open-channel twins are calibration rows, for good. A term that is present but changes nothing doesn't count as a pipe term. A length chosen while looking at pipe data at those numbers gives the channel the same answer, so the channel there is no independent test of it.

# Card: the layer with rest places, second version

> **To be read first (coordinator's ruling, 2026-12-23; note by Maya).** Any law grown from this card carries the smooth-channel rows near 181 and their open-channel twins as calibration rows, for good. Reason: one evaluation of this law as a channel at Re_tau 181 (data only), compared with nothing; reported by the grower.

`GROWER REPORT  idea=rest_places  round=2` — Kwame. Screen grade. Beside the first card, which stands. Numbers: `rest_places_v2.py` (every channel and pipe solve through `starter.py`); older numbers: `rest_places.py`.

## 0. What the second round changed

- **The inversion does not repeat in the channel.** Share × Re_tau at y+ 5 is 49 to 50 (channels 109, 150), against 60 to 65 (four pipes). My first card said the slope beat the push. That is not settled: the data sit between.
- The carried form, solved in a round pipe, gives part of the pipe's extra shortening for free, with the right sign and too little of it.
- A thin cylinder is a **serious failure** of the wall-slope key.
- A heavier tail of rest lives (borrowed from Noemi) fits the pipes better; it does not mend the near-wall evenness.

## 1. Core (unchanged) and the complete law

The wall layer is a patchwork of busy places, which carry stress as at constant stress, and resting places, which carry none. A stress that falls away from the wall creates rests; they are born at the wall, live a while, and reach up as far as viscosity carries the news.

Wall units; `h` half height, radius or d99; `tau` total stress over wall stress.

```
g      = -d(tau)/dy+ at the nearest wall point          (channel 1/h, pipe 1/h, plate 0)
phi    = 1 - exp[ -max(g,0) * t * exp(-y+/sqrt(t)) ]    resting share
l      = min(0.4 y+, 0.14 h) * (1 - exp(-y+/A))         busy mixing length
Sb     :  Sb + (l Sb)^2 = tau
S+     = Sb + phi (tau - Sb) ;   -uv+ = tau - S+        channel and pipe: tau = 1 - y+/h
```

**Every number, counted honestly.** Set on channel 5186 friction: A = 27.82. Read from data: t = 100 (rest life). Chosen after sight of the free flows: the wall slope as key (over the local slope and the push); the length cap instead of Nikuradse's shape; exponential ages of rests; births per unit time exactly g. Chosen before: 0.4, 0.14. Assumed closure: resting stress zero, mean = weighted sum, nothing carried across the border (section 3).

## 2. Question 1: the inversion with the channel table

Share needed, times Re_tau (no law: busy shear = tau × shear at 5186, resting shear = tau):

| y+ | 5 | 7 | 10 | 15 | 20 | 30 | 40 |
|---|---|---|---|---|---|---|---|
| channel 109 | 50 | 42 | 31 | 20 | 13 | 7 | 6 |
| channel 150 | 49 | 40 | 27 | 16 | 11 | 5 | 5 |
| pipe 181 | 65 | 53 | 39 | 23 | 14 | 7 | 5 |
| pipe 361 | 60 | 46 | 30 | 16 | 10 | 5 | 4 |
| pipe 550 | 60 | 45 | 28 | 14 | 8 | 4 | 3 |
| pipe 999 | 60 | 43 | 26 | 12 | 7 | 3 | 2 |

(Channels from the two-digit table; taking -uv from the momentum balance instead gives 45 and 47 at y+ 5. Pipes recomputed from S and l; the first card's 66, 63, 64, 68 used -uv/stress directly and differ by this much.)

- **The channel does not give 65.** A slope key says channel = pipe; a push key says channel = half the pipe (about 32). It gives about 48: **between**, nearer the slope. Per unit slope the pipe needs 1.2 to 1.35 times the channel's share at y+ 5 to 10, less higher up. That is the measured 1.13 to 1.33.
- Part of the spread is saturation (a share near 0.45 cannot grow linearly): -ln(1-share) × Re_tau at y+ 5 is 67 and 59 (channels), 80, 66, 64, 62 (pipes). Better for the channels, worse for pipe 181.
- **4 to 8% of pipe length, in share** (at pipe 181): the pipe's share is 0.044 to 0.089 larger at y+ 5 and 0.03 to 0.06 at y+ 10, or 12 to 28% of the share at every height. So it is a modest, even change of the share, not a different picture.

## 3. Question 2: what a patchwork carries beyond the weighted sum

Exactly, for two kinds of place with shares 1-phi and phi, in a flow that is statistically the same along x:

  **-uv = (1-phi)(-uv)_busy + phi (-uv)_rest - phi (1-phi) (U_r - U_b)(V_r - V_b)**, with (1-phi) V_b + phi V_r = 0, so the last term is **- M (U_r - U_b)**, M = phi V_r.

M is the net volume flow of resting fluid through height y, fed by the net exchange E across the border: dM/dy = E(y) - (no other source in a steady state). The first card sets M = 0.

- U_r - U_b > 0 near the wall (a quiet place has steeper shear and is faster at a given height). So the term **raises** -uv, lowering the mean shear, if quiet places move wallward (V_r < 0), and lowers -uv if they move outward.
- To carry the deficit at y+ 40 in pipe 181 (share .018 short, i.e. .013 in stress) with U_r - U_b of 3 to 20 wall units, M must be +0.001 to +0.004 wall units, V_r of 0.1 to 0.4 at a share of .01. The size is possible. **The sign needed is quiet places that are both fast and rising**, counter-gradient, which I would not expect.
- Note that a rest front that grows upward and then ends moves no fluid: growth of a phase is not flow. So M can well be zero with a busy border.

**Answer:** the term is real and unclosed; it is not determined by shares; I can't claim the y+ 30 to 40 deficit for it. A simulation that sorts places should print U_r - U_b and V_r.

## 4. Question 3: the second clock

A rest of age a has depth sqrt(a). It ends when the sheared layer on top breaks up: depth × velocity difference across it (integral of tau - Sb) reaches a critical Re_c. **F6**: t = depth² at break-up.

- With life 100 at zero slope, **Re_c = 15.4**, a value one can believe for an inflexional layer, but I have not derived it; it replaces one number (t) by another.
- The slope enters only weakly: life 100 → 102 (slope 1/181), 104 (1/150), 106 (1/109). Longer rests at falling stress, **the seed's own claim**, come out with the right sign and are small. It raises B at 109 from +0.108 to +0.132.
- The depth grows as the busy profile lets the difference build, so the clock needs the busy law. It is not a second constant-free derivation of t.

## 5. Question 4: the border in a converging wall

- **Carried form in a round pipe (F5p).** The rest age equation (1/r) d(r dphi/dr)/dr = phi/t gives I0(r/sqrt t)/I0(h/sqrt t) instead of exp(-y/sqrt t): converging walls concentrate the news. No new number. Pipe length shorter than by F1s by 0.3, 0.6, 1.4, 1.6% at y+ 5, 10, 20, 30 at 181 (0.1 to 0.4% at 361). Right sign, **a tenth to a third of 4 to 8%**, and weakest at the wall where the inversion wants it most. Rise at pipe 181: +0.093 against F1s +0.083 and data +0.115.
- **Curvature of the border itself** (which phase grows at a bent front) would need a surface tension between busy and resting fluid. I have none, and I will not invent one.

## 6. Question 5: what a simulation must sort

Rival (fitted before, per Bea): one damped layer, length A/(1 + B dtau/dy). Cut wall-parallel planes at y+ 10 into windows (about 200 by 50 wall units), record window-averaged -uv/tau and S/tau, at channel Re_tau 150 and at a high-Re reference.

| | rests | one damped layer |
|---|---|---|
| excess share of near-laminar windows at y+ 10 (over the reference) | 0.18 to 0.25 | about 0 |
| upper tail (90th percentile) of window -uv/tau, ln ratio to reference | -0.1 or less | about -0.35 |
| windows of equal activity: ln ratio of l to reference | 0 | about -0.2 |

The second and third rows are estimates from the mean numbers, not from data. Every detector finds some quiet windows at high Re, so only the **difference** between the two Re counts.

## 7. Common questions

**Table 1: thought experiments**, mean ln(S/S of the same law at channel 5186), y+ 10 to 40; E3 against the law at channel 1400, at y+ 15 and 25. "off" = the law minus its idea (t = 0).

| | E1 (force outside h/2) | E2 (force within h/2) | E3 y+15, y+25 |
|---|---|---|---|
| off | +0.002 | -0.235 | 0.000, 0.000 |
| **F1s** | **-0.005** | **+0.073** | **0.000, 0.000** |
| F6 | -0.005 | +0.121 | 0.000, 0.000 |
| F8 | -0.010 | +0.238 | 0.000, 0.000 |

E3 is exactly zero: a dip away from the wall changes no wall slope. In E2 the rests do 0.31 of work (off → F1s).

**Table 2: free flows** (rise 10 to 40 | -ln l, 5 to 40 | U_b+). Channel data from the packet's table, pipe data recomputed from the files.

| | ch 109 | ch 150 | pipe 181 | pipe 361 | pipe 550 | pipe 999 |
|---|---|---|---|---|---|---|
| data | .141, .339 | .075, .206 | .115, .241 | .034, .089 | .017, .053 | .005, .025 |
| off | -.125, .007, 13.29 | -.092, .000, 14.37 | -.074, .000, 13.48 | -.034, .000, 15.69 | -.021, .000, 16.92 | -.010, .000, 18.57 |
| **F1s** | .108, .314, 15.11 | .092, .234, 15.90 | .083, .198, 14.70 | .050, .102, 16.44 | .034, .066, 17.45 | .018, .033, 18.88 |
| F6 | .132, .343, 15.29 | .106, .251, 16.01 | .094, .209, 14.78 | .053, .105, 16.46 | .035, .067, 17.46 | .018, .034, 18.88 |
| F8 (t 100) | .245, .438, 16.05 | stopped by guard | .186, .287, 15.41 | .109, .152, 16.98 | .074, .099, 17.86 | .039, .051, 19.13 |

Pipe U_b+ data: 14.64, 16.20, 17.27, 18.87. F1s: +0.4, +1.5, +1.0, 0.0%. Channel 109/150 friction: no data file here. Plate (first card, unchanged, no rests): U+ at y+ 100 is 16.88/16.85 and 16.99/16.51.

**Q2, where t comes from.** Not derived. Closest: F6, where t is the age at which the sheared top of a rest reaches Re_c ≈ 15. What has to be known: the distribution of lifetimes of quiet wall patches from a simulation at constant stress.

**Q3, evenness.** -ln l by height (5, 7, 10, 15, 20, 30, 40):

| | data | F1s |
|---|---|---|
| ch 109 | .34 .33 .33 .34 .34 .33 .36 | .31 .32 .36 .39 .37 .26 .19 |
| ch 150 | .22 .21 .20 .20 .20 .19 .22 | .23 .24 .27 .30 .29 .20 .12 |
| pipe 181 | .26 .25 .25 .25 .24 .22 .23 | .19 .20 .23 .25 .25 .17 .10 |
| pipe 361 | .11 .10 .09 .09 .08 .07 .08 | .09 .10 .12 .13 .13 .09 .05 |

It breaks above y+ 25 (too little), and there is a hump at y+ 15 to 20. The assumption that does it: **exponential ages with one viscous reach**, exp(-y/10), set against a busy shear that falls by ten from y+ 5 to 40. The mixture makes l out of two profiles that don't share a shape, so evenness is a coincidence to be tuned, not a property. This is a weakness of the core's arithmetic, not only of F1s.

**Borrowed element (from Noemi, the deductible): a heavy tail, index 5/2.** **F8**: rest lives Lomax(5/2) with mean t, so the reach is .64, .43, .21, .11, .064 at y+ 5, 10, 20, 30, 40 (exponential: .61, .37, .14, .05, .02). With t = 100 it overshoots. Refitted on the four pipes: F8 t = 74, pipe rms 0.022, channel 109 rise .118; F1s t = 103, rms 0.030, .119. F8 at 181 gives -ln l .14 .15 .18 .21 .23 .21 .18: it mends y+ 30 to 40 and loses y+ 5 to 10. **Fate: kept beside; not handed in** (one more borrowed number, and no gain in evenness).

**Q4, pipe against channel, and plate.** F1s: none (pipe = channel at equal stress and h); F5p: a tenth to a third of it. Plate: nothing, because the wall slope is zero. The inversion says a plate at 252 keeps share .05 at y+ 5 that the law does not have.

**Q6, words and signs.**
- *Stress rising outward.* F1s: no change from the busy law (max in g). **F1s± (new, beside):** let g keep its sign; then phi < 0, fewer rests than at constant stress, a longer length and a lower shear: tau = 1 + y/181 gives mean ln(S/S const) -0.19, where the busy law alone gives +0.066. The sign agrees with the archive fact (length longer); the size is untested. It says the constant-stress layer itself contains rests, which the inversion cannot see. It breaks down as g → -∞ (near separation), so F1s stays the one handed in.
- *Zero wall stress.* g in units of the wall stress diverges; rising stress: F1s gives phi = 0 and the busy law's own damping kills turbulence near the wall (bad). Falling: phi → 1.
- *Thin cylinder, tau = R/(R+y).* The wall slope is 1/R, so the law makes it rest: -ln(l/l const) at y+ 15, 20, 30 = 1.2, 1.1, 0.8 (R = 21) and 0.8, 0.7, 0.5 (R = 43); the carried form on the outside of the cylinder (F5c, K0) 1.0, 0.9, 0.6 and 0.7, 0.6, 0.4. The judged fact: within 0.1 to 0.15 of a channel at 182, itself shortened by about 0.2. **The law is wrong by about 0.4 to 1.0 in ln.** The push key (zero there) would be wrong by far less. Together with section 2: neither slope nor push; something between, and I have no derived "between". Nothing was set on this fact.
- *Far from walls.* Nothing.

**Q7, register.** About 260 form-times-condition comparisons over both rounds (counted roughly from the scripts, not logged one by one), plus 10 inversions.

## 8. Forms, both rounds

First card: F0, F1, F1f, **F1s**, F1p, F1s-N, F1s-L, F2, F2b, F3, F4, F5. New: **F1s±** (kept beside), **F5p** (carried, pipe; kept), **F5c** (carried, cylinder; kept, fails), **F6** (breaking clock; kept), **F8** (heavy tail; kept beside). **Count 17.** Dropped: F0, F1p (its fit; see section 2: push is not excluded as a part), F1s-N, F1s-L, F2.

## 9. Predictions that could fail

1. E1 (channel, h+ 140, force only beyond h/2): **rise 0.00 ± 0.03**, against about +0.08 uniformly forced at that h+.
2. E3 (dip at y+ 30 to 110, wall untouched): **0.000 ± 0.02** at y+ 15, where the page law gives 0.09.
3. The sorting test of section 6: excess quiet share at y+ 10, Re_tau 150: **0.22 ± 0.08**, with busy windows unchanged.

## 10. What would kill

- **Core:** quiet-window excess absent at low Re, or busy windows short by as much as the mean; or E1 keeping the channel's rise.
- **The wall-slope key:** already strained by the cylinder and by the channel-pipe ratio. A key that is zero on the plate, 1 in channel, 1.2 to 1.35 in pipe and well below 1 on a thin cylinder is what the next form needs.
- **F1s:** the hump in -ln l at y+ 15 to 20 and the deficit at 40 persisting with any reasonable busy law.
- **F6:** a lifetime of quiet patches independent of depth. **F8:** lifetimes with no tail beyond exponential.

## 11. QUESTIONS FOR THE LIBRARIAN
1. Does any file hold window-sorted or conditional data at two Reynolds numbers?
2. Has the age/reach equation (a screened diffusion from the wall) been tried in any form?
3. Anything on lifetimes of quiet wall patches in wall units?

## 12. To colleagues
- **Noemi:** I borrowed your tail; it helps at y+ 30 to 40 only. Your flat shortening with a floor: what would a floor mean for a rest, other than "no rest shallower than 40"? That would fill my missing even share.
- **Leila:** your emission and my slope bracket the channel/pipe ratio from two sides, and the cylinder is the case that separates us.
- **Viktor:** E3 is our cleanest difference.

## 13. Accounting
- **Read this round:** `second_round.md`, the packet's additions, `starter.py`, the other five cards. Not the librarian pages.
- **Solves:** 151 through the starter in the final run (the script's own count), and about as many again in earlier and stopped runs; a second code was not used this round (the first card's numbers were checked by one).
- **Slips:** the row guard stopped one outcome (F8, channel 150, near an annulus row's twin); no number from it was used or printed. Thin-cylinder figures are formula evaluations on a shape the packet states a fact about; no data opened. The first card's "about six runs" were unguarded only as it says there.
- `tools/check_repo.py`: run before the push.
