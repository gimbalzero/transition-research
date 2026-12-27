# What symmetry allows, and what tells the readings apart (Clothilde, 2026-12-26; paper, before any run)
**The question is put slightly wrong, so first:** "the memory under shear" is two things at first order in S. (i) The shear acts *while* the trio lives. (ii) The flow was already lopsided when the trio was born. (ii) needs no shear at all: it is the answer of memory to lopsidedness (Isaura's question). I measure (i): **the shear is switched on at the moment of the nudge**, on a round flow. Then energies, spectra and trios at birth are the same with and without shear, by construction.

**First order in S.** e = strain part of the gradient, n = direction of the wave, w = its turning part. The start is round, so the answer G of one swirl can only change by

    G1(k,t) = S [ A (n.e.n) P + B P e P + C (w.n) (n x) ]            A, B, C: functions of size and age

- Averaged over directions the energy part of G1 is zero: **the memory gets neither longer nor shorter at first order.** The same holds for a trio's exchange. This is exact, for any S small enough.
- So look at two directional readings: **direction** (energy, weighted by 2 n_x n_y) and **tensor** (the product along x and y, xy + yx). C carries the turning only, and the strain can't enter it.
- +S and -S are mirror images. Half their difference is the first order, with an error of order S³.

**Second order.** A change of the mean length is allowed: S² (a e:e + b w.w). In simple shear e:e and w.w are tied, so one number comes out, and it can't say which of the two does it.

**Early ages** (S t small, exact): A and B start as linear motion says, order S t. A change of forgetting enters only as S t³ (h grows as t, its lopsided part as S t²). So nothing about forgetting can be read at early ages.

**Three ways to carry the shear,** all with exact linear motion on every leg and with the present waves in every coupling:

| Way | Rate of forgetting |
|---|---|
| **size** (1c with its partners kept round; one way of having linear motion alone, not the only one: see "fresh" in plan.md) | the unsheared rate at the wave's present size, the same in all directions |
| label | the same at its size at birth; differs little from "size" |
| **1c** | from the partners' present averages, which linear motion has made lopsided, at their present waves |

**The reading that separates them is the tensor part** (theory alone, made-up spectrum, `separate_model.log`; fraction of the start, per unit S, age 0.48):

| | swirls 5 to 8 | 8 to 12.7 | trios L | trios E |
|---|---|---|---|---|
| tensor: size / 1c | -0.029 / -0.003 | -0.019 / 0.000 | -0.0043 / +0.0024 | -0.0007 / +0.0010 |
| direction: size / 1c | 0.023 / 0.027 | 0.018 / 0.020 | 0.0084 / 0.0099 | 0.0035 / 0.0039 |

In words: linear motion builds up an xy part in a swirl's answer; in 1c the lopsided partners forget that part faster. The direction part would pass for either.
**These numbers leave the exchange out of the partners' change; with it (way '1cX', which is form 1c as written) the gap is smaller. The plan uses '1cX'.**

**What else could fake a difference**
| Rival | What is done |
|---|---|
| changed energies or spectra | same field at birth for +S, 0, -S; the change afterwards is part of the physics and is in 1c's prediction too |
| moving waves, remeshing | coordinates move with the shear; the box is never remeshed; S T = 0.24. Trios keep their labels |
| stirring | same kicks in all three runs; a kick has no nudge in it |
| finite nudges | linearised equations: no size |
| finite S | half S from the same start |
| the theory's *unsheared* memory is off (Dashiell's question) | both ways are also computed at a clock that matches the unsheared curve measured here |
| our own shortcut in 1c: partners changed by linear motion alone | not used for a word: their exchange is computed (`partners.py`) |
| linear motion wrongly coded | every reading checked against the exact linear answer |
