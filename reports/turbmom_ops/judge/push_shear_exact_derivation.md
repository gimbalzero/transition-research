JUDGE REPORT  mode=DERIVATION  item=`push/shear-exact/page.md`  commit=07b3e575  (Radomir)

**VERDICT: SOUND WITH LIMITS for a flow that is round when the shear starts. As printed, the general formula (section 1) is NOT exact and must be corrected: a term that sits in the author's program is missing from the page.** The main finding stands: form 1c, without its cap, misses order S t³ in A, B and C, by the amounts in the table.

## My own road
Written before I opened the author's programs (I had read the page). One nudge plus the two partner waves p, -p; every field a power series in t and first order in S; the path followed to second order in the displacement; no closure (`mine.py`). It gives the answer read along the nudged path, made perpendicular to the present wave. That is what `srun.py` stores (`Path.advance`, `Path.spec`) and what 1c's G is. Relative miss in dG/dt at order S t²:

| 16 cases, any traceless gradient | page as printed | page + missing term | 1c |
|---|---|---|---|
| lopsided partners, real or complex | 0.002 to 0.70 | 4e-16 to 6e-15 | 0.22 to 0.80 |
| one pair with a round average | 0.002 to 0.36 | 3e-16 to 2e-15 | 0.21 to 0.36 |
| lopsided, pure strain | 5e-16 to 9e-16 | the same | 0.12 to 0.29 |

