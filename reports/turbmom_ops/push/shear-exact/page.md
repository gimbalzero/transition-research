# What a weak shear does to a swirl's answer: the exact equation, and what is missing (Ottilia, 27 December 2026)
**JUDGED (Radomir, `judge/push_shear_exact_derivation.md`, 27 December 2026): sound with limits for a flow that is round when the shear starts. Corrections, entered by the coordinator; the text below is as written:**
- *The printed M lacks a term* that is in `formula.py`: t² P[(grad U)^T - grad U] n n^T {(k.R.k)P_(k+p) + P_(k+p)(R k)p^T + (p.m)/m² (R k)p^T} P, n = k/|k|, summed over p. It is zero for round partners and in pure strain; with it the formula is exact for any homogeneous start.
- *"Fresh" gives zero turning* as the box's programs define it, not a negative number.
- *The Gaussian-start test* can accuse the measurement, but agreement doesn't clear it.
- *"No program there reads it"* is wrong: `check_srun.py` tests the turning reading.
- *Cores 1 and 2 are closures beyond S t³*; "averages stay possible" isn't proven.

Read at commit 3e259a4b. **Label: HINT**, my own algebra and programs, nobody has tested it. A candidate is not evidence.

**Answer in five lines**
1. For a round start the first term in which forgetting meets shear, order S t³, is exact and needs pair averages only. Form 1c doesn't have it right: it overdoes A and underdoes B, and it has no C.
2. Two things are missing in 1c. (i) Partners push with what they were *through the swirl's life*, not with what they are now: this lowers A a lot and B a little. (ii) While a swirl is carried about, it is spread over neighbouring waves, and there the shear's pressure turns it differently: this raises B, and gives C.
3. The signs agree with both readings, **which I knew beforehand, so that is no support**. At all ages, on a made-up spectrum, the two together remove only part of the direction shortfall.
4. **Unseen and nearly free:** the turning part C. 1c, "size" and "label" give exactly zero for the box's turning reading at every age, "fresh" a negative number, term (ii) a positive one. The windows already hold it (`Gp`, `Gm`, fourth column); no program there reads it, and I didn't open it.
5. "Direction" is 2A - B, not A. So A and B follow from the two seen readings, and B alone is no longer unseen.

## 1. The exact equation (a)
Main flow U = (grad U) x, grad U = S(e + w). L_k u = -(grad U)u + 2k(k.(grad U)u)/k² - nu k²u, and dk/dt = -(grad U)^T k. F(t,s) = the exact answer in one flow, u = the stirring swirls, b = swirl on swirl. Same start and kicks with and without shear, so nothing else changes:

    G1(t) = int ds < F(t,s) L1(s) F(s,0) >  +  int ds int dr < F(t,s) b[ F(s,r) L1(r) u(r) , F(s,0) ] >
            the shear acts on the nudge         the shear acts on the partners

Second order in u, first order in S, along nudged paths (p a partner, m = k - p, no viscosity in the memory part):

    dG/dt = [ L_k - h + M ] G
    h = 2 sum_p int_0^t ds ( k(t).R_p(t,s).k(s) ) (P p)(P p)^T / |k+p|²            all other waves at time t
    M = t² sum_p P { Q_(k+p) [ (k.R.k) + (R k) p^T ] + (p.m)/m² Q_p (R k) p^T } P     (exact at order t²)
    Q_q = 2 q q^T (grad U) P_q / q²  = the shear's own pressure at wave q

- **Checks.** Against a series program without closure, for lopsided R and any gradient: miss 5e-11 to 7e-10; the 1c form misses by 0.20 to 0.63 (`formula.log`). Against a very large partner taken as a uniform gradient, a separate calculation: (A, B, C) = (-.0635, .8251, .4443), formula (-.0632, .8252, .4444), 1c (.229, .673, .267) (`large.log`). My first two formulas for M were wrong. Each lacked a piece of the part of the answer along k; for round partners that piece adds up to zero.
- **Beyond t³:** three-swirl averages at birth (order S t⁴), viscosity times forgetting, forgetting of the partners.

**Which term acts where.** Contribution to dG/dt over sigma t² S; sigma t = unsheared rate. Made-up spectrum, waves 2 to 8 (`kernels.log`).
| Term | A | B | C | size | label | fresh | 1c |
|---|---|---|---|---|---|---|---|
| linear motion on the nudge | viscous only | -1 (times 1/(sigma t²)) | the same | yes | yes | yes | yes |
| forgetting at the wave's moved size, partners round | +1.6 to +1.0 | **0** | 0 | yes | no | no | yes |
| partners' present averages lopsided | +1.4 | +1.6 to +1.8 | 0 | no | no | no | yes |
| present average replaced by the past (i) | **-0.78** | -0.09 | 0 | no | no | no | no |
| shear's pressure at scattered waves (ii) | +0.44 to +0.10 | +0.42 to +0.56 | **+1.00** | no | no | no | no |
| **Sum beyond "size", 1c** | +1.43 to +1.44 | +1.60 to +1.82 | 0 | | | | |
| **Sum beyond "size", exact** | +1.08 to +0.76 | +1.94 to +2.29 | +1 | | | | |

