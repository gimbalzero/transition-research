# Where the missing length at y⁺ 60 to 100 comes from (version 2, paper only)

Status: **in work, not judged.** No fit, no solve of any law. Data reductions only. Branch base 7dc1603e.
Wall units throughout; S = dU⁺/dy⁺, β = y⁺S, l = √(−uv)/S, τ̂ = 1 − y/h.

## 1. The target: rule, written before the bands were computed

**Not blind.** I had seen the judge's table of line 15a for every source and the misses of all six models
([audit](../judge/f_omega_audit.md)). The rule below is therefore argued from SPEC section 5 alone, and every choice
that could be bent is given with its alternative in the log. No model value is read by the script.

1. **Quantity.** Primary: **Q1 = mean of β over y⁺ 60 to 100.** It is one measured number, with no κ, no power of τ̂
   and no log layer in it. Secondary: Q1d = the smallest β between y⁺ 40 and 150, and **Q2 = Q1 over the mean of β in
   the same profile's own log layer, minus 1** (y⁺ 200 to 0.1 Re_τ, only where Re_τ ≥ 3000, so the window has at least
   a factor 1.5). Q3 = the old 15a with κ 0.401, for the link to earlier pages.
2. **Sets.** Every held profile with Re_τ ≥ 900, so that y⁺ 100 lies below y/h 0.11. Lower ones are printed, not used.
3. **Slope.** The source's own dU/dy where printed; otherwise the derivative of a cubic spline through U.
4. **Band, per flow** (SPEC section 5). Centre: channel, Lee & Moser; pipe, El Khoury; Couette, Hoyas & Oberlack;
   boundary layer, Sillero. a = the source's stated uncertainty, if any. b = the largest difference to an independent
   source of **the same flow**, within 2% in Re_τ or interpolated in ln Re_τ inside its span. c = the largest difference
   to the source's own second route, S from total stress minus −uv, where total stress is known exactly.
   The judge found that route poor (a small error of stress over a small S). It is still printed, and the band is given
   with and without it.
5. **The two outlying sets (Pirozzoli 2023 open channel, 2024 pipe) stay in.** Rule 8 has no ground for leaving out an
   independent source because it disagrees, and no fault in them has been shown. By point 4 the pipe set widens the
   *pipe* band. The open channel is another flow than the plane channel, so by the SPEC's words it sets no part b for it.
   Because the quantity should be nearly the same in all flows at high Re_τ, a **wide band over all flows, outliers in**,
   is printed too. Only a miss outside the wide band is called a miss without qualification.
6. **When the target is gone.** If the wide band, on Q2, reaches 0 (no excess over the own log layer), or if the wide
   band on Q1 is wide enough to hold the plain log law with the profile's own κ, the job stops here.
7. **Added before the file was opened: is the pipe's offset a grid effect?** The same group publishes its Re_τ 1132 pipe
   with twice the radial points (328 instead of 164) and with 30R and 45R length, CC BY 4.0. Reading: if halving the
   radial spacing moves Q1 by at least half of the distance to El Khoury's value (interpolated to the same Re_τ), the offset is a grid effect
   and Q1 of the coarse series is not used as a band of the pipe. If it moves by less than a quarter, the grid is not
   the cause and point 5 stands. In between: undecided, point 5 stands. The length runs show the sampling scatter.
