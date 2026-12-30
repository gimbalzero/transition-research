JUDGE REPORT  mode=DERIVATION  item="v9 weight of one partner"  commit=f4b75ae147439f0ec1deb58c755e7376ddf3ca00  (Ragnborg)

VERDICT: SOUND WITH LIMITS. Claims 1-4 hold (with the limits below). Claim 5 is NOT UPHELD: "reading on own paths ... gets one end by itself" is false. The check table is not converged.
Reason: both ends and the no-single-weight statement survive an independent calculation; one sentence of section 4 does not.

FINDINGS (most serious first)

1. [decides claim 5] Version 2.2's paths reading does not give the large-partner end. Only the power s^2 comes out; the coefficient does not. ragnborg_f.py (project's paths.py kprime; converged in time step and quadrature), w/s^2 at s = .01, K' against K+L, for U1 then U2:
   trio 1: -.066, -.066 against -.207, -.245
   trio 2: -.149, -.149 against -.298, -.531
   trio 3: -.0058, -.0058 against +.328, +.013 (wrong sign)
   trio 4: -.0094, -.0094 against -.077, -.052
   K' does not depend on the spectrum at all; the true a does. At the small end it also misses: -5 s^2 w from K' is 3.4 and 3.7 at s = 6 (trios 1, 2, U1; three time steps), not 1 (ragnborg_h.py, ragnborg_g.py). The repository already shows the first failure: paths_check.log.txt line C, large slow waves, K+L -39.12, K' -7.16. weight.log.txt computes no K'. So paths get neither end. "Plain pairs get the small one" is right: the loop falls as s^-4 (-5 s^2 L/P = .037, .0043, .0004 at s = 10, 30, 100).

2. [decides the "In short" wording; limits claims 1, 5] "At both ends yes [a law of size]" and "A law of the weight comes out at the two ends" hold only at the small-partner end. At the large-partner end only the form s^2 is general. The coefficient a runs from -.53 to +.33 with trio and spectrum, sign included. That is no weight by size. "What any reading should give back" can mean at most: s^2 with a trio- and spectrum-dependent a (exact, this order), and -U/(5 s^2) (loss k^2 only).

3. [limits claim 4, section 3; rule 7] The table is not converged; it has one resolution in time and one in directions.
 - Direction sampling: random turned axis sets are exact only to low degree. With a Gauss x uniform sphere quadrature (two resolutions; ragnborg_e.py, ragnborg_d.py), w at s = 1: 1U1 -.0319 (table -.040, 26% off), 2U1 -.0119 (-.022, 85% off), 3U1 +.113 (.129), 4U1 -.067 (-.076), 4U2 -.038 (-.047).
 - a at s = .01: 3U1 +.328 (table +.24); 3U2 +.0127 (table -.11, wrong sign); 4U2 -.052 (-.07); 4U1 -.077 (-.09).
 - Time grid, on the program's own 240 directions (ragnborg_a.py against the log): 1U1 -.2114 against -.2065; 3U1 .240 against .373. Trio 3 is steady in truth; its drift is the grid.
 - Small end: "within 11% at 6, 6% at 10" is sampling noise, not approach. Converged, -5 s^2 w is 0.995 to 1.029 at s = 10 and 1.0000-1.0003 at s = 100. With the program's directions trio 1 stalls at .925 even at s = 100 (ragnborg_c.py), so the committed check could not tell 1/5 from .185. The claim is better than its check.
 - All eight signs at s = 1 survive.

4. [limits claim 2] "Every trio and spectrum" needs loss k^2 and a spectrum that does not grow at large wavenumber. With other energies growing as k^2, -5 s^2 w reaches 60, 520, 5750 at s = 10, 30, 100 (ragnborg_c.py; artificial). With others bounded but non-zero at size s (power law, exp(-2k)+.3) it still tends to 1.0000 (ragnborg_i.py tail). The committed check uses only exponential spectra. For another loss k^p the legs get (4+p)/30 x U/nu(s) x k^2, so w depends on the trio through (sum k^2)/(sum k^p). The 1/5 is special to p = 2 (viscous loss), not to a turbulent loss.

5. [minor, claim 1] "a depends on ... the slope of the spectrum" is too narrow: curvature enters. Same value and slope at trio 2's waves, a = -.2977 against -.2900 (ragnborg_i.py curve). The hand step "what is left is <A A>" skips <V times second gradient>, which is also of order s^2 (by homogeneity it is like -<A A>). The s^2 result stands; the named source of it is incomplete.

6. [minor] "No coupling correction at the small end" rests on one compressed sentence. The argument needs more: the correction is linear in the trio's small momenta, and the uniform-ride identity applies with each of the three legs as carrier. The numbers confirm it.

