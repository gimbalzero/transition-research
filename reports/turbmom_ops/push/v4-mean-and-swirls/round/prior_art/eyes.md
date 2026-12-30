**Vigdis: prior art, cat's eyes and their stress (stage BEFORE; branch claude/v4-mean-and-swirls at a689d6a).** Read marks: [full], [part], [abs] = abstract or search summary only, [mem] = memory, unverified. No files written, nothing closed opened.

**Already known?** The parts are, under "nonlinear critical layer", "vortex-wave interaction" (VWI), "critical-layer model" (resolvent) and "resonance overlap". I did not find "eye size set by room or touching" used to close a mean momentum equation. The search was shallow, so nearest work is not excluded.

**1. Stress of an eye**
- **Viscous linear layer:** a -pi phase change, hence a jump in -<u'v'> across the layer ([Maslowe 2009 lecture](https://www.imi.kyushu-u.ac.jp/wp-content/uploads/2022/07/Maslowe.pdf) sec. 2 [full]). The jump is proportional to U''_c |phi_c|^2, so there is none in uniform shear [mem].
- **Steady nonlinear eye, lambda = 1/(alpha Re eps^{3/2}) << 1** (half-width of order eps^{1/2}): the only compatible solutions have zero phase change (Benney and Bergeron 1969, via Maslowe p. 10), so no jump. Vorticity is uniform inside, with thin viscous layers on the separatrix.
- **In between:** Haberman 1972: the phase change runs continuously from -pi to 0 (via Maslowe's references and [Alexakis et al. 2002](https://arxiv.org/abs/physics/0204002) p. 3 [part]). That the jump falls linearly in lambda as lambda goes to 0 is [mem].
- **In time:** [Killworth and McIntyre 1985](https://www.damtp.cam.ac.uk/user/mem2/killworth-mcintyre-jfm85.pdf) [part, pp. 449-451], on Rossby waves. The layer absorbs at first, at a rate proportional to the mean absolute-vorticity gradient, then reflects perfectly in the long-time average. The time-integrated jump is bounded by about that gradient times width^3, provided vorticity is neither supplied to nor removed from the layer. The classic Stewartson-Warn-Warn eyes are also shear-unstable, probably going chaotic inside.
- **Three dimensions (VWI):** wave amplitude O(R^-7/6), rising to O(R^-5/6) in a layer O(R^-1/3); rolls O(R^-1), streaks O(1). The wave's stress sits in the critical layer and drives the rolls through jump conditions ([Song et al. 2026](https://arxiv.org/abs/2601.18023) pp. 3-4 [full]; Hall and Smith 1991; Hall and Sherwin 2010). Oblique critical layers are more singular than plane ones [mem].
- **Rotation:** uniform spanwise rotation cannot act on a spanwise-uniform eye [mem; agrees with both examiners]. A gradient of background vorticity (beta) does enter (Killworth and McIntyre). I found nothing on rotating oblique eyes, after little searching.

**2. A mean flow or stress built from critical layers**

| Work | What is put in | What comes out, or what fails |
|---|---|---|
| Sreenivasan 1988, as cited by McKeon and Sharma p. 4 | a coefficient 2 from data | stress-peak height goes as R^{1/2} |
| [McKeon and Sharma 2010](https://arxiv.org/abs/1001.3100) [part] | mean profile identified with the turbulent one, data used for comparison; forcing unknown | mode scalings, no closure |
| [Moarref et al. 2014](https://arxiv.org/abs/1401.6417) [part] | weights fitted to DNS spectra at Re_tau 2003 | spectra including uv; the authors call derived weights open |
| [Hall 2018](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/vortexwave-interaction-arrays-a-sustaining-mechanism-for-the-log-layer/FCBDBCB65D7FEC942B23428F51BE1BD6) [abs] | arrays assumed universal | a log profile and staircases; no constant seen |
| [Blackburn, Deguchi and Hall 2021](https://doi.org/10.1017/jfm.2021.616) [abs, search snippet] | self-similar VWI arrays | a log law from closed asymptotics; no constant seen. **Read this first** |
| Song et al. 2026 [full] | alpha, beta, R prescribed; 2-3 waves | a hierarchy of critical layers in channel flow; no log law or friction law; the mean is not the turbulent one |

**3. "Touching" as the strength condition**
- Overlap is used in shear flows for tracer transport and barrier breaking with prescribed waves ([del-Castillo-Negrete and Morrison 1993](https://web2.ph.utexas.edu/~morrison/93PFA_morrison.pdf) [part, pp. 955-957]). I did not find it used to set wave amplitude in a turbulent shear-flow closure.
- Against it:
  - Primary-resonance overlap over-estimates the chaos threshold. For the standard map it is about 2.47 against 0.97 [mem]; the direction is confirmed [abs].
  - Flows with a velocity extremum (jets) need separatrix reconnection as well (same paper).
  - It describes particle paths, not the stress.
- An eye winds up its vorticity in about half a turn (Killworth and McIntyre). After that the jump dies unless something restores the gradient. My inference: touching eyes mix vorticity but do not by that alone carry a sustained momentum flux.

**4. Count of conditions** (per eye: c, alpha, beta, amplitude, phase, shape)
- The linear or neutral wave problem gives shape and one dispersion relation.
- In VWI, R, alpha and beta are prescribed and c comes out as an eigenvalue (Song p. 4). Amplitude follows from roll-streak self-consistency.
- One overall phase is free by translation [mem].
- Not supplied: which alpha, beta and branch, how many eyes, and their packing. Touching adds at most one condition, on amplitude.

**5. Our record**
- Konrad (ideas/round_4/konrad/card.md, unjudged): Result D, one layer of VWI states carries only about nu S; C4 PARKED, no size condition; fold ladder expected to miss the slope. The R^-1 roll scaling in Song agrees with D's premise.
- prior_art_reports/round_4_real_motion_before.md: Hall 2018 seen as a page summary only.
- v4 seeds 3.2 and 4.D: Ingrun PARKED them (D2 fails; 3.2 also D4). Dagrun would grow 3.2; a steady eye has zero stress.
- I found no cat's-eye or critical-layer entry in turbmom_derivations.md, the theory-book blackboard or the lab book (keyword search).

**Untried** (low confidence): a stack of eyes with room or touching as the amplitude rule, stress from the viscous-restored jump, and nothing taken from data; rotating oblique eyes; this construction for jets and wakes.

NOVELTY
stage: before
rating: N2
confidence: low
depth: shallow
read_in_full: 2 (one primary, Song et al. 2026; one lecture, Maslowe 2009)
nearest: Hall 2018 and Blackburn-Deguchi-Hall 2021 (log layer from stacked vortex-wave critical layers)
difference: amplitude set by eyes filling the room or touching, as a mean-flow closure; nearest work not excluded
would_change: Blackburn-Deguchi-Hall 2021 in full, if its array condition amounts to eyes filling the spacing, would move it to N1

The rating covers the combination. Eyes and their stress are N0 (published), and overlap as a transport criterion is N0/N1. The claim that steady eyes "hand momentum across" is in tension with the zero-jump result and the bound above. I do not rate it N4 at this depth.

**Papers to register** (Moarref and McKeon entries appear to exist already)

| key | reference | link | read | access |
|---|---|---|---|---|
| Maslowe2009 | Critical layers in shear flows, lecture | imi.kyushu-u.ac.jp link above | full | open |
| Song2026 | Song, Deguchi, Kawahara, Hwang, multiscale quasi time-periodic structures | arXiv:2601.18023 | full | open |
| KillworthMcIntyre1985 | JFM 161, 449 | damtp.cam.ac.uk link above | pp.449-451 | open (author copy) |
| dCNMorrison1993 | Phys. Fluids A 5, 948 | web2.ph.utexas.edu link above | pp.955-957 | open (author copy) |
| Alexakis2002 | wind-driven gravity waves | arXiv:physics/0204002 | pp.1-3 | open |
| BlackburnDeguchiHall2021 | Distributed vortex-wave interactions, JFM 924 | doi:10.1017/jfm.2021.616 | snippet | wanted |

**What a grower must know first**
1. A steady, strongly nonlinear eye at high Re has no stress jump; a viscous layer has the -pi jump (Haberman 1972; Maslowe 2009).
2. In time, a 2-D eye's integrated jump is bounded unless vorticity is resupplied (Killworth and McIntyre 1985).
3. The jump needs a mean vorticity gradient at the eye (Killworth and McIntyre); uniform shear gives none [mem].
4. In 3-D VWI the critical-layer wave stress drives rolls, and rolls act on streaks (Song et al. 2026; Hall and Sherwin 2010).
5. Single-layer VWI rolls are O(1/R), so stress is of order nu S (our Konrad card, own scaling).
6. A log law from self-similar VWI arrays is already claimed (Hall 2018; Blackburn et al. 2021, abstracts only); read these first.
7. Resolvent critical-layer models take the mean and the weights from data (Moarref et al. 2014).
8. Overlap is a particle-chaos estimate, not a derived amplitude or stress (del-Castillo-Negrete and Morrison 1993).
