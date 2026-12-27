# Does the next form ever give an impossible average? (Gudrun, 27 December 2026)
**JUDGED (Sigrun, `judge/push_possible_from_start_derivation.md`, 27 December 2026): sound with limits.** Holds: "Without a cap, the next form (exchange (1) with C = G R and answers read on paths) gives negative averages from some possible starts, also from starts strictly inside the possible, and in modest shear with viscosity. With one empty direction it can happen at once, at t^4, where the exact flow can't. So possible averages aren't guaranteed by the form itself. On the starts tried, 1c's cap prevents it."
**Not to be used from the text below:** "the fault is C = G R" and "the page's dropped D": the larger part of the shortfall (.470 of .715) comes from using the answer read on paths for averages at places, the rest (.245) from trios that hang together at t'. On paths C = G R is right at this order. The condition reads h/kap >= 2. Not every such start fails. Section 4's either-or is too narrow. The two-time demand is broken on paths and exact at fixed places; 1c's cap is a closure assumption with a cost.

Form: (3) to (8) and the exchange (1) as printed, C = G R, own partners, no cap. Status of all below: HINT, one hand, for the judge.

## 1. On paper: yes, and at once. No run is needed for "ever"
**Start (possible, Gaussian):** wave k holds one direction only, R_k = r m m^T; n is the empty direction across k and m. Its partners q are energised, their sums and differences with k are empty, and no two energised waves add up to k. No main flow, no viscosity, so B = 0 and S, Z drop out. Early on:
- the exchange turns m into n: R_nm = -(kap/2) r t², with kap = kap_nm the exact loss. Exact equations and form agree here (checked).
- R_nn has to be at least R_nm²/r = **kap² r t⁴/4**.
- The form feeds R_nn through C(t,t') = G(t,t') R(t'), whose nm part is -[kap t'² + h (t-t')²] r/2, h the form's own forgetting. Two integrations give **R_nn = kap (kap + h) r t⁴/12**, plus a gain by scattering there and back that falls as 1/(number of partners).
- The exact part is -kap t² r/2. What is lost is the cross term kap t'(t-t'): **trios that already hang together at t'**, the page's dropped D. The same swirl u_n is pushed coherently; the form sees strangers.

So the average is negative from the first instant unless h >= 2 kap or the gain fills the gap. Even with h = kap (fixed places) it is kap²/6 against kap²/4. By hand, not run: main flow and viscosity only turn m and change higher powers of t, so they don't cure it; 1c without cap has the same leading term. The fault is C = G R, not the scattered part.

**Run of the printed equations** (`short.py`, `more.py`, `slight.py`; the committed trio replays, -.0428 against -.0430):

| Partner pairs | R_nn/t⁴ run (hand) | needed |
|---|---|---|
| 1 / 2 / 4 | .285 (.280) / .270 (.262) / .080 (.077) | .760 / 1.406 / .699 |

Lowest value with three pairs: **-6.6% of the total** at t = .95; half the step -6.6%, 28 waves instead of 10 -7.4%. Filling n at the start with 1, 3 or 10% of m doesn't help (-6.7 to -7.0%): so strictly possible starts fail too. The committed trio had already shown it on one closed trio.
**A round start** has no empty direction, so this proof says nothing there at short times. That is what a run can still tell.

## 2. The two-time demand must go
"The whole matrix R(t,t') >= 0", with G R off the diagonal and R_k(t) on it, **isn't an exact demand**: G is read on paths, R_k(t) at places. The exact equations break it: energy in wave 4, one slow partner of wave 1 and strength e, t = .4: 1 - G² = .60 e², but R_k falls by 4.5 to 5.1 e² (`check2.py`). A swirl carried about remembers itself while its energy moves to neighbour waves. So a violation earns nothing against the form. **1c's cap uses this very bound, G R(s) G^H <= R(t);** the judge should look at that. The run prints it and draws nothing from it.

## 3. The run (about 30 minutes): from a round start, in shear
- Box waves |n_i| <= W, cut net: the exchange stays inside and sums to zero. All waves are partners. Start R = f(|n|) P, energy at n² <= 3 only. S = 0, 1, 2, 4 over tau0 (tau0 from S = 0), nu = .05, to 2 tau0. **Energy free:** the printed equations; a holding force would add a term.
- *Beyond the net:* bent swirls dead (main), or by linear motion (check).
- **Read:** L = lowest eigenvalue of any R_k(t) across k, over the total at the start. Nothing else is printed but its wave, time, and the errors. No energies by component, no ratios.
- **Settled first, alone:** W = 3, 4 (5 if the first two differ), 32 and 64 ages, both treatments beyond. Error d = the sum of the three largest changes of L.

| Outcome, fixed now | Words |
|---|---|
| L <= -.001 and \|L\| >= 3d, the same wave and sign at the two finest settings | "Without cap the form gives impossible averages also from a round start in shear, on this net." One case is enough |
| L >= -d, with d <= .001 | "None found from this round start, to 2 tau0, at these shears. That proves nothing"; section 1 stands |
| else | "Not settled; no word." No third setting |

**Controls:** (a) S = 0: L >= -d, else no word on shear; it is expected, not proven, for a round start that decays. (b) Section 1's start and the committed trio in the *new* program: -.066 and -.043 within 2%. (c) 1c without cap, same net, no line: is it earlier or deeper? (d) Second-order part against `check_bare.exact`, 1%; exchange sum 1e-12.
**Added, and it tells more than the run:** section 1's start **with 1c's cap**. Still negative beyond 3d: "the cap doesn't cure this start". Not negative: "the cap cures this case", no proof.

*Prediction:* round start negative 65%, none found 20%, not settled 15%. With cap: still negative 40%.
*Cost on 4 cores:* counted, not timed: W = 4, 64 ages about 3 minutes, W = 5 about 10; all shears and controls 30 to 45. Disk under 5 MB. The exchange must be joined to `form.c`; that program doesn't exist yet. **If only one thing is done: a second hand on section 1, then the cap on its start.**

## 4. What it earns
- *Section 1, once judged:* "The form without cap (C = G R) gives negative averages from possible starts, at once. For all starts it needs a second assumption, or the trios that hang together at the start of each memory." Not earned: that a cap is the right one or is enough; that a settled flow ever goes there; anything on walls.
- *Section 3* tells whether that also hits an ordinary start.

## 5. Not checked
Shear and viscosity in section 1 (by hand only); a second hand; the cap; steady states. That "answer times earlier average" can break averages in transients is, from memory, known for plasma closures (Bowman, Krommes, Ottaviani 1993): not looked up, so no claim of novelty.
**A slip of mine:** `truth.py` in the strong-shear folder stops when called without g (one line joined wrongly). It can't give a wrong number, and `exact.c` is separate. Mended in the copy here.
