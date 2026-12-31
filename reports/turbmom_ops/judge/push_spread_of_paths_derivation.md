# JUDGE REPORT, mode DERIVATION: `push/spread-of-paths/page.md` at 28532ef3 (Walpurga, 27 December 2026)

**VERDICT: SOUND WITH LIMITS as a hint; neither way 1 nor way 2 is ready to freeze or build.** The central identity is right and the runs reproduce. But (a) blurring S and Z is a guess and breaks "carrying is free"; (b) the shear-dispersion rate assumes wander right at the wall, where there is none; (c) by scaling, second order in the partners has nothing small to rest on near a wall.

## Rulings
**1. Real or label: RIGHT, three statements too wide [limits].** By hand.
- *dW/dt* is exact on un-nudged paths if "its pressure" is that of the whole product, twice that of (v.grad)u alone.
- *Second order holds:* D gives [D,Λ]g, the carried part of S gives -XΛXg + ΛXXg; together (1/2)[X,[X,Λ]] + [c.grad,Λ].
- *The exponent* is exact for the **average of the link**, for Gaussian wander along the stream that is the same all along it. It isn't the average answer: the rest of S, <[X,Λ]W1>, is second order too and grows faster (age⁵ while partners last).
- *"Only the difference"* is true along the stream. Wander **across** it counts even when common to both heights, where U' varies or a wall is near.
- *Earlier sentences:* "D always feeds some as it damps others" stands (B[D] alone). "Second order ends at about (k_x²U'²<vv>T)^(-1/3)" stands as an estimate for partners of the swirl's size; larger ones end it later, a uniform one in a uniform gradient never.

**2. Labels: four rows RIGHT by hand (the later label only as a sketch); "no label" NOT SHOWN [limits].** Four examples aren't all. The trio form (reading-memory, way 4) is at fixed places and free of common carrying.

