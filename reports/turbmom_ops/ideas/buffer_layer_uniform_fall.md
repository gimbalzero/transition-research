# At low Reynolds number the near-wall length does not follow the local stress

Status: an observation from published simulations, **judged UPHELD WITH LIMITS** (`judge/v2_low_re_audit.md`, second part; this page is corrected
to it). Screen-grade. No model, no fit. It was found while looking for something else
([page](v2_low_re_damping.md)), so it is a reading and not the outcome of a test.
[Script](../b1d/screens/buffer_uniform_fall.py), [output](../b1d/screens/buffer_uniform_fall_output.txt).

## The quantity

l = (−uv)^½/(dU/dy) in wall units, and f = −ln(l / l_ref) at the same y⁺, with l_ref from the channel at Re_τ 5200. f is about the fraction by
which the length has fallen.

| y⁺ | 5 | 10 | 20 | 30 | 40 | mean | spread over height |
|---|---|---|---|---|---|---|---|
| channel, Re_τ 109 | 0.33 | 0.33 | 0.34 | 0.33 | 0.36 | 0.34 | 0.10 |
| channel, 150 | 0.21 | 0.20 | 0.19 | 0.19 | 0.22 | 0.20 | 0.15 |
| pipe, 181 | 0.26 | 0.25 | 0.24 | 0.22 | 0.23 | 0.24 | 0.17 |
| pipe, 361 | 0.11 | 0.10 | 0.08 | 0.07 | 0.08 | 0.09 | 0.41 |
| pipe, 550 | 0.07 | 0.06 | 0.05 | 0.04 | 0.04 | 0.05 | 0.63 |
| pipe, 1000 | 0.04 | 0.03 | 0.02 | 0.01 | 0.01 | 0.02 | 1.02 |
| channel, 1000 | 0.03 | 0.02 | 0.01 | 0.01 | 0.01 | 0.02 | 1.21 |
| boundary layer, 252 | 0.03 | 0.00 | −0.02 | 0.00 | 0.06 | 0.01 | – |
| boundary layer, 359 | 0.01 | −0.01 | −0.03 | −0.02 | 0.00 | −0.01 | – |

Spread: largest minus smallest over the mean, seven heights. If l followed any power of the local stress, the spread would be about 2 in every channel
and pipe, with f growing eightfold from y⁺ 5 to 40.

## What it shows

What may be claimed, in the judge's words:

> In channels and pipes at Re_τ of about 180 and below, the mixing length at fixed y⁺ is shorter than at high Re_τ by nearly the same factor from
> y⁺ 5 to 40. No power of the local stress gives this, and the zero-pressure-gradient layer at Re_τ 252 and above doesn't show it.

- The spread over height is 10 to 19%, with two more channels the judge added (Lee & Moser at 182: 0.18, 0.17, 0.15, 0.15, 0.17 at y⁺ 5, 10, 20, 30, 40).
- **A pipe and a channel at equal stress differ.** At Re_τ about 181 the stress is the same at every height, yet the pipe falls 1.35 to 1.7 times as much. So one
  stress for the buffer layer is not the full description, not even below 180.
- The mean pressure gradient is twice as large in the pipe, but it can't act by itself: at constant density it appears in no equation for the
  fluctuations, only through the mean velocity. What is left is geometry, the converging wall.

**Withdrawn.** "Fades with height above Re_τ 180": that comes largely from the reference. Divided by the boundary layer at 1272 the fall is about uniform
at every Re_τ. Neither "uniform" nor "fading" above 180 is established. "32 to 47 over Re_τ at y⁺ 5 in every channel and pipe": other channels give 24 to 30.

## Pipe and channel at equal stress

**Judged UPHELD WITH LIMITS** (`judge/v2_low_re_audit.md`, third part). My first statement was worded too widely and is
withdrawn. What may be claimed, in the judge's words:

> Near Re_tau 181 the mixing length over y+ 5 to 40 is about 4 to 8% shorter in a pipe than in a channel at equal stress. A rule with one solution that uses only wall distance, viscosity, half-width, stress and wall-normal derivatives of U can't be exact in both.

