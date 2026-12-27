EXAMINER REPORT  mode=EXAMINE  commit=5f458147285d488d8c3dbc3d166aa3fdb865dd94
# Rings and memory corrections in one integral, over a wide range of sizes (Hiltrud)
**AUDITED (Richlind, `judge/push_rings_on_paths_audit.md`): UPHELD WITH LIMITS.** The seven corrections of the audit are in the text.
Lines: `lines.md`, sha256 4a65db11..., 18:13 UTC, before any fourth-order integral. Addendum fce5efe3..., 18:18, written after first numbers; no line was changed.

## Answer
1. **A cut-free form exists.** Rings plus the corrections to all three memories at fixed places, on the same four points, form one integral in which slow carrying cancels. It settles at both ends.
2. **For k^(-11/3) the pair closure on paths hands over too much:** (exact order - closure)/pair term = **-0.183 ± .001**, same in two seeds and two samplings. Over the bare pair term that is above 15%; over the closure's full hand-over, which the line had in mind, it is -12%: "between".
3. **But formally the outcome is "can't tell".** The memory I had named to decide (the closure's own, not exponential) breaks the cancelling and would need a cut. The -0.183 is the second reading, with one-exponential memory. Over the closure's whole hand-over it is -12%; with the rate placed otherwise -11 to -17%. So: **at this order the exact answer lies about an eighth below the closure's (11 to 17% for three placements of the rate; other placements give more or less). Sign clear for k^(-11/3).** This is no estimate of the closure's error.
4. **It hangs on the spectrum:** -0.37 for k^(-4), +0.01 for k^(-10/3).
5. **It isn't the rings alone, and it sits among like sizes.** One reading: on paths the closure forgets too little there. The split between ring and memory is a convention, so this isn't shown.
6. **Exact runs show the same sign at full strength:** with the run's own energies put in, they hand over 23 to 36% less than the path closure says where spectra are steep, and 9 to 17% less in the one box with a flatter spectrum (nu .02). Against the closure fed like the flow they are 4 to 15% (nu .05) and 1 to 4% (nu .02) lower, in band 1..6 (judge). Read them as support, not proof: their own test line was missed by up to 0.9 points.

**Verdict.** Form "pairs with memories on paths" (M), endless range: **NO DECISION by the line I had named**; the second reading says "matters" or "between", depending on what it is divided by. Form "pairs with memories at fixed places" (P): exact - P is the ring alone and grows without end; at this order it has no finite answer. Core ("memory comes from partners"): not tested.
*Worth another look if* somebody finds a zeroth motion with M's own memory that slow carrying leaves unchanged.

## 1. On paper
E exact energies (given), m rates, M = m_a+m_b+m_c, inner trio (b,x,z) of leg b, s = m_x+m_z, m' = M - m_b:

    S = A_b (A_x E_z + A_z E_x),   N = A_b A_b E_x E_z
    leg b at a place:  answer  S / [M² (s+m')],    two-time average  { S E_b/[M(s+m')] + (S E_b + N)/[(s+m_b)(s+m')] } / M
    leg b on paths:    -H / [M² (M+m_q)],   H = E_q k² q² sin⁴ / |k+q|²      from h = 2 sum_q (k.c_q k)(P_k q)(P_k q)^T/|k+q|²
    EXACT ORDER - M  =  RING + sum_3 legs(place) - sum_3 legs(paths)          EXACT ORDER - P = RING

The subtraction of the zeroth rate is the same in exact and closure and drops out. This is the full fourth order minus the fourth order of the very closure compared with.
- *Why no cut:* a slow wave at distance d from corner j of the outer trio gives, over the three corners, minus the squares (legs) and plus the cross terms (rings) of (k_a + k_b - k_c).V = 0. Adding the three corners and ±d leaves d². Against E ~ d^(-11/3) that converges.
- *Which M:* next-form (3) to (5), no main flow, no viscosity; there C = G E and S = Z = 0. That is Kaneda's equation, so nothing had to be chosen. My solution gives its constant as 1.724 (published 1.72).
- *Rate:* the exponential whose area M's first correction leaves unchanged, m² = 5.287 K k^(4/3) for E = K k^(-11/3). It comes from the energies alone. M's own first-order sum is then 1.446 pair terms, its whole value 1.507.
- *Why memory I fails:* G(t1+t2) = G(t1)G(t2) only for one exponential. Otherwise the zeroth motion treats a carried swirl differently from one at rest.

**Checks (rounding, 1e-12 or better):** legs and ring against the exact series of small nets; fast program against a slow one. The slow-wave remainder falls as d² from d = .1 to .001. Legs with several exponentials agree with brute time sums to 2e-6.

## 2. The integral, k^(-11/3), in units of the pair term
| Run | sampling A, seeds 1, 2 | A, other slopes | sampling B, seeds 1, 2 |
|---|---|---|---|
| exact order - M | -.1839, -.1834 (± .0006) | -.1813 ± .0013 | -.1828, -.1813 (± .001) |

| Size ratio of outer trio and fourth point (B) | 1-3 | 3-8 | 8-64 | 64-256 | above | sum |
|---|---|---|---|---|---|---|
| ring | +.03 | +.88 | +9.3 | +19.8 | +1500, grows | none |
| ring + legs at places | -.195 | -.286 | -.217 | -.028 | -.012 | **-.738** |
| legs on paths | -.119 | -.204 | -.190 | -.030 | -.011 | **-.554** |
| exact order - M | -.076 | -.081 | -.027 | +.003 | -.001 | **-.183** |

- *Ends:* what lies beyond 64 is +.001 in B. In A the same bins hold +.033, just over the line's .03. There one point is shared between corners, so its bin depends on the sampling. Sorted by the outer trio alone, A and B agree in every bin and beyond 64 leave -.004.
- *Spectra:* k^(-4): -.378 ± .011 and -.368 ± .004. k^(-10/3): +.011 and +.013. These two aren't steady without feed.
- *Rate placed elsewhere:* where M's first-order sum is stationary: -.22 of the pair term, -17% of M to first order. Where the exact sum is stationary: -.17 and -11%.
- *Loss of one swirl:* over endless sizes its loss at a fixed label diverges already in the pair term (exchange with near neighbours). The cut-free replacement is the speed at which extra energy at one size moves down, all else held. Energies enter three times against twice, so the ratio is 3/2 of the above: **-.275** (-.183 if rates follow the energies).

## 3. Like sizes alone (bands), as the coordinator asked
**Share here = pair loss in the energy equation over rate, exponential memory.** It is not the .9 of the earlier report. Table: g = (term/pair)/share.
| Band | ring | legs, places | legs, paths | **exact - M, hand-down** | exact - M, plain loss |
|---|---|---|---|---|---|
| 1..2, k^(-11/3) | -.21 | -.80 | -.64 | **-.37** | -.39 |
| 1..3, k^(-11/3) | -.09 | -.77 | -.46 | **-.40** | -.75 |
| 1..4, k^(-11/3) | +.05 | -.72 | -.35 | **-.32** | -.96 |
| 1..3, energy 1 / .1 | -.16 | -.89 | -.56 | **-.49** | -.62 |

Errors about .005. The earlier report's exponential share is about 1.54 times mine (its ring values, -.136, -.057, +.030, -.103, are mine divided by 1.5 to 1.6). In its share, band 1..3 gives **-.26 and -.32**, not the -.74 and -1.22 of its wide cuts. So for M like sizes are not small.

## 4. Beyond first order: exact runs, every wave of the box, nothing thinned
ln(run/closure) at the cuts k = 1.5, 2, 3, 4, the run's own energies put in. Statistical error of the runs .5 to 3.5%.
| Band, nu | M, true signs | first order foretells for M | P, true signs | P, random signs (test) |
|---|---|---|---|---|
| 1..6, .05 | -.33 -.32 -.34 -.26 | -.33 -.31 -.32 -.17 | -.04 +.01 +.14 +.30 | -.01 +.02 +.03 +.03 |
| 1..8, .05 | -.33 -.34 -.40 -.35 | -.28 -.27 -.42 -.24 (± .05) | -.05 -.02 +.07 +.21 | -.01 +.02 +.03 +.04 |
| 1..8, .03 | -.28 -.26 -.34 -.34 | -.23 -.21 -.38 -.31 (± .04) | +.01 +.07 +.17 +.29 | .00 +.02 +.03 +.03 |
| 1..11, .03 | -.26 -.27 -.41 -.44 | too noisy | +.01 +.04 +.09 +.17 | not run |

- **The test line (3% at every cut) is met at the first two cuts and missed at the last two** (3.0 to 3.9%). By my line the boxes are "can't tell"; the effect on M there is about seven to thirteen times the test's error.
- **What first order is worth:** with M's rates it gives the box's M error to about .1 or better (half to all of it). For P it doesn't: at the last cut (band 1..6) the ring foretells about +.11, the run has +.30. No general trust in first order follows.
- M's viscous part is left out. In band 1..6 it takes about .04 off M's error, but its memory doesn't settle there (judge); in 1..8 it breaks down. I have no second check of it.
- At lower nu (.02, 1..6) the band's end fills up and flattens the spectrum; M's error falls to -.09 to -.18, in line with the dependence on the spectrum.
- In these boxes P is nearer to the truth than M at the first two cuts. That can't be carried to an endless range, where P has no finite answer at this order.

## 5. What it means for our candidate
Rings by themselves are no longer the question. At the next order the exact answer is 11 to 17% below the path reading for given energies, mostly by swirls within a factor 8 in size. Nothing follows for a benchmark row: rows fix the feed, not the energies, and have mean flow and walls. Taken alone this order would move the closure's constant from 1.72 to about 1.9, away from the measured one, so higher orders must undo much or all of it. No number here may go into a closure.
**Not covered:** main flow, walls, intermittency, preferred directions.

## 6. Costs, not checked
- 18 box runs of 8 copies each, no mean shear (wall-flow solves: 0); 14 sampling runs of the endless range, 1 to 20 million outer trios each, and one stopped when memory I had failed. Two threads, about 80 minutes, 2.2 MB. One started run (random signs, 1..11) was stopped for time.
- Not checked: next order (sixth); a Lagrangian loss rate at fourth order; the box closures by a second program (only by random signs and half steps); M's viscous part; the 3% left in the random-sign test; boxes with a true k^(-11/3) range; the conversion 1.54 by direct count.
- Nothing refused; repository only read; no closed file opened.

This folder is kept because the files are handed over from it. **Files:** `ref.py`, `chk_net.py` (graphs, exact nets); `kern.c`, `k.py`, `prod.py`, `ana.py` (integral, `ana_mc.log`); `lra.py`, `fit.py`, `mem3.py` (closure M); `bands.py`; `box.c`, `clos.py`, `runclos.py`, `runvisc.py`, `latfirst.py` (boxes, `q3.log`, `q5.log`, `lat8.log`, `lat11.log`).
