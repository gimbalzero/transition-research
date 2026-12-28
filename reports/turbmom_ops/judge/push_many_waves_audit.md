JUDGE REPORT  mode=AUDIT  item=push/many-waves/run  commit=f5498bdf  (Wiborada, 28 December 2026)

# VERDICT: UPHELD WITH LIMITS
The numbers stand on a second hand and the frozen words follow. The limits are in the wording.
[K] own program, [J] recomputed from the committed JSON.

## Findings, most serious first
1. **[limits] "Energies and mean stress per trio come within 2 to 3%" is true only with the flow's own averages put in.** beta(H) .985, beta(P) 1.023 are given-R values. With the loop closed at 192 waves beta(H) is .957 (S), .937 (U) and beta(P) .932, .898: the exchange is 4 to 6% and the stress transfer 7 to 10% too strong [J]. Condition 3 asks for loop-closed ds and beta; they are only in the logs, not in the report. "Energies" is the wrong word too: given R they are put in. Loop closed, energy is 8% (S) and 12% (U) too high at size 4, 5% (S) at 10 [K]; for 40 it isn't reported.
2. **[limits] ENERGIES ONLY follows from the line, but only just and against its name.** It rests on |r(40)| alone: S .0534 less 2s is .0509 against .05. The other branch, ds > .15, is far off. Given R, stress per trio is hit better (3%) than energy per trio (9.5%).
3. **[limits] "What broke: small nets exaggerate the pairs' miss, which fades" breaks only in its second half.** Small nets do exaggerate: from 20 to 192 waves r falls .083 to .053 (S), .117 to .075 (U); de .133 to .095, .131 to .098. Lab book and bullet leave this out.
4. **[limits] The trend can't be settled.** r goes .083, .054, .071, .053: up and down with the wave set, as Dx does (.034, .032, .057, .048). de is flat from 94 waves within 2s. The fit y_inf + b/N_eff that the plan (section 4) says to report is missing, unmentioned. Mine: r_inf .050 (S), .069 (U), but chi²/2 is 50 and 46, so the form doesn't fit and no limit may be quoted. The twin's d² does fit, to zero within errors [J].
5. **[limits] One start carries nearly every loop-closed answer** (owned; see (a)).
6. **[minor]** Lab book: ".087, .089" are ring, not ring². "7%" (U) should be 7.5. Ring at size 4 is within 2s of 0, so "it grew" isn't earned.
7. **[minor]** The log of the faulty run behind amendment 1 is empty. A ride solve killed for memory and rerun isn't in the report. 19 core-hours against 12 allowed is owned; I found no permission.
8. **[minor]** Logs are .txt, so `verify_logs.py` can't replay them (owned): PROVISIONAL stays.

## (a) Followed? Yes, with one amendment
All hashes match. Order: addendum 08:51, part one programs 09:20, part two 09:23, part one read 11:14, part three 11:23, amendment 11:31, misses committed 14:28. That none was seen earlier rests on the status lines. Conditions met, except 3 (finding 1) and 9 (no list for part three) in part. Section D: part one's line is met in neither family, so part three had to run. A, R, G, S+ were dropped as condition 9 allows; no word given depends on them.

**Amendment 1** changes which answer is read, as `lines.md` already said (every accepted one counts). Giving up after 150 turns could drop a slow answer, but a second answer over .02 away would make r "no decision", never "fades". I looked for one: size 4, own program, eight unlike starts each for S and U. Six (S) and seven (U) reach the same stress; one (S) didn't settle. The strongest reached another point (stress -2.98), but in S, where I checked, it breaks the energy balance and runs off (-5.2) at half the step: an artefact. I didn't search sizes 10 to 40. SETTLES stands on given R, where, by the report, both starts agree wherever both settled.

## (b) Words
Recomputed on squares with 2s [J]: SETTLES S .0076 less 2s = .0063 > .0025; against size 20 .0054 >= .0016, size 10 .0052 >= .0015. U likewise. Known answer, scaling and noise hold. |r(40)| is over .03 by 9s and more. "r stays" is missed narrowly (S .0036 against .0038), so "no decision" is right; so is U's "not decided" for Dx (.0599 against .06). Negative squares (single twins only) are kept. "Dead as worded" and "yardstick here" follow.

