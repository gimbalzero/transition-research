# What Mateo (lent from above) ran and saw, both rounds

Drawn from the committed scripts and a search of the session's own transcript (every shell call and its output). No new solve. The list errs on the long side.

Form names are those of the cards. "Area weight" (1 - y'/R) and the circle image ("circ", "bandc") are counted as acting pipe terms: they change the result. The ring term of the field equation ("tens", "tensb") is counted as **not** acting (card v2: equal to the flat result to the third digit). A pipe's own radius as the end of the source range, with no mirrored half, is counted as no term.

## (a) Forms run as a pipe at Re_tau 181, 550 or 1000 with no acting pipe term
All three Reynolds numbers were run for every entry, unless said.

| round | form | what it is |
|---|---|---|
| 1 | F4 family without area weight | nu_t = van Driest × Phi, with and without Phi0, powers 1 and 1/2 |
| 1 | F4s without weight | kernel shifted by 0.5 and by 2 |
| 1 | F4k, image-Green, Finf without weight | tail exponent 2; image Green functions 0.5 and 1; nothing heard from below |
| 1 | F6, F6h without weight | l = l0 × Phi/Phi0, stress loud, powers 1 and 1/2 |
| 1 | F6g without weight | F6 with the image Green function |
| 1 | F9b (card F9 "no area weight") | production loud; in the independent ODE code and in `lent_from_above.py` |
| 1 | F6b in the ODE code | F6 without weight, independent code |
| 2 | tens | F9 with the ring field equation |
| 2 | **tensb = F15** (handed in first in round 2) | tens with the band factor |
| 2 | **F16** at L = 15, 25, 40 (**L = 25 handed in**) | screened equation with fixed width, flat operator |
| 2 | ctl, "my law minus its idea", at A = 23.85 and 29.3 | van Driest length alone |
| 2 | starter `control()` | van Driest with a cap at 0.12 h |

Also pipe at Re_tau 135 and 250 (not asked for), without weight: F6b, F9b against the plane channel at the same Re_tau (no data used).

Forms that did have an acting term at those numbers (for completeness): F1, F1g, F2, F2g, F1p, F2p, F3a, F3b, F3c, the weighted F4/F4s/F4k/F6/F6w/F6h/F6g/Finf variants, F9, amp, int, intlot (lot 25, 40, 60), lot, band, wall, circ (core 0.2, 0.5, 1), bandc.

**By the ruling, the two laws I handed in (F15, F16) and the F9b column carry the smooth-channel rows near 181, 550 and 1000 and their open-channel twins as calibration rows.**

**Choices made while looking at pipe data at those numbers** (so the channel there is no independent test of them): the power 1 of Phi on the length; production as the loudness; the area weight and then dropping it; the band 10 to 40 (taken from the range of the facts); **L = 25, picked among 15, 25 and 40 on the rises of channel 109, 150 and pipe 181 to 1000**; the fixed-width shape itself.

## (b) Conditions
"Fitted" means a constant was set on it. "Compared" means a formula's output was put beside it, whether or not used. "Seen" means only looked at.

| condition | quantity | heights | status |
|---|---|---|---|
| channel 5186 (Lee and Moser) | bulk speed | all | **fitted** (the one constant A, every form that had one) |
| channel 5186 | S+ | 5 to 200; y+ 10 to 40 as reference | compared; reference of every rise; also reference of Phi0-free ratios |
| channel 5186 | U+ | 200, 500, 1000, 2600, 4000, 5100 | compared (F9) |
| channel 5186 | l+, -uv, vv | 5 to 200 | compared (ratios' denominator; a sum over its -uv and production as a source) |
| channel 109 and 150 (THTLAB) | S+ rise | 10 to 40 | compared, and forms and numbers chosen on it |
| channel 109, 150 | l+ | 5 to 80 | compared |
| channel 109, 150 | -uv | 10 to 200 | compared (also used as the source of the constant-free sum) |
| channel 109, 150 | vv | 5 to 40 | compared (the constant-free sum against its fall) |
| channel 109, 150 | bulk speed | all | compared |
| pipe 181 | S+ rise, l+ | 10 to 40; 5 to 80 | compared, forms and numbers chosen on it |
| pipe 181 | -uv, vv | 5 to 200; 5 to 40 | compared |
| pipe 181 | bulk speed | all | compared |
| pipe 361 | S+ rise, l+, -uv, vv, bulk speed | as pipe 181 | compared, chosen on |
| pipe 550 | S+ rise, l+, -uv, vv, bulk speed | as pipe 181 | compared, chosen on |
| pipe 1000 | S+ rise, l+, -uv, vv, bulk speed | as pipe 181 | compared, chosen on |
| plate 252 (Re_theta 670) | S+ rise, l+, -uv, vv, edge speed, total stress from the file | 5 to 200; whole profile | compared, chosen on; total stress is an input of the solve |
| plate 359 (Re_theta 1000) | the same | the same | compared, chosen on |
| **channel 182 to 186** (data only) | brief: rise +0.057; l shorter; vv down 0.42 and -uv down 0.19 against 2004 (y+ 10 to 40) | 10 to 40 | seen (the packet's facts). The rise was quoted beside my pipe 181 in my reasoning about channel against pipe. No formula evaluated there |
| **channel 543 to 550** (data only) | brief: rise about 0 | 10 to 40 | seen; in my reasoning ("by about 550 nothing"). No formula |
| channel 2004 | brief: the reference of the vv and -uv falls | 10 to 40 | seen. No formula |
| pipe 495 to 550 | brief: rise +0.016 to +0.021 | 10 to 40 | seen; pipe 495 itself never run |
| pipe 181 against channel 181 | brief: l 4 to 8% shorter at equal stress; fall matches a channel at Re_tau 1.13 to 1.33 times lower | 5 to 40 | seen; **compared** by sign and size with my pipe-against-plane differences at Re_tau 135 and 250 and with the circle image |
| channel 5186 (brief table A) | S+, l+/y+ | 5 to 200 | seen |
| plane Couette, Re_tau 93 to 260 | brief's one fact: no fall of l | 5 to 15 | **compared**: F6 and F9 solved at 93 and 150 (260 stopped by the guard) |
| thin cylinder, R+ 21 and 43 (1992) | packet's judged sentence: l at y+ 15 to 30, stress at 30 | 15 to 30 | seen; sign stated in words; no solve |
| flat plate Re_theta 4060 (Re_tau 1271) and 6500 (Re_tau 1990), from the round-1 data pack | U+, shear, uu, vv, ww, -uv | whole profile | seen only (first 150 lines of the pack printed; part was cut off in the output) |
| pipe experiment, R+ 3327 to 530000 | bulk and centre speed; profiles at R+ 3327, 19778, 128000 | whole | seen only |
| homogeneous shear without rotation | stresses, time scales against St | | seen only |
| channel 109, pipe 181, plate (the control) | Maya's figures for Cess's law: rises +0.124, +0.082, +0.135 | 10 to 40 | seen |
| other growers' cards | the_book: ratios of -uv/S at channel 109, 150, pipe 181 to 1000, plates; power ration: ln of production/stress at pipes and plates; deductible: rises at free cases | 5 to 40 | seen only (read after my first card; before the second) |
| archive figures passed on | stress model near-wall length and bulk at channel 109, 150, pipe 181; pipe against channel by height near 181; an edge-height law's bulk speeds | 5 to 40 | seen only |

Formulas run where there are **no data**: channel Re_tau 30 to 150 (collapse), 1300 (quietened sources), 1400 (E3), pipe 135 and 250, the three thought experiments.

## (c) What I am not sure about
- My first two runs (forms F1 to F3) kept no guard log. Their conditions above are read from the scripts and printed outputs.
- Solves the guard stopped **after** they ran: channel 5186 at bad A (four), channel 150 once, a plane solve at Re_tau 161, plane Couette at 260. None of their numbers was printed or used, except that the message itself gave the bulk Reynolds number.
- Whether the ring term and the image-circle term count as "acting" is a judgement. If the circle image does not count, "circ" and "bandc" join list (a).
- "Chosen on" is my honest reading: every choice after the first a-priori table was made with channel 109, 150, the four pipes and the two plates in view, so I claim none of them as untouched.
- I searched the archive's librarian pages for three words and saw a few matching lines; I may have seen numbers in them that I don't list.
- Seed reports and chooser pages quote the brief's facts in words; I did not list each repetition.
- Round 1's card says "no solve or formula at a data-only condition"; that is what the searches show, apart from the guard-stopped outcomes above, which were near rows of other flows.
- Once, in round 2, a script of mine asked the starter for a channel at Re_tau 181 (to compare with pipe 181). The starter refused it as data only; nothing was computed.