**3. Shear dispersion: number RIGHT, use between walls WRONG [decides here].** .509 needs K the same up to the wall. There v = 0, so K = 0. Size left (`hand.log`), time in (k_x²U'²K)^(-1/3):

| K over height | 4 | 12 | 20 |
|---|---|---|---|
| uniform (the page) | .058 | .001 | 2e-5 |
| as at a slip wall, sin² | .29 | .13 | .08 |
| as at a no-slip wall, sin⁴ | .48 | .32 | .28 |

Next to the wall only viscosity ends it. *"On paths wander alone never ends it"* is right for ink. For a swirl the linear motion and the rest of S can end it too, not only h and viscosity.

**4. The ways [decides].**
- *Equal at second order:* yes, both. *Way 2's link bounded at any strength:* **proven**; that limits growth and doesn't make it fade. The rest has no bound.
- *Blurring S and Z:* a **guess**. The Gaussian identity is for one reading with commuting X; its use in a rate is a choice. h is read on a wandering particle too and isn't blurred. Blurring it alike moves the weak miss at ages 3 / 4 / 5 from .026 / .071 / .178 to .012 / .043 / .110, the strong one from .21 / .33 / .53 to .24 / .52 / .87.
- *At strong wander* M goes to 0 and way 1 becomes L - h: the full pressure link returns, where the page's own formula says it fades.
- *The weak point is large.* I added a uniform speed a along the stream, random from draw to draw. It changes nothing in the exact reading. Way 1, weak case, miss over linear (U'/k_x is 1 to 1.5; way 2 within .1):

| age | none | a = .5 | a = 1 | huge (= h alone) | partners left out |
|---|---|---|---|---|---|
| 3 | .026 | .067 | .105 | .114 | .126 |
| 5 | .178 | .45 | .53 | .54 | .26 |

**So carrying isn't free:** it costs nothing alone, but switches off what other partners do.

**5. Box form, Kaneda: RIGHT formally, hollow at high speed [decides].** Without main flow and viscosity nothing changes. S t³ is second order in partners and survives, but only while k x carrying speed x age is below 1. With strong large swirls that is shorter than a swirl's life; then the scattered part, put in to meet S t³, is off.

**6. Runs: REPRODUCE [limits].** Own program, 1000 pairs of draws, finer grid within .005. Un-nudged, miss over linear:

| | weak: 2 | 3 | 4 | 5 | strong: 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|---|---|
| sampling | .002 | .004 | .009 | .019 | .009 | .021 | .046 | .10 |
| zero | .96 | .94 | .96 | 1.00 | .73 | .56 | .33 | .21 |
| nothing added | .08 | .13 | .15 | .26 | .36 | .49 | .69 | 1.00 |
| h alone | .04 | .11 | .26 | .54 | .18 | .25 | .29 | .45 |
| judged | .009 | .023 | .11 | .41 | .17 | .57 | 2.0 | 1e5 |
| way 1 / 2 | .008 / .010 | .026 / .031 | .07 / .08 | .18 / .18 | .14 / .14 | .21 / .19 | .33 / .23 | .53 / .41 |

- *Weak:* better than the judged rate from age 4, not before. *Strong:* from age 4 h alone is as good as way 1 or better, and way 2, unconverged, moves towards zero.
- *Nudged:* from age 4 (weak) and 3 (strong) no form is shown better than "nothing added"; weak differences there are inside sampling. C = G R rests on this answer, so past about its first halving the candidate's partner terms aren't shown to help. It is no verdict on the coupled equation: partners are given here, one wave, one flow, two dimensions.
- *Record:* `late.sh` isn't stored; the particle table's viscosity (.01, inferred by me) and run commands are missing.

**7. The larger question [decides].** The number is N = k_x²<(eta_x(y) - eta_x(y'))²> over one memory T. The difference is about vT + U'vT²/2. With sizes y, T = 1/U' and speeds U'y, everything drops out: **N is of order one, whatever y, U' or viscosity.** If the swirls' own turnover sets T, kvT is about 1 and the result is the same. N is small only where v is far below U'y, or for motions very long along the stream.
**Plainly: yes. Every closure of this family has an uncontrolled error of order one there, with any label or blur.** That doesn't prove it inaccurate, and a round box has kvT about 1 too. So second order is no controlled start; it is a closure that only a test against exact averages can support. In the "weak" flow, k_x v/U' about .07, the root of N is already .9 at age 2 and 1.4 at age 3.

## Corrections in exact words
- Line 1: "D and the carried part of S together hold the difference of wander **along the stream** between two heights that pressure links, and any wander **across** it where U' varies or a wall is near."
- Line 2: "In the average of the link it stands in an exponent; the average answer also holds the rest of S, which grows faster. None of the four labels tried removes it without counting carrying."
- Line 3, add: "At strong wander way 1 ends because M switches S and Z off; it is then L - h."
- Line 4, first sentence: "Un-nudged at weak wander the bounded ways beat 'nothing added', and the judged rate from age 4; nudged, no form is shown better than 'nothing added' from age 4 (weak) or 3 (strong)."
- dW/dt: "(v.grad)u with the pressure of (u.grad)v + (v.grad)u".
- For "So at fixed places the memory ends by itself": ".509 holds for K uniform up to the wall. K vanishes at a wall, and motion next to it is ended by viscosity only."
- "On paths wander alone never ends **ink's** memory; a swirl's can also end by the linear motion and the rest of S."
- Constants: "0 fitted; chosen: what is blurred (h isn't), where M stands, the order of pairing."
- "Slow carrying costs nothing", ways 1 and 2: "alone, yes; but it switches off S and Z of all other partners, so carrying isn't free."
- Box row, 1 and 2: "S t³ is kept only while k x carrying speed x age is below 1."

## May be said (widest)
"Along the stream only the difference of wander between linked heights is real, and in the averaged link it can only weaken it. Two rates, equal to the judged one at second order, stay finite in a made-up two-dimensional flow for waves that vary along the stream, and at weak wander follow un-nudged particles better than the judged rate from age 4 (two programs). In both, carrying isn't free. Near a wall second order in the partners has no small number behind it."

## May not be said
That way 1 or 2 is derived, bounded as a whole, accurate at strong wander or free of carrying; that memory ends by itself at fixed places between walls; that no label can help; that second order is refuted, or justified, at real walls.

## Not checked
Nudged reading with my own particles (their log read); late age and k_x = 0 (logs read, not replayed); ways 3 and 4; costs; no slip; three dimensions; full answers in partners; papers. Points 1, 2, 5, 7 are by hand, and so is "a uniform speed changes nothing". No closed file opened, nothing refused, repository unchanged. Beside this: `part.py`, `clos.py`, `hand.py`, `comp.py`, logs.
