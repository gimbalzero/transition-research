EXAMINER REPORT  mode=EXAMINE  commit=fd0566572d892caceb8c4448eac5f0695a5251ae
**AUDITED (Irmengard, `judge/push_endless_partners_audit.md`): UPHELD WITH LIMITS.** These corrections replace the text below:
1. Report, Answer 2, first sentence -> "**Among swirls within a factor 3 in size**, with the true energies put in, about -3.9% at share .85 (net B; 3 to 4.5%) and -2.5% at .9 (net A; 2 to 3%): below the 5% line there. Fed like the flow, the closure misses by 0.7% and 0.5% or less."
2. Report, section 2, after "(raw -0.06, +0.03, +0.11)" add "Cuts 1 and 2 give -0.74 and -1.22 for 1..3: for memory read on the moving fluid the like-sized part isn't known either."
3. Report, section 3, "**First order holds far beyond its due:**" -> "**First order is good for net B; for net A at high share it gives about half:**"
4. Report, section 3, "fits, so it couldn't see the staying part" -> "fits at share .5. At .65 to .8 the audit found -0.6 ± 0.1%, more than this count gives."
5. Report, section 4, "at equal sharing all of this vanishes" -> "at equal sharing the hand-down itself vanishes; the rings' part of it falls to 1 to 3% per share at first order, not to zero".
6. Book, Reasoning, last sentence -> "A uniform slow flow turns all three legs alike: at first order its rings are equal and opposite to the memory loss in fixed-point pairs. What a closure on the moving fluid leaves out was not computed."
7. Book, Outcome, from "Like-sized swirls" to "within 1.2 points." -> "Like-sized swirls (within a factor 3), true energies put in: a part stays, 2 to 5%, pairs too strong; about 3.9% at share .85 (net B) and 2.5% at .9 (net A). With the same feed the miss is 0.3 to 0.7% there. With random signs under 1% is left. The first-order sum on each box's own waves is within 1.2 points of every box, but gives only about half for net A at high share." Also "not judged" -> "judged, upheld with limits".
8. Book, Broke on, "Nothing broke for like sizes." -> "First order missed its trust line for net A."
9. Book, Taught (1) -> "(1) Most of the earlier fall with 1/N was the repeats; a small staying part was there too (audit)."
10. Book, Taught (3) -> "(3) More share doesn't mean more relative ring error, since energies even out. It doesn't go to zero at equal sharing."
11. Book, Unsure, "Steeper spectra at high share (first order says 8 to 14% in a narrow band)" -> "Narrow bands with steep spectra (first order: 8 to 14% for 1..2, 3 to 6% for 1..3)".

# What a pair closure still gets wrong with infinitely many partners (Ludgera)
Lines: `lines.md`, sha256 9ace6594..., 15:50:45 UTC, before any ring integral or production box. Two addenda, hashes in `lines.sha`. No line was changed.

## Answer
1. **Something does stay: with true signs the error doesn't go to zero, with random signs it does.** Rings make the true hand-down *smaller* than the pair closure's.
2. **Among swirls within a factor 3 in size it is small by the line:** -3.3% ± 0.1% at share .85 (net B), -2.1% ± 0.1% at .9 (net A); line 5%. It doesn't grow with the share, because the swirls then share energy more evenly. Largest value met: -4.3% to -5.2%, net B at share .5, so just at the line there.
3. **Endless range of sizes: can't tell.** The first ring term is of the order of the pair term itself, and its value and even its sign depend on what is called slow carrying (+0.9 to -2.6 times the pair term). "Small" may not be carried over to the full cascade.

**Verdict:** form "pairs with whole memories, like-sized swirls": ALIVE, off by 2 to 5% through rings. The same form over a wide range: NO DECISION. No core was tested.

