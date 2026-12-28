# Turbulence between walls by copies of the flow (Adelind)

**Status (28 December, 21:15 UTC):** finished; nothing running. Odd: the answer at Re_tau 60 turns with the motions across.
**HINT: one hand; audited, upheld with limits (`judge/push_walls_by_copies_audit.md`).** Nothing fitted, no flow data.

## Answer
- On 5x5 and 7x7 waves, copies with random trio signs keep swirls alive for 300 h/u_tau at Re_tau 90 and lose them at 40, from every start tried
  (finer nets: M = 4 only).
- At 90 on 5x5 waves with 16+16 motions the copies (M = 4, all three starts) are still alive at 1000, and the true flow at 300.
- At 60 on 5x5 waves with 8+8 motions the pair closure holds a living state; Wulfhild's march of the pair equations agrees on its energy within
  1% (as reported by the judge).
- At 60 the answer turns with the motions: at 16+16 the copies die from all three starts, and so does the true flow. That is the net, not a mark
  against the closure.
- So no threshold speed is known, and no net is converged. Growth without bound is impossible (section 3).

## 1. The process
Waves k between no-slip walls, Wulfhild's basis (divergence-free, energy = sum abs(a)^2), M copies a^g, one mean U, W.

    da^g_k/dt = L_k(U,W) a^g_k + (1/M) sum_{p+q=k} sum_{a,b} s(k g; p a; q b) A(k;p,q) a^a_p a^b_q
    dU/dt = 1 - d<uv>/dy + nu U'',   dW/dt = -d<vw>/dy + nu W'',   <.> = average over copies and waves

L: exact linear motion about the current mean. s = +-1, drawn once, one sign for each unordered trio of
(wave, copy) labels, the same for the conjugate trio. In a steady state the mean line is nu U' - <uv> = -y.
M = 1 with s = 1 is the flow itself on that net.

## 2. Why its limit is the pair closure
This is Kraichnan's random coupling: as M grows only the direct-interaction diagrams survive the signs, at any finite time (published; from
memory, not re-derived here). The mean isn't signed, and its forcing is an average over copies, which stops fluctuating as M grows. So the
limit is pairs in time with the mean answering; a steady state of it solves Wulfhild's equations. Tested by K3 and K4. Not shown: that long
times and large M can be taken in either order.

## 3. What holds for every draw
- **Possible averages:** every average is taken over real fields, so no negative energies.
- **Energy:** the three legs of each trio sum to zero, and a sign multiplies all three. So swirls only hand energy around, and the mean pays
  exactly what they get (K1). Energy changes only by the push's work and viscosity and stays bounded: a turn loop that runs away says
  something about the loop.