7. [minor] K+L is of degree two in the partners' energies, so the sum of w x energy is not K+L when two-partner terms count. w is a sensitivity, not a share. weight.md has no list of free choices (rule 11): direction average, projection on P, energies held, the trio and spectrum set. No lines were written first (declared). weight.py with no argument uses 360 directions and cannot reproduce the log; argument 40 reproduces it byte for byte.

RULINGS
(a) 1/5: derived. Eddy viscosity from much smaller swirls, nu = (1/15) int theta (5E + p dE/dp), theta = 1/(2 nu(p)), nu = p^2 (formula from memory). Parts integration gives (1/15) int 6 theta E = (2/5) int theta E. Per single wave of energy U per direction: (2/5) U/(2 s^2) = U/(5 s^2). Numerics agree. P goes as 1/(sum of losses), so dP = -(U/5s^2) P: right, although the partner's loss is what makes it fast (the large end is s -> 0, where it is slow). Loop: zero at this order, falls two powers faster. Two-partner terms: negligible for bounded spectra. Small-argument end: order s^0 vanishes exactly (uniform ride, any loss law); s^1 by q -> -q; s^2 confirmed to s = .01, loss k^2, k^(2/3) spot-checked, loss alike.
(b) The program computes w as defined: three loop places, both partners of a line (the factor 1/2 is cancelled by the two labellings), each two-partner term once per partner. My own route (ragnborg_ladder.py: stationary moment equations, no time grid, no project code, no K/L split) agrees on the same directions at s = 1: 1U1 -.040134 against -.040121, 1U2 .025623/.025639, 2U2 .11493/.11495; also s = 6 and small s within the grid error. Accuracy carries signs and the two powers, not the table's digits.
(c) Claim 3 follows; one counter-pair suffices. At s = 1, trio 2: trio energies U1 with others U1 give -.012, with others U2 +.176 (ragnborg_j.py), so the others alone flip it. Another normal: trios 2 and 4 have w parallel to P, so the flip is real there. In trio 1 it is not: read on the first leg, 1U1 and 1U2 are both negative. s = 1 is "the trio's own size" only for trios 1 and 2. It is a statement about K+L (whole first correction), not the loop alone. "Loss alike": confirmed, w tends to a constant that varies with trio and spectrum, sign included.
(d) Too far: findings 1, 2. Prior art, all from memory, not looked up: spectral eddy viscosity of distant small scales (Kraichnan 1976); non-correction of the coupling by Galilean invariance (Forster, Nelson and Stephen 1977; Yakhot and Orszag 1986); removal of sweeping and strain by large scales (Kraichnan's Lagrangian-history theory 1965; Belinicher and L'vov); nonlocal triads (Brasseur and Wei 1994). Both ends look like known physics; I would claim no novelty.
(e) Allowed wording, all at: first order beyond pairs, second moments held, no mean flow, direction average, read along P.
 1. "With loss k^2, a partner much larger than the trio enters as s^2; the coefficient depends on the trio and on the spectrum near its waves (value, slope, curvature), in size and sign."
 2. "With loss k^2 and a spectrum that does not grow at large wavenumber, each much smaller partner adds a loss k^2 U/(5 s^2) to every leg, so w -> -1/(5 s^2); the loop falls faster."
 3. "In between, w is not a function of s alone: in the cells tried its sign changes with trio and spectrum."
 4. "With a loss alike for all, w tends to a constant that depends on trio and spectrum, not to -1/(5 s^2)."
 5. "Plain pairs give the small-partner end. Version 2.2's paths give the s^2 power at the large-partner end but not its coefficient."

SAFE SENTENCE FOR OTHER VERSIONS
"On paper, at first order beyond pairs with loss k^2 and no mean flow, much smaller partners act on a trio as a common viscosity U/(5 s^2) and much larger ones only as s^2 with a coefficient that depends on trio and spectrum; in between there is no weight by size alone, and version 2.2's paths do not give the large-partner coefficient."

MAY CLAIM: wordings 1-5.
MAY NOT CLAIM: that any reading here gets the large-partner end; a universal weight at that end; the table's digits or its "within 11% / 6%"; anything about real strength, shear, walls, a turbulent loss law, or which sizes carry the action in a flow.
NOT CHECKED: tools/verify_logs.py (the files are .py.txt; I reran weight.py.txt 40 directly and diffed: identical; its 0.1 absolute tolerance would not discriminate these numbers anyway); weight.py with 60 or 10 directions; the "fast partners" lines beyond reading; K' on any reading other than 2.2's paths (kprime, which leaves out the D part of the path averages); the prior art. No closed file opened. Nothing written in the repository (worktree clean). No process of mine left running; my work directory is removed, programs kept beside this report. No prediction is frozen here, so blindness does not apply.
PROGRAMS in /tmp/claude-0/s/982888984227/scratchpad/: ragnborg_ladder.py, _a, _c, _d, _e, _f, _g, _h, _i, _j.py. _f, _g, _h read the worktree's folder.
