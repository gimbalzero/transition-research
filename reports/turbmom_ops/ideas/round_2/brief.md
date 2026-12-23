# Brief for the seeders of idea round 2: the layer next to a smooth wall

*Made from the direction lead's brief (`ideas/brief_wall_layer.md` on `claude/lead-direction`), without the lines that mention earlier proposals. It is pasted into each seeder's prompt; the seeders run in sessions without this repository.*

**The question.** Next to a smooth wall, what physical mechanism makes the mean shear RISE when the shear stress falls away from the wall faster? Explaining that (B) is a full answer; a mechanism that also gives the shape of the layer at constant stress (A) is welcome.

**Notation.** Wall units (friction velocity, viscosity). y+ distance from the wall; S+ = dU+/dy+ mean shear; -uv+ turbulent shear stress; Re_tau = half height or radius in wall units.
**Exact statements.**
1. S+ + (-uv+) = tau+. In a channel or pipe tau+ = 1 - y+/Re_tau; between plates sliding past each other tau+ = 1 everywhere. At equal Re_tau channel and pipe have the same stress at every height, but the pipe's pressure gradient is twice as large and its wall converges.
2. Mixing length l+ = sqrt(-uv+)/S+: a definition, not a model.
3. At a smooth wall -uv rises at least as fast as y^3.
4. Turbulent energy is produced at the rate -uv S. At constant stress that is largest where S+ = 1/2.
5. At constant density a mean pressure gradient appears in no equation for the fluctuations; it acts only through the mean velocity.
6. A mechanism may not depend on the observer's frame.

**A. Nearly constant stress (channel at Re_tau 5186).**
y+     5     10    15    20    30    40    60    80    100   150   200
S+     0.876 0.558 0.333 0.211 0.105 0.066 0.039 0.029 0.024 0.016 0.013
l+/y+  0.080 0.119 0.163 0.210 0.298 0.363 0.418 0.422 0.415 0.396 0.385
l+/y+ doesn't rise to its far value and stay: it passes a maximum near y+ 80 and comes down again. Several simulations show it; one group's newer pipe and open-channel data show much less.

**B. The same heights when the stress falls (low Re_tau).** Rise of S+ at fixed y+: mean of ln(S+/S+ at Re_tau 5186) over y+ 10 to 40. Simulations of one flow scatter by 0.017.
channel: Re_tau 109 +0.140; 150 +0.073; 182 to 186 +0.057; 543 to 550 about 0
pipe: 180 to 182 +0.110; 361 +0.034; 495 to 550 +0.016 to +0.021
flat plate without pressure gradient: 252 -0.004; 359 -0.018
- The stress falls and the shear rises. With a length that stayed the same, the shear would fall.
- At Re_tau of about 180 and below, l+ is shorter than at 5186 by nearly the same share at every height from y+ 5 to 40: by 0.34 (channel 109), 0.20 (channel 150), 0.24 (pipe 181), as -ln. No power of the stress at the point does that.
- Near Re_tau 181 the pipe's l+ is 4 to 8% shorter than the channel's, at equal stress at every height.
- At equal pressure gradient in wall units the pipe's shear rises less than the channel's; at equal Re_tau it rises more.
- Channel 186 against 2004: the wall-normal stress vv+ falls by 0.42 and -uv+ by 0.19 (in -ln, y+ 10 to 40). Pipe 181 against 1000: 0.45 and 0.21.

**Rules of the game.** No test that asks which flow it is. Few constants. The picture must have a meaning where the wall stress is zero, on a curved wall, and far from any wall, and it must make sense from a moving or turning point of view.
The numbers above are for reading: seeds are pictures, so evaluate and fit no formula on them.
