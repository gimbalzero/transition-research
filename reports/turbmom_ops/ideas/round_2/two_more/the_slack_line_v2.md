> **Coordinator's ruling, 2026-12-23 (note by Maya).** A law, form, control or "law minus its idea" column without a pipe term, run as a pipe at Re_tau 181, 550 or 1000, *was* the channel there: equations count, not names. For every such form on this card the smooth-channel rows near those numbers and their open-channel twins are calibration rows, for good. A term that is present but changes nothing doesn't count as a pipe term. A length chosen while looking at pipe data at those numbers gives the channel the same answer, so the channel there is no independent test of it.

GROWER REPORT  idea=the_slack_line (second version)  commit=the commit that carries this file

# The slack line: an eddy reaches as far as the tension on its line lets it

Ines. Screen-grade. Numbers: [the_slack_line_v2.py](the_slack_line_v2.py) (seconds; channel and pipe only through `starter.py`; plates evaluated pointwise, the starter has no plate). Wall units throughout.

## 1. In five lines

- One local law, no height picked out, no quantity read from anywhere but the point itself.
- **No constant is set.** Every number is taken as it stands.
- The rise of the shear comes out with the right sign in every channel and pipe; the plates hardly move.
- It does **not** give the flat shortening: near the wall there is far too little of it.
- On a thin cylinder it shortens too much.

## 2. Core

Think of the momentum carried towards the wall as tension on a line. Where the line is taut, a disturbance travels far along it. Where part of the tension has been let out before it arrives, the line is slack and the disturbance dies sooner. So the reach of an eddy at height y is not only a matter of how far the wall is: it is cut by the fraction of the wall's tension that is left there. Two things slacken the line: a force between the point and the wall takes tension out (channel, pipe), and in a pipe the line is also spread over a shrinking area as one moves in.

The assumption I replace: **the mixing length at a wall distance y is the same function of y+ whatever the stress does above the wall.** Here it is a function of y+, of the tension left and of the area, all taken at the point. A lower length means a lower eddy viscosity and a higher mean shear for the stress that remains, which is (B). Nothing happens on a plate because its tension is nearly whole through the wall layer.

What is exact: S + (-uv) = tau. What is assumed: a length; local balance; a power of the tension; damping by the patch's own Reynolds number; a power of the area.

## 3. The complete law

`t` = total stress over wall stress at the point; `a` = area ratio (1 flat wall, 1 - y/R inside a pipe); `y` = wall distance in wall units.

```
q = y^2 |t|                                  (a patch's own Reynolds number, squared)
M = 0.160801 y^2 * [1 - exp(-sqrt(q / 635.04))]^2 * min(|t|, 1)^1.278 * a^0.704
S = 2 t / (1 + sqrt(1 + 4 M |t|))            (that is, S + M S |S| = t)
```

M is the square of a mixing length. Channel and pipe: t = 1 - y/h. Plate: t from the file. Two walls with unequal stress: each wall has its own region up to the zero of the stress and its own wall units.

**The numbers.** 0.160801 is 0.401 squared, the slope the packet uses. 635.04, 1.278 and 0.704 are carried over unchanged from an earlier fit that is not mine; I neither derived them nor refitted them for this round. **I set no constant**, so I name none and give no bracket. The price is that the law is not tuned to zero friction error anywhere: on channel 5186 it gives U_b+ = 24.119 against 24.104 in the data.

**Count, honestly:** four numbers from data by way of that earlier fit (slope, damping number, two powers), one shape from van Driest (the exponential), and the choice to cut the size of the length by the tension, with the cap at 1. I chose the cap so that a stress larger than the wall's does not lengthen the size of an eddy; it may still weaken the damping.

### What each piece is for

- **The power on the tension, inside M.** This is the idea. Without it (G0 in section 8) the law knows about the falling tension only through the damping and the local balance, and that is far too little: the channel's shear then falls where the data's rises.
- **The cap at 1.** It matters only where the stress exceeds the wall's: adverse pressure gradient, a wall losing its stress. It keeps the far-wall size from growing without limit as the wall stress goes to zero.
- **The damping.** It is the ordinary one, written in the patch's own Reynolds number, so it too reads the local stress. At y+ 5 it gives a good part of what little shortening there is; higher up the size factor gives most.
- **The area.** It is the only thing that separates a pipe from a channel at equal stress. It is a property of the geometry and asks nothing about the flow's name.

### Where the number would come from (question 2)

The one number that carries my idea is the power on the tension. I cannot derive it. Two readings are clean: a line's speed goes as the root of its tension (length as t^0.5, form G2), and a momentum flux sets a velocity as its root, which is the same thing. The number I use is larger, 0.639 on the length, and larger does better here. What would have to be known is how the correlation length of the wall-normal motion at fixed y+ changes when only the stress above is changed, at one Reynolds number. That is a measurement of the power itself, and I know of no file that holds it.

## 4. Flows