At order t without shear all agree to rounding. The missing term, with n = k/|k| and a sum over p:
`t² P [(grad U)^T - grad U] n n^T { (k.R.k) P_(k+p) + P_(k+p)(R k)p^T + (p.m)/m² (R k)p^T } P`.
It is `formula.py`'s part "long". The turning part of the shear brings the answer's part along k back into the reading. It adds up to zero over round partners (a transverse vector can't be built from n alone).

Round shells by the same series, no formula used: p/k = 0.5, 1, 3 give exact (A, B, C) = (.418, 2.833, 1), (2.0, 2.2, 1), (3.088, 1.765, 1), as in `kernels.log`. On the made-up spectrum, beyond "size", k = 2, 4, 8: 1c (1.43, 1.60, 0), (1.44, 1.71, 0), (1.44, 1.82, 0); exact (1.08, 1.94, 1), (.94, 2.11, 1), (.76, 2.29, 1). The page's table holds.

## Rulings
**1. Exact equation: SOUND WITH LIMITS.** The structure (shear on the nudge plus shear on the partners) is right, and so is "pairs only at S t³": one-swirl averages vanish, three swirls enter at S t⁴, so do kicks. Two readings of the page differ:
- It holds in fixed space with L1 the whole first-order effect of the main flow, its carrying included. The page defines L_k in moving waves without that. Then the change of the coupling b with the moved wave is missing. In my test this alone changes the S t³ term by more than its own size (4.6 against 2.9).
- It gives the answer at a fixed place. The path reading needs the change of the path too. The page's formula has it, this equation doesn't.

**2. h + M: h SOUND; M as printed NOT SOUND in general, SOUND for a round start or pure strain.** With the missing term it is exact for any homogeneous start, Gaussian or not, lopsided or not. "Against a series program ... for lopsided R and any gradient: miss 5e-11" is true of the program, not of the printed formula. The page's own remark, "each lacked a piece", describes the fault still standing in it. Same quantity as 1c's and the box's: yes, after the projection on the present wave, which the page should state.

**3. 1c misses A, B, C: SOUND, 1c without cap.** It is represented correctly: h from the partners' present averages at the present waves, the partners' own answers without shear, linear motion on the nudge, no other term. Nothing in its definition gives C. The partners' exchange changes R only at S t², so G at S t⁴. Cap (on paper): in a steady round flow survivors lie strictly inside the bound at every age above zero, so for S small enough it is idle. For a flow that decays quickly I didn't show this; there too the cap's map is symmetric and can't make C. Exact demand broken: *"Switch a weak shear on in a round flow at the moment of the nudge: at order S t³ the change of the average answer follows from the pair averages alone, and form 1c gives another value, among them zero for the turning part, which is +sigma t³/3 per S."* The amounts belong to a made-up spectrum; only C = 1 doesn't depend on it.

**4. Table, symmetry, readings: SOUND.** The three readings rederived by hand. "e only in A, B; w only in C" needs a round, mirror-symmetric start; the part K holds both e and w. The inversion of the seen readings is right algebra, but it carries no errors: A and B each move by about 0.01 within the measured intervals, and 1c's columns are screen-grade. "The flow has 1c's change of B and almost none of A" is a hint.

**5. Turning reading: "1c", "size", "label" zero: SOUND at first order in S. "Fresh" negative: NOT SOUND as the box defines it.**
- The stored fourth column is G_ab - G_ba, a and b as in U_a = S x_b, so (K+C)/6 has the right sign. Zero holds for shells with cubic symmetry too, at every age, cap or not.
- *"Fresh":* `plan.md` and `sheory.fresh` use int G0 L G0 with the whole L. Then K and -C are the same integral, and the turning reading is **zero** at first order. The page's negative value needs K = t g, that is, an extra projection on the present wave. So "negative: points to fresh" falls, unless "fresh" is redefined.
- *At S = 0.5 not exactly zero:* exact linear motion alone leaves -0.038 S² t³ per S (mine). That is the same power of t as the sought start, 2 to 5% of it on the page's made-up spectrum. `check_srun_linear.log` shows such small values.
- *Start sigma t³/18: SOUND* at leading order, sigma the inviscid rate. On the made-up spectrum it is only 2e-5 to 7e-5 per S at the first lag and 2e-4 to 6e-4 at the second. A miss accuses the measurement only where errors are smaller and later orders (viscosity, three swirls) are bounded.
- "No program there reads it" is wrong: `check_srun.py` tests it, exchange off, and it passes; `predict.py` writes it into the theory files. I opened neither those files nor the sets.

**6. Gaussian-start test: the identity is SOUND, the use NOT SOUND as worded.** For a round Gaussian start the two-time average along paths equals answer times starting average, exactly, at every age and every S, with shear, carrying and kicks independent of the start. Conditions: the nudge has the ensemble's spectrum. The box gives it the window's own, a small finite-box bias. But the identity holds for *any* map from start to end with a consistent tangent. A fault shared by field and nudge (paths, spline, shear) passes unseen. So "if they differ, it is the measurement" stands within errors and that bias; "if they agree, it is the fluid" doesn't follow.

**7. Cores: closures, not consequences.**
- *Core 1:* exact only through S t³. Beyond, two assumptions: the stated one (two-time average = answer times earlier average), and an unstated one, that this second-order rate holds at all ages. 1a and 1b agree. It does remove 1c's jump at the moment of a sudden independent addition, since the past average doesn't contain it. Nothing follows for later growth.
- *Core 2:* closure as soon as t²R becomes Y. Unstated: the scattered part doesn't fade or move by itself, and the hand-back is instantaneous. It inherits the missing term, so with lopsided partners in a turning shear it isn't exact even at the start. For the box's round start this does no harm.
- *Energy:* the exchange still sums to zero, whatever G is: SOUND. *Possible averages:* the cap can be applied in the same way, but for 1c itself non-negative averages were argued, not proven. Say "the same cap can act", not "stay possible".
- 2b, 2c, cores 3 and 4: not derived on the page and labelled so.

**8. History: fairly declared.** Both seen readings are named as known and as no support. All came in one commit after the measurement's report, so the order of formula and reading rests on the author's word. That the turning column was unopened can't be shown by a commit either.

## May be said
- "For a round start, the first meeting of forgetting and shear, S t³, is exact and needs pair averages only; two hands agree. Form 1c without cap misses it in A, B and C."
- "On a made-up spectrum, 1c gives A 1.43 to 1.44 where 1.08 to 0.76 is exact, B 1.60 to 1.82 where 1.94 to 2.29 is exact, C 0 where 1 is exact."
- "At first order in S, 1c, 'size' and 'label' give zero turning reading at every age; the exact start is +sigma t³/18."

## May not be said
- That the printed M is exact for lopsided partners in a shear that turns, or that core 2 is exact there.
- That "fresh", as the box's programs have it, gives a negative turning reading.
- That agreement in the Gaussian test clears the measurement.
- That this explains the box's shortfall, that the seen readings support a core, or that a core is right beyond S t³. The amounts hold for a made-up spectrum, not the box's.

## Not checked
The late-age table (`ages.py`, read, not rerun); the author's other programs weren't rerun, `large.py` included; the split "past / scattered" only as a sum; cap on paper only; walls, cost, cores 2b, 2c, 3, 4; the printed literature; the Gaussian identity by a run. `verify_logs.py` can't take .txt programs. No closed file, set or stored turning value opened; repository unchanged.
Programs here: `mine.py`, `test2.py`, `round.py`, `eq1.py`, `turn.py`.
