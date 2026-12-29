GROWER REPORT  idea=self-recorded-crowd  commit=76a23e3
CARD  seed=A4+Y3  round=v7-1  (Eirny)
All numbers are screen-grade, from one hand and made-up nets. No wall or scored flow was solved.

**Core.** Nobody else is described. Each followed swirl hears recordings of followed swirls and, the sharpening I add, each recording answers. Nature would need a swirl's partners to act like strangers with the right statistics, plus their reaction to that swirl.
Picture: a choir practising with tapes, each tape bending a little when you sing at it.

**The first question**
- **Answer, forced.** A recording that never answers can only give energy. The input is the recorded force's spectrum smoothed by the hearer's decay, which is never negative. That leaves viscosity as the only drain. The answer is the partner's mean response, taken from its own equation. No number enters.
- **Orientation.** A record may be moved only by symmetries the crowd's statistics has: shifts along uniform directions and time, and reflections. No rotation under shear, no change of height at a wall.
- **Place.** Only the ride is left. A record is taken relative to its own path and replayed on the hearer's (F2). Which point's path an extended wave follows is not fixed.
- **Resizing.** Not needed if every size is followed. Interpolation between sizes is a numerical limit.

**Forms.** No constants, no calibration flow. u_k' = L u_k + pushes + stirring; L holds viscosity and mean shear.

**F1, tapes with an echo (integral over the past).**
u_k' = L u_k + sum M v_p v_q - int Gamma_k(t,s) u_k(s) ds.
v are independent records; Gamma is built from the records' two-time averages C and answers G.
- This is Kraichnan's direct-interaction closure written as a process (from memory), so it is not new.
- Energy per trio: transfers go as A_i times one shared integral, and sum A = 0. Averages are possible (real process).
- A common uniform ride is exact. A ride that differs between tape and hearer is not.
- A trio's memory ends by the others' echo and noise. An isolated trio's copies disturb it too, which the real trio does not suffer.

**F2, tapes along paths (carried record).** As F1, with records and answers measured along fluid paths.
- Both rides are exact by construction. This is the Lagrangian-history family (Kraichnan; Kaneda). A search summary gives Kaneda's constant as 1.72 with no free number.
- Free choice, a gap: which quantity is recorded changes the answer.
- Energy (from memory) and possible averages: not shown by me. Nothing computed.

**F3, a live trio in a taped crowd (a small simulation in a bath).** The followed trio keeps its exact three-body motion. Each member hears its other partners as noise plus echo, computed from the live trio's own C.
- An isolated trio is exact, slaved swirls included.
- Averages are possible (sampled process).
- **Energy is not kept:** on the test net, what one trio pays and the others receive differ by 10 to 22%.
- A common ride is not exact across the noises unless the trio shares one tape. What counts as "ride" is then a choice.

**By hand and program: one driven trio, losses 5, 1, 1, two unstirred**
- Case R: x' = -5x+2yz+f, y' = -y-xz, z' = -z-xy, noise strength 40. Exactly, y+z and y-z die, so both fed energies are 0. F1 gives .295 each. A one-rate version gives .54.
- Case P: x' = -5x+yz, y' = -y-2xz+f, z' = -z+xy, noise strength 20. Energies (x,y,z): exact .195, 8.04, .975; F1 .38, 6.18, 1.90; one-rate .39, 6.11, 1.94.
- Same tapes without echo, case P: runs away.
- F1 with a ride mismatch of spread W: at W=1 almost unchanged; at W=10 the fed energies fall from .38, 1.90 to .035, .18. The exact trio has no such effect.
- F3 on one trio is the exact trio by construction, so it is no test.

**Test where F3 can fail: two trios sharing the stirred swirl y** (losses y 1, each partner pair 5 and 1; noise strength q).

| q | y loses: exact / F1 / F3 | fed pair, loss-5 and loss-1 energies: exact | F1 | F3 |
|---|---|---|---|---|
| 15 | .59 / 2.55 / .84 | .030, .151 | .127, .637 | .033, .164 |
| 30 | 5.9 / 7.9 / 6.1 | .298, 1.49 | .393, 1.97 | .24, 1.20 |
| 60 | 18.0 / 19.4 / 18.1 | .905, 4.53 | .967, 4.85 | .815, 4.09 |