"Fresh" drops all changes of forgetting and lets each piece forget from its own birth. "Partners' answers": 1c leaves the shear out of A_p; putting it in is (i).

**By symmetry.** e enters only A and B, w only C. Nothing forbids a term in A alone: *any rate that is one number per size* acts there and nowhere else, which is the whole difference between "size" and "label". I found no term in B alone.

## 2. Exact ties (b)
| Constraint | What it gives | 1c |
|---|---|---|
| No divergence | the part along the moved wave is K = t g(t), g = unsheared answer; three functions are left | keeps it |
| Average over directions | no change of length; readings over the unsheared area, per S: **xy (-2A+7B+3K)/30, direction (2A-B)/15, turning (K+C)/6**. No tie between A, B, C | keeps it |
| Rapid distortion | A = 0 (viscous +nu k²t²), B = C = -t | keeps it |
| Order S t³ | the last row of the table above | **breaks it** in A, B and C |
| Very large slow partner = a second uniform gradient | the numbers of `large.log`; its effect fades as (p/k)² | fades rightly, **wrong tensor** |
| Uniform speed | no tie; h and M hold only relative motion | keeps it |
| Energy of the nudge | concerns squares, not the average answer: no tie | - |
| Gaussian start | nudge answer = two-time average / energy, first order in S included, carrying included | see 4 |

**Seen readings in A and B** (`invert.log`, algebra on printed numbers, "size" = 0). Fluid: A -0.000 to +0.014, B +0.055 to +0.072. 1c: A +0.034 to +0.048, B +0.042 to +0.072. "Label": A -0.019 to -0.049, B 0. So the flow has 1c's change of B and almost none of A.

## 3. Candidate cores (c)
No new number in any. In each, trios still give no net energy, because one trio average serves all three legs, and the cap still acts afterwards, so averages stay as possible as in 1c. **Not shown** for strong shear.

**Core 1. A partner pushes with all it was since the swirl was born.** *Assumption: a partner's two-time average is its answer times its average at the earlier time.*
- *Form 1a:* h above with R_p(t,s) = G_p(t,s) R_p(s). Without shear it is Kaneda's theory. *Form 1b:* carry how far partners have shifted paths, Y_p(t) = <eta eta^T> in moving coordinates, eta = path shift; h uses half of d/dt (k0.Y_p.k0). Equal to 1a for a symmetric sum; Y also serves core 2.
- *Mechanism.* Pressure pushes back in proportion to the shift gathered over the swirl's life. Shear needs time to turn the partners lopsided, so the gathered shift is less lopsided than the present flow.
- *Gain:* it also removes 1c's judged fault, that old trios lose faster at once after a sudden addition. *Cost:* the sum over partners once per age, as now, but with stored two-time averages. *Weakest point:* it leaves C at zero and B slightly lower, so it can't stand alone.
- *Not new:* the published theory keeps R_p(t,s) (Yoshida et al. 2003, eq. 23), without the waves' motion inside h.

**Core 2. A carried swirl feels the shear's pressure where it has been spread to.** *Assumption: the spread is that of the partners' path shifts.*
- *Form 2a:* M above, with t²R replaced by Y_p(t). *Form 2b:* the scattered part as its own variable V_(k+p), fed by G_k, moved by L_(k+p), fading with its own h, and handed back. *Form 2c:* 2a times (1 - exp(-z))/z, z = k.Y.k, so that no more than the whole swirl is spread. **2c's shape is a choice.** 2b's return to M at small age isn't checked.
- *Mechanism.* Pressure depends on direction only. Path shifts mix directions, so the swirl gets a mixture of pressures instead of its own.
- *Published relative:* eq. 24 there has only -P(grad U)G, no such term. *Cost:* a second sum like h, plus Y: my guess is two to three times the memory part. *Weakest point:* 2a grows with age (made-up case: turning .011 against .007 for 2c), so late ages hang on the form.
- *Walls:* Q becomes the pressure operator between walls, and the carried part of M is half of the double commutator with (eta.grad), averaged. The (R k)p^T terms still need writing out. In 2-D and 3-D the same operators hold; no flow label.