Rise: mean ln(S/S of the same law at channel 5186) over y+ 10 to 40. U_b+ bulk velocity (plate: U+ at y = h). The last two columns are forms of section 8.

| flow | data rise | G1 rise | U_b+ G1 | **law minus its idea** (no slackening) | G3 (mean tension) |
|---|---|---|---|---|---|
| channel 109 | +0.144 | +0.073 | 14.002 | -0.076 | -0.007 |
| channel 150 | +0.074 | +0.051 | 14.967 | -0.053 | -0.004 |
| pipe 181 | +0.116 | +0.088 | 14.237 | +0.005 | +0.045 |
| pipe 361 | +0.032 | +0.042 | 16.255 | +0.003 | +0.022 |
| pipe 550 | +0.015 | +0.027 | 17.403 | +0.003 | +0.015 |
| pipe 1000 | +0.004 | +0.014 | 18.978 | +0.002 | +0.008 |
| plate 252 | -0.007 | +0.008 | 19.340 | -0.008 | -0.003 |
| plate 359 | -0.021 | +0.004 | 20.139 | -0.004 | -0.002 |
| rms of rise - data | | **0.031** | | 0.099 | 0.066 |

The pipe files integrate to U_b+ 14.637 (180), 16.195 (360), 17.271 (550), 18.868 (1000). U_b+ of G1 is unchanged between 4000 and 8000 points to 0.0001.

The idea does most of the work: without slackening the channel has the wrong sign and the pipe next to nothing. But at channel 109 the law gives half of the measured rise.

## 5. Evenness (question 3): the law fails it

-ln(l/l_5186) at y+ 5, 7, 10, 15, 20, 30, 40:

| flow | G1 | measured |
|---|---|---|
| channel 109 | .05 .07 .10 .15 .19 .29 .39 | .34 .33 .33 .34 .34 .33 .36 |
| channel 150 | .04 .05 .07 .10 .14 .20 .26 | .22 .21 .20 .20 .20 .19 .22 |
| pipe 181 | .04 .06 .08 .12 .15 .22 .30 | .26 .25 .25 .25 .24 .22 .23 |
| pipe 361 | .02 .03 .04 .06 .07 .10 .14 | .11 .10 .09 .09 .08 .07 .08 |

**Where and why.** Everywhere under y+ 30. At y+ 5 the tension is still 0.95 even at Re_tau 109, so a power of the local tension has nothing to work with. The assumption that fails is **locality**: that the line is slack where it is measured. The data say the lower part of the layer is slack by the amount that belongs to about y+ 30. I tried to mend it inside the core by letting the line feel its mean tension from the wall up (G3). That makes it worse, since the mean is tauter than the local value. A mend would need the line to feel tension from **above**, which is not my core any more. I leave it broken and say so.

One thing to set against this: at y+ 30, where the measurements and the law are both free of any argument about the sublayer, the law gives .29, .20, .22, .10 against .33, .19, .22, .07.

## 6. Pipe against channel, plate (question 4)

At equal stress and h the only difference is the area: ln(l_pipe/l_channel) = 0.352 ln(1 - y/h). At h = 181 and y+ 5, 7, 10, 15, 20, 30, 40 this is -.010, -.014, -.020, -.030, -.041, -.064, -.088. The measured 4 to 8% at every height is met at y+ 20 to 30, slightly passed at 40 and missed below 20. Again locality: the area is read where the point is.

Plate: at y+ 40 the tension is still above 0.9, so the length there is shortened by a few per cent at most (-ln l +.048 at 252, +.024 at 359) and at y+ 5 to 15 by nothing. Measured: +.06 and +.00 at y+ 40, scattering about zero below.

## 7. The common thought experiments (question 1)

| law | E1 | E2 | E3 y+ 15 | E3 y+ 25 | E3 y+ 70 (my addition) |
|---|---|---|---|---|---|
| **G1** | -0.001 | +0.122 | 0.000 | 0.000 | +0.084 |
| G2 | -0.001 | +0.068 | 0.000 | 0.000 | +0.033 |
| G3 | 0.000 | -0.021 | 0.000 | 0.000 | -0.094 |
| minus its idea | +0.001 | -0.131 | 0.000 | 0.000 | -0.151 |

(E1, E2: mean ln(S/S own 5186), y+ 10 to 40. E3: against the same law in the channel at 1400.)

- **E1:** nothing. **E3:** nothing below the dip, by construction: a local law cannot know about a dip higher up. Kwame's card gets the same zero; Viktor's gets +0.055.
- **E2 is where the law says something odd.** By height, ln(S/S_5186) at y+ 5, 10, 15, 20, 30, 40: -0.05, -0.01, +0.04, +0.09, +0.16, +0.24.

Why the sign changes: near the wall the tension in E2 is almost whole, so the length hardly shortens, while the stress that has to be carried is already smaller than in the reference and the shear is a little lower. Higher up the slackening takes over.