- F1 is pairs with whole memory.
- Bare guesses at q=30, for y's energy (exact 9.09): all energies equal 1.15; no exchange 15.
- F3's y is near, but its fed swirls are 8 to 20% low at q=30 and 60. Its y figure partly benefits from the energy it fails to keep consistent.
- Halving the step moves the exact values by at most 3%. F3 at q=30, other seed and step, moved at most 3%. F3 at q=15 and 60 had one run each.

**Followed against given.** The nets: nothing is given. A channel at Re_tau 1000: two-height, two-time tables for 400 sampled wave pairs, 100 heights and 100 ages are about 7e9 complex numbers. A direct simulation holds about 1e9 values (from memory). **As written, the followed set is not smaller than the flow.** Given: viscosity, walls, drive.

**Limits**
- Still flow: exact. With linearly stable mean shear, small records die. Whether a second, self-kept state exists at a wall is unknown.
- Wall: divergence-free no-slip records give stress as y³.
- No shear: zero stress by symmetry.
- No viscosity, truncated: F1 allows equipartition (from memory).
- Constant change of frame: exact. Rotation: Coriolis sits in L.
- Plain shear removes no term.

**Surprising prediction.** In a box simulation, keep a chosen set of triads live. Replace everything else they hear by recordings from a different run at the same forcing, ride aligned, plus the computed echo. Their mean transfer should match the original, though no partner is the real one. Without the echo the same tapes can only pump them.

**Reach, if it closed.** One equation for box, free shear and walls. 2-D and 3-D only add directions to C and G.

**What would count against**
- F1: it already misses the slaved trio and a ride mismatch.
- F2: a recorded-quantity choice that nothing forces, or an impossible average.
- F3: its gain over F1 vanishing as partners multiply, or no energy-keeping echo existing.
- Core: in a solved large system, independent records with the exact mean echo still miss a followed set's transfer, however many records.

**Weakest point, as a fact.** With independent strangers and many partners, the crowd is the direct-interaction closure. Version 7's page says "not the pair closure again". F3 differs only through the trio's own coupling, which is one among very many partners, so I expect its difference to fade as partners multiply. I have not computed that.

**Forms tried: 9; kept 3 (F1, F2, F3)**

| tried | outcome |
|---|---|
| tapes, no echo | only gives energy; dropped |
| F1 | kept |
| F1 with one decay rate per swirl (algebraic) | like F1 in P, worse in R; dropped |
| tapes of the whole force, source's echo removed | by hand, the loop is satisfied by any echo, so it fixes nothing; dropped |
| tapes of velocity gradients only | needs a cut between carrier and carried sizes; dropped on paper |
| parcel records, borrowed pressure curvature | loses spatial arrangement; dropped on paper |
| F2 | kept, paper only |
| F3 with the answer from nudging the live trio | sampling blew up at the sixth pass; dropped |
| F3 with the echo computed from C | kept |

**Comparisons made**
- Two one-trio cases against exact: F1, one-rate, no echo, and F1 at W = 1, 3, 10.
- Three five-swirl nets against exact: F1 and F3.

The couplings were my choice. F3 was built after seeing F1's one-trio misses.

**QUESTIONS FOR THE LIBRARIAN**
1. Has Kaneda's or Kraichnan's path-based closure been worked for walls here? I did not open `DERIV_LRA_T.md`.
2. Has a live triad in a direct-interaction bath been tried?
3. Has the recorded-surroundings test with an echo been run anywhere in the project?

**Sources and housekeeping**
- I read no paper. One search summary was used for the 1.72: [Kyoto repository](https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/bc3c8798-64dd-495c-90e0-0f3a15a05f2b/content), [RIMS note](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0661-18.pdf). Which of the links it drew on I could not tell. Everything else is from memory.
- The repository is unchanged.
- I removed my scratch directory, `/tmp/claude-0/s/704935686741/scratchpad/eirny.f0n9`, as the scratch rule asks. **The programs are therefore gone**, and a tester has to rebuild them from the equations above.
- A final process listing showed another agent's `trio.py` run (in a `ljufa.*` directory). I did not touch it.