*What the data show.* Near Re_τ 181, at constant density and the same total stress at every wall distance, the mixing length over y⁺ 5 to 40 is **about 4 to 8% shorter
in a pipe than in a plane channel**. The judge added Hoyas & Jiménez 186 and Pirozzoli et al. 2021, which I had left out: all nine pairs have the same sign at every
height, by at least 2.2%. The size at a single height isn't resolved: codes for one geometry differ by up to 4.7% there.

*Conditions for the argument about rules.*
- Constant density, smooth wall, fully developed, equal Re_τ, so equal τ̂ = 1 − y⁺/Re_τ.
- The rule uses neither the radius, nor the pressure gradient as an input, nor transport across the layer. Rules with the bulk or centre velocity, or a Laplacian
  of U, aren't covered either.
- **The rule has one solution, and the mean shear is solved for, not given. This condition carries the argument.** With the simulated shear as input,
  l = (τ̂ − S)^½/S is exact in both flows, and it uses only stress and shear.

*What it does not show.* It is shown near Re_τ 181 only. A rule without geometry could miss each flow by just 2 to 4% in length. So this is a requirement on an exact rule,
not a proof that any benchmark row fails.

*Why it follows.* With the same τ̂(y⁺) and the same l(y⁺; …), S + l²S² = τ̂ is the same equation in both flows.

*Data* ([script](../b1d/screens/pipe_against_channel.py), [output](../b1d/screens/pipe_against_channel_output.txt)): my four pairs, no reference flow needed. The codes are not four independent ones: Xiao, Pirozzoli and Bernardini are one
group, and its two pipes share a solver. 1 − l_pipe/l_channel, %:

| Pipe / channel | y⁺ 5 | 10 | 20 | 30 | 40 | mean |
|---|---|---|---|---|---|---|
| El Khoury et al. 2013 / Lee & Moser 2015 | 7.7 | 7.9 | 7.9 | 6.9 | 5.8 | 7.3 |
| El Khoury / Bernardini et al. 2014 | 5.0 | 5.1 | 6.0 | 6.8 | 7.7 | 6.2 |
| Xiao et al. 2024, no rotation / Lee & Moser | 10.0 | 10.4 | 8.0 | 4.5 | 5.2 | 7.2 |
| Xiao / Bernardini | 7.3 | 7.7 | 6.1 | 4.4 | 7.1 | 6.1 |
| *scatter:* the two pipes | −2.5 | −2.8 | −0.1 | 2.5 | 0.7 | 0.1 |
| *scatter:* the two channels | 2.9 | 2.9 | 2.0 | 0.1 | −2.1 | 1.1 |

- In these four pairs the difference is 6.1 to 7.3% in the mean. The judge's nine pairs widen that to about 4 to 8%.
- At Re_τ about 550 it is 1.4% and at 1000 0.4%, one pair each. That is no larger than the scatter seen at 181, so **nothing is claimed there.**
- Averaged over y⁺ 5 to 40 the pipe falls 1.4 to 1.5 times as much as the channel, by this script.
- I first read two columns of the Xiao file the wrong way round; the output was plainly impossible and was corrected before this table was made.
- Version 1 is not contradicted by this: it has (r/r_w)^q. But that factor grows with height (about 1% at y⁺ 5 and 4% at 20), and the measured difference doesn't.

## Uncertainty

- Reference: against the channel at Re_τ 1000 the spreads are 0.16, 0.20, 0.09, 0.20, 0.33 and 0.55 for the first six rows. The sizes at Re_τ 361
  and above depend on the reference.
- Taking −uv from the total-stress balance instead of the table moves the mean by at most 0.002.
- The boundary layer's scatter, 0.03, is as large as f itself at Re_τ 1000. Those two rows carry little weight.
- No error bars from the sources were used. The channels at 109 and 150 are one laboratory's, the pipes one group's.
- At Re_τ 109, y⁺ 40 is already 0.37 of the half gap, so the outer flow may matter there.

## What would refute it

- A second simulation of a channel or pipe at Re_τ 80 to 180 where f grows by more than half from y⁺ 5 to 40.
- **Plane Couette flow, line written before anyone looks.** One simulation at Re_τ 100 to 150 that is not a row; mean f over y⁺ 5 to 15 against channel Re_τ 5200.
  At most 0.05: falling stress is needed for the fall. At least 0.10: it is not, and "no power of the local stress" stops being about stress at all.
  Between: undecided. Channels at 109 and 150 have 0.33 and 0.20.
