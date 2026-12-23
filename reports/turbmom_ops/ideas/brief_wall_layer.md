# Brief: a mechanism for the layer next to a smooth wall

*For inventors and seeders. Measured facts and exact limits only. Nothing here says what has been tried, by whom or how it went. Numbers: [script](../b1d/screens/wall_layer_facts.py), [output](../b1d/screens/wall_layer_facts_output.txt), and the sources named.*

## The question
*Changed 2026-12-23 after the first two inventors had answered:* explaining (B) alone is a full answer; one mechanism for both is wished for, not known to exist.
Give **a physical mechanism** for the facts below, for both sets if you can: the shape of the layer where the shear stress is constant (A), and how the same layer changes when the stress falls away from the wall (B).

## Notation and exact statements
Wall units (friction velocity, viscosity); y⁺ distance from the wall; S⁺ = dU⁺/dy⁺; −⟨uv⟩⁺ turbulent shear stress; Re_τ = half height or radius in wall units.
1. Momentum: S⁺ − ⟨uv⟩⁺ = τ⁺. In a channel or pipe τ⁺ = 1 − y⁺/Re_τ; in plane Couette flow τ⁺ = 1 everywhere. At equal Re_τ channel and pipe have the **same stress** at every height, but the pipe's pressure gradient is twice as large (2/Re_τ against 1/Re_τ) and its wall converges.
2. Mixing length l⁺ = √(−⟨uv⟩⁺)/S⁺. This is a definition, not a model.
3. At a smooth wall −⟨uv⟩ rises at least as fast as y³.
4. Turbulent energy is produced at the rate −⟨uv⟩S. At constant stress that is largest where S⁺ = ½, whatever the mechanism.
5. At constant density a mean pressure gradient appears in no equation for the fluctuations; it acts only through the mean velocity.
6. A mechanism may not depend on the observer's frame.

## A. Nearly constant stress (plane channel, Re_τ 5186, Lee & Moser 2015)
| y⁺ | 5 | 10 | 15 | 20 | 30 | 40 | 60 | 80 | 100 | 150 | 200 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| S⁺ | 0.876 | 0.558 | 0.333 | 0.211 | 0.105 | 0.066 | 0.039 | 0.029 | 0.024 | 0.016 | 0.013 |
| l⁺/y⁺ | 0.080 | 0.119 | 0.163 | 0.210 | 0.298 | 0.363 | 0.418 | **0.422** | 0.415 | 0.396 | 0.385 |
| y⁺S⁺ | 4.38 | 5.58 | 4.99 | 4.21 | 3.16 | 2.65 | 2.33 | **2.32** | 2.36 | 2.46 | 2.53 |

- **l⁺/y⁺ doesn't rise to its far value and stay: it passes a maximum near y⁺ 80 and comes down again.** The same shape appears at Re_τ 1000 and 2000. Boundary layers and Couette flow in several simulations show it too; one group's newer pipe and open-channel data show much less.

## B. The same heights when the stress falls (low Re_τ)
Rise of S⁺ at fixed y⁺: mean of ln(S⁺/S⁺ at Re_τ 5186) over y⁺ 10 to 40. Different simulations of one flow scatter by 0.017.

| Flow | Re_τ | rise of S⁺ | sources |
|---|---|---|---|
| channel | 109, 150 | +0.140, +0.073 | 1 laboratory |
| channel, *data only* | 182 to 186 | +0.057 | 3 |
| channel, *data only* | 543 to 550 | about 0 | 3 |
| pipe | 180 to 182 | +0.110 | 3 |
| pipe | 361 | +0.034 | 1 |
| pipe (495: *data only*) | 495 to 550 | +0.016 to +0.021 | 3 |
| flat plate, no pressure gradient | 252, 359 | −0.004, −0.018 | 1 |

- ***Data only* means: read these numbers, but evaluate and fit no formula of yours there,** not even by hand; the same holds for channels near Re_τ 934 to 1000, 2000 and 4180. They lie at the conditions of benchmark rows. Free for a formula: channel 109, 150 and 5186, the pipes at 181, 361 and 550 and the flat plate of this table. Anything solved enters `tools/b1d_row_guard.py` first, search points included.
- **The stress falls and the shear rises.** With a length that stayed the same, the shear would fall.
- At Re_τ of about 180 and below, l⁺ is shorter than at Re_τ 5186 **by nearly the same share at every height from y⁺ 5 to 40**: by 0.34 (channel 109), 0.20 (channel 150), 0.24 (pipe 181), as −ln. No power of the stress at the point does that.
- Near Re_τ 181 the pipe's l⁺ is 4 to 8% shorter than the channel's, at equal stress at every height.
- At equal pressure gradient in wall units the pipe's shear rises less than the channel's; at equal Re_τ it rises more.
- In the same comparison (channel 186 against 2004) the wall-normal stress ⟨v²⟩⁺ falls by 0.42 and −⟨uv⟩⁺ by 0.19, in −ln, over y⁺ 10 to 40. In the pipe (181 against 1000): 0.45 and 0.21.
- **May refute a proposal, may not shape one:** in plane Couette flow at Re_τ 93 to 260 the length over y⁺ 5 to 15 shows no such fall.

## What a proposal must say
1. The mechanism in plain words, then in an equation, and **which common assumption about wall layers it replaces**.
2. At least two forms of the same idea, built differently.
3. How it gives B, or A and B from one cause; which number is exact, which is assumed, which constant is left. Constants in a proposal are sketches: they don't go forward, and a surviving idea is fitted anew in a judged plan. They may be set only on the plane channel, the smooth pipe, the flat plate without pressure gradient, decaying or uniformly sheared turbulence.
4. What it says for a channel and a pipe at equal stress, and why nothing happens in the flat plate.
5. *Known trap:* a height or strength written in the wall's own units has no value where the wall stress is zero. Two proposals have died of it.
   No test that asks which flow it is. It must have a value where the wall stress is zero, on a curved wall, and far from any wall.
6. One surprising prediction that a simulation could contradict.
7. The nearest published idea you know, by name.
Say what you read, what you remember and what you guess. Don't declare your own idea dead or true: someone else tests it.
