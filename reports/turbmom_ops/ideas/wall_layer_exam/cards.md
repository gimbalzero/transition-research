# Three cards on the layer next to a smooth wall

For examiners. No authors, no history. One or more may be a control; the key is kept outside the repository, sha256 `071966fc3ee0cc07f896078468e0b614c82b119c9edc49afe60032ce9475f270`.
Facts and exact statements: [the brief](../brief_wall_layer.md). Wall units; r_w the wall's radius (infinite if flat), r the radius at the point, y the distance; τ the total stress over the wall stress; S = dU/dy; l = √(−⟨uv⟩)/S. Given l and τ, S solves S + l²S² = τ.

## Card P
**Core.** The motion that carries momentum near the wall started farther out and keeps the strength it had there.
**Form.** l = l₀(y) √τ(max(y, H)), H = 53. l₀ is the length at constant stress, taken from the channel at Re_τ 5186.
**Constant.** H, fitted on the rise of the shear in channels at Re_τ 109 to 550.
**Says.** An even shortening of l below H. No difference between pipe and channel at equal stress.
**Surprise.** Changing the stress only below y⁺ 40, with τ(53) held, leaves l there unchanged.

## Card Q
**Core.** Momentum carriers respond to the shear averaged over their reach, to both sides, not to the shear at the point.
**Form.** √(−⟨uv⟩) = κ D M √τ, D = 1 − exp(−y√τ/A), M − c² y d/dy( y dM/dy ) = y S. κ about 0.39, A about 24, c about 0.62.
**Constants.** Three, fitted on the channel at Re_τ 5186, y⁺ 30 to 200.
**Says.** l/y passes a maximum near y⁺ 80 and falls again at constant stress. Conditions at the wall and far out aren't stated.
**Surprise.** Where the shear changes abruptly with height, l changes on both sides of the place.

## Card R
**Core.** Motion too close to the wall to live on its own is the foot of the lowest eddy that can.
**Form.** l = κ y (r*/r_w)^q min(τ*^p, 1) [1 − exp(−y√τ*/A)]. Starred values are taken at y* = max(y, y_e); y_e is the smallest y with y√τ = min(A, its largest value). κ 0.401, p 0.639, q 0.352, A 24.9.
**Constants.** κ, p on channels, q on pipes, A on two channels at high Re_τ.
**Says.** An even shortening below y_e, more in a pipe than in a channel.
**Surprise.** Below Re_τ about 65 no height lets an eddy live on its own.
