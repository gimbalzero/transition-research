# Why version 2.2's form is wrong early: the exchange to third order in time, cut into pieces (Ealhswith, version 3, 30 December 2026)
**Status:** paper with exact sums and draws of starting fields; no flow is stepped in time. **Judged: expansions, sorting and closing SOUND; my first reading of them UNSOUND** ([report](../../judge/v3_early_22_derivation.md), whose words bind); sections 3 and 4 corrected since and judged again: hold with limits ([report](../../judge/v3_one_path_audit.md)). Asked by Ada (06:37 UTC). *Seen by me:* that the form's flux is 13% too high at t = .2 ([split_22_result.md](split_22_result.md)). *Not opened:* version 9's pages except [names.md](../v9-chances-in-motion/names.md) (on claude/v9-chances-in-motion), whose names are used here; Ada's across.md.
**In short:** at this order the form remembers every *single* swirl rightly on paths, and still its exchange formula misses 55 to 76% of the exact term. Pairs, read at fixed places, miss 8 to 14% from k0 = 4 up, a third at 3 and 72% at 2.5. *Most of what the form misses at 4 and above comes with the change of reading,* from fixed places to paths; the loop, what pairs lack too, is the smaller part there and nearly the whole at 2.5. Which part of the formula fails isn't told.

## 1. The question made exact
Gaussian start (flow C's, 1 a component), no shear, **no viscosity.** The flux of energy up through a wave number k0 is odd in t:

    flux = a t + b t³ + ...

a is the same in exact flow, form and pairs. **b is the first place where they can differ.** *Why no viscosity:* from a Gaussian start b holds only a part from swirls on swirls and one in viscosity squared; the second is exact in all three (the judge's argument). So what a closure misses in b doesn't depend on viscosity.

**Exact b.** u = sum u_n t^n with (n+1) u_(n+1) = sum_j B(u_j, u_(n-j)), B the equations' own product. b comes from <u0 u4> + <u1 u3> + <u2 u2>/2, averaged over 192 starts (box 4 pi). `taylor.py`.
**The closures' b,** by hand from their equations (`pieces.cpp`), with P_k, H_k the pairs' and the form's loss factors and X1 = a's exchange:

    form:   g = 1 - H (t-r)²/2,  C = g U(r)
    pairs:  G = 1 - P (t-r)²/2,  C = U(r) - P U (t-r)²/2 + (X1/2) r (t-r)
    X = int dr b [ G_k C_q C_m - G_m C_q C_k ],   and  int r²/2 = int (t-r)²/2 = int r (t-r) = t³/6

## 2. The pieces
| Name | Meaning |
|---|---|
| **E** | the energies U(r) have changed since the start; the same in both closures |
| **L_k, L_partners** | *lines:* one swirl forgets by itself; at fixed places (pairs) or on paths from the earlier time (form) |
| **D** | average less answer times energy. *Places:* the (X1/2) r (t-r) above. *On paths:* **zero at this order, by proof:** along a path du/dt = -grad p without viscosity, and a gradient has no part in a no-slip wave, so the average starts flat from any r; and from r = 0 average and answer are the same thing (Gaussian start) |
| **L** | *loop:* a partner met by two *different* swirls of the three; fixed places |
| **remainder** | on paths: L plus Y, Y being what lines and D at places have more of than the lines on paths |

    exact = E + lines(places) + D(places) + L   =   E + lines(paths) + remainder

## 3. Result: b/a (flux through k0; `early.log`)
| k0 | exact | **form** = E + L_k + L_partners | **remainder** | **pairs** = E + L_k + L_partners + D | L, left over | **L, by itself** |
|---|---|---|---|---|---|---|
| 2.5 | -3.78 +- .07 | -.89 = +1.34 -.51 -1.72 | **-2.89** | -1.05 = +1.34 -.41 -2.65 +.67 | -2.73 | -2.91 +- .20 |
| 3 | -5.18 +- .04 | -2.16 = +.25 -.62 -1.79 | **-3.02** | -3.44 = +.25 -.58 -3.23 +.12 | -1.75 | -1.73 +- .10 |
| **4** | **-8.14 +- .03** | **-3.66** = -.92 -.78 -1.96 | **-4.48** | **-6.97** = -.92 -.99 -4.61 -.46 | -1.17 | **-1.21 +- .06** |
| 5 | -10.65 +- .02 | -4.33 = -1.32 -.83 -2.18 | **-6.32** | -9.80 = -1.32 -1.17 -6.65 -.66 | -.85 | -.86 +- .06 |
| 6 | -9.13 +- .03 | -2.87 = +.34 -.66 -2.55 | **-6.26** | -9.92 = +.34 +.07 -10.50 +.17 | +.79 | +.88 +- .09 |

**The sum closes by itself.** L in the last column isn't a remainder. b is a sum over all ways of pairing six starting fields on the trees of B (`together.py`): graphs in which two B's share two lines are single swirls' matters, the others tie all three together. The first kind gives -7.02 +- .09 at k0 = 4, where the pairs' formula gives -6.97.

**Checks**
- The closures' own programs at viscosity 0 (short times, step taken to zero), k0 = 4: form -3.65, pairs -6.92.
- *Single swirls against the exact flow* (`legs.py`, 30 starts): second-order forgetting at places, exact against pairs' P: 7.92 and 7.80 at k 3.2 to 4.2; on paths, exact against the form's H: 5.42 and 5.37. In seven bands from 1 to 7.2 both agree to 1 to 4%, H to 6% in the lowest.
- Energy over all sizes: zero to 1e-16 (exact), a in box and endless sums: 4.60 +- .02 and 4.69 at k0 = 4; .44 and .50 at 2.5, where the box holds few waves.
- *Not an explanation of the 13% at t = .2:* by a t + b t³ alone the form would be 27% over the exact flux there and pairs 7%; measured, with viscosity and all powers, 13 and 3%. Two terms aren't enough at .2.

*At 2.5, L left over mixes a box's b with endless-size pairs; in the box alone it is about -3.0, not -2.73 (the judge).* The title covers the t³ term only.

**What the form misses, cut in two** (from the table: L by the left-over column, Y the rest):
| k0 | 2.5 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| missed | -2.89 | -3.02 | -4.48 | -6.32 | -6.26 |
| loop L | -2.73 | -1.75 | -1.17 | -.85 | +.79 |
| **Y, change of reading** | -.16 | -1.27 | **-3.31** | **-5.47** | **-7.05** |

## 4. What it says
1. **At this order the form's single swirls are right:** answers and averages on paths, to second order in age, with D zero.
2. **Its exchange formula misses all the same,** by 55 to 76% of b. The formula takes three things at once: a product of three memories, each read on its own path, with the couplings of the start. Which of them fails isn't isolated here.
3. **Pairs contain exactly the single-swirl graphs and lack exactly the loop.** From k0 = 4 up that is a small part.
4. **From 4 up most of the form's miss is Y** (74, 87, 113% at 4, 5, 6), the difference between lines with D read at fixed places and lines on paths; L is the smaller part there and nearly the whole at 2.5. *An untested reading of why:* at places single swirls lose more, being carried too, and with carriers as large as the carried that loss may be mostly real for the trio. No run varied the ratio of sizes.

**Withdrawn after the ruling:** "what it lacks is what the three do together"; "the fault is the product of three single memories"; "the three together lose far more" (no memory of a whole trio is computed here); that this speaks against my idea T in [streak_miss_22.md](streak_miss_22.md), which is about shear and a larger motion.
**Not said:** that fixed places are the better reading. Under a ride by much larger swirls the pairs' lines grow without limit and the loop has to cancel them.
**Not covered:** viscosity mixed with this order, later times, shear, other starts (b/a hangs on the spectrum), and whether the same piece fails in a settled flow. **No repair is proposed;** no number here may enter a form.

## 5. Choices
Flow C's start; flux as quantity and the five borders; box 4 pi with waves to 16; paths named at the earlier time (the form's own); L and Y in one remainder; the sorting of graphs by a double line, which is what "one swirl by itself" means here; energies taken at the earlier time, which defines E; "left over" sets endless-size closures against draws in a box (a = .44 and .50 at 2.5). *In the logs* L is called T and D is called A. All files can be made again with `early_22/make.sh`, seeds included.
