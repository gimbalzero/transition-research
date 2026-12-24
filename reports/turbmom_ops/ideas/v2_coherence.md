# Two clocks under rotation: does coherence outlast its share of the energy loss?

2026-12-22. Paper only: nothing solved, no flow data read, no comparison made. Averages checked in [coherence_check.py](v2_rival_scripts/coherence_check.py).
It examines the suspicion in [v2_two_foundations.md](v2_two_foundations.md), section 4: that an eddy's coherence time falls, in units of `k/ε`, when the flow rotates.

## 0. Answer

- **The derivation does not support my suspicion.** In the triad closure of `v2_nonlinear_part.md` the time an eddy keeps its stress *is* the inverse of its loss rate.
  Rotation slows both by the same factor, so the ratio stays put.
- **"The loss slows while coherence is left alone" is not what that page derives.** Its assumption B2 sets the damping to 3/2 of the reduced loss rate, so the damping falls too. Leaving it alone is a different
  assumption, and even then it is the wrong clock for the stress (section 2). To take it as the stress's clock assumes the answer.
- **The test I proposed is withdrawn.** Two-time correlations at a fixed point measure sweeping and wave periods, not the scrambling that ends a stress.
- My belief in the suspicion drops from "the likeliest fault" to about 15%.

## 1. Three clocks, not two

| Clock | Definition | Sets |
|---|---|---|
| `1/m` | damping of third moments | how far rotation can put a triad out of phase |
| `1/h` | rate at which a mode's stress leaves it | the memory of the stress: `dC/dt = (linear) - hC + return` |
| `k/ε` | energy over net loss | the unit in which F, S and Ω are measured |

My suspicion needs `(1/h)/(k/ε) = ε/(k h)` to fall with rotation.

## 2. What the triads give (pure rotation)

*Exact:* the third moment turns at `D`; its transfer moves energy between eddies, conserving the sum. *Assumed:* Gaussian fourth moments with damping `m` (B1), eddies of equal size (B3), isotropic weights (B4), one mean rate (B5).

**Both parts carry the same factor.** Removal from an eddy and arrival in another are two ends of one exchange, each multiplied by `m²/(m² + D²)`. So removal `h` and net loss `ε/k` are the same kind of sum over triads.
Their ratio can change only if rotation weakens the triads that pass energy down in size more, or less, than those that only redistribute it. Equal-size triads can't tell: they pass nothing down.

**What the damping does** (`h0` the rate at rest, `m0 = 3h0/2`, `x = 8Ω/(3h0)`):

| Choice | `h/h0`, weak | `h/h0`, strong | Memory of the stress × `ε/k` |
|---|---|---|---|
| Damping tied to the loss (B2) | 1 - (32/27)(Ω/h0)² | (3π/16) h0/Ω | unchanged |
| Damping left at `m0` | arctan(x)/x = 1 - (64/27)(Ω/h0)² | (3π/16) h0/Ω | unchanged for the stress; only `1/m` × `ε/k` falls |

The two choices share the strong limit and differ by a factor of two in the weak one. Neither has a new constant.

**Direction matters a little.** An exchange between eddies `k` and `p` through a third eddy `q` turns at `4Ω n_q`. With `y = Ω/m`:

    mean over directions: arctan(4y)/(4y)      eddies along the axis (n_z = 0): 1/√(1 + 12y²)

Eddies along the axis therefore keep their stress *longer* than average, by at most a factor `π√3/4 = 1.36` at strong rotation. That is the opposite of my suspicion.

**Consistent with whose assumptions?** With theirs: yes, but it gives no effect. With mine: A3 as I wrote it (`T` a fixed multiple of `k/ε`) is what this closure *implies*, up to that direction effect. I had called it the broken one.

**What would still allow two clocks:** (i) unequal triads for which rotation blocks the passage down more than the scrambling, for example if eddies keep redistributing direction while the cascade stalls; (ii) scrambling with
no energy exchange, which a closure in one-time averages can't contain. (i) can be computed from the published spectral closure; I have not done it. I know of no argument for its sign.

## 3. What measurements say

| Quantity | Finding | Source, and how I know it |
|---|---|---|
| Net loss in decaying rotating turbulence | reduced by rotation; energy decays more slowly | Jacquin, Leuchter, Cambon & Mathieu 1990 and Wigeland 1978: citing papers, in a search summary. Not read |
| Cause of the reduction | damped energy transfer | Cambon, Mansour & Godeferd 1997: abstract, in a search summary |
| Two-time coherence, rotating | modes with short wave periods lose correlation in one wave period; the others, the most energetic included, by sweeping | arXiv 1310.4214 (simulations; not established that they decay): search summary, not read |
| Two-time coherence, model | sweeping, turnover and wave periods all enter | Favier, Cambon & Godeferd: record only |
| Memory of the stress under rotation, apart from the loss | **nothing found**, in two searches | - |

So the loss is measured and the memory of the stress is not, as far as I found. The right test is the relaxation of a *prepared* anisotropy in decaying rotating turbulence, beside `ε/k` in the same run, with the exact turning by rotation taken out.
HOM12 is close to it but has strain as well.

## 4. If two clocks existed all the same: the prediction for the pipe

Stated before anyone computes it, and conditional on something section 2 does not support. Let the memory stay at `T0` while the loss falls by `f`. Then `T/(k/ε) = c f`, with `c` its value at rest.

- **Sign:** stress per `<u_r²>` × shear × `k/ε` is, for short lives, proportional to `T/(k/ε)`. So F is lower than with fixed `T/(k/ε)`.
- **Dependence on N:** no change at first order; a fall as `(Ωk/ε)²` for weak rotation. For strong rotation `Ω/h0 = c f Ωk/ε` gives **`f` proportional to `(Ωk/ε)^(-1/2)`**, a slow fall.
- **`u_θu_z/u_ru_z`:** the turning per life grows only as `(Ωk/ε)^(1/2)`, so the ratio should grow more slowly than with fixed lives.
- **Which rotation?** In shear this is a choice. For the 1-D flows here one definition is free of the frame: the turning rate left when the mean gradient is written as rotation plus a simple shear, `V/r` in the pipe.
- **Plain shear:** untouched with that definition. With the frame-independent operator form (three propagators) it is *not*: plain shear changes and the constants must be refitted. The definition does not extend to general 2-D and 3-D flows, so R11 is open.

## 5. What it could not explain in S-RENEW

This is a possible failure of its own and rescues nothing.

| S-RENEW outcome | Could two clocks explain it? |
|---|---|
| L1 fails from too much stress, growing with N | sign yes |
| L1 fails from too little stress at any N | **no** |
| Any line fails at N 0.25 | **not by the leading effect**, which is second order in rotation there |
| L3 fails (`u_ru_θ` not small) | **no** known reason |
| L4 fails from too little stress on the convex wall | **no** |

Even in the first row, section 2 says the closure does not produce the effect. A version built on it would need case (i) or (ii) derived first.

## 6. What I now think is broken

I have no single assumption I can defend from the equations. The evidence against N is that its rotation effect was three times too large in HOM12. Isotropic return, the direction law and the shared memory of an
eddy's direction and its polarisation are all still open. Rotation acts on polarisation only, so if the nonlinear part wiped out polarisation faster than direction, the rotation effect would shrink. That would also change plain shear, possibly for the worse. It is a guess, not derived.
