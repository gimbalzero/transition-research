# One truncation for forgetting and scattering, with the main flow in the zeroth order (Sieglinde, 27 December 2026)
**CORRECTION to (7), judged (Osanna, `judge/push_shear_averages_audit_addendum.md`):** "Right only for (k,q) and (k,-q) together. Where a cut keeps one of them, the first term is - c_q(r,t) q^T, also with real averages." First seen by Walburgis (`push/wall-averages/second_hand/report.md`).

**JUDGED (Eberhard, `judge/push_next_form_derivation.md`, 27 December 2026): sound with limits. Equations (3) to (8) are right as printed. Corrections, entered by the coordinator; the text below is as written:**
- *More choices than three* are equally exact at second order; with full answers the form is a closure, not a consequence. "They agree through S t³" fails for reading at fixed places.
- *Strong shear:* the 14.7 at S = 8 is mostly the set-up: the made-up partners' own energy grows 27 times there. With it held the last value is .2 to .64, with peaks of about 1.4. "Nothing bounds it" is right only without the cap.
- *Possible averages* aren't shown, with or without the cap; the one-trio run doesn't test the scattered part.
- *The turning numbers* aren't numbers for the box; the choices alone move them by 5 to 42%.

Blocker: form 1c breaks the exact demand at S t³. Read at commit eb57970a. **HINT: one hand, unjudged, a candidate and no evidence.** All numbers screen-grade, spectra made up.

## Answer in five lines
1. **Yes, both terms come from one truncation.** Keep everything of second order in the partners, with the full main flow and viscosity inside the zeroth order, read along the moving fluid. Then h with the partners' past *and* the scattered part M appear together. M is a memory integral over the scattered swirl's own answer; no separate variable is needed.
2. Before full answers are put in, this is **exact at second order in the partners, for any gradient, any age, with viscosity** (extrapolated miss 4e-6 or less). The S t³ demand is one corner of it.
3. **The step that puts full answers in is not unique.** Three choices remain (section 3). They agree through S t³ and differ later: at k = 6.3 the turning reading is .0095 or .0120, and a third way blows up.
4. **It doesn't keep averages possible by itself.** Without a cap one trio goes to -4% of the total energy, and finer steps don't cure it. The cap is a second assumption.
5. **Weakest point: strong shear.** The scattered part has no bound. At S = 8, on made-up partners, one answer reaches 14.7 where linear motion alone leaves 0.01.

## 1. The assumption
**A swirl meets the same pair of partners only twice: they bend it, and later they act on it again. In between, the swirl, the bent swirl and the partners each move as the average swirl of their size does: main flow in full, average forgetting. Everything is read on the moving fluid.**

This is Kraichnan's direct interaction, placed on fluid paths as in Kaneda's theory. New here against 1c: the main flow acts at every step, on the bent swirl too.

