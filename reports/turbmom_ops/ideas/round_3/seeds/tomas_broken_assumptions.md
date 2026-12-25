SEEDER REPORT  source=broken assumptions about an eddy's memory and lifetime (Tomas)

**Seed 1: Folded, not forgotten**

- **Assumption broken:** memory fades irreversibly as time passes. Relaxation and viscoelastic closures make it, following the line of [Crow 1968](https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/viscoelastic-properties-of-finegrained-incompressible-turbulence/CF20D325C94C57E9A82C87251FF6CE30). Crow's memory function is not itself a single time.
- **Core:** Shear does not erase what an eddy was given. It folds it into the eddy's tilt, where it can come back. An eddy truly forgets only when other eddies or viscosity scramble the tilt before it unfolds, so net forgetting is what is lost minus what echoes back.
- **Everyday picture:** a drop of dye sheared into an invisible streak that reappears when you crank backwards.
- **Carried:** how the fluctuations are spread over tilt, leading against trailing, with their phase.
- **What sets the memory time, and why nothing is fitted:** the net flux into ever finer tilt, forward minus return. Both come from the nonlinear term of Navier-Stokes acting on tilted waves.
- **Surprise:** a brief reversal of shear hands momentum flux back. Stronger surrounding turbulence could lengthen memory, by returning more than it destroys.
- **Puzzles:** 8 (very fast shear is pure folding), 4 (folded memory supports mixing where the shear stress vanishes).
- **Where the analogy breaks:** plasma and 2-D vortex echoes live in systems with fewer ways to scramble than 3-D turbulence has.
- **Sources:** read [fluidization of plasma turbulence](https://ar5iv.labs.arxiv.org/html/1808.04284). Search summaries only: [2-D vortex fluid echoes](https://nnp.ucsd.edu/pdf_files/Yu_PRL_94_05.pdf).

**Seed 2: The group remembers what the member forgets**

- **Assumption broken:** memory belongs to one eddy or one parcel, which has a lifetime. Mixing-length, lifetime and particle-following pictures make it.
- **Core:** Each parcel loses its past, but the arrangement of several parcels need not. Certain combinations of their separations and shape stay fixed on average while every member wanders. Momentum transfer remembers through these shared arrangements.
- **Everyday picture:** dancers each forget where they started, while the figure of the set persists.
- **Carried:** the joint shape and size of small clusters (pairs, triangles, tetrahedra).
- **What sets the memory time, and why nothing is fitted:** the slowest-decaying function of cluster shape. Its decay exponent is an eigenvalue of the many-point evolution operator. Some functions do not decay until the cluster meets a wall or the largest scale.
- **Surprise:** points deep inside the flow keep a trace of the outer size and shape that dimensional analysis would discard. A thin inner cylinder would cut the set of allowed shapes differently from a flat wall.
- **Puzzles:** 5, 1, 7.
- **Where the analogy breaks:** these conservation laws are established for particles and scalars carried by random flows. Momentum is also pushed by pressure and acts back on the carrier.
- **Source:** read in part [Falkovich, Gawedzki and Vergassola](https://ar5iv.labs.arxiv.org/html/cond-mat/0105199).

**Seed 3: Forgetting is a meeting, not ageing**

- **Assumption broken:** memory drains continuously, with a mean time that exists. It underlies rate equations for stress or time scale.
- **Core:** An eddy keeps its momentum essentially whole until something resets it: a wall, a larger eddy, or fluid of opposing spin. Waiting times for such meetings are broad. In some places the typical age and the average age are wholly different, and the average may not be set by anything local.
- **Everyday picture:** a rumour is not worn down by the clock; it ends when it meets someone who corrects it.
- **Carried:** the age distribution of the momentum at each point, and where it was last reset.
- **What sets the memory time, and why nothing is fitted:** the first-passage time of a parcel, moving with the very motion it helps make, to the next reset surface. Geometry gives the surfaces, and self-consistency gives the motion.
- **Surprise:** two flows with the same local shear and intensity mix differently because their return paths differ. A round jet and a plane jet offer different odds of meeting.
- **Puzzles:** 1, 4 (old momentum arrives from elsewhere), 5, 7.
- **Where the analogy breaks:** renewal theory treats resets as independent jumps, whereas real fluid is continuous and pressure changes momentum between meetings.
- **Source:** read [wall flows as first-passage problems](https://arxiv.org/html/2612.13535). That paper chooses its rate constants, including von Kármán's; this seed asks for them from the meetings themselves.

**Seed 4: The eddy's clock counts angle, not seconds**

- **Assumption broken:** memory is a duration, one for the whole stress, set by energy over dissipation or by one over shear.
- **Core:** An eddy lives through a turn. It starts leaning against the shear, grows while being stood upright, and dies as it is laid over. Its age is its tilt, and each velocity component reads that clock differently: the cross-stream motion dies, while the streaks it leaves behind stay.
- **Everyday picture:** a sundial, not a stopwatch.
- **Carried:** tilt angle relative to the mean strain axes, which observers in any frame agree on, plus the separate residue left in streaks.
- **What sets the memory time, and why nothing is fitted:** the tilt follows exactly from kinematics, arctan(shear × time) for uniform shear, and the cross-stream amplitude follows its cosine squared in the inviscid linear case. The turn rate of the wave crests and the Coriolis turning of the velocity are separate rates.
- **Surprise:** rotation or curvature need not change the lifetime to calm a side. It can change what the eddy does at each tilt, so the same turn returns momentum instead of carrying it. Where shear is zero the clock stands still and memory there is borrowed from neighbours.
- **Puzzles:** 2, 3, 4, 8.
- **Where the analogy breaks:** this is one linear wave. It does not say who creates the next backward-leaning eddy, or how strong it is.
- **Source:** read in part [Encinar and Jiménez on linearised eddies](https://ar5iv.labs.arxiv.org/html/1911.06096). The rotation and frame statements are my own reasoning and memory.

**The extra question, across the four.** An eddy remembers whatever its motion can undo or whatever it shares with others. It forgets when scrambling outruns return (1), when the arrangement relaxes (2), when it meets a reset (3), or when its turn is complete (4).

Several PDFs would not open as text. Only the pages marked "read" above were read, through a summarising fetch tool.
