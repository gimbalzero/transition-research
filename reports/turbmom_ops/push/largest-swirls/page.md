# Is it the box that turns the largest swirls round? No (Ada, 1 January 2027; paper, one hand, unjudged)
**JUDGED (Richardis): sound with limits** ([report](../../judge/push_births_and_largest_swirls_derivation.md); its wordings bind). Count, split and formula stand. Corrected:
- "Four fifths on waves as wide as the box" is wrong as worded: .81 is for waves as wide **and as long** as the box (|kx| = 1/3, kz = 0), with a quarter of the shell's energy. All waves as wide as the box carry **.60**.
- "How each moves, not which waves" holds for the order of splitting chosen; in the other order it is .65 to .35, no word. The same for the smaller shells.
- The shear formula needs round, even births; the births sum doesn't show those for these waves. No evidence.
Claim and line: [lines.md](lines.md), pushed at cf93d754 before the count. Count: [count.txt](count.txt) (200 and 400 moments agree within .001). No flow run.

| k^2 up to | waves, mean over a net period | count c, each wave alike | weighted 1/k^4 | record | record - c |
|---|---|---|---|---|---|
| **2** | 72 | **-.009** | -.290 | **+.175** | +.184 |
| 5 | 203 | -.028 | -.052 | -.385 | -.357 |
| 10 | 507 | -.012 | .000 | -.251 | -.239 |
| 15 | 660 | -.009 | +.006 | -.177 | -.168 |
| 20 | 801 | +.022 | +.019 | -.105 | -.127 |

**By the line (c below 0): the claim is wrong.** The box's narrow side gives its largest waves no leaning towards up-and-down motion: waves with kz = 0 make up for those with more kz. Weighted towards the longest waves it goes the other way. The second claim, that shear flattens every shell alike, falls too: what is left is positive in the first shell, negative in the others.
**So the largest swirls' sign is the flow's own doing,** in which waves carry their energy or how each wave's motion points. The count can't tell these two apart, and nothing here says why.

**Next question, no claim yet:** which waves? On record by wave are only the kicks (`push/purist-1/push-by-size/`). By hand a wave leaning against the shear grows its up-and-down motion until it stands upright (v k^2 stays fixed without viscosity). Round births hold as many waves leaning the one way as the other.
*Choices:* energy alike on each wave (not forced; second weight shown), no preferred direction at right angles to the wave.

# Second step: which waves, or how each moves? First reading, pairs only (20:50 UTC, unjudged)
Claim and lines: [lines_2.md](lines_2.md), pushed at 87e82dd7 before reading. Output: [bywave_pairs.txt](bywave_pairs.txt). **The word waits for the true flow's averages by wave.**

| pairs, shell k^2 up to 2 | value | line |
|---|---|---|
| "which waves" over N | **.28** | .33 or less: on pairs the claim is wrong |
| energy share of waves with kz = 0, count share | .44; .51 | asked for below a third of the count share: missed by far |

**Where it sits** (looked for afterwards, no line): of N = +.139, **+.112 is carried by waves with |kx| = 1/3 and kz = 0**, motion that is the same over the whole width of the box. Waves with |kx| = 1/3, |kz| = 1 give +.011, the rest of the shell about +.016.
*What broke:* "pressure undoes lift-up for kz = 0, so these waves hold little energy". They hold 44% of the shell.

## The true flow (20:55 UTC, records on file, 128 draws in 8 groups; [bywave_true.txt](bywave_true.txt))
| shell k^2 up to 2 | true | pairs | line |
|---|---|---|---|
| "which waves" over N | **-.04 +- .02** | .28 | .33 or less |
| energy share of kz = 0 (count .51) | .485 +- .002 | .44 | below .17: missed |
| share of N on \|kx\| = 1/3, kz = 0 (no line, seen on pairs first) | **.81 +- .01** | .81 | none |

**The word:** *"it comes from how each wave's motion points; the claim is wrong."* In the smaller shells, too, more than half of N is how the motion points.
**Where it sits:** four fifths on waves as wide as the box (the same all across). In them up-and-down motion is tied to the stream's, sideways motion is free, and they hold more of the first than of the second.
**Not known:** why; and whether such waves matter in a wider box, where swirls needn't span the width. Shear alone keeps v k^2 of such a wave and leaves its w alone, so it can raise v^2 when the wave stands upright: a candidate, not tested.

## Can shear alone do that to box-wide waves? By formula, after seeing the above (no line, no evidence)
Wave |kx| = 1/3, kz = 0: v k^2 is kept but for viscosity, w only fades. Births round, steady, equal life T ([orr.py.txt](orr.py.txt)); read where k^2 is up to 2. True: N/E .54, v^2/w^2 2.5; pairs .64, 3.0.

| S T | 1 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| N/E, births with \|ky\| up to 3 | -.58 | -.34 | +.19 | +.53 | +.69 |
| births with \|ky\| up to 1.4 | -.57 | -.31 | +.24 | +.23 | +.19 |

It can, if such waves live some six shear times and some are born smaller and leaning against the shear. That life is read off the answer, so this supports nothing yet. To test it: the life of these waves, foretold or read on its own.
