# At low Reynolds number the near-wall length does not follow the local stress

Status: an observation from published simulations, screen-grade, not judged. No model, no fit. It was found while looking for something else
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

1. **No power of the local stress describes it.** f never grows with height the way the stress does. It is flat at low Re_τ and falls with height at high Re_τ.
2. **Up to Re_τ about 180 the fall is the same from y⁺ 5 to 40**, within 10 to 17% of itself.
3. **Above that it is not uniform.** It is largest near the wall and fades upwards. At y⁺ 5 it stays near 32 to 47 over Re_τ in every channel and pipe,
   about seven times the fall of the stress there. At y⁺ 40 it drops from 39 to 9 over Re_τ between Re_τ 109 and 1000.
4. **It is not low Re_τ as such.** The boundary layer without pressure gradient has no fall above its scatter, about 0.03 (0.06 at one height).

"One stress for the whole buffer layer" is therefore a fair summary only up to Re_τ about 180. My earlier messages said it without that limit.

## Uncertainty

- Reference: against the channel at Re_τ 1000 the spreads are 0.16, 0.20, 0.09, 0.20, 0.33 and 0.55 for the first six rows. The order stays, the
  sizes at Re_τ 361 and above don't.
- Taking −uv from the total-stress balance instead of the table moves the mean by at most 0.002.
- The boundary layer's scatter, 0.03, is as large as f itself at Re_τ 1000. Those two rows carry little weight.
- No error bars from the sources were used. The channels at 109 and 150 are one laboratory's, the pipes one group's.
- At Re_τ 109, y⁺ 40 is already 0.37 of the half gap, so the outer flow may matter there.

## What would refute it

- A second simulation of a channel or pipe at Re_τ 80 to 180 where f grows by more than half from y⁺ 5 to 40.
- A plane Couette flow at Re_τ 100 to 150 whose length falls by more than 10% over y⁺ 5 to 15: its stress doesn't fall, so point 4 says it shouldn't.
- A boundary layer without pressure gradient at Re_τ below 250 with a fall as large as a channel's.

## Known before

The coordinator's prior-art search (short) found no published test of a common stress against the local one. Kays 1971 says that damping by local stress has
the right trend and too weak an effect, which agrees with point 1. Cebeci 1970 takes the stress at y⁺ 11.8 in the damping; that is a model, not such a test.
