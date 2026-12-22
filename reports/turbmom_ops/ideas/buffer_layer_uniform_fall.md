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