**Core 3. Partners are developed turbulence, and hold together less long than their answers last.** *Assumption: a partner's own trio at birth decides how its average fades.*
- *Form 3a:* R_p(t,s) = G_p R_p + int G_p W_p, W from the trio average at time s. *Form 3b:* R_p(t,s) obeys its own equation, with the slope at t = s set by the exact energy balance. **PARKED:** W along paths isn't derived.
- It enters at S t⁴ only. It bears on the judged gap between answer and two-time average. *Weakest point:* the sign for A and B is unknown.

**Core 4. A nudge keeps its circulation; all forgetting is stretched and folded lines.** *Assumption: path gradients are Gaussian with the pair averages.*
- Exact without viscosity (Weber, textbook): the divergence-free part, at birth positions, of [(dx/dX)^T u] doesn't change. *Form 4a:* average the inverse of that map over Gaussian dx/dX. *Form 4b:* the same for vorticity, omega = (dx/dX) omega_0.
- It holds cores 1 and 2 together and must give the table's last row, a hard check. **PARKED:** the inverse is non-local, and viscosity breaks the law. The judged negative on the renaming rule says that the rule alone supplies no lifetime; here the pair averages supply it.

**At all ages, made-up spectrum, partners' exchange and cap left out** (`ages.log`; twice finer steps with more shells move it by at most .0001). Area over unsheared area, per S:
| k = 6.3 | xy (seen kind) | direction (seen kind) | turning (**unseen**) |
|---|---|---|---|
| size / label | -.031 / -.027 | .025 / .017 | 0 / 0 |
| fresh | -.034 | .019 | **-.005** |
| 1c / core 1 | -.012 / -.010 | .029 / .024 | 0 / 0 |
| core 2, form 2a | -.004 | .028 | **+.011** |
| cores 1+2, with 2a / 2c | -.003 / -.005 | .023 / .023 | **+.011 / +.007** |

**Against us:** in direction the two together (2a) lie 2% over "size" at k = 3.5, 7% under at 6.3 and 18% under at 10; the box lies 12 to 22% under at every size. They also move xy beyond 1c, by more at small swirls, where the box sits nearest to 1c.

## 4. What could kill them, unseen (d)
| Test | Kills | Cost |
|---|---|---|
| **Turning reading** of the stored windows, y - x over trace | not above zero: core 2. Not zero: 1c, "size", "label" as complete. Negative: points to "fresh" | minutes, after a judged plan; the error bar is unknown to me |
| Its start: (K+C)/6 = sigma t³/18, sigma from the spectrum before the shear | exact, so a miss at the first lags accuses **the measurement** | the same |
| **A pulse of shear in mid-life:** forgetting jumps in 1c by the whole lopsidedness, in core 1 only by the part at time t | core 1 | a few hours of box, new plan |
| Gaussian start, same spectrum | no change of the shortfall: core 3 | a few hours |
| Form 4a against the table's last row | form 4a | paper |

- **Pure strain and added rotation test nothing new in A and B:** by symmetry A and B are the same in shear, strain and rotation, in the flow and in every way. Rotation moves C alone.
- Second order in S: the length change is seen already, and nothing here predicts its tensor part.

**Could the direction shortfall be the measurement?** The nudge is linearised, so its size is excluded. Kicks are the same in all copies. The box's cubic symmetry leaves the three readings unmixed. What is left is the path reading with shear *and* carrying together, which no check covers. **Test:** start from a Gaussian field with the same spectrum. Then the nudge's direction reading must equal the two-time average's, at first order in S and every age, exactly. Both are stored kinds of reading. If they differ, it is the measurement; if they agree, it is the fluid.

## 5. Earlier work, not checked, sources
- **Ours, searched** (book, reports, derivations, ledger, ideas): "sudden addition", "stirrers' past", "present average", "one-sided", "displacement", "Weber", "Gaussian start", "rapid pressure", "turning part". Hits that matter: the jump of 1c after a sudden addition; plan section 9(g), "shear acting on the wave between two pushes is left out", which is part of (i). D61 and rows 74, 140, 141 concern pressure in stress models, not memory. No hit for M.
- **Not checked:** a second hand on anything; the box's own spectrum; the partners' exchange and the cap in the last table; trios; form 2b at small age; walls; the cost, which is a guess. I didn't search print for M beyond one paper and two queries, so nothing is called new.
- **Programs** in `programs/`: `exact3.py` (series), `formula.py`, `large.py`, `kernels.py`, `ages.py`, `invert.py`.
- Yoshida, Ishihara & Kaneda (2003), Phys. Fluids 15, 2385, sections I and II and the start of III read: [open copy](https://tsukuba.repo.nii.ac.jp/record/17368/files/PF_15-8.pdf).

**Status (coordinator, 27 December 2026):** a hint, stored word for word; programs are kept as .txt. Judge Radomir checks the derivation. The turning reading is opened by nobody before a judged plan.
