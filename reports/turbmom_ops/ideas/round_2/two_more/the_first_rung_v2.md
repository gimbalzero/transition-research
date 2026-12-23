> **Coordinator's ruling, 2026-12-23 (note by Maya).** A law, form, control or "law minus its idea" column without a pipe term, run as a pipe at Re_tau 181, 550 or 1000, *was* the channel there: equations count, not names. For every such form on this card the smooth-channel rows near those numbers and their open-channel twins are calibration rows, for good. A term that is present but changes nothing doesn't count as a pipe term. A length chosen while looking at pipe data at those numbers gives the channel the same answer, so the channel there is no independent test of it.

GROWER REPORT  idea=the_first_rung (second version)  commit=the commit that carries this file

# The first rung: below the lowest height where a patch can turn over by itself, everything hangs from that height

Tobias. Screen-grade. Numbers: [the_first_rung_v2.py](the_first_rung_v2.py) (seconds; channel and pipe only through `starter.py`; the plates are pointwise evaluations, since the starter has no plate).

## 1. What this version holds

1. **The core is one sentence, and it is now a complete law** for channel, pipe and plate, wall to centre line, with one constant.
2. **It gives a nearly flat shortening below the rung**, with no term written for that, and a pipe-to-channel difference of about the right size from the area ratio read at the rung. The flatness breaks just above the rung.
3. **The choice on which everything rests is not derived:** that the height where a patch first stands alone is set by the same number that sets the damping. I moved it by a quarter each way and the answers move a lot (section 5).
4. **On a thin cylinder it shortens far too much.** I have no mend.

## 2. The picture and the replaced assumption

A patch of fluid at height y can only keep itself turning if its own Reynolds number is large enough: y times the velocity its local stress sets, over nu. Low down that number is small. The motion there is real, but it is not its own: it is the lower end of something that starts higher up. Climbing from the wall, the **first rung** is the first height at which a patch passes the number. Everything under the first rung is hung from it, and takes its measure (how hard it is stressed, how much area there is at that radius) from the rung and not from where it happens to be. Above the rung every height is its own master.

The assumption I replace is that **every height in the wall layer reads the stress where it stands.** In a high-Reynolds channel the two readings agree, because the stress hardly changes between the wall and the rung. At Re_tau 109 the rung sits at y+ 29 and the stress there is well below the wall's, so everything under it is weakened together, by one factor. That is the mechanism for the rise of the shear: the motions under the rung are fed less than their own local stress would suggest, the eddy viscosity drops, and the mean shear has to rise to carry what is left.

**What is exact, what is assumed.** Exact: only S + (-uv) = tau and the wall behaviour. Assumed: (a) there is a sharp rung; (b) the motions below it share its stress and its area ratio; (c) the number that defines it equals the damping number; (d) a length, and local balance between that length and the stress.

## 3. The complete law

Wall units. `t(y)` total stress over wall stress (channel and pipe: 1 - y/h; plate: from the file). `a(y)` area ratio (1 on a flat wall, 1 - y/R inside a pipe). `y` distance to the wall.

```
rung    z  = lowest y with  y * sqrt(|t(y)|) = R1
             (if no height gets there, z = the height where y sqrt|t| is largest)
read at    b = max(y, z)
length     l = 0.401 * y * (1 - exp(-y * sqrt(|t(b)|) / R1)) * min(|t(b)|, 1)**0.639 * a(b)**0.352
shear      S + l^2 S |S| = t          so  S = 2t / (1 + sqrt(1 + 4 l^2 |t|))
```

Note what is read where: the geometric `y` in the length and in the exponent is the patch's own height; only the stress and the area ratio are the rung's. Two walls with different stresses: each wall has its own region up to the zero of the stress, its own wall units and its own rung.

**The one constant is R1**, bracket [24, 27], set on the friction of the channel at Re_tau 5186 and on nothing else. The script gives **R1 = 25.067**. It appears twice (the rung and the damping), and that double use is assumption (c).

**Every other number.** 0.401 is the Karman-type slope the packet itself uses. The powers 0.639 (stress) and 0.352 (area) are carried over unchanged from an earlier fit that is not mine; I did not derive them and did not refit them. The exponential shape of the damping is van Driest's. So: one constant set, three numbers borrowed, one shape borrowed, and the choices (a) to (d). I have not counted the borrowed numbers as free of data, because they are not.

## 4. Flows

Rise of S at y+ 10 to 40 over channel 5186 (mean ln), and the model's bulk velocity in wall units. Rung height in the last column.

| flow | data rise | F1 rise | U_b+ (plate: U+ at y = h) | rung y+ | **law minus its idea** (stress of the wall everywhere) | starter's law with no idea |
|---|---|---|---|---|---|---|
| channel 109 | +0.144 | +0.128 | 14.764 | 29.3 | -0.144 | -0.108 |
| channel 150 | +0.074 | +0.082 | 15.451 | 27.8 | -0.099 | -0.087 |
| pipe 181 | +0.116 | +0.121 | 14.719 | 27.2 | -0.033 | - |
| pipe 361 | +0.032 | +0.055 | 16.470 | 26.0 | -0.014 | -0.036 (a channel, in effect) |
| pipe 550 | +0.015 | +0.035 | 17.532 | 25.7 | -0.008 | - |
| pipe 1000 | +0.004 | +0.018 | 19.036 | 25.4 | -0.003 | - |
| plate 252 | -0.007 | +0.013 | 19.415 | | -0.014 | - |
| plate 359 | -0.021 | +0.007 | 20.173 | | -0.007 | - |
| rms of rise - data | | **0.018** | | | 0.131 | |