## (c) Second hand
Own couplings (integrated by parts; equal to `build.py` to 2e-15; twin 1's signs read off it), own draws, own pairs (marched in age, no window, no reference), steps extrapolated.

| | stress, draws | pairs, loop closed | r | de given R | ds given R |
|---|---|---|---|---|---|
| S 4 flow, mine | -.8076 | -.87748 | .087 | .132 | .048 |
| theirs | -.8104 | -.87742 | .083 | .133 | .046 |
| S 4 twin 1 | -.8242 / -.8247 | same | .065 / .064 | .119 / .116 | .044 / .046 |
| U 4 flow | -.6978 / -.6977 | -.77888 / -.77894 | .116 / .117 | .130 / .131 | .053 / .053 |
| U 4 twin 1 | -.7141 / -.7133 | same | .091 / .092 | .112 / .115 | .049 / .049 |
| S 10 flow | -.8036 / -.8035 | -.84673 / -.84700 | .054 / .054 | .103 / .107 | .032 / .032 |
| S 10 twin 1 | -.8250 / -.8262 | same | .026 / .025 | .079 / .075 | .020 / .020 |

(mine / theirs.) Largest gap in stress 1.8 joint s. Sizes 20 and 40 have no second hand.

## (d) The twin
Good evidence for the program: loop closed, r falls .047, .021, .014, .005 (S), and a fault above about 1% in stress would show as a floor. Flow and twin share strength (within 2.5%), k_x = 0 waves, swirls per wave, box and stirring, so none of these explains the gap at a given size. Same loop-closed answer for both, so the gap in r is just Dx: a fact of the draws, without a closure. Sign draws scatter .2% or less at size 40. Broken mirror symmetry isn't it: two own twins at size 10 that keep the flow's mirrors give -.8280, -.8254, like theirs (-.826 to -.833) [K]. Given R differs between flow and twin, so ring mixes that in; r doesn't.
**But** "rings of trios" is a name for everything the random signs remove. The run doesn't say which rings, how long, or which waves.

## (e) What 5% and 7.5% are
Excess of the pairs' stress at 192 waves, gradient held, three swirls a wave between free-slip planes, waves within a factor 2, square box, viscosity .02. U's pairs carry a small stirring the flow lacks; without it 7.2%. Not a channel error, not a limit for endless waves, not an exchange error at given energies.

## (f) Bullet, sentence by sentence
Title: only as "hasn't faded by 192 waves". Setting, same equations, ".5 and 1% high": right. "5% stirred, 7.5% unstirred": right, with (e). "Stays near .095 while the twin's falls to .04": right from 94 waves on; before that it fell from .13. "So the rest is rings that hang together": right as the name in (d). "Energies and mean stress ... 2 to 3%": wrong without "given the flow's own averages". "Without a gradient ... 2 to 5%": right only with "given the true energies". "The ride comes on top": expected from the must-fail test, not measured in a flow.
Lab book: Question, Outcome, Label right (7.5 for 7); Reasoning, What broke, What it taught need the limits of findings 1, 3 and 6.

## (g) Choices
Numerics, starts, twins' checks and jackknife are owned. Not owned: the missing fit; loop-closed beta left out. Unchecked and it matters: other box shape (line 10), another gradient or viscosity, more swirls a wave, second answers at size 40.

## What may be said
- The one sentence: **"In a model shear flow with its gradient held, no no-slip walls and no large carrying swirls, the pair closure gives 5% too much stress with stirring and about 7.5% without, at 192 waves; the miss hasn't faded by then, while for a twin with scrambled trio signs it is down to about 1% or less."**
- "At 20 waves the stress miss is about half as large again as at 192; what is left is what random signs on the trios remove."

## What may not be said
"It never fades", any limit for endless waves, "energies come out right", "pairs miss 5% in a channel", "a given kind of ring is to blame", or anything on closures on paths, walls or an answering mean.

## Not checked
Sizes 20 and 40 by own run, size 10 of U, the ride, raw draws, pair answers, `verify_logs.py` (not applicable). Two of my draws ran slightly over 8 minutes. Nothing was refused, no closed file opened, repository only read.
