# Turbulence between walls by copies of the flow (Adelind)
**JUDGED (Mechthilda, [report](../../judge/push_walls_by_copies_audit.md), whose wordings bind): UPHELD WITH LIMITS. The program is right (second program, 3e-15). "Lives" means survival for 300 units on the nets tried; at Re_tau 60 the fate turns with the motions across, for the true flow too; two routes agree on the settled energy at 60, 5x5, 8+8 within 1%.**

**Status (28 December, 19:30 UTC):** checks done; 5x5 and 7x7 nets done; 16+16 motions running (about 2 h more). Odd: the answer at Re_tau 60 depends on the motions across the channel.
**HINT: one hand, screen-grade, unjudged.** Nothing fitted, no flow data.

## Answer
On every net tried the plain pair closure with the mean answering, simulated by M copies, **keeps turbulence alive by itself at Re_tau 90**
(all three starts, watched 300 h/u_tau) and **loses it at Re_tau 40** (all starts, all M up to 16). Between, at 45 to 60, it depends on the
start and on the motions across the channel. So no speed is settled: "somewhere between 40 and 90 on these nets". It never grew without bound, and can't (section 3).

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
**Numerical:** M; which waves (box 2 pi x pi; 5x5 and 7x7 index nets); motions a wave (8+8, 12+12, 16+16) and mean modes; step (0.01, RK4);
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
falling. Lives: E > .1 throughout. Entries: how many of A, B, C **live**.

| net, motions | Re_tau | truncated true flow | M = 1 random | M = 4 | M = 8 | M = 16 |
|---|---|---|---|---|---|---|
| 5x5, 8+8 | 40 | 0 | 0 | 0 (two draws) | 0 | 0 |
| | 45 | 0 | | 1 | 2 | |
| | 50 | 3 | | 3 | 3 | |
| | 60 | 3 | 3 | 3 (two draws) | 3 | |
| | 90 | 3 | 3 | 3 | 3 | |
| 7x7, 8+8 | 40 | 0 | | 0 | | |
| | 60 | 2 (C dips to .003, recovers) | | 3 | | |
| | 90 | 3 | | 3 | | |
| 5x5, 12+12 | 40 | 0 | | 0 | | |
| | 60 | 1 | | 2 (C dies) | | |
| | 90 | 3 | | 3 | | |

- **Lifetimes** (first E < .1) at Re_tau 40, 8+8: true flow 14 to 16; M = 1 random 14 to 20; M = 4 15 to 127; M = 8 15 to 76; M = 16
  17 to 73. Scattered, with no clear rise with M.
- **Living runs:** A, B and C forget their starts and settle to the same energy level (seen at 60 and 90 with random signs). The swing in E
  narrows about as 1/sqrt(M), as a steady pair state requires.
- **M:** matters only at the edge (45), where more copies live longer.
- **Half step** (M = 4, start A): 40 dies, 60 and 90 live, as at the full step.
- A death is final: no noise, and rest is linearly stable (runs stopped at E = 1e-5).

## 7. Not checked
A second hand. Box lengths. Convergence in motions (8+8 to 12+12 moves the edge; 16+16 running) and in waves. Whether a living state exists
that these starts miss at 40 and 45. Which pair state the copies sit on, if there are several. Watches beyond 300 (the 1000 of the
lines wasn't done). No unstirred solve by turns to compare with.

**Slip:** the first committed `runs1.log.txt` (commit 342cd89) also holds the true flow's energies and the row guard's lines with bulk Reynolds
numbers of these 12-wave runs. Both are out of the present files.

**For Wulfhild:** a living run at Re_tau 90 gives a state to start the loop from.

## Lab book entry (for the coordinator to enter)
- **Question.** Does the plain pair closure keep turbulence alive between two no-slip walls, unstirred, with the mean answering, and from
  which speed?
- **Reasoning.** It is the large-M limit of M copies with random trio signs (equations in section 1): a real process, so averages are possible,
  energy is kept in the exchange, and one can watch.
- **Outcome. HINT.** Alive at Re_tau 90 and dead at 40 on all nets tried (5x5 and 7x7; up to 12+12 motions); at 45 to 60 it depends on start and
  resolution. The truncated true flow on the same nets mostly lives or dies the same way; at the edge the copies hold on a little more often.
- **What broke.** The reading "alive from 50" at 8+8 motions: at 12+12 Re_tau 60 is no longer sure.
- **What it taught.** A living state with no stirring is there at 90; the resolution across the channel moves where it begins.

Files here: programs (`*.py.txt`, `copies.c.txt`; `walls.py.txt` is Wulfhild's, unchanged), `jobs*.txt`, logs; `guard.log.txt` has bulk numbers blanked.
