# Prior art, stage AFTER: passive-swirl demand and three companions (Hiltrun)

**Limits.** `push/between-nets/page.md` is not in the working tree, and I had no tool to read commit 43ba462. I rated the wording in the brief, not the page's proofs. No source was read from end to end, so N2 is the highest rating allowed. None of the four items has a BEFORE rating in `novelty.md`.

Reading codes: **T** = text sections read; **R** = text seen through a web reader tool; **A** = abstract; **S** = search summary only.

## 1. Passive-swirl demand: N1, low confidence

**Published theorem.** Any self-energy and vertex that obey both the Schwinger-Dyson equation and the functional-derivative relation must be the exact ones. Kugler & von Delft 2018, Appendix B [1, R] prove it by induction, order by order in propagator and bare vertex, and credit Smith 1992 [2, S] with essentially the same proof. The setting is fermions with a four-point interaction.
- A later paper cites [1] as the formal proof that only the exact solution keeps crossing symmetry and the Ward identity together [3, S].
- Janiš states the same incompatibility and keeps two self-energies instead [4, R].

**Turbulence side** (Krommes's review [5, T]).
- The Martin-Siggia-Rose formalism already has the tools: response to a source in the linear operator (eqs. 303-311), and random linear operators, either averaged out or carried as variables (sec. 6.4).
- Sec. 5.5 counts a field both ways. The passive direct-interaction approximation (DIA) follows from the self-consistent one by relabelling. That is agreement between two approximations, not with the exact random-operator average.
- DIA breaks an exact mean-field/response identity for passive advection (p. 137, citing Orszag & Kraichnan 1967).
- No nth vertex renormalisation is invariant under random Galilean transformation (p. 160).

**Difference.** I found no statement that starts from an uninfluenced group of modes. Whether the demand is equivalent to the functional-derivative relation is my reading, not something I proved.

**Published caution.** Order-by-order uniqueness may not fix the function. Kraichnan argued that expansions averaged over a Gaussian may not determine what they represent [6, A], and that such Reynolds-number series have zero radius of convergence [5, p. 83].

## 2. Signed averages over coupling strength: N2, low confidence

- Kraichnan 1961: models with random couplings among many copies give closed, realisable equations [5, sec. 5.2; 7, S].
- Kraichnan 1968-70: Padé and orthogonal-function "convergents", extended to expansions in Reynolds number and about DIA [6, A; 5, sec. 3.9.10].
- Kraichnan 1985: approximants on a positive weight times polynomials [5, sec. 3.9.12].

**Not found:** exact solutions at several couplings, combined with signed weights, offered as a closure or as a counterexample to constraint lists. Extrapolation methods in numerical analysis and quantum computing look related (unverified, from memory).

## 3. Hidden fast modes: N2, medium confidence

- The Fierz ambiguity is published. Mean-field results depend on an unphysical parameter, and so do simple truncated flows; absorbing the regenerated interactions removes it (Jaeckel [8, R]; Jaeckel & Wetterich [9, S]).
- **Counterpoint:** the summary of [9] says Schwinger-Dyson equations do *not* suffer from it. Check this before carrying the analogy over to DIA.
- Nearest in turbulence: a separate cubic DIA exists beside the quadratic one [5, eq. 302], used for Langmuir turbulence by Sun, Nicholson & Rose 1985 [10, S]. I found no confirmed head-to-head comparison.

**Not found:** two fast sets with one slow dynamics, used against DIA-type closures.

## 4. "What disturbs a trio is passive for that trio": N2, medium confidence

**Nearest: Kraichnan's own DIA derivation** (weak-dependence principle, 1958-59; [5, sec. 5.1]). One trio is removed, and its effect is carried by the *exact random* response in the sea of all other modes (eq. 231). Only then is the average factorised (eq. 233). Solving the random linear problem whole appears to replace that last step.

| Relative | What it does | Known failure or number |
|---|---|---|
| DIA | drops vertex corrections | k^(-3/2) spectrum; oscillator correlation time 1 against exact 1.253 |
| First vertex correction (1961) | adds one correction | 1.27 against 1.253; higher polynomial versions misbehave; still not Galilean invariant |
| Test-field model (1971) | damping time from a passively advected field [11, R; 12, S] | its constant was not checked |
| Lagrangian-history DIA | follows fluid elements | Kolmogorov constant 1.77 [11, R] |
| Constrained decimation (1985) | random force on sample modes, fixed by moment constraints | a constraint can give Galilean invariance; very complex, little studied [5, sec. 7.5]; trouble at strong decimation [13, S] |
| Goto & Kida | tests removal of a trio | good for many modes with weak coupling, fails for strong coupling [14, S] |
| Generalised quasilinear | small scales linear in the large ones | trio interactions dropped by scale [15, S] |

Kraichnan & Chen 1989 applied decimation to a tree-like triad model and caught some intermittency that DIA misses [5, p. 198].

**Not found:** a turbulence closure that averages the trio's random linear problem without factorising and then restores back-reaction. T-matrix, coherent-potential and parquet schemes are the analogues; that search was thin.

## Ratings

```
NOVELTY
stage: after
rating: N1
confidence: low
depth: shallow
read_in_full: 0
nearest: Kugler & von Delft 2018, Appendix B, after Smith 1992 (both relations together force the exact theory)
difference: premise is an uninfluenced mode group in quadratic stochastic dynamics; equivalence not proved; nearest work not excluded
would_change: a proof that the demand is weaker than, or different from, the functional-derivative relation (up to N2)
```

For items 2-4: stage after, depth shallow, read_in_full 0, "nearest work not excluded".

| Item | Rating | Nearest | Would change it |
|---|---|---|---|
| 2 | N2, low | Kraichnan 1970 | full text of [6] or the 1970 Padé chapter (down) |
| 3 | N2, medium | Jaeckel & Wetterich; Sun et al. 1985 | a cubic-against-quadratic DIA comparison (down to N1) |
| 4 | N2, medium | Kraichnan 1959 | Kraichnan 1985 full text (down) |

## Not opened

- Refused (403), dropped: APS page for [2], AMS page on a 1973 generalised DIA, William & Mary thesis page.
- Unavailable (503): Springer (Kraichnan 1985, tried at two addresses), UNT (Kraichnan & Chen 1989).
- No PDF went into the repository. The web tool cached three outside it; I read [5] from that cache.

## Sources (also the lines to register in `papers.md`)

1. Kugler & von Delft 2018, New J. Phys. 20, 123029. https://arxiv.org/abs/1807.02898
2. Smith, R. A. 1992, Phys. Rev. A 46, 4586. https://journals.aps.org/pra/abstract/10.1103/PhysRevA.46.4586
3. "Tiling with triangles: parquet and GWγ methods unified" (authors not checked). https://arxiv.org/abs/2009.12868
4. Janiš, Green functions in the renormalized many-body perturbation theory. https://arxiv.org/abs/2109.04231
5. Krommes, Fundamental statistical descriptions of plasma turbulence in magnetic fields (preprint 2001). https://digital.library.unt.edu/ark:/67531/metadc717574/
6. Kraichnan 1970, J. Fluid Mech. 41, 189. https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/convergents-to-turbulence-functions/A244A96D576816AC7B6F58FEA1F7E7C6
7. Kraichnan 1961, J. Math. Phys. 2, 124. https://www.osti.gov/biblio/4098774
8. Jaeckel 2002. https://arxiv.org/abs/hep-ph/0205154
9. Jaeckel & Wetterich 2002. https://arxiv.org/abs/hep-ph/0207094
10. Sun, Nicholson & Rose 1985, Phys. Rev. Lett. 54, 1664. https://ntrs.nasa.gov/citations/19850061665
11. "Robert H. Kraichnan", biographical chapter (authors not checked). https://arxiv.org/abs/1011.2383
12. Lagrangian Markovianized Field Approximation (for Kraichnan 1971, J. Fluid Mech. 47, 513). https://arxiv.org/abs/1301.5519
13. Williams 1988, thesis on constrained decimation. https://scholarworks.wm.edu/etd/1539623778
14. Goto & Kida, NIFS-499. https://www.nifs.ac.jp/report/nifs499.html
15. Marston, Chini & Tobias 2016, Phys. Rev. Lett. 116, 214501. https://arxiv.org/abs/1601.06720

Wanted: Kraichnan 1985, *Theoretical Approaches to Turbulence*, pp. 91-135; Kraichnan & Chen 1989, Physica D 37, 160; Orszag & Kraichnan 1967.
