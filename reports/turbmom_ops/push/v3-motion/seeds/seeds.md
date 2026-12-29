# Eight seeds for version 3 (collected by Merewen, 29 December 2026; stored verbatim)
Asked: is there a finite object, much smaller than a simulation, that the fluid equations single out and from which mean flow and friction could be read? Seeders saw the open literature only, not our work. Two seeds from each of four sources, each source read a second time. "Read" marks and quotes are the seeders' own and weren't re-opened. Nothing here is rated or tested.

Agreement: 3A and 4A agree (every height sits at the birth point of an exact wave).
Agreement: 1B and 2A agree (zero saddle-point growth, as for a pulled front, fixes the state).

## Source 1: many exact patterns, few shown

### 1A. Stirred-flat staircase
Picture: Slow rolls stir their interiors flat, like cream in a cup. Leftover shear is squeezed into thin sheets. The cells stack from the wall, growing taller.

Object: One cross-section roll cell plus one wave on its sheet, repeated upward.

Selection: Claim: around every closed roll streamline, wave push exactly balances viscous drag, however small viscosity is. Where waves are absent, streamwise vorticity is therefore uniform. Its strength is set at the rim: in Batchelor's circular case, core speed squared equals the rim's average squared driving speed. Each wave is neutral. Cell width is where neighbouring rolls push neither wider nor narrower. A shared sheet sets the height ratio. Constant stress gives equal velocity jumps, hence the logarithm. Spin couples rolls and streaks, unequally at the two walls.

Size: Cells grow as ln Re; fine structure sits in sheets and waves.

Consequence: Zone-averaged cross-stream motion is nearly solid-body, its rate following the root-mean-square, not the mean, of the rim drive.

Nearest: Montemuro, White, Klewicki, Chini (read), https://arxiv.org/abs/2006.15801, builds such rolls with a prescribed spanwise period. Selection rule: Batchelor 1956 (read), https://courses.physics.ucsd.edu/2020/Winter/physics218b/Batch56.pdf: vorticity is "uniform in a connected region of small viscous forces".

### 1B. Streaks held at the hold-or-wash threshold
Picture: A ripple born on a slow streak can be swept off before it feeds the rolls, or stay and tear the streak apart. Turbulence sits on the edge between, as a spreading front picks one speed from endlessly many.

Object: At each height, a steady roll-streak cross-section plus one complex wavenumber.

Selection: Claim: in the frame of the fluid at the roll centre, the streak's fastest lingering ripple has exactly zero growth, with zero group velocity (the saddle-point condition that fixes pulled-front speeds, applied as a marginality rule). The ripple's amplitude is what its rolls need against viscosity. The momentum balance then gives the mean speed. Coriolis force enters both equations, so spinning treats the two walls differently with no switch.

Size: ln Re levels, each a two-dimensional eigenproblem whose resolution rises slowly with height Reynolds number.

Consequence: A tiny pulse put on a conditionally averaged streak, at any height or Re, should have its trailing edge stay with the roll core.

Nearest: Brandt, Cossu, Chomaz, Huerre, Henningson (read: abstract and opening), https://www.mech.kth.se/~luca/papers/lucaparis.pdf. They report that boundary-layer streak instability "is found to be unambiguously convective for all streak amplitudes and streamwise stations" (laminar-transition base flows). The front rule is from van Saarloos (read in part), https://arxiv.org/abs/cond-mat/0308540.

## Source 2: generations

### 2A. The pulled lineage
Picture: Turbulence is a family tree climbing away from the wall. Each generation of eddies lays down streaks on which finer ones are born. Like an advancing front, the family is governed by its youngest tip, too weak to act on itself.

Object: Navier-Stokes linearised about a parent streak-roll pattern, daughter shaped like parent, repeating after a shift in ln(height); parent amplitude set by stress balance.

Selector (could be wrong): the lineage neither gets flushed away nor floods its birthplace. The minimum, over all tip decay rates gamma, of its spreading speed v(gamma) is zero. This fixes y(dU/dy)/u_tau = 1/kappa. No wavelength is chosen.

Size: one cell per generation, plus a wall cell; generations grow as ln(Re_tau).

Surprise: finitely many generations act as a Brunet-Derrida cut-off, which lowers the speed by pi^2 v''/(2 ln^2 Re_tau) at leading order. The lineage then needs more shear: 1/kappa approaches its limit from above as 1/(ln Re_tau + c)^2, with coefficient computable from the same linear problem.

Nearest work: Brunet and Derrida, where a cut-off's shift "has the form K(log ε)−2", https://arxiv.org/pdf/cond-mat/0005362 (read). Hwang and Eckhardt, quasilinear attached eddies, https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/attached-eddy-model-revisited-using-a-minimal-quasilinear-approximation/156A4048919DA5BB0747A694990E63EA (summary only).

### 2B. The uninvadable community
Picture: Waves of different lengths are species living on one streaky mean flow. Each drains the streaks that feed it. Turbulence is a community no newcomer can enter.

Object: the streamwise-averaged flow U(y,z,t), plus one linear wave field per resident streamwise wavenumber. Waves do not interact directly. Each forgets its initial condition, becoming the flow's top Lyapunov vector.

Selector (could be wrong): evolutionary stability. Residents have exactly zero long-time growth; every other wavelength, in an arbitrarily long box, decays. Feedback sets amplitudes; invasion picks wavelengths. Rotation enters the growth rates without any switch.

