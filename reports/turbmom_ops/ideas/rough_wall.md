# Rough walls for `principle-c1`: derivation (draft)

## Screen S1, written before any run of this form

The form under test: the wall distance d of a rough wall is replaced by d + δ in the length and the damping,
with δ⁺ set by U⁺_smooth,CS(δ⁺) = ΔU⁺(k_s⁺). Here U_smooth,CS is the rule's own constant-stress smooth profile and
ΔU⁺ = ln(1 + e^(−κ(B_s − B0)) k_s⁺)/κ, B_s = 8.5.

**Question.** Does the rule's outer part leave that shift alone, so that ΔU⁺ in a finite channel is the input ΔU⁺?

**Cases** (channel; none has the (Re_τ, k_s⁺) of a benchmark row): (330, 22), (1500, 45), (2600, 130), (4000, 270),
(9000, 90), and one deliberately large roughness, (750, 150), k_s/h = 0.2.

**Measure.** e = [mean over 0.2 ≤ y/h ≤ 0.3 of U⁺_smooth − U⁺_rough] − ΔU⁺_input, smooth and rough both solved with
the rule at the same Re_τ.

**Fail line.** S1 fails if |e| > 0.10 on any case with k_s/h ≤ 1/15. The k_s/h = 0.2 case is reported only.
0.10 is a third of the 0.3 floor band. All numbers are screen-grade.
