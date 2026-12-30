# The closures' answers, taken over before any draw (30 December 2026, 00:56 UTC)
**Don't pass these numbers on to whoever makes the draws before the draws' hash is pushed.**
`push/kaneda-shear/exam_closures.json` at 362b2bd4b, claude/kaneda-shear; sha256 a94056c0818328b5fa14b6d5cf6209b7df92b6eb3c263eea4ea3875b9c203c3d. Pushed 00:54 UTC; check (ii) passed before it, in 3072ee160 (00:14 UTC). `round.cpp` and `exam_start.py` as of b6af0e005. No production draw existed (version 10's branch at 522326f74).

Energy of the band with carriers of V = 1 over without, less 1, made by `score.py`:
| | t = .8 | t = 1.2 | n at 1.2 |
|---|---|---|---|
| form | +1.1% | +2.4% | .04% |
| pairs | +7.8% | +15.9% | .14% |
| rho_ride (pairs, carrying alone) | +7.0% | +14.6% | not measured |

*Said beforehand:* the two lie 13.5% apart at t = 1.2, far over any limit expected, so the draws can tell them apart. The hand estimate for a ride was 12 to 13%. By hand the drain of the carriers alone could give the draws up to +6% at 1.2: nothing here says which closure is right.

## Before the values are opened (30 December, after d711185ac on claude/v10-gas-of-swirls; the values file was pushed at 04:47:43 UTC, this note at 04:48:13; I had not opened or fetched it when I wrote this)
Checks H and G passed. e = .11% at t = .8 and .21% at 1.2; hash of the values cf7ea8ce116ec86e5bff3fed1aaa8bd0ad41a052ba6212d08227525ef28002e8, of the file 35633a2c1339f323a4a3ac97af0dee84865227daefa7354b702a1f54796e6d89. One run (40006, V = 3, beside only) was broken off by a time limit and made again from its seed, as the rule says.
So the limits L are, at t = .8 and 1.2, **.30 and .59% for the form, .36 and .69% for pairs.** *Said now, while nobody has seen the values:* the draws are far more exact than I had guessed, so a closure is called a MISS for less than one per cent. A MISS here can be a small thing; its size has to be read with it. The lines stay as they are.