## 2. The equations (uniform gradient, any strength)
**Symbols.** A = grad U, A_ij = dU_i/dx_j. Waves move: dk/dt = -A^T k; q a partner, m = k + q the bent swirl's wave. P_k = 1 - k k^T/k². L_k = -A + 2 k k^T A/k² - nu k². R_k = <u_k u_k^H>. G_k(t,s): average answer at t, read along the nudged path and made perpendicular to k(t), to a nudge at s. * is the complex conjugate. Waves without an argument are taken at t; inside an integral over r, at r.

    (1) dR_k/dt = L_k R_k + R_k L_k^H + X_k            production, pressure, viscosity exact; X_k = exchange from T, as in 1c
        T_kpq(t) = int dr [G_k x G_p x G_q](t,r) sigma(R(r))      sigma = Gaussian source, 1c's (3)
    (2) C_q(t,r) = G_q(t,r) R_q(r) for t >= r,   C_q(r,t) = C_q(t,r)^H
    (3) dG_k(t,s)/dt = (L_k - h) G_k(t,s) + P_k sum_q [ B_m S_q + B_q Z_q ],     G_k(s,s) = P_k
    (4) c_q(t,r) = int_s^t dr' C_q(r,r') k(r')          partner's speed at r with the path shift it has made by t
    (5) h = 2 sum_q (k.c_q(t,t)) (P_k q)(P_k q)^T / m²
    (6) S_q = int_s^t dr G_m(t,r) [ k.c_q(t,r) + c_q(t,r) q^T ] G_k(r,s)
    (7) Z_q = int_s^t dr { c_q(r,t)* q^T - C_q(t,r)* [ k j^T + j q^T ] } G_k(r,s),    j(r) = int_r^t dr1 G_m(r1,r)^T q(r1)
    (8) B_w = 2 w w^T A/w² - nu (w² - k²) + (A^T - A) k k^T/k²

The sum runs over all q, both signs. Kicks don't enter (3) at this order.

**Mechanism.** Partners bend swirl k into wave m, and the same path shift later brings it back to k (S). The nudge also shifts the partners' own paths (Z). While away, the piece feels pressure and viscosity at m, not at k; B is just that difference. The slow pressure met on the way is h. The last term of B is the one missing from Ottilia's page: turning brings the part along k back into the reading.

**Two-time average.** C = G R is the leading term, not exact. The rest comes from trios that already hang together at the start: D' = L D + sum_q i P_k B_m <(k.eta_q) u_m u_k(s)^H>, eta the path shift. For given waves I checked the first-order path reading behind it. It is zero without main flow and viscosity; **with shear it is of the same low order as the viscous gap in the ruling on two-curves**. In (3) it would enter only two orders higher, so it is left out there.

## 3. What was dropped, and what isn't unique
**Dropped:** everything of fourth order in the partners: trios at the start (S t⁴), a second pair in between, D in C. At second order nothing is dropped, by the check above. Nothing small controls the dropped part at high speed.

| Choice when full answers go in | Taken | The other way | What it costs |
|---|---|---|---|
| Read where | on paths, labelled at the earlier time (Kaneda) | labelled at the later time (Kraichnan); fixed places | later: another equation, not derived here. Fixed places: carrying counts as forgetting |
| k's answer inside S, Z | G_k(r,s), where it stands in the series | G_k(t,r)^-1 G_k(t,s): no history, far cheaper | divides by a dying answer: **blows up** by age 0.4 on the made-up case |
| The bent swirl's answer | G_m, forgets | linear motion only, as in form 2a | turning +15% at k = 3.5, +26% at 6.3, +42% at 10 |

Written with G_k(r,s) and G_m, each bare answer is replaced where it stands and none is split or inverted. That is a rule of tidiness, **not physics**. Two more ways are open: B_w with forgetting beside viscosity, and D kept in C. I didn't compute them.

## 4. Checks
| Demand | Result |
|---|---|
| Second order exact, any A, lopsided complex R, viscosity | **pass**, 7 cases: 2e-6 or less; the printed (3)-(8), typed again: 4e-6 or less. On the same cases 1c misses by .05 to .81 where main flow or viscosity acts |
| S t³, round shells p/k = .5, 1, 3 | **pass**: (.418, 2.833, 1), (2.0, 2.2, 1), (3.088, 1.765, 1), as the judge has it |
| Rapid distortion; energy sum | pass by algebra: R -> 0 leaves L; one T for three legs. Drift 1e-15 on one trio |
| Uniform carrying | pass: q -> 0 gives nothing |
| Large slow partner | pass: h and scattered part both fall as (q/k)², q/k = .4 to .025. Exact only to second order in its gradient |
| Round, steady, no main flow | **Kaneda's equation plus a viscous term.** Its share of the loss at k = 2: .056, .028, .015, .008, .005 for viscous ends at 20 to 320 (given fading). So the constant should return to 1.72 at high speed; *I didn't solve for it* |
| ... at low speed | **miss, small:** the viscous term takes the smallest swirls' answer below zero, to -.005 |
| Equal sharing, no viscosity, no main flow | pass: sigma = 0, B = 0; constant on one trio |
| Sudden addition of independent swirls | pass on paper: C_q(t,r) holds R at the earlier time, so all loss terms start from zero |
| **Possible averages** | **miss without cap:** lowest -.0025, -.043, -.020 of the total in three one-component starts, the same at three steps; none in three round starts |

**The cap.** 1c's cap can act on G R G^H in the same way, and at each moment it is still the least change *given what went before*: that is algebra. Two things change. The history in (6), (7) carries capped answers on, so "least" holds step by step and not for the whole. And the bound is exact for C, not for G: where D isn't zero it isn't an exact demand on G R G^H. At first order in a weak gradient on a round steady state the cap is idle, by 1c's argument.

**Strong simple shear, made-up partners with given fading** (largest stretch of the answer, ages .5, 1, 2, 3; k = (.7, 0, .7)):
| S | linear motion | h only | full form |
|---|---|---|---|
| 1 | 1.15 1.25 1.35 1.33 | 1.04 .82 .24 .06 | 1.03 .77 .16 .02 |
| 4 | 1.42 1.50 1.09 .41 | 1.20 .65 .17 .04 | 1.17 .73 1.20 1.56 |
| 8 | 1.55 1.37 .32 .01 | 1.22 .61 .07 .00 | 1.25 1.84 6.5 14.7 |

Half the step changes the last line by 1%. A piece bent to a wave with little streamwise variation does grow longer in shear, so part of this may be real. Nothing in the form bounds it. In wall turbulence S times lifetime is of this size, and **our earlier wall form of the same family (LRA-T, `first_principles/DERIV_LRA_T.md` 9.13) had answers that diverged**.

## 5. Cost beside 1c, and walls
- **Ages.** 1c needs one partner sum per age for its memory; this form needs one per *pair* of ages, two or three sums each. With J ages: about J times the memory part. Every sum is still a function of q times a function of m, so fast sums apply.
- **My guess, not timed:** at Re_tau 180, J = 60, from the counted .09 core hours per round for the sum over partners: 3 to 5 core hours a round, 30 to 50 for ten. **Over our line of 30.** If J is fixed the growth is 1c's, about Re_tau^1.4; if J must grow, J² comes on top.
- **Stored:** steady, J operators per wave, as in 1c; unsteady, C for pairs of times.
- **Between walls** (shape only, not derived; L the full linear operator with U(y), no slip, pressure): P_k (B S) becomes P <[eta.grad, L] u'>, u' the bent swirl, fed by -P[(u.grad)G + (G.grad)u] and moved by its own G. Z becomes P <[eta'.grad, L] u>, eta' the change of path by the nudge. h is 1c's wall operator with the partners' past. New where averages vary with height: [1/2 <eta eta>:grad grad + <eta>.grad, L] G. No flow label. The same operators hold in 2-D and 3-D.
- **Constants:** none. **Inputs:** U, nu, geometry, stirring.

## 6. Prediction for the turning part (made-up spectrum of `ages.py`, not the box's)
Per unit S, at first order in S. e(t) = exp(-int(nu k² + h)). b(t) is the part of the scattered term along P w P, w = (A - A^T)/2, plus t times its round (viscous) part:

    turning(t) = (1/6) int_0^t dt' [e(t)/e(t')] b(t'),     b -> sigma t² at small age,  so turning -> sigma t³/18

| k | age .12 | .24 | .36 | .48 | area over unsheared area | without the scattered part |
|---|---|---|---|---|---|---|
| 3.5 | .0005 | .0033 | .0081 | .0137 | **+.0059** | 0 |
| 6.3 | .0010 | .0051 | .0100 | .0128 | **+.0095** | 0 |
| 10 | .0013 | .0049 | .0069 | .0066 | **+.0098** | 0 |

Positive at every age, with a maximum near the swirl's lifetime. Steps halved, or more waves and angles: area within .0002; the last value at k = 10 moves between .0057 and .0066. For completeness, the seen kinds: xy -.0207, -.0098, -.0039; direction .0232, .0227, .0179. **I knew those box readings beforehand; no agreement counts and none steered a choice.** Left out here: the partners' exchange at first order in S. The cap is idle.

## 7. Smallest programs that would test it
Numbers to be met are **to be fixed by somebody else beforehand**.
1. *Round box, steady:* solve (1)-(8) with A = 0 on shells. Read: Kaneda's constant as viscosity falls; how far the smallest answers go below zero.
2. *Weak uniform shear on it,* first order in S, exchange of the partners included: the three readings, then momentum at the asked time.
3. *Before both, the cheapest kill of the strong-shear side:* a few given stirrers, exact average answer by many draws, S times lifetime 1 to 8, against (3). If the exact answer stays bounded where (3) grows, (3) can't serve at walls.

**Kills the form:** 3, or a turning reading not above zero. **Kills the core** ("meets twice only"): the exact answer at S times lifetime of order one differing already where partners are weak. That can't happen at second order, so the core dies only by what third meetings do.

## 8. Not checked, earlier work, sources
- **Not checked:** a second hand on anything; a turning frame (its force must join B); the solved box constant; walls; the momentum handed over in weak shear; strong shear solved with its own fading; D's average form; the cap run inside this form.
- **Ours, searched** (derivations, results, ledger, ideas, first_principles, book): "displaced", "direct interaction", "double commutator", "relabelled", "memory term M", "scattered", "label at". Hits: `DERIV_LRA_T.md` 8.3 to 8.6 planned nearly this expansion for walls, with M named and not worked out in full. New against it: the closed kernel, Z, the viscous part, and the check at all ages. The judged negatives on memory rates that are one number per size don't bind, since B is a tensor.
- Two-curves was used only as the judge allows (`judge/push_two_curves_derivation.md`): C = G R at 1c's order, apart from viscosity.
- **Sources:** Yoshida, Ishihara & Kaneda 2003, [open copy](https://tsukuba.repo.nii.ac.jp/record/17368/files/PF_15-8.pdf): through our own pages, the copy didn't open for me today. Kaneda's 1.72: [Yoshida's slides](https://www.u.tsukuba.ac.jp/~yoshida.kyo.fu/presentation/warwick060719.pdf), search summary only. Label against measuring time: [Frederiksen, Kitsios & O'Kane 2024](https://arxiv.org/abs/2407.10085), search summary only. Kraichnan and Kaneda 1981 from memory. Whether (3) to (8) are in print I don't know.
- **Programs** (`programs/`, logs beside them): `kernel.py` (3)-(8); `check_bare.py`; `printed.py`; `core.c`, `sheared.py`, `check_core.py`, `runs.py` (section 6); `triad.py`; `strong.py`, `strong_step.py`; `fades.py`, `falls.py`, `below_zero.py`; `gap.py`. Build: `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC core.c -o core.so`.

**Status (coordinator, 27 December 2026):** a hint, stored word for word; judged later, see the top. Order of events: the page's file was finished at 02:35 UTC, the blind turning reading was pushed at 02:36:36 (`claude/push-turning-part`), this page was first committed at 02:36:58, 22 seconds later. The commits alone therefore don't prove that section 6 came first; an earlier version of this line said so, wrongly.