## 1. On paper
E energy, m rate of forgetting, c coupling, D(abc) = (A_a E_b E_c + A_b E_a E_c + A_c E_a E_b)/(m_a+m_b+m_c). Outer trio (abc), inner trios (axy), (bxz), (cyz) with couplings A1, A2, A3:

    pair:  T = c D(abc)        ring:  T = c^3 [A1_a Q(xy|bc) + A2_b Q(xz|ac) + A3_c Q(yz|ab)] / (m_a+m_b+m_c)
    Q(xy|bc) = [(A2_x E_b + A2_b E_x) D(cyz) + (A3_y E_c + A3_c E_y) D(bxz)] / (m_x+m_y+m_b+m_c)
    fluid: gain of k = 1/2 c Int d3p A.T,  ring = 1/2 c Int d3p Int d3l A.T(k,p,q; l),  both flow directions summed

So each partner trio carries one free integral over the inner wave l, with signs: that is the staying part. A trio repeated on itself has measure zero there: that is the 1/N part. With share s, **ring/pair = g s** for given energies and rates (s² in the hand-down itself).
*Checks, all equal to rounding:* against the exact fourth-order series on nets of 3, 6, 10 swirls; the loss rate against the exact answer to a constant push; the fluid count against the full net of a small box (18 waves, 36 real swirls, 192 trios).
**Slow carrying:** the rings of pure carrying are exactly the opposite of the memory loss that a pair closure at a fixed point books (ratio 1 to rounding). Clean only for a wave slow against both legs it links; at like sizes the split is a convention.

## 2. The ring integral at first order (exponential memory)
| Band, energy | g, hand-down | g, loss rate | hand-down by longest/shortest wave |
|---|---|---|---|
| 1..3, energy 1 / 0.1 | **-0.103** ± .001 | -0.175 | below 2: -.076; 2 to 3: -.027 |
| 1..2, k^(-11/3) | **-0.136** ± .001 | -0.092 | all below 2 |
| 1..3, k^(-11/3) | **-0.057** ± .001 | -0.219 | below 2: -.046; 2 to 3: -.011 |
| 1..4, k^(-11/3) | **+0.030** ± .002 | -0.303 | below 2: -.019; 2 to 3: +.016; 3 to 4: +.033 |

From ratio 3 up the sign turns: carrying enters. Taking out waves slower than half the legs they link, 1..3, 1..4 and 1..8 give -0.10, -0.09, -0.07 (raw -0.06, +0.03, +0.11).
**Endless range**, rates on the moving fluid, flux one, C = 1.72 (published pair theory). Pair integral 29.5, expected near 30. Ring/pair:
| Carrying taken out | none | cut 1/4 | cut 1/2 | cut 1 | cut 2 |
|---|---|---|---|---|---|
| sum up to size ratio 64 | +24.6, growing | **+0.9** | **-0.9** | **-2.0** | **-2.6** |
| of it, ratio below 3 | +0.02 | +0.02 | -0.04 | -0.32 | -0.48 |

With a cut the sum settles (outermost bin -.12 to -.002), so the derivation of the carrying part holds; the size doesn't settle. *This table uses the second cut (addendum 1), made after the first cut failed.* By the lines' own cut: +4.3, +1.3, -0.7, not settled at 64: can't tell either way.

## 3. Boxes: every wave of a periodic box in the band 1..3, exact couplings, long random runs
Net A: loss k^(2/3), feed 1 below 2, 0.1 above. Net B: loss k², no feed above 2. Numbers: ln(true/pair) of the hand-down **with the run's own energies put into the pair closure** (Q2, the harder test). D = true signs minus random signs.
| Net, share | L, partner trios | true signs | random signs | D | first-order ring, same box |
|---|---|---|---|---|---|
| B .85 | 1, 27 | -.017 | -.005 | -.013 ± .002 | -.005 |
| | 1.5, 73 | -.039 | -.004 | -.035 ± .001 | -.033 |
| | 2, 190 | -.034 | -.002 | -.032 ± .001 | -.030 |
| | 2.5, 342 | -.042 | -.004 | -.038 ± .002 | -.038 |
| A .9 | 1, 27 | +.006 | -.005 | +.010 ± .003 | +.019 |
| | 1.5, 73 | -.017 | -.002 | -.015 ± .002 | -.006 |
| | 2, 190 | -.018 | -.004 | -.014 ± .002 | -.008 |
| | 2.5, 342 | -.027 | -.001 | -.026 ± .002 | -.015 |

