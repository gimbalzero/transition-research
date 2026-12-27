# JUDGE REPORT, mode DERIVATION: `push/two-curves/page.md` at 0d6c3696 (Brunhild, 27 December 2026)

**VERDICT: UNSOUND as a page; the core survives.** Section 1 (exact relations, order counting): SOUND WITH LIMITS. Sections 3 and 4: UNSOUND until F1 and F2 are mended.

## Findings that decide
**F1. The gap of 1B and 1C is four times too large** (`checks/lra.py.txt`, lines `D+=`, `D3+=`). The sum runs over all partners and adds both t(k|q) and t(k|p), so each trio counts twice; it is then divided by rho where the trace needs 2 rho. The energy rate in the same program is right, so Kaneda's constant comes out right.
Test: a direct average over 2 million Gaussian draws of one trio gives the energy rate of k as -0.5797 +- 0.0007; the program's energy routine -0.5800; the weight used for D -1.1599. My own program (other coordinates, three nets, constant 1.722) agrees with the corrected one:

| First order, inertial range | Page | Mine | Author's, corrected |
|---|---|---|---|
| 1B: area of C over area of G | -0.24 (replayed: -0.17 to -0.23 by net) | **+0.66** | +0.69 |
| 1B: ln of Kaneda's constant | +0.22 | **+0.057** | +0.056 |
| 1C: lowest C/R | below -1 | **-0.49** | -0.46 (gap at age 8) |

1C's area stays negative (-0.6, window-dependent). The page doesn't say that the fading was held fixed; 1c's fading uses the stirrers' two-time average, and with the new C there too, +0.057 becomes +0.041.

**F2. "A negative area is impossible for a settled average" isn't exact size by size when moving.** At fixed places it is exact for each size, and for the trace (spectrum in frequency). Moving, a size is filtered on the labels at the start: C_k averages the *whole* velocity at the end with *one size* at the start, a cross average. Only the **sum over sizes** is a particle's own average and needs a spectrum nowhere negative.
Counterexample (`persize.py`): fixed patterns, shifted at random and redrawn at random times, so settled. In 3 of 25 one size has negative area (-0.33; -0.31 on a finer net); the summed area is always positive. It is kinematic, not a stirred fluid, but the page's argument uses only "settled". The book entry's "test for a non-negative area before anything else" falls with it, per size and moving.

## Ruling per claim
1. **Relation (1): UPHELD.** Needs a smooth density with vanishing ends, white stirring after s, derivatives on the divergence-free non-empty motions, k and -k taken as one complex pair, even space. No settled state needed.
2. **(2), fixed places: UPHELD, one limit.** The slope is W = <n u^H>; pairs fix only W + W^H. Enough in a round, mirror-symmetric flow, not with shear or walls. C = G R and the exact answer can't both hold where energy flows; that doesn't prove such a theory's one-time transfer wrong.
3. **(3), (4), moving: UPHELD, better than claimed.** Derived by hand; on the author's field, shell by shell, measured and formula agree within 0.015 in up to 419. **For white, even stirring and a settled state no stirring term is missing:** all of it sits in T_k. For stirring with a memory: not shown. **Sign: LIMITED.** "C must fall below G R at first" is earned only summed over sizes, given <w.S.w> > 0 and the pressure excess seen in simulations. Per size it is an expectation.
4. **Ordering: UPHELD as counting, not as "right".** At fixed age I get the same: lambda² only through viscosity, otherwise lambda⁴. In weakly stirred settled flow all is viscous, so the exception is the leading gap. In the renormalised theory lambda only labels which terms were kept; at high speed the next rung may be as large. *Earned:* "At the order at which 1c is built, C = G R follows when moving, apart from viscosity; the rest of the gap belongs to the next order, and its size at high speed isn't known from this."
5. **1A: UPHELD at second order with bare viscous fading.** Replayed: miss below 1e-4 (three waves, two ages). The full l_k and G in 1A as written are a further choice; the displayed integral with exponentials at the full rates gives 1B's equation, not 1A's. **1B, 1C numbers: NOT UPHELD** (F1). The kill of 1B is void; that doesn't show 1B possible.
6. **Negative area: NOT UPHELD** per size when moving (F2).
7. **Equal sharing: UPHELD** for a finite undamped set of waves (or stirring that balances damping) with D in the one-tensor form. Trios stay empty only if each trio's three memory integrals are equal; a *fixed* ratio differing by size breaks that. "Only if D vanishes or is one common factor" is sufficient, not proved necessary. A ratio that depends on the state and goes to 1 at equal sharing is **allowed**.
8. **"Can't be closed without a number is not shown": UPHELD.** Trios at one moment don't fix D'': right as algebra; the example isn't settled, so it doesn't show that two *settled* flows can differ. "Nothing small controls it" means "none found"; its number was F1's.
9. **Core 2: UPHELD as a made-up example.** The sign differs either way, but +0.73 and -1.0 have different reference points. Against 1c with the same G: +0.73 and **-0.52**; against no patches: +0.25 and -1.0.
10. **Table: no wrong entry among those checked** ([1], [4], [5]; [2] by abstract). Limits: [1] reports G above C "for small wavenumbers", label-time order; C = G R in Kaneda and Kida-Goto is for the divergence-free part. The "trilemma" calls itself an argument, not a theorem.

**Missed in the author's own source.** [3], Nelkin and Chen, Table I, gives the pressure excess: 1.35 at R_lambda 38, 3.62 at 90, 5.84 at 235 (Kolmogorov units). The viscous half, 2 nu <w.S.w>, is about 0.30 (my estimate, derivative skewness 0.5). So summed over sizes the pressure part is the larger, 4 to 1 or more, and by the page's own test "1A as the whole cause" looks untenable in the sum. Per size, and in our box: open. The source also cites an experiment without growth at 1000 to 2000, so "grows with speed" holds to about 235 only.

## May be said
- "At fixed places the gap starts with slope <n u^H>; with its mirror added this is the energy transfer. Moving, it starts with age squared: a viscous part fixed by the transfer and a pressure part that needs averages of four swirls. Exact for white stirring."
- "Summed over sizes, C falls below G R at first, given the pressure excess seen in simulations."
- "1B, first order, inertial range: the area of C is about two thirds of that of G; Kaneda's constant changes by about +0.06 in ln with the fading held (screen-grade)."

## May not be said
- That C = G R is right when moving, or its error small at high speed.
- "-0.24", "+0.22", "below -1", "as large as G itself", "gives an impossible average".
- That one size's negative area, moving, breaks a rule, here or in our box.
- That a ratio C/G differing by size is excluded, without "fixed, whatever the state".
- That four swirls are proved necessary, that the cause in our box is known, or anything on shear or walls.

## Not checked
2A, 3B, 4A, 4B beyond reading; 1C's derivation beyond a sketch; whether 1B or 2B give possible trios; `tri.py` (`tri2`, `lag`, `lra` replayed; no logs committed, nets not named); (3), (4) in a stirred run; the box's stirring; novelty; papers in the original beyond [1], [3: Nelkin and Chen], [4], [5], read in part. No box data opened. Nothing was refused. Programs: `inert2.py`, `norm.py`, `lra_quarter.py`, `persize.py`, `perk.py`.