- A boundary layer without pressure gradient at Re_τ below 250 with a fall as large as a channel's.

## Known before

The coordinator's prior-art search (short) found no published test of a common stress against the local one. Kays 1971 says that damping by local stress has
the right trend and too weak an effect, which agrees with this page. Cebeci 1970 takes the stress at y⁺ 11.8 in the damping; that is a model, not such a test.

## Plane Couette flow: reading S-COUETTE-1

[Script](../b1d/screens/couette_low_re_length.py), pushed before any number of the files was read. It holds the exact definition, the line as first written, and
what the rolls can do. Deciding case: Avsarkisov et al. 2014, JFM 751, R1, Re_τ 125
([file](https://www.fdy.tu-darmstadt.de/media/fachgebiet_fdy/dns_daten/Couette_Retau125_data.txt), kept local). The planned check against the Kawamura laboratory's Re_τ 126 can't be made: the site
resets the connection from here.

**Judged UPHELD WITH LIMITS** (`judge/v2_low_re_audit.md`, last part). What may be claimed, in the judge's words:

> In plane Couette flow at Re_tau 93 to 260 the near-wall mixing length over y+ 5 to 15 shows no low-Reynolds-number fall, unlike channels and pipes. Low Re_tau alone, or y/h alone, therefore can't be its cause; a stress that falls across the layer, or what comes with it, is needed.

**Outcome by the line: no fall** (at most 0.05) ([output](../b1d/screens/couette_low_re_length_output.txt); script committed and pushed at 9a92cd2
before the run). f is −ln(l/l_ref), negative where the length is longer. The file named 125 runs to y⁺ 263 across the gap, so its half-gap Re_τ is about 132.
The line's words "falling stress is needed" say more than one flow can show; see below.

| y⁺ | 5 | 10 | 15 | 20 | 30 | 40 | mean 5 to 15 | mean 5 to 40 |
|---|---|---|---|---|---|---|---|---|
| **Couette 125** (decides; limit 0.05) | −0.01 | −0.02 | −0.03 | −0.04 | −0.03 | −0.02 | **−0.02** | −0.03 |
| Couette 180, same group | −0.00 | −0.01 | −0.02 | −0.03 | −0.03 | −0.02 | −0.01 | −0.02 |
| Couette 250, same group | −0.00 | −0.01 | −0.02 | −0.02 | −0.02 | −0.02 | −0.01 | −0.02 |
| Couette 171, Pirozzoli et al. 2014 | −0.01 | −0.02 | −0.03 | −0.03 | −0.03 | −0.03 | −0.02 | −0.03 |
| Couette 260, Pirozzoli et al. 2014 | −0.02 | −0.02 | −0.02 | −0.03 | −0.02 | −0.02 | −0.02 | −0.02 |
| *channel 109 / 150, for comparison* | 0.33 / 0.21 | 0.33 / 0.20 | 0.34 / 0.20 | 0.34 / 0.19 | 0.33 / 0.19 | 0.36 / 0.22 | | |

- **No trend with Re_τ:** f(125) − f(250) is −0.01, where a fall by Re_τ alone would give about +0.10 to +0.15. A second code agrees, and so does the wider range.
- **Rolls are very unlikely to hide a fall of 0.10.** I put their direct stress over y⁺ 5 to 15 at up to about 0.03 before looking. By the judge's estimate hiding 0.10 needs them to
  carry about 4% of the wall stress at y⁺ 10, or to vary the friction velocity across the span by more than 20% rms. These are estimates, not measured roll
  stresses, and a fall of about 0.05 can't be excluded as firmly. Above y⁺ 15 rolls could hide more.
- **What differs besides low Re_τ.** Couette flow has no falling stress and no pressure gradient. It also has no zero-stress centre, it has shear and production at
  mid-gap, it has large rolls, and a wall moves. **The reading does not say which of these removes the fall. In particular it doesn't show that the stress
  gradient near the wall acts.**
- **What it excludes:** a factor of y⁺ and Re_τ alone, or of y/h alone. Combined with something that differs between the flows, such a factor stays open.
- **Scope:** the judge added Lee & Moser's Couette flow at Re_τ 93, 219 and 500, with the same result in both box sizes: three groups, Re_τ 93 to 500. What is excluded holds for Re_τ of about
  93 to 180, where channels and pipes do fall.
- The line came first and could have failed. Version 1 predicts the same for Couette flow, so this favours no form.

## Stress line or pressure gradient: reading S-FACTOR-1

[Script](../b1d/screens/pipe_channel_factor.py), with what counts as which, pushed before it was run. **After the fact:** the falls near Re_τ 181 and the ratio 1.35 to 1.7 were already seen;
they suggest about 1.3 to 1.4. Let f be such that the pipe's fall at Re_τ equals the channel's at Re_τ/f. f = 1: the stress line decides. f = 2: p⁺ does.

**What the equations say first.** The balance is dP/dx = (1/r) d(rτ)/dr. In a plane parallel flow that is the slope of the stress, so no plane parallel flow with constant density can separate
the two. In the pipe half of dP/dx is the slope and half is τ/r, which is geometry. That f measures how a converging wall counts is one
reading; it may as well be curvature, confinement or the core.

**Judged UPHELD WITH LIMITS** (`judge/v2_low_re_audit.md`, last part). What may be claimed, in the judge's words:

> Near Re_tau 181 the near-wall mixing length falls more in a pipe than in a channel at equal stress, but less than if the pressure gradient alone set it; the fall matches a channel's at a Re_tau about 1.1 to 1.35 times lower, so the cross-section's geometry matters.

**Outcome by the line: between** ([output](../b1d/screens/pipe_channel_factor_output.txt); script and ranges committed at 59269d1; two faults in reading files were then fixed before
anything was printed). After the judge: **p⁺ alone is out; the stress slope alone is disfavoured, not cleanly out.**

| Pipe | Channel | f | interval, source error 4.7% in length | reads as |
|---|---|---|---|---|
| El Khoury 181 | Iwamoto 109 to 150 | 1.33 | 1.15 to 1.48 | between |
| Xiao, no rotation, 180 | Iwamoto | 1.32 | 1.14 to 1.47 | between |
| Pirozzoli 2021, 182 | Iwamoto | 1.25 | 1.05 to 1.41 | between |
| El Khoury 361 | three groups | 1.26 to 1.34 | 0.68 to 1.80 | 2 excluded, 1 not |
| three pipes, 495 to 550 | three groups | 1.22 to 1.50 | below 1 to about 2.2 | mostly can't tell |

The table is against channel 5200. With the boundary layer at 1272 as reference f moves by at most 0.05 and the outcome is the same.

- **p⁺ alone (f = 2) is out** at Re_τ 181 and 361. The judge adds at 361: three other channels at 180 exceed that pipe's fall by 0.071 to 0.090, where 0.047 is allowed.
- **The stress slope alone (f = 1) is disfavoured, not cleanly out.** Compared directly at 181, without f, eight of the judge's nine pairs differ by more than 0.047 (0.051 to 0.080);
  Pirozzoli against Bernardini doesn't (0.038). So it isn't one laboratory's result, but it is not shown by every pair.
- **No constant f of 1.3 may be claimed.** The values at 181 lean on Iwamoto's channels; with the other channels scaled by Re_τ^−1.6 f is 1.13 to 1.30 (judge).
- Nothing is claimed about f = 1 at Re_τ 361 and above.
- **f does not name a cause.** Pipe and channel share more than the stress line, the zero-stress centre for one, and a converging wall changes more than p⁺.
- A rule that uses slope **and** pressure gradient carries τ/r without saying so, and isn't excluded. None is proposed here.
- *Pirozzoli 2021:* −uv is the file's own stress, and its Re_τ, 182.2, comes from a straight-line fit to the total stress. The file states 180.3, which gives f = 1.24.

**Which flows could separate them later.** None that is plane and parallel (see above). I first named sliding Couette flow between cylinders and a boundary layer along a thin cylinder.
*Withdrawn as a clean test:* without a pressure gradient d(rτ)/dr = 0 near the wall, so the slope there is itself −τ/r. They separate p⁺ from the rest, which is already
settled, but not the slope from the geometry. **I know of no flow that isolates the slope.**
