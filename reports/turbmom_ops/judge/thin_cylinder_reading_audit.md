JUDGE REPORT  mode=AUDIT  item=thin cylinder reading  commit=92f154d2
VERDICT: UPHELD WITH LIMITS

The arithmetic, the exact stress and the readings hold. "Not shorter" is only a statement of no resolved difference, to about 0.1 to 0.15 in ln. It also depends on which channel is chosen. "Eddies" must read "mixing length".

I fetched the source lawfully by curl from the README's Stanford address (12.5 MB, 165 pages). I read its sections 2.1, 2.5, 2.6.1, 3.1, 3.2 and its conclusions, and looked at figures 3.1 and 3.6. My copy is deleted. `verify_logs.py` gives OK for `length.py` and `turbmom_neves_check.py`. Numbers marked * are my own read-only calculation from committed data. "Own Re_tau" means interpolated linearly in 1/Re_tau between Lee & Moser's 182 and 543.

FINDINGS

1. [decides] **The choice of channel changes sentence (a).**
Mean ln length ratio over y+ 15 to 30, blind reading*:

| Channel compared with | radius 43 | radius 21 |
|---|---|---|
| Re_tau 182 | +0.03 | 0.00 |
| the cylinder's own Re_tau (214, 239) | 0.00 | -0.04 |
| Re_tau 543 | -0.09 | -0.12 |
| equal pressure gradient in wall units (channel Re_tau 749, 1553) | -0.10 | -0.14 |
| equal loss of force r tau at each height (555 to 637, 919 to 1155) | -0.10 | -0.14 |
| Re_tau 5186 | -0.12 | -0.15 |

- Re_tau is thickness over viscous length in both flows, so the definition matches and the source makes the same comparison. The dynamics do not match: the cylinder's driving force in wall units is 4 to 9 times weaker than in the channel at 182.
- If the channel's shortening comes from the driving force or the loss of r tau, the cylinder is shorter than its proper partner by 0.10 to 0.14. If it comes from the thickness, it is not.
- The data do not choose between these. (a) and (b) must always appear together.
- `direction_two_walls.md`:156, "a stress that falls around a cylinder adds nothing to that", is therefore not supported. It assumes the comparison at equal thickness.

2. [decides] **"Not shorter" does not survive as a strict inequality.** The parts, kept separate:
- *Reading:* 0.005 in stress moves the four-point mean by about 0.04 to 0.05*. The stated ±0.003 gives 0.02 to 0.03. That is mostly systematic, so averaging four heights does not reduce it.
- *The figure's own channel lies 0.015 to 0.018 low.* If the cylinders are low too, their lengths are about 0.12 to 0.16 longer*. This is one-sided and favours (a), but the cause is unknown. The velocity figure speaks against applying it.
- *Averaging:* 2.5 and 2.1 delta/u_tau, about 500 wall time units, around a perimeter of 268 or 141 wall units. The source sees three to four streaks, and two. No statistical error is given. For scale, 3% in the turbulent stress moves the mean by about 0.10 to 0.12*. Agreement of the total stress with its exact line does not bound this error. Both figures share the same sample, so they do not test it.
- *Second route, velocity figure:* one common factor on the length for y+ 15 to 30 gives, against 182, +0.01 (-0.03 to +0.06) at radius 43 and +0.01 (-0.04 to +0.06) at radius 21. Against own Re_tau it gives -0.02 and -0.04, each ±0.05*. This supports the central value.
- *Range of y+:* against 182, radius 21 goes from 0.00 at y+ 10 to -0.04 at 40, -0.09 at 50 and -0.14 at 60. Radius 43 goes the other way, to +0.18 at 60*. The sentence holds only from 10 to about 30 or 40.
- My judgement of the total is about ±0.1 to 0.15, with the sampling part estimated, not known. A shortening above about 0.15 against a channel of similar Re_tau is disfavoured. One of 0.05 to 0.10 is not excluded.
- For (b), the sign is probable: both figures give -0.12 to -0.16. The size is not established, and 0.12 against 0.15 is not a resolved difference.

3. [limits] **"Eddies" is too strong; the mixing length is one measure among several.**
- At equal y+, the eddy viscosity is lower than in the channel at 182 by 0.12 to 0.17 (radius 43) and 0.26 to 0.40 (radius 21) in ln*.
- In local units (distance and length scaled with the local stress), the cylinder's length is longer by 0.13 to 0.24 and 0.21 to 0.33*.
- The source's direct measures are mixed. Streak spacing is about 100 wall units at y+ 12, and near-wall vortices are weaker but of similar radius, which supports (a) in spirit. Streaks are longer along the axis. The azimuthal correlation length of wall pressure is smaller.