**The surprising prediction.** In E2 the change of the shear has **opposite signs** at the two ends of the buffer layer: down by about 0.05 in ln at y+ 5 (range 0.02 to 0.10) and up by about 0.24 at y+ 40 (range 0.12 to 0.3). The ranges are my judgement from G1, G2 and the known weakness of locality, not a computed error. A simulation that finds a rise of 0.1 or more at y+ 5 kills the law.

A second, smaller one: in E3 the shear **at** the dip (y+ 70) is higher by 0.08 in ln than in the undisturbed channel at equal height, although the stress there is lower by 0.30.

## 8. Forms and fates

| form | how it is built | fate |
|---|---|---|
| **G1** | size cut by the local tension to the power 1.278 on M | **handed in** |
| G2 | size cut as the velocity of the patch: M times min(t, 1) | dropped: rms 0.044, channel 109 rise +0.041 |
| G3 | size cut by the mean tension from the wall to y (an integral, not a point) | dropped: rms 0.066, channel 109 and 150 get the wrong sign |
| G0 | the law minus its idea: M with no tension factor | reference only; rms 0.099 |

Count: 4 forms solved, 2 dropped, 1 reference. The script keeps all four.

## 9. Zero wall stress, thin cylinder, rising stress (question 6)

- **Zero wall stress.** In wall units of the pressure rise: the tension ratio to the wall is large, so the cap holds the size factor at 1, and the damping reads y sqrt|tau|/nu. The length is finite and nothing diverges. I have not solved such a layer.
- **Stress rising outward** (flat wall, t = 1 + y/181): the size is capped, the damping is weaker, and the length is longer than at constant stress: -ln(l/l const) = -0.012, -0.029, -0.039 at y+ 5, 15, 30. The sign matches the archive fact; the size is untested.
- **Thin cylinder**, t = R/(R+y), a = 1 + y/R. The area acts twice and in opposite directions. -ln(l/l const) at y+ 15, 20, 30: R = 21: 0.36, 0.43, 0.52; R = 43: 0.20, 0.24, 0.30. The judged fact allows 0.1 to 0.15 against the channel at 182, which is itself shortened by about 0.2. R = 43 is about right near y+ 15; R = 21 is too short, and both grow with height where the fact speaks of similar values from 15 to 30. Nothing was set on it.
- **Turning frame:** the law uses distance, stress and area only, so it does not see rotation; that is a gap, not a prediction. **Jet and far from walls:** no wall, no length; the picture of a line with tension has a meaning there, but I have not written a law for it.

## 10. Honest weaknesses

- Evenness, the largest fact on the table after the rise itself, is missed under y+ 30. Not a detail.
- The power on the tension is a number with no reason in the picture. A line's wave speed goes as the root of its tension, which is G2, and G2 is worse.
- Four numbers from data, none derived here. "No constant set" is not "no constants".
- Nothing outside the wall layer: the length vanishes where the stress does, so at a channel's centre it goes to zero, which no measurement supports.
- Half of the measured rise at channel 109.
- The law is close to a re-writing of what many mixing-length modifications do; its content is the claim that the tension is what they should depend on.

## 11. What would kill

- **G1:** E2 with a rise at y+ 5; or a simulated channel near 100 whose shortening at y+ 5 is confirmed equal to that at y+ 30 by a second group.
- **The core:** a flow with the stress lowered between wall and y+ 40 by a force, pipe or channel alike, where the length at y+ 40 does not shorten.
- **The area part:** a pipe against a channel at equal stress near 181 with the full difference already at y+ 5. The table in the packet already leans that way.

## 12. Nearest published ideas

Van Driest (1956); the semi-local scaling of compressible layers, where the local stress and properties set y+ in the damping; the many corrections of the mixing length for pressure gradient that put a function of the local stress into the length (Cebeci and Smith's among them, from memory). I claim no novelty for the form.

## 13. Questions

- **Librarian:** has a power of the local total stress on the length been tried and set aside before? On what flows?
- **Noemi:** your floor gives the lower layer the stress of a higher one. That is exactly what I lack. Would you lend it, and what would my line be if it did?
- **Kwame, Viktor:** which of you expects a change of sign with height in E2?

## 14. Register, files, slips

- **Formula x condition comparisons with data:** 32 in the script (4 forms x 8 flows); an earlier run of the same script had made the same 32 before it stopped, so 64.
- **Solves:** 57 through `starter.py` in the final run, its own count, thought experiments included.
- **Read:** `grower_packet.md`, `second_round.md`, `starter.py`, the book and rest-places second cards, parts of the deductible script and the power-ration card.
- **Slips:** one. The first run of my script tried a channel and a pipe at Re_tau 165 for the pipe-to-channel ratio; the row guard stopped the channel's outcome (0.79% from an annulus row). That number was not used or printed, and the ratio is now the closed formula of section 6, with no solve. No data-only or closed condition was evaluated.
