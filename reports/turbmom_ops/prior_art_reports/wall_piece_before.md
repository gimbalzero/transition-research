# Prior art BEFORE: the smooth-wall piece (bounds on a closure, which closures sustain, routes A and B, low Re_tau)

Stored verbatim from the prior-art checker, 2026-12-25, on `pieces/wall/page.md` at commit e2b3d8fd.

**Prior art, wall piece page.md (e2b3d8fd), stage BEFORE. Depth shallow: 2 sources read in full.** [F] read in full; [P] read in part; [S] abstract or search snippet; [M] memory, unverified.

**1. Bounds on a statistical closure (G1-G3): N1.**
- I found no paper that states energy-stability or background-method bounds for DIA, LRA, EDQNM or CE2.
- The parts are classical. G1 is the Serrin/Joseph energy limit [M]. Farrell-Ioannou [P] quote Couette global stability below R = 20.7 (Joseph 1966). G2 uses Howard 1963, Busse 1970 and Doering-Constantin 1992-95 [M], which rest only on energy and mean-momentum integrals.
- My inference: a realisable covariance is the average of an ensemble of fields, and those constraints are linear in it. So the published bounds carry over, including the sharper optimised ones (e.g. Plasting & Kerswell 2003, Couette [M]). The constant 1.54 is a weaker, unoptimised member.
- G5: the unforced streamwise-constant (2D/3C) system decays; laminar flow is globally asymptotically stable (stated by Thomas et al. 2014 [F], citing earlier work). This is N0/N1.

**2. Do closures sustain turbulence? N2.**
- **Streamwise mean (S3T/RNL):** sustains in plane Couette. Thomas et al. [F]: R = 1000, Re_tau 64.9 against DNS 66.2, -uv close, uu much too high. They find that the feedback of the mean on the streamwise-varying perturbations decides it (parametric non-normal growth on a time-dependent streak). Without it (2D/3C) the streak decays. RNL is a single realisation of S3T. Half-channel RNL: Bretheim, Meneveau & Gayme 2015 [S, reference list only].
- Farrell-Ioannou review [P]: with no forcing, S3T reduces to hydrodynamic stability, and any S3T fixed point needs a hydrodynamically stable mean.
- **Plane mean:** Tobias & Marston [F] run it (cut-offs 0/0) in *rotating* Couette at Re 1300 and 3000. It keeps a state there, fed by rotational linear instability, and is the poorest model (core over-mixed, narrow spectrum). This says nothing about non-rotating flow.
- I found no published statement that unforced plane-mean CE2 dies in non-rotating channel or Couette. My inference: a steady state could only sit on neutral modes of the mean, and measured channel means are linearly stable (Reynolds & Tiederman 1967 [M]; Malkus 1956 marginality is the old attempt). In uniform shear it is viscous rapid distortion, where each wave eventually decays [M].
- **DIA, LRA, EDQNM in channel or Couette:** no computation showing either outcome found. Kraichnan 1964 (DIA for shear flow) not opened.
- **EDQNM in uniform shear:** exponential energy growth reported (Briard et al. 2016 [S]). One unpinned snippet says non-rotating shear needs an added Weinstock return-to-isotropy term to grow; check this before relying on it.

**3. Routes: A N2, B N2.**
- A: a fixed shape with amplitude from the energy integral, including mean-flow distortion, is Stuart's 1958 shape assumption [M]. Relatives: Townsend's attached wall eddy (quoted in Gad-el-Hak [P]); Aubry et al. 1988 wall-region POD model with mean feedback [S]; Hwang & Eckhardt 2020 minimal quasilinear attached eddy, amplitude by optimisation with the mean prescribed [S]. I did not find A used to get the low-Re_tau wall shift, or your sum rule.
- B: relatives are saddle-node exact coherent states (Waleffe 2003 [M]) and minimal flow units (Jimenez & Moin 1991 [S]). I did not find the higher shear read as closeness to a fold.
- Published evidence against B: transition in these flows goes through localised patches that decay or split (Avila et al. 2011, pipe [M]), not through a fold of a plane-averaged state.

**4. Why channels and pipes differ from the boundary layer: N1 for "the stress gradient sets the viscous layer".**
- Pressure-gradient-dependent Van Driest constant (Cebeci-Smith; A+ = 26/(1+11.8 p+)^0.5 [M, formula and sign to be checked]). A channel has p+ = -1/Re_tau, so A+ rises; a flat plate has p+ = 0, so nothing changes. This is the published form of your observation; test it as published.
- A+ rises as h+ falls in ducts while kappa stays 0.41 (snippet of a later channel paper [S]). Huffman & Bradshaw 1972 keep kappa fixed and let the intercept vary [S]; they link the boundary-layer low-Re effect to the viscous superlayer [S]. Galbraith et al. 1977 sqrt(tau/tau_w) is already in your register.
- Other published causes: stronger vortex stretching at low Re, so v' and uv fail inner scaling while u' nearly scales (Wei & Willmarth 1989, seen through Gad-el-Hak [P]). Interaction between the two walls (Antonia et al. 1992 [M for the mechanism; abstract S]). Vortex intensification (Antonia & Kim 1994 [M]).
- **Contrary published statement:** Gad-el-Hak & Bandyopadhyay 1994 [P], sect. 5: the inner mean velocity of plates, pipes and channels is universal at all Re. It reads older data whose resolution may hide the DNS shift.
- Not found: "the layer answers, as a whole, to the stress fall at heights 20-50".

**Untried (medium-low confidence):** a plane-mean DIA/LRA/EDQNM channel solve reported as sustaining or dying; bounds written for a named closure; route A's sum rule.

**Sources**
- [F] Thomas, Lieu, Jovanovic, Farrell, Ioannou, Gayme 2014, Phys. Fluids 26, 105112, https://arxiv.org/pdf/1402.5059
- [F] Tobias & Marston 2017, JFM 810, https://arxiv.org/pdf/1605.07410
- [P] Farrell & Ioannou, Statistical State Dynamics review, https://arxiv.org/pdf/1412.8290
- [P] Gad-el-Hak & Bandyopadhyay 1994, Appl. Mech. Rev. 47, 307, https://gadelhak.github.io/-gadelhak/ReEffects.pdf
- [S] Briard, Gomez, Mons, Sagaut 2016, J. Turbul. 17, https://hal.sorbonne-universite.fr/hal-01429646
- [S] Hwang & Eckhardt 2020, JFM 894 A23; Antonia et al. 1992, JFM 236, 579 (doi 10.1017/S002211209200154X)

(The report's suggested register lines and its five rating blocks are entered in `papers.md` and `novelty.json`.)
