# Lines: do the loops cancel in a crowd? By formula only (Oddny, 30 December 2026)
Ada's yes, 03:08 UTC, one core hour, three conditions: compare the sign with the flow's; true couplings with more and more corners, random signs beside them; say *"wrong at the first order beyond pairs"*, not "at weak exchange". Written before any crowd number; seen so far are only the program's checks ([crowd_check.log.txt](crowd_check.log.txt)). Program: [crowd.py.txt](crowd.py.txt).

## 1. What is summed
A trio x, y, z = y - x in a crowd: all whole wave vectors in a ball, unit 1/n, so a larger n is the same field in a larger box with more waves. Couplings are those of the fluid. Loss k² (viscous). Energy per wave and direction, two kinds, both chosen now: **U1 = k² exp(-k²)**, little in waves larger than 1; **U2 = exp(-2k)**, most in the largest waves. Energies are *given*, not solved.
- **P**, the trio's transfer at first order; pairs hold it exactly.
- **K**, what the pair closure adds at the next order: changed answers and memories of the three waves, equal-time energies held; summed over all partners.
- **L**, the loop, which pairs lack at that same order, summed over all fourth corners w (carrier.md, section 3).
Exact = P + K + L + higher. All per n³, so they become integrals as n grows. Read along P: K.P/P.P, L.P/P.P, and **L/K = (L.P)/(K.P).**
**Trios** (x; y): 1 (1,0,0; 1,1,1), 2 (1,0,0; 0,1,0), 3 (1,0,0; 0,0,3), 4 (2,1,0; 0,2,1). In all four P isn't zero.
**Runs:** n = 2, 3, 4, 6, 8, 12, ball radius 4; radius 5 at n = 8. **Random signs:** each trio's coupling gets a sign from a hash, the same in all its readings; 8 draws, root mean square; K doesn't change.
**Whole wave:** transfer into waves k = 1 and k = 3 summed over all partners as well, n = 4, radius 4, sampled evenly, 2 million samples, standard error given.

## 2. Checks (all pass)
The loop against loop.py.txt on a tetrahedron, 1e-15. K against the solved pair closure at small R, 4e-5. Equal energies: P, K, L all zero. *Strong, slow, very large waves only:* they merely carry the trio, so L must undo K; L/K = -.953 and, with waves four times larger, -.997.

## 3. Lines, per trio and energy (8 cells), at n = 12
- **Settled:** L.P/P.P and K.P/P.P each change by at most 5% of |K.P/P.P| from n = 8 to 12 and from radius 4 to 5 at n = 8. Else *not settled*.
- **|K.P| under a tenth of |K||P|** (K nearly across P): L/K isn't read; L.P/P.P is reported.
- **Cancels:** settled and |L/K| < .1. **Lasts:** settled and |L/K| >= .1.
- **Control:** random signs' rms under a tenth of |K.P/P.P| at n = 12 and at least 3 times smaller than at n = 4 (chance says 5.2). If it fails in a cell, that cell isn't read.
**All together.** *The loops last:* at least 6 of 8 cells last. *They cancel:* at least 6 cancel. Else: *it depends on the trio*, and which.
**Sign.** L.P < 0: pairs make the transfer too strong at this order; L.P > 0: too weak. Reported per cell and for whole waves (read if over 3 standard errors). The flow's record: pairs too strong, 4 to 6% in exchange and 5 to 7.5% in stress at 192 waves, energies solved, mean shear ([audit](../../judge/push_many_waves_audit.md)).

## 4. What I expect
The loops last: K and L are sums over the same corners, and nothing makes true signs random. In trio 4 with U2 the large waves mostly carry it, so L/K negative, between -.5 and -1, and L.P > 0: *there pairs are too weak*, against the flow's sign. If so, the reason to look at is carrying: the flow nets have wave numbers 1 to 2 and hardly any carrying. For U1, whose waves are alike as in the flow, I guess L.P < 0, with little confidence.

## 5. What each outcome changes
- *Last:* whatever its memory, a closure of pairs alone is wrong at the first order beyond pairs, also in a crowd of the fluid's own waves, for smooth given energies and no mean shear. The size at real strength is not known.
- *Cancel:* the fault is one of small nets, at this order.
- *Depends:* said by trio.
- No number goes into a form. Nothing follows for channel flows.

## 6. Choices nothing forces
The two energies, loss k² without extra stirring named (the stirring is whatever holds the energies), four trios, reading along P, holding equal-time energies in K, .1, 5%, 6 of 8. None is changed after a number.

## 7. Added 03:20 UTC, AFTER the numbers of section 3 ([crowd_read.log.txt](crowd_read.log.txt)): changes no row
The whole-wave runs give L/P only, and L/P means nothing without K, since both grow with strength while L/K doesn't. So K, too, is summed over all partners of one wave: k = 1 and 3, U1 and U2, n = 2, radius 4, every partner and every corner, no sampling (`total`). Seen: L/P for whole waves is .4 to 1.7%, two of four within noise. Reported as L/K with its sign, without a verdict.
