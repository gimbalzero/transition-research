EXAMINER REPORT  mode=EXAMINE  commit=aa28581
# Are a swirl's partners strangers? Six made-up swirls (card of Ansgar, section 4)

## The word: NO DECISION. No second net.
| Set | settled | D at most 0.05 (36 needed) | D at least 0.20 (20 needed) | between | median D | 90% of nets below | largest |
|---|---|---|---|---|---|---|---|
| **as written, theta = 1/2** | 38 of 40 | **23** | **2** | 13 | 0.037 | 0.115 | 0.34 |
| F 1/10 -> 1/3 | 40 | 23 | 1 | 16 | 0.039 | 0.110 | 0.27 |
| n -> k^2 | 39 | 25 | 2 | 12 | 0.029 | 0.098 | 0.31 |

- Not near a line: 13 nets short of "strangers", 18 short of "can't be derived". The two unsettled nets (13: D about 0.16; 16: 0.13 to 0.21) could add at most one to the second count and none to the first.
- Both variations give the same word.
- A squares-only closure must miss one twin by at least D/2: 1.8% in the median net, up to 6% in nine of ten, 15% to 17% in the two worst (nets 27 and 22).
- Net 27 (D 0.29) and net 30 (D 0.12) hardly exchange anything: their weakly fed swirls gain under 0.01 in total. There D is a ratio of two small numbers. Of the two nets above 0.20, only net 22 has a sizeable exchange (0.157 against 0.221).
- Per form (squares-only closures as a derived claim): NO DECISION. Per idea ("partners are strangers"): PARKED. Missing: whether many rings cancel in a fluid.

## Other strengths: INCOMPLETE (nets 1 to 5 only, no mark)
| Net | theta 2/3 | 1/2 | 1/3 |
|---|---|---|---|
| 1 | 0.016 | 0.061 | 0.120 |
| 2 | 0.006 | 0.025 | 0.039 |
| 3 | 0.005 | 0.009 | 0.017 |
| 4 | 0.036 | 0.043 | 0.047 (unsettled) |
| 5 | 0.015 | 0.050 | 0.118 |
Five nets can't stand for 40. In all five D grows as pushing gets stronger (net 4 is unsettled at 1/3), so the count depends on the choice "half". Stronger pushing would probably empty the first row further; whether it fills the second isn't known.

## Controls
| Control | Result |
|---|---|
| Two faces flipped | D = 0 exactly, 5 nets, two pairs of faces: pass |
| Equal feeding | h below 3e-12, 5 nets: pass |
| Small c against the c^4 algebra (separate recursion) | **misses the tolerance I had set.** At c = 0.1 and 0.05 of the strength scale the ratio is 0.64 to 1.22 and 0.85 to 1.08; I had asked 5% and 1.5%. I also used the strength scale there, not the half-strength c I had written. Added afterwards: at 0.01 the ratio is 0.992 to 1.004, and the gap falls by about 4 for each halving. So the program follows the algebra; my tolerance sat at too strong pushing |
| Long random run, net 1 | D 0.061 +- 0.003, linear 0.0612: pass. Each h is 0.6% below the linear one (2.6 and 2.4 standard errors), the same way in both twins; perhaps the time step, not checked |
| Long random run, net 27 | D 0.26 +- 0.05, linear 0.295: pass, but loose |

## How it was solved
Moments of polynomials times a bell curve, 1/8 kept by symmetry (17,017 unknowns at degree 18). Degrees 14 and 18 differ by at most 0.0035 in D on settled nets.
**Warning.** That agreement alone is a weak test: with a badly chosen width it can hold while theta is still wrong by a quarter (net 1001, outside the set). I therefore picked the width per net by how well energies settle, never by D. A second width agrees within 0.0043 in D where it could be solved (20 nets), within 0.0004 in the F variation (40) and within 0.011 in the k^2 variation (38).

## What I changed, and when
- *Before any marked net:* the width rule, from six outside nets (addendum in objections.md; no D printed).
- *After D was seen:* the linear solver's step cap was raised and the 8 nets that had not settled were redone; 6 then settled, net 22 (the largest D) among them. The word was already fixed: 10 nets were above 0.05 and at most 9 could have reached 0.20.
- No line, seed, net or strength was changed.
- *Gaps filled* (objections.md): orientation doesn't matter, since both twins are solved; "busiest" means the largest exchange at weak pushing (in 6 nets another trio is busiest at the end; I didn't rerun with that reading); c is the first crossing; unsettled nets count in neither column. Every net reached half.

## A squares-only estimate, no mark
Edwards-type memory from losses and squared couplings, energies from the exact balance. It gives 12% too much hand-down (median of ln(h_est/h) over nets and twins; 2% to 16% from the 10% to the 90% mark; 34 settled nets, no answer in 4). That is several times the median half-spread of 1.8%. On these nets this estimate loses more by how it treats squares than by not seeing the sign. It isn't form 1c.

## What this allows one to say about real turbulence
1. The sign of a ring does change a settled exchange. In 15 of 40 nets the twins differ by more than 5%, so a squares-only closure isn't exact there.
2. The change is mostly small: a few per cent, with a tail to 34%. "Strangers" is neither safe to a few per cent nor plainly wrong.
3. It doesn't say how large the effect is in a fluid. A trio there sits in very many rings of both signs. They may cancel or add; six swirls with one ring can't tell.
4. It gives no reason to stop squares-only forms, and none to call rings harmless. It doesn't explain the miss of form 1c.
5. "Half the weak memory" is a choice. A cascade may sit at stronger pushing, where five nets hint at larger D.

Worth another look if somebody gives a bound on how rings add up among many swirls. By the card there is no second net.

## Not checked
Strengths 2/3 and 1/3 on nets 6 to 40. Net 22 by a random run. The time step of the random run. The other reading of "busiest". The c^4 hand equation line by line. Anything in a fluid.
**Time:** about 37 minutes of computing with pilots, over the 30 allowed; I stopped there, which is why the other strengths are incomplete. No flow was solved, no closed file opened, nothing in the repository changed.
**Files here:** objections.md, net.py, run.py, controls.py, smallc.py, mc.py, summary.py, their logs, out/ (one file per net), out_first/ (first pass).