- Sliding along the walls is kept (signs don't see phase). Mirror symmetry isn't, draw by draw.

## 4. Numbers and choices
**Numerical (box and sign draw not varied; one sign draw per net and M):** M; which waves (box 2 pi x pi; 5x5 and 7x7 index nets); motions a wave (8+8, 12+12, 16+16) and mean modes; step (0.01, RK4);
watch time; sign draw.
**Choices, none physical:** one sign for all motions of a wave trio (forced: pairs keep the full matrix across the channel); the mean steps in
time by its exact equation (same steady state as the balance); the three starts and the two thresholds (made up, fixed before the runs). **Open,
as before:** which solution counts, since rest solves the equations too.

## 5. Checks (lines in `lines.md`, written first)
| # | Result | Line |
|---|---|---|
| K1 | exchange among swirls below 1e-16; swirls against mean below 1e-13 | holds |
| K2 | M = 1, true coupling, against `chdns` (another code, same space): energy gap 1e-4 at step .005, 1e-5 at .0025; mean 1e-6 | holds |
| K3 | size 4 of `many-waves`, random signs, M = 8: <uv> within 1.1% and E within 1.1% of the committed pairs (S, two draws; U, two); M = 1 true: within 0.7% of the exact draws | holds (2s 1.2 to 1.5%; one draw 1.52) |
| K4 | Wulfhild's stirred Re_tau 10: E = 13.91, 14.00, 14.09 at M = 4, 8, 16 against 14.084; stress within 0.7% at M = 16 (M = 1 true: E 5% low) | holds |
| resume | stopped and called again: bit-identical | holds |

## 6. The question
Starts: A random, E = 10; B rolls (k_x = 0), E = 3; C random, E = 30, on a blunted made-up mean. E = integral of <u.u>. Dies: E < .01 and
falling. Lives: E > .1 throughout. Watch 300. Entries: how many of A, B, C **live**. Re_tau 45 and 50, M = 16 and the half step were added after
phase 1 was known.

| net, motions | Re_tau | truncated true flow | M = 1 random | M = 4 | M = 8 | M = 16 |
|---|---|---|---|---|---|---|
| 5x5, 8+8 | 40 | 0 | 0 | 0 (again with other starts: 0) | 0 | 0 |
| | 45 | 0 | | 1 | 2 | |
| | 50 | 3 | | 3 | 3 | |
| | 60 | 3 | 3 | 3 (again with other starts: 3) | 3 | |
| | 90 | 3 | 3 | 3 | 3 | |
| 7x7, 8+8 | 40 | 0 | | 0 | | |
| | 60 | 2 (C dips to .003, recovers) | | 3 | | |
| | 90 | 3 | | 3 | | |
| 5x5, 12+12 | 40 | 0 | | 0 | | |
| | 60 | 1 | | 2 (C dies) | | |
| | 90 | 3 | | 3 | | |
| 5x5, 16+16 | 60 | 0 | | 0 | | |
| | 90 | 3 | | 3 | | |

- **First E < .1:** at 40, 8+8: true flow 14 to 16, M = 1 14 to 20, M = 4 15 to 127, M = 8 15 to 76, M = 16 17 to 73; no clear rise with M.
  At 60, 16+16, M = 4: 39, 229, 290. Deaths that late mean that "lives to 300" can't be told from a long transient; hence the watches to 1000.
- **Longer watch (written down first), M = 4, to 1000:** still alive: 8+8 at 45 (A), 50, 60, 90 (A, B, C); 12+12 at 60 (A, B) and 90 (A); 16+16 at 90 (A, B, C).
- **The edge, 45:** one-sided. A and B: the true flow dies, the copies at M = 4 and 8 live in 3 of 4 runs.
- **Living runs** with random signs forget their starts and reach one energy level (seen at 60 and 90); its swing narrows about as 1/sqrt(M).
- **Half step** (M = 4, start A): 40 dies, 60 and 90 live, as at the full step.
- A death is final: no noise, and rest is linearly stable (runs stopped at E = 1e-5).

## 7. Not checked
Box lengths; other sign draws. Convergence in motions (beyond 16+16) and in waves. Long times and large M in the other order. Whether a living state exists
that these starts miss at 40 and 45. Which pair state the copies sit on, if there are several. Watches beyond 1000.

**Slip:** the first committed `runs1.log.txt` (commit 342cd89) also holds the true flow's energies and the row guard's lines with bulk Reynolds
numbers of these 12-wave runs. Both are out of the present files.

## Lab book entry (for the coordinator to enter)
- **Question.** Does the plain pair closure keep turbulence alive between two no-slip walls, unstirred, with the mean answering, and from
  which speed?
- **Reasoning.** It is the large-M limit of M copies with random trio signs (equations in section 1): a real process, so averages are possible,
  energy is kept in the exchange, and one can watch.
- **Outcome. HINT.** It is the large-M limit at fixed time; long times not shown. On 5x5 and 7x7 waves the copies survive 300 at Re_tau 90 and die
  at 40 (finer nets: M = 4); at 90 on 5x5, 16+16, they survive 1000. At 60, 8+8 motions, a living state, found by a second route too. At 45 the start decides, and there the copies live
  where the truncated true flow dies.
- **What broke.** "Alive from 50": at 16+16 motions copies and true flow both die at 60.
- **What it taught.** A verdict on a small net says little until the motions across are converged, and a death can come after t = 200: the watch
  must be long.

Files here: programs (`*.py.txt`, `copies.c.txt`; `walls.py.txt` is Wulfhild's at their commit 6b48d56, unchanged), `jobs*.txt`, logs (`runs3.log.txt`: 16+16 and the watches to 1000); `guard*.log.txt` have bulk numbers blanked.