4. [limits] **(c) is like for like with (b), not with (a).**
- (c) compares version 1 with its own length at constant stress, and the matching measurement is (b): -0.29 against -0.12, and -0.46 against -0.15.
- The partner of (a) is version 1 on the cylinder against version 1 in the channel at 182: -0.17 and -0.33, or -0.19 and -0.36 at own Re_tau*. The measured values are +0.03 and 0.00.
- Set beside (a), the numbers in (c) overstate the fault, because version 1's own channel shortening of 0.13 is inside them.
- Either way the excess is about 0.31 to 0.33 at radius 21, which clears the uncertainty. At radius 43 it is 0.17 to 0.20, which is marginal.
- "Two to three times too much" is a ratio with a poorly known denominator. The difference is the safer statement.
- (c) is version 1's formula evaluated on the exact stress, not a solve and not a friction result.

5. [limits] **The three readings are independent only as readings.**
- All use one printed figure from one simulation. Their agreement tests digitising and nothing else.
- The second reader knew the first, as stated.
- The blind reading contains none of the project's numbers. That the reader saw none rests on the README and the roster; no brief is committed. The source's own text and caption were visible, as declared.
- My own rough trace of the same figure (400 dpi, started from the blind values, so not independent) lies 0.001 to 0.005 below the blind reading and close to the second. The stated ±0.003 is slightly tight. The conclusion does not change.

6. [supports] **The stress is exact for this flow.**
- The source's equation 3.2.1, with no slip at the wall, zero shear and zero radial velocity at the edge, and a uniform axial pressure gradient, gives the README's formula. I re-derived it.
- It requires a statistically steady mean. The source's figure 3.2 shows the computed stress on the line.
- The mean shear as total minus turbulent stress, and l = sqrt(-uv)/S, are correct. So is the sign: a turbulent stress read too low gives too short a length.
- The stresses 0.41, 0.56 and 0.84 are right. They follow from geometry and are not measurements. Most of the fall is spreading: r tau at y+ 30 is still 0.97 and 0.95 of its wall value.

7. [limits] **The source disagrees with itself at radius 21.** Its table gives an edge velocity of 14.3 (14.2 from its C_f), about 0.3 above its figure, or roughly 2%. If that is a friction-velocity error it enters the stress twice. The check page lists this as open; the README does not mention it.

8. [minor] The README says the source blames the measurements for the near-wall disagreement. The source does mention measurement difficulties. Its conclusions, however, attribute the difference in near-wall stress and intensities to the experiments' much larger a+.

9. [minor] README, readings table: the second reading's file is `second_reading.csv` / `second_reading.py`, not `validation/turbmom_neves_check.py`.

10. [minor] `direction_two_walls.md`:157 says "not shorter" is known better than 0.1. Finding 2 contradicts this. The README's "safe against that" is true only for the figure's channel offset.

WHAT THE RESULT MAY CLAIM (may be given to people developing laws, in these words)
> "In one 1992 simulation of flow along a cylinder (radius 21 and 43 wall units, one wall, stress-free outer edge), the mixing length at equal y+ from 15 to 30 is the same, within about 0.1 to 0.15 in ln, as in a plane channel at Re_tau 182, and probably shorter, by roughly 0.1 to 0.15, than in a channel at high Re_tau. The total stress at y+ 30 is 0.41 and 0.56 of the wall value, mostly because it spreads over a larger area. Which channel is the right partner is open. The eddy viscosity is lower than in the channel."

- *Rejecting a law:* it may count against a form, at radius 21, when the form is evaluated on the exact stress and compared like for like, and its length is off by clearly more than about 0.2. Version 1's length formula at radius 21 meets that. At radius 43 it is indicative only. It should not be the sole ground for discarding a law, because it is one source with an unstated sampling error.

WHAT IT MAY NOT CLAIM
- That the eddies are unaffected by curvature, or by the fall of the stress.
- That the length is proven "not shorter", or any size finer than about 0.1.
- Any trend between radius 43 and 21.
- That stress lost and stress spread are shown to act differently.
- Anything beyond y+ of about 40, for other radii, for real growing boundary layers, or for the annulus.
- That three readings are three confirmations.
- Any constant or form chosen from it, or any statement about friction.

NOT CHECKED
- The 1994 journal version and other thin-cylinder simulations.
- The true sampling error, which the parts of the report I read do not state.
- `digitize.py`, `second_reading.py` and `blind_reading.py` were not re-run, since they need images that are not committed.
- The mapped-streak theory in `thin_cylinder_check.md` part 2, and the -0.61 and -0.58 to -0.77 quoted for other forms.
- R04, R25, R37 and R40 were seen only as search hits, not re-audited.
- No closed file was opened. No repository file was changed. My scratch directory is removed.

Noor
