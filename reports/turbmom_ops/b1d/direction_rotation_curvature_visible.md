# Weak rotation against weak curvature: could a factor of 2 in the slope be seen?

*Nadia, for Clara and Ada, 2026-12-23. The question before the comparison in [direction_rotation_curvature.md](direction_rotation_curvature.md).* [Script](screens/weak_slope_visible.py), [output](screens/weak_slope_visible.txt). Rates, curvature parameters, strains and errors only; no slope formed. Not judged.

## Verdict: it could not, with the data we hold

**The rotating data have no weak case.** The curved ones do, and they alone could fix their slope well enough. There is nothing to compare it with.

## The one line of algebra

Curved shear, `U(r)` along the stream, against a shear `S` in a frame turning at Ω, production terms only: the groups `dU/dr + U/r` and `2U/r` stand where `S(1 + R)` and `S R` stand. So

    S = dU/dr - U/r,     R = 2 (U/r)/S = 2s/(1 - s),     B = R(1 + R) = 2s(1 + s)/(1 - s)²,     s = (U/r)/(dU/dr)

R > 0 stabilises. *Not checked by a second person; Rosa's algebra should confirm it.*

## Every case, for the trial law length = plain value x (1 - βB)

| Case | R | B | size of βB, β 2 to 5 | weak? (at most 0.3) |
|---|---|---|---|---|
| curved A, B (s ±0.03) | +0.06, -0.06 | +0.07, -0.06 | 0.11 to 0.33 | **yes,** nearly to β 5 |
| curved C, D (±0.08) | +0.17, -0.15 | +0.20, -0.13 | 0.25 to 1.0 | D for β 2; otherwise no |
| curved F (-0.15) | -0.26 | -0.19 | 0.39 to 0.96 | no |
| curved E (+0.18) | +0.44 | +0.63 | 1.3 to 3.2 | no: past zero |
| **rotation -1/2** | -0.50 | **-0.25, the lowest B there is** | 0.50 to 1.25 | **no** |
| rotation -1 | -1 | **0** | 0 | no effect: tests whether B is the right variable, not the slope |
| rotation +1/2 and -3/2 | | +0.75 | 1.5 to 3.8 | no: past zero |

**Clara's worry is right on both counts.**

## Why -1/2 can't give the slope
- It isn't noise. Against an error of about 5% an effect of 50 to 125% is plain to see.
- **It is the curve.** Give the law a square term of ordinary size, `1 - βB + c(βB)²` with c anywhere between -1 and +1. The slope read at -1/2 is then between 0.5 and 1.5 times the true one for β = 2; for β = 5 even its sign isn't fixed. That is a factor of 3 or more from a term nobody knows, and we want to see a factor of 2.
- **The trial law itself breaks there.** If the length is measured as `√(-uv/k)`, it can't grow by more than about 1.8, since the shear stress can't exceed `k`. β = 5 asks for 2.25. Measured with the dissipation instead, S k/ε enters, and at -1/2 it is known only to 4 to 29%.

## What the growing and decaying does
- *Raw length:* it grows with the energy, so it must be divided by a scale of its own. That brings in `k` or ε, above.
- *Time:* the rotating runs last 6 to 14 shear times from an isotropic start; curved E and F have only 3.7 and 4.5 behind them and are at about 70 to 80% of their adjustment (with an assumed 3 shear times).
- *Shear number:* the rotating runs start at S k/ε = 18, fast shear. The curved flow's isn't in its README. If the response depends on it, the two flows differ for that reason alone, and nothing we hold can tell.

## The curved flow by itself
From the difference between the two bends, where a square term mostly drops out: A against B gives β to ±0.4, C against D to ±0.15 (plus up to 40% from a square term at β 5). So β = 2 and β = 4 could be told apart. The error of s from rounding is 15 to 18% in A and B, 5 to 8% in C and D.

**Nearest thing to a comparison, and why I wouldn't make it.** Curved F (B -0.19) lies close to rotation -1/2 (B -0.25). A law in B alone, whatever its shape, should give them nearly the same response; a doubled response to curvature would put F 25 to 40% higher. That is larger than the reading error. But it is one pair, F is unfinished, and the shear numbers differ in an unknown way.
A difference could then be blamed on any of the three, and agreement could be chance.

**What would answer it:** uniform shear with rotation at R of about ±0.05 to ±0.15, at a shear number like the curved flow's. We hold none.

## Errors used, and what I saw
- **The sources state no error for the stresses,** in neither README. ±0.01 on b₁₂ (about 0.15) is T-ID's choice for scatter within one paper: 3% in a length, 5% in a response. Brethouwer's reading error is below 0.01. Twice the error changes nothing in the verdict: the rotating side fails by its curve.
- **A slip:** while looking for the file's columns I printed the first three stations of HOM27B, stresses included. I haven't used them, and they are at the bend's start. I had also seen, on T-ID's pages, how laws fitted to plain shear answer to rotation, not these data.