For the pipes the files' own profiles integrate to U_b+ = 14.637 (180), 16.195 (360), 17.271 (550), 18.868 (1000). The U_b+ values are the same at 4000 and 8000 points to the four decimals printed.

The rise is as close as the scatter between simulations (0.017) allows one to ask, on the average. It is not uniform: the pipes from 361 up are all a little high, and the plates rise slightly where the data fall slightly. The two right-hand columns say that the rung does all of the work: with the wall's own stress everywhere the law has the wrong sign in every low-Reynolds channel and pipe.

## 5. Question 3, evenness, and the choice that decides

-ln(l/l_5186) at y+ 5, 7, 10, 15, 20, 30, 40:

| flow | F1 | measured |
|---|---|---|
| channel 109 | .34 .33 .33 .31 .30 .29 .39 | .34 .33 .33 .34 .34 .33 .36 |
| channel 150 | .22 .22 .21 .20 .20 .20 .26 | .22 .21 .20 .20 .20 .19 .22 |
| pipe 181 | .23 .23 .22 .22 .21 .22 .30 | .26 .25 .25 .25 .24 .22 .23 |
| pipe 361 | .10 .10 .10 .10 .09 .10 .13 | .11 .10 .09 .09 .08 .07 .08 |
| pipe 550 | .06 .06 .06 .06 .06 .07 .08 | .07 .06 .06 .05 .05 .04 .04 |

**Where it breaks:** at y+ 40, which is above the rung. There the length reads its own, lower stress, and the shortening jumps by a third. The measured values do not jump. The assumption that does it is (a), a sharp rung: in the law the length has a corner there. A soft rung (an average over a band of heights) would round the corner and would cost a second number, which I have not paid.

**The choice (c).** Rung number = k times R1, with R1 refitted each time:

| k | channel 109 rise | channel 150 | pipe 181 | pipe 361 | rms over eight flows |
|---|---|---|---|---|---|
| 0.75 (F1a) | +0.090 | +0.061 | +0.099 | +0.047 | 0.025 |
| 1 (F1) | +0.128 | +0.082 | +0.121 | +0.055 | 0.018 |
| 1.25 (F1b) | +0.207 | +0.120 | +0.157 | +0.069 | 0.039 |
| data | +0.144 | +0.074 | +0.116 | +0.032 | |

This is the softest spot of the card. k = 1 is the natural choice and it is also about the best of the three, and I saw the comparison before writing this sentence, so it is no evidence.

## 6. Pipe against channel, plate (question 4)

- **Pipe.** Under the rung the area ratio is the rung's, the same at every height: a(z)^0.352 = (1 - 27/181)^0.352, about 0.945. So the pipe's length is 5 to 6% shorter than the channel's at equal stress, flat from the wall to the rung, against 4 to 8% wanted. A law that reads the area where it stands gets almost nothing at y+ 5. This came out; I did not build it in. The pipe term is the area ratio, and it is genuine: without it the pipe would be the channel.
- **Plate.** At y+ 27 the plate's stress is still close to the wall's, so hanging from the rung changes little: rise +0.013 and +0.007, against -0.007 and -0.021. Right size, wrong sign, both inside 0.03.

## 7. The common thought experiments (question 1)

Mean ln(S/S of the same law at channel 5186) over y+ 10 to 40 for E1, E2; for E3 against the law at channel 1400.

| law | E1 | E2 | E3 y+ 15 | E3 y+ 25 |
|---|---|---|---|---|
| **F1** | -0.002 | +0.310 | 0.000 | 0.000 |
| F1a (k 0.75) | -0.002 | +0.162 | 0.000 | 0.000 |
| F1b (k 1.25) | -0.003 | +0.561 | +0.012 | +0.013 |
| F2 (rung in the damping only) | -0.002 | +0.195 | 0.000 | 0.000 |
| F3 (read at y+ 40, no rung) | -0.004 | +0.390 | +0.065 | +0.069 |
| minus its idea | +0.003 | -0.253 | 0.000 | 0.000 |

- **E1** (force only beyond h/2): nothing changes. The rung never sees it.
- **E2** (force only within h/2): the rung climbs to y+ 36 and sits where the stress is about one half.
- **E3** (dip at y+ 30 to 110): the rung is at 25, below the dip, so nothing below it moves. This puts me with Kwame's zero and against Viktor's +0.055, for a different reason: my reading height is not fixed, and in this flow it happens to lie under the dip.