Size: a short list of wavenumbers. Proposed: about one new resident per constant factor in Re_tau, so ln(Re_tau). Cross-stream resolution still grows with Re_tau.

Surprise: hand-trimmed communities should be invadable. A one-wave state can sustain itself, yet other wavelengths should grow on its streaks. New residents arriving with speed would kink the friction curve. No resident can live on a steady streak.

Nearest work: Farrell, Ioannou, Jiménez et al., https://arxiv.org/pdf/1512.06018 (read). At Re_tau near 940 only six streamwise wavenumbers survive; each top exponent is "either exactly zero or negative"; keeping only one still self-sustains. Their fixed box has length pi h; the invasion test over all lengths, and the Re_tau law, are the additions here.

## Source 3: exact solutions of the flow equations

### 3A. The newborn ladder
Picture: turbulence wears the mean shear down until, at each height, an eddy of that size can only just exist.

Object: a travelling wave at its birth point, where low- and high-drag branches merge, solved with its own mean. At the wall, as Re grows, this is one parameter-free problem: viscous stress plus wave stress equals wall stress. Higher rungs obey the same rule. Finer rungs supply both the momentum flux and the energy drain, replacing any eddy viscosity.

What singles it out: the claim that the mean profile sits on the edge of supporting waves at every height. A birth point has no branch to choose; one eigenvalue is neutral there. The box width is its smallest possible.

Size: the wall rung used 36×36×97 points. Rungs number about log Re; identical ones are solved once.

Check: hold the mean profile fixed in a simulation and lower shear slightly in one band. Eddies of that size should vanish abruptly.

Nearest: Yang, Willis & Hwang 2019: birth near width 50 wall units, speed 11. At the birth mode, "the zero crossing takes place exactly when the solution reaches the saddle node". Higher up they use eddy viscosity. https://eprints.whiterose.ac.uk/139818/1/20181208_WR.pdf (read)

### 3B. The wall never waits
Picture: a sweep lays fast fluid against the wall. A viscous layer thickens beneath it until it can first tear itself away and lay down the next.

Object: the exact Rayleigh–Stokes layer, erf(y/2√(νt)), plus one disturbance in a small box, repeating: grow, burst, reset.

What singles it out: the claim that renewal happens at the earliest age at which any disturbance, of any amplitude and box width, can reproduce itself. That age is a birth point where one multiplier reaches one, so neither period nor width is chosen.

Friction: the Stokes stress averaged over one life, 2ρU√(ν/(πT)). The birth point fixes U²T/ν, hence arriving speed in wall units.

Size: one box fixed in wall units, independent of Re. For the logarithm, repeat outward: layers at height y renew on a time proportional to y/u_τ.

Check: intervals between sweeps at a wall point should have a hard lower cutoff. Wall suction stops thickening at ν/V, so above a computable suction no birth age exists and turbulence must die.

Nearest: Porporato 2026: surface renewal gives friction, with renewal time supplied as input (T⁺ ≈ 100). https://arxiv.org/pdf/2612.13535 (read)

## Source 4: free invention

### 4A. Every eddy on its threshold
Picture: To an eddy, smaller eddies act as syrup. Thin syrup lets it thrash and breed, thickening it; thick syrup kills eddy and brood. It settles where the eddy can only just exist.

Object: one travelling or periodic solution on a no-slip wall under constant total stress u_τ², including its own mean-flow change, at the lowest R = y²S/ν_eff where any such solution exists, over all horizontal periods. y is its peak-stress height, S the mean shear there.

Singled out by the claim: every height sits at this threshold R*. There upper and lower branches merge, so no branch is chosen. The lowest rung is exact Navier–Stokes with molecular viscosity.

Consequences: if the eddy itself carries fraction f of the stress at y, then S = u_τ√(R*(1−f))/y: a log law with κ = 1/√(R*(1−f)), both numbers from one solution. Where spin allows no solution, the wall is laminar.

Size: one solution, rescaled; independent of speed.

Nearest: Yang, Willis & Hwang (2019) derive this wall system and say such states "can be further sought using (4.5) rather than the full equations"; their higher-speed states use an adjustable eddy viscosity. **Read**: https://eprints.whiterose.ac.uk/139818/1/20181208_WR.pdf

### 4B. The eddy that wears its own copy
Picture: Far from the wall, an eddy's children are the same creature at half size, riding on its back. One box can supply its own missing small scales, like a picture containing itself.

Object: a small chaotic box at height H, resolving motions down to a fraction of H. Finer motions enter as a stress law: the box's own measured stress versus local large-scale strain, shrunk by two. Iterate until parent and copy agree. Copy the law, not a pasted flow field, so children stay in step with their parent.

Singled out by the claim: a child's effect on its parent is the parent's effect on the grandparent, rescaled. This could be false. The box is the smallest that stays alive with its own copy; halving or thirding must agree.

Size: independent of speed far from the wall, plus one wall box. Friction follows by joining them.

Consequence: in a spinning channel, the calm side's copy chain should break at a sharp height, instead of fading smoothly. Check: in full simulations, the stress–strain law should repeat from scale to scale.

Nearest: Mizuno & Jiménez (2013) feed a rescaled interior flow plane back as an off-wall boundary. **Summary only**: https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/wall-turbulence-without-walls/D90021F1F39A135761428C917CAA7E6B
Kwon & Jiménez, whose first six pages I read, report it formed a spurious buffer layer from "incoherence between the off-wall boundary and the adjacent flow": https://arxiv.org/pdf/2102.04316