| Net, share | staying part by the line (mean, L = 2 and 2.5) | second way (fit D0 + b/N) | first-order integral, infinite box |
|---|---|---|---|
| B .5 | -.043 ± .001 (L = 2 only) | -.052 | -.052 |
| B .85 | **-.033 ± .001** | -.039 | -.038 |
| A .5 | -.018 ± .002 (L = 2 only) | -.025 | -.031 |
| A .7 | -.021 ± .002 (L = 2 only) | -.034 | -.030 |
| A .85 | -.020 ± .002 (L = 2 only) | -.030 | -.021 |
| A .9 | **-.021 ± .001** | -.026 | -.017 |

- **Test works:** random signs, fitted constant -0.2% ± 0.1% in both nets at the highest share (line 2%). Errors of D at most .3%.
- With the same feed instead of the same energies (Q1) the error is only -0.6% (B .85) and -0.4% (A .9): the supply fixes the hand-down, so that number hides the fault.
- **First order holds far beyond its due:** every D is within .012 of the ring sum on the same waves, up to share .9. The line for trusting it (share .5, 30% or 3 errors, against the infinite box, L = 2) is met by net B (17%) and **missed by net A** (43%); on the box's own waves A is off by 32%. So for A it is a guide to a point, not to a third of the value.
- **D isn't smooth in L** (few waves near the band's edges; the ring sum on the same waves jumps alike). The 1/N fits are therefore poor (chi² 14 to 33 for 2) and their errors too small. Real uncertainty of the staying part: about one point.
- Half the time step: Q2 -.0388 for -.0390 (B), -.0199 for -.0230 (A), within 2 errors.
- The earlier test's nets should show about a quarter of this (one flow direction per wave gives half; each pair of points being its own wave, another half; my count, not run). Its -0.3% ± 0.2% at 22 partners fits, so it couldn't see the staying part.

## 4. What it means, and what isn't covered
Like-sized rings are no reason by themselves to leave pairs: they cost 2 to 5% of the hand-down, always with pairs too strong. Two limits:
- The boxes are nearer to equal sharing than turbulence is, and at equal sharing all of this vanishes. For the steeper k^(-11/3) in a narrow band g is -0.136: 8 to 14% at high share, depending on how the share is counted with exponential memory; first order only. That would be "between".
- Swirls of size ratio 3 and more are where the first ring term gets large and where rings and carrying can't be told apart.

**Not covered:** main flow, walls, rotation, unlike sizes at full strength, inertial range, intermittency, a preferred direction. No number here may go into a closure.
**Would settle the wide range:** the ring term plus the pair closure's own memory correction in one integral (carrying cancels in the sum, no cut needed), or boxes with band 1..8.

## Changes, costs, not checked
- Share .95 not solved by the pair closure (.9 and .85 are the highest). L = 2.5 only at the highest share. Net B at 2.5 ran a quarter of the planned time (addendum 2). Bigger solver depth after some solves didn't settle; no net dropped. Net B at L = 2, share .7 wasn't reached.
- Random runs: 102, on 22 boxes and 2 repeats with half the step, 3.6 h of computing; each with several solves of the pair closure (all settled). Shape samples: 4 million draws per band, 30 million for the endless range. Two threads, 2 h 30 min, under 2 MB. Wall-flow solves: 0; no mean shear anywhere.
- Not checked: a second program for the boxes (only its pair closure against random-sign runs, and energy balance); the loss rate inside the boxes; the second carrying cut with a second seed; true whole memories in the ring integral (exponential ones used); other shapes of feed. No closed file opened, repository only read.


**Status (coordinator, 27 December 2026):** stored word for word; audited, see the top.