**The surprising prediction.** In E2 the shear over the Re_tau 5186 value changes like this: y+ 5: +0.01, y+ 10: +0.26, y+ 15: +0.38, y+ 20: +0.39, y+ 30: +0.29 (in ln). The buffer layer thickens its shear by nearly a half while the viscous sublayer does not notice. I would put ln 0.38 at y+ 15 with a range of 0.2 to 0.5 (my judgement from how far the E2 means of my forms spread, 0.16 to 0.56). A simulation that gives less than 0.1 there kills the law.

A second one, with no fitted freedom: a rung exists in a channel or pipe only if h is at least R1 times 3 sqrt(3)/2 = **65**. Below that no height in the flow can turn over on its own. I read this as "no self-sustained turbulence much below Re_tau 65", but the formula itself stays finite there and does not give a laminar flow, so the reading is mine and not the law's.

## 8. Zero wall stress, thin cylinder, rising stress (question 6)

- **Zero wall stress.** Measured in wall units of the pressure rise instead, the rung condition y sqrt|tau|/nu = R1 has a solution at a finite height, the cap in the stress factor is reached, and the length stays finite near the wall. Nothing diverges. I have not solved such a layer.
- **Stress rising outward** (flat wall): the rung is reached lower, the reading stress is larger than the wall's, the damping is weaker and the near-wall length is **longer**. The sign agrees with the archive fact.
- **Thin cylinder**, t = R/(R+y), a = 1 + y/R, formula evaluations only: -ln(l/l at constant stress) at y+ 15, 20, 30 is 0.77, 0.74, 0.67 for R = 21 (rung at 44) and 0.38, 0.36, 0.33 for R = 43 (rung at 33). The judged fact says within 0.1 to 0.15 of a channel at 182, itself shortened by about 0.2. **For R = 21 this is far too short.** The law cannot tell stress lost to a larger area from stress lost to a force. Nothing was set on this fact.
- **Turning frame, jet, far from walls.** The law uses distance, stress and area, so a uniform motion of the observer changes nothing. It has nothing on rotation. A jet has no wall, so no lowest rung; the picture would hang the thin edge of the jet from its first self-standing height, and I have no formula for that.

## 9. Forms and fates

| form | what it is | fate |
|---|---|---|
| **F1** | rung for stress and area, in size and damping | **handed in** |
| F1a, F1b | rung number 0.75 and 1.25 times R1 | kept as the sensitivity; not to be chosen from |
| F2 | rung speaks to the damping only, size is local | dropped: shortening runs from 0.17 at y+ 5 to 0.29 at y+ 30 (channel 109), far from flat; rms 0.024 |
| F3 | no rung: read at a fixed y+ 40 (built the other way, as a page) | dropped: rms 0.055, channel 109 rise +0.215 |
| F0 | the law minus its idea | reference only; rms 0.131 |

Count: 6 forms solved in the script, 2 dropped, 1 reference.

## 10. Honest weaknesses

- The rung is a corner. Nothing in nature is that sharp, and the data show no step between y+ 30 and 40.
- The double use of R1 is a choice, and the results are sensitive to it (section 5). A form with that much leverage on a chosen ratio needs the ratio derived. I can't derive it.
- Three borrowed numbers. The idea is one sentence; the law around it is not mine.
- No outer length. The length falls as the stress falls and goes to zero at the centre line, so the centre velocity will be too high. I have not compared the outer profile with data.
- The thin cylinder.
- It says nothing about which motions carry the hanging: no statement about fluctuations that a simulation could sort, only about means.

## 11. What would kill what

- **F1:** E2 rise at y+ 15 below 0.1; or a channel near Re_tau 80 whose shortening is not flat below y+ 30.
- **The core:** correlation between motions at y+ 10 and 30 that does not change with Reynolds number; or a flow where the stress between wall and y+ 25 is changed, the stress at y+ 30 held, and the near-wall length follows the local value.
- **The pipe term:** a pipe and channel at equal stress near 181 whose lengths differ at y+ 30 but not at y+ 5.

## 12. Nearest published ideas

Van Driest (1956) for the damping. Cebeci (about 1970) took the stress at a fixed edge of the viscous layer into the damping. Nickels (2004) takes the stress at an implicit edge for the inner scaling; I have this second-hand and have not read it. Mine differs in putting the edge's stress and area into the size of the length as well, and in using the damping's own number for the edge. I do not claim novelty.

## 13. Questions

- **Librarian:** is there a simulation with a body force confined to part of the height at low Reynolds number (E2)? Anything on the area ratio entering a pipe's near-wall length?
- **Viktor:** your page is fixed, mine climbs when the stress falls. E2 separates them. What does your F7b give by height there?
- **Kwame:** we agree on zero in E3. Is there a flow where the wall slope and the stress at y+ 27 part in sign?

## 14. Register, files, slips

- **Formula x condition comparisons with data:** 48 in the script (6 forms x 8 flows). The measured rows were in front of me while I chose what to report.
- **Solves:** 120 through `starter.py` in the final run, its own count (searches for R1 included), thought experiments included. The row guard stopped none.
- **Read:** `grower_packet.md`, `second_round.md`, `starter.py`, the book and rest-places second cards, parts of the deductible script and the power-ration card.
- **Slips:** none that I know of. No data-only or closed condition was evaluated. The thin-cylinder numbers are formula evaluations on a stated shape; no data opened.
