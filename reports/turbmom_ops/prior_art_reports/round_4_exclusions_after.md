# Prior art, stage AFTER: Konrad's Result E and Evander's point 2 (Eudora, 2026-12-25)

**In short.** A: special cases and ingredients are published; the general statement was not found (N2). B: the mathematics is textbook and has been stated for random flows (N1); only its use as a limit on a shear-turbulence closure was not found. Neither item has a BEFORE rating.

## A. Steady repeating patterns only in simple shear
**Who has it**
- **Special case, almost in words:** Sekimoto & Jiménez, [arXiv:1609.06040](https://arxiv.org/abs/1609.06040), sec. 2.3. In homogeneous shear with shear-periodic copies in height, "Strictly equilibrium solutions are technically impossible in this system". Their solutions are periodic orbits with period Lx/(S Ly). This is Konrad's section 2 (stacked copies), given as a remark, not a theorem.
- **Same case, magnetic:** Herault et al. 2011, [arXiv:1109.1811](https://arxiv.org/abs/1109.1811): only cycles whose period is a multiple of Ly/(S Lx) are allowed in shearing boxes.
- **Kinematic core, any gradient:** Dobson 2014, [arXiv:1408.7078](https://arxiv.org/abs/1408.7078). Copies of a particle must move apart as dL/dt = A L, and a fixed periodic box is "incompatible with a homogeneous linear background flow". It is about particles; it does not say that steady flow patterns leave only simple shear.
- **Single waves:** Craik & Criminale 1986 ([abstract](https://ui.adsabs.harvard.edu/abs/1986RSPSA.406...13C/abstract)): in uniform strain rates, periodic disturbances have time-dependent wavenumber. I did not find the steady corollary drawn.

**Ways round**
- *One repeat, along a direction the flow does not move in:* Kerr & Dold 1994, a steady row of vortices in plane stagnation flow; more families in Kerr 2024, [arXiv:2409.09695](https://arxiv.org/abs/2409.09695). There G p = 0, so this is a non-shear example with one repeat, not two.
- *Repeating in time:* Kraynik & Reinelt 1992 (via Dobson). Konrad's memory is right: lattices return to themselves in plane extension. None do in uniaxial or biaxial stretching. Dobson keeps the box bounded there, but not time-periodic.
- *Localised in height:* Sekimoto & Jiménez approach a true equilibrium as the box gets tall. Their oscillation falls to O(1e-5) above aspect ratio 2, in LES.

**Not found:** (G p).grad u = 0 for the nonlinear equations; the count "two repeats leave simple shear, three leave G = 0"; its use against closures with steady small patterns. The proof is one subtraction, so an unlabelled earlier statement is likely.

```
NOVELTY
stage: after
rating: N2
confidence: medium
depth: shallow
read_in_full: 0
nearest: Sekimoto & Jimenez, arXiv:1609.06040 (no strict equilibria in a shear-periodic box), with Dobson 2014 (lattice must move with any linear flow)
difference: general gradient, nonlinear steady patterns, count of repeats leaving only simple shear; nearest work not excluded
would_change: the statement in Craik & Criminale 1986, Craik 1989, Adler & Brenner 1985 or Kraynik & Reinelt 1992 would lower it to N1 or N0
```

## B. Level average energy means single swirls die
**Who has it**
- **The theorem:** Arnold 1984 ([abstract](https://scilit.com/publications/e297f319a740ed6f842aeda94d0d696c)): the growth rate g(p) of the p-th mean is convex, g(0) = 0, and g'(0) is the sample Lyapunov exponent. This is Evander's L(q).
- **In random flows, nearest:** Seshasayanan & Pétrélis 2018, [arXiv:1809.01877](https://arxiv.org/abs/1809.01877). Moments of the magnetic field turn unstable at different thresholds: Rm about 9.8 for the energy, 20.0 for the logarithm. With feedback, the logarithm sets the onset and the energy underestimates it. Earlier: Molchanov, Ruzmaikin & Sokoloff 1985; Zeldovich et al. 1987.
- **In sheared flows:** Farrell & Ioannou 2002, J. Atmos. Sci. 59, 2647: sample-stable uncertain systems may be unstable in higher moments such as variance (search excerpt only).
- **Population form:** Lewontin & Cohen 1969 ([open](https://pmc.ncbi.nlm.nih.gov/articles/PMC223613)): expected size "may grow infinitely large" while the chance of extinction "may approach unity".

**The two exits are published too**
- *A source:* Sornette 1997, [cond-mat/9708231](https://arxiv.org/abs/cond-mat/9708231), after Kesten. With negative mean log growth, an added term (or a push away from zero) gives a steady law with a power tail, exponent from <b^mu> = 1.
- *Self-action:* Seshasayanan & Pétrélis use x' = (mu + noise) x - x^3.
- *A working turbulence example:* Farrell & Ioannou 2017, [arXiv:1607.05020](https://arxiv.org/abs/1607.05020). Their S3T Couette model lasts without a source. The swirls' covariance acts back on the streak that feeds it, and the top Lyapunov exponent is zero. All members share one mean flow, unlike independently drawn labels.
- *Related warning:* Nivarti, Marston et al., [arXiv:2202.04127](https://arxiv.org/abs/2202.04127): a second-order closure can disagree with the quasilinear system it is exact for ("rank instabilities").

**Not found:** the statement as a limit on steady shear-turbulence closures whose shears are set by averages. That sub-part alone would be N2, low confidence.

```
NOVELTY
stage: after
rating: N1
confidence: high for the mathematics, medium for the closure use
depth: shallow
read_in_full: 2
nearest: Arnold 1984 (convex moment exponents) with Seshasayanan & Petrelis 2018 (random flows, feedback picks the logarithm)
difference: applied as a no-go for a label-conditioned shear closure; the inequality itself is not new
would_change: the same limit in Farrell & Ioannou 2002 or Zeldovich et al. 1987 for a closed mean-flow rule would make it N0
```

## Papers to register
| Paper | Identifier | Free copy | Read |
|---|---|---|---|
| Sekimoto & Jiménez, vertically localised equilibria in LES | arXiv:1609.06040 | yes | pp. 5-10 |
| Dobson 2014 | arXiv:1408.7078 | yes | 10 of 11 pp. |
| Kraynik & Reinelt 1992, Int. J. Multiphase Flow 18, 1045 | DOI not found | not found | no, via Dobson |
| Adler & Brenner 1985, Int. J. Multiphase Flow 11, 361 | DOI not found | not found | no, citation only |
| Craik & Criminale 1986, Proc. R. Soc. A 406, 13 | DOI not checked | not found | abstract excerpt |
| Craik 1989, J. Fluid Mech. 198, 275 | DOI not checked | not found | no, citation only |
| Kerr & Dold 1994, J. Fluid Mech. 276, 307 | DOI not checked | not checked | no, secondary |
| Kerr 2024 | arXiv:2409.09695 | yes | abstract |
| Herault et al. 2011, Phys. Rev. E 84, 036321 | arXiv:1109.1811 | yes | extracts |
| Arnold 1984, SIAM J. Appl. Math. 44, 793 | DOI not checked | not found | abstract |
| Seshasayanan & Pétrélis 2018 | arXiv:1809.01877 | yes | in full |
| Farrell & Ioannou 2017, Phys. Rev. Fluids | arXiv:1607.05020 | yes | in full |
| Farrell & Ioannou 2002, J. Atmos. Sci. 59, 2647 | DOI not checked | author's site, refused (403) | excerpt |
| Nivarti et al., CE2 and quasilinear | arXiv:2202.04127 | yes | extracts |
| Sornette 1997 | arXiv:cond-mat/9708231 | yes | extracts |
| Lewontin & Cohen 1969, PNAS 62, 1056 | 10.1073/pnas.62.4.1056 | yes | extract |
| Zeldovich et al. 1987, Phys.-Usp. 30, 353 | DOI not checked | [listing](https://ufn.ru/en/articles/1987/5/a/) | no |
| Molchanov et al. 1985, Kinematic dynamo in random flow (Phys.-Usp.) | DOI not checked | [listing](https://www.mathnet.ru/eng/ufn8295) | abstract excerpt |

**Limits.** "Extracts" were pulled from the page by a reading tool; I did not check them against the paper. Elliptical instability turned up nothing nearer than Craik & Criminale; Lagerstrom's work was not searched by name. Lam, arXiv:1903.12098, appeared in a search excerpt linking periodicity to zero strain; I read pp. 1-14 without finding the passage, so it is not counted.
