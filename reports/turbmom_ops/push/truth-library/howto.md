# How to use the channel simulation (Bertrand, truth library)

A direct simulation of flow between two plane walls: the equations are exact, nothing is modelled or fitted; the solution isn't converged. Program `src/turbmom/chdns.py` with its kernels `_chdns.cpp` (built by
itself on first use, needs only g++), driver `tools/chdns_run.py`, tests `tests/test_chdns.py`.
**Allowed use:** an idea's equation, with all its numbers, and the line it must meet are committed first; then it is compared, once, and the answer is 'misses here' or 'not shown wrong here'.
These data never set, start, bound or adjust a number, never pick or rank rival forms, and never count as support; being the only one of several not shown wrong is no reason to choose it. An idea changed
after a comparison is a new idea, says that it has seen these data, and can't use them as a test again. Data put into an equation in place of something it should predict are a diagnosis: labelled so, and no part of the rule.
**No team uses a production run before [status.md](status.md) says so.** The program itself is free to use.
**Box A may be used since 26 December, 14:50 UTC** (`data/A_*.npz`, since 27 December t 10 to 210, marks in `data/marks_t210.txt`; the first files, t 10 to 110, are in commit 00cc7fa), on these terms (Ada, after the averages were seen):
- Every use prints: "A: not converged, not settled; near-wall values open (M3 fail and M4 undecided at y+ 5)". **For the files to t 210:** "A: direct simulation of a plane channel at Re_tau 150, no model in it; settled, not converged. Near-wall values open (M3 fail, M4 undecided at y+ 5); whether the box is long enough: undecided." Answers already given keep the old label.
- Comparisons count only from y+ 30 up. Below that a comparison is "open" and gives no answer either way.
- A miss must exceed the error bars and the A-to-B difference together (last column of the marks table: its size plus its interval). For budgets, spectra and pairs take it from `data/B_*.npz`, waves both runs have; **B's files are there for this difference only.** The height alone isn't enough: from y+ 30 up A and B differ by 3.3% in pressure variance, 3 to 6% in pressure-strain and loss, 10 to 18% in the small budget terms.
- After the extension to t 210 the marks are read again as frozen; answers already given aren't redone. B only for the A-to-B difference; E not at all (`data/E_*.npz` were read once against A).

**C and D are released since 26 December, 17:35 UTC**, on Alaric's terms (`judge/push_truth_library_CD_release.md`); neither drifts and both pass M1 and M2 ([lines](data/steady_CD.txt)):
- "C and D may be used, each only against itself: same box, waves, degree, push, step rule and averaging rules. Never against A, B, E, each other's numbers, published data or a real channel; the table of distances is the one exception. An equation is compared with D only if it is given D's box and D's waves. The allowed use above holds unchanged. A's two rules (y+ 30 and up; the A-to-B difference) are for A and don't apply here."
- Printed beside every use: "D (C) is a flow of its own, one resolution, not known whether converged. Against A: rms v and w at y+ 5 -17% and -14% (C: -9% and -7%), rms u in the middle -12% (C: +5%); box and grid both differ, the cause isn't separated. The plan's 'honest near the wall only' is withdrawn."

**Who may use what, and in which words** (audit, Wigburg, `judge/push_truth_library_audit.md`)

| Files | Use |
|---|---|
| `A_profiles`, `A_budget_*`, `A_spectra`, `A_pairs`, `A_bars` | y+ 30 up; miss larger than bars plus A-to-B difference of that same quantity |
| `A_waves` | histories at y+ 30, 60 and the middle; one run, no bars given |
| `B_*` | only for the A-to-B difference |
| `C_*`, `D_*`, `start_C`, `start_D` | each only against itself, on the released terms |
| `E_*`, `start_E` | nothing further |

- May be said: A's label above. "The idea misses A at y+ .. by .., more than its error bar and the A-to-B difference together." Otherwise: "not shown wrong here". "The averaging program was compared with an independent one on made-up fields: same numbers."
- May never be said: "converged", "exact values", "the truth"; "A is right below y+ 30"; "the grid passes the line of 100 at all heights"; "A's box is large enough" or "E agrees with A"; "supported by" or "consistent with the data"; anything on a logarithmic slope, other speeds or other flows; C or D "as in a channel" or "honest near the wall"; one wave's miss as a result.

**Speeds:** this page's cases are at Re_tau 150. Ask the row guard before you take another one.

## Run it
```
python tools/chdns_run.py runs/small --T 12 --Lx 1 --Lz 0.5 --Kx 21 --Kz 21 --N 80      # small box, 0.02 s a step on 4 cores
python tools/chdns_run.py runs/large --T 30                                             # 4 pi x 2 pi, 127 x 127 waves, 0.31 s a step
```
The same words again go on from the last save, bit for bit. Lengths in half gaps (`--Lx`, `--Lz` in units of pi), velocity in u_tau, time in h/u_tau. The push is
fixed at 1, so u_tau is 1 by definition and the bulk speed is an outcome. `--flux X` holds the bulk flow (int U dy = X) instead. `--start STATE.npz` starts from a saved
state, another grid included. The random start is violent: throw away at least the first 10 time units, and look at the walls in the log.

## What is in the state
`sim.a[j, l, m]`, `sim.b[j, l, m]`: coefficients of v and of eta = du/dz - dw/dx for the wave kx = `sim.kx[m]`, kz = `sim.kz[l]` (negative ones at the end).
`sim.U`, `sim.W`: the mean. Only kx >= 0 is stored: sums over all waves need `sim.weight` (1 for kx = 0, else 2).
```python
from turbmom.chdns import from_file
sim = from_file("runs/large/snap_00080.npz")
u, o = sim.synth(frame=0)             # velocity and vorticity amplitudes [3, point, l, m] at sim.y; the mean is in [.., 0, 0]
uv = (sim.weight * (u[0] * u[1].conj()).real)          # -> [point, l, m]; drop l = m = 0 before summing
v = sim.to_physical(u[1])                              # values [point, z, x]
e, loss = sim.energy_by_wave()                         # integrated over the gap
```
Averages over y use the weights `sim.w` (they add up to 2). For other heights: `sim.basis.at(y)` gives psi, psi', psi'', chi, chi'.
The grid moves at `sim.frame`; times exp(-i kx offset) turns a wave into the wall frame. This matters for time series, not for averages at one time.

## Averages
`python tools/chdns_stats.py runs/small OUT --t0 10` reads all snapshots from t = 10 on and folds the mirrors (upper wall on lower, right on left). It writes seven files; y is the distance from the lower wall, 0 to 1.
- `OUT_profiles.npz`, arrays [snapshot, height]: `U`, `dU`, `uu`, `vv`, `ww`, `uv` (about the momentary plane average), `pp`, `Ub`, `wall`; `OUT_budget_uv.npz` and so on, each budget term, `uv_prod`, `uv_turb`, `uv_pdiff`, `uv_pstrain`, `uv_visc`, `uv_loss`, `uv_rate` (the same for uu, vv, ww):
  rate = prod + turb + pdiff + pstrain + visc - loss. `pp` holds only the pressure waves of the run's own set. Turbulent transport and viscous diffusion go through the heights of the grid: 1e-7 at degree 72, 9e-5 at 48, 4e-3 at 32. Error bars: from blocks of 5, 10 and 20 time units, the widest counts; the bulk speed remembers itself for about 9. Never treat snapshots as independent.
- `OUT_spectra.npz`: `uu`.. [height, kz >= 0, kx >= 0]. Mirror waves are added in, so the plain sum over kz and kx is the stress.
- `OUT_pairs.npz`: `R[kz, kx, i, j]` = <q_i q_j*> of one wave, not summed over mirrors: **to add up to a stress an entry counts 4 times (kx and kz both not 0) or 2 times (one of them 0)**; q = (u, v, w) one after the other, each at the heights `y` (whole gap, 0 to 2).
- `OUT_bars.npz` (`python tools/chdns_bars.py RUN OUT --t0 10 --t1 210`): 95% half-widths, same arrays and order as the spectra and pairs (`R`: real and imaginary part). **Single waves are known far less well than profiles:** at the
  strongest wave of A about 10% (spectra) to 16% (pairs). Many waves are read at once here: about one in twenty lies outside its bar by chance, so a miss at one wave says nothing.
- `python tools/chdns_reach.py A=OUT`: how far the spectra fall to the last wave, and what is left of the two-point averages at half the box ([all four runs](data/reach_t210.txt): A falls 84 times at y+ 0.8, below the plan's 100; 274 from y+ 30 up).
- `OUT_waves.npz` (`python tools/chdns_waves.py RUN OUT`): histories of a few waves at nine heights, wall frame.
- **C and D (small boxes) differ from A,** D by -17% in rms v at y+ 5 ([table](data/boxes_CD.txt)). What you change in a small box is compared with that same box.

## Calliope: switch classes of trios off
**Words for a switch-off made in D** (Alaric): "In the flow in D, weakening this exchange by .. changed .. to .. +- .. of D's own base. D's swirls differ from the larger box's by up to 17%, and its long motions are held by the box; whether the ratio is the same in a larger box isn't known." Both runs' error bars go into the ratio. Not allowed: "in wall turbulence", "near a wall", "in a channel"; a ranking of exchanges beyond D; the 17% as an error bar, or as a reason to drop or keep a result. The same experiment in C, planned before D's result is read, may stand beside it as a second flow; agreement isn't proof for a channel.

The term is u x omega, summed over trios k = p + q. Give every wave a class and every trio a weight by the classes of its three waves:
```python
k = np.sqrt(sim.k2)
cls = np.where(sim.k2 == 0, 0, np.where(k < 4, 1, np.where(k < 12, 2, 3)))     # 0 is the mean; the borders are yours
w = np.ones((4, 4, 4))
for p in set(itertools.permutations((2, 2, 2))): w[p] = 0                      # off: trios of three class-2 waves
sim.set_classes(cls, w)                                                        # set_classes() alone: exact again
```
- **Energy holds for any such weights,** trio by trio, tested to round-off: w must not depend on the order of the classes, and the program refuses it otherwise.
  Weights between 0 and 1 are fine. A one-way switch (A acts on B, B not on A) breaks energy; it needs your own term, below.
- **Class 0 is the mean flow.** Trios (0, c, c) are the mean carrying and shearing class c, and class c's stress on the mean, together: they can't be parted by weights, because parting
  them breaks energy. If you touch them, use `frame=0`, since the moving grid assumes that the mean carries everything.
- **Classes are by wave number along the wall, all heights together.** Size across the gap isn't in it.
- **Off also means: not carried.** Trios (small, small, large) hold both the straining and the plain carrying of small swirls by large ones. Switching them off removes both. That
  is the first rival explanation for whatever you see.
- Same push, so the total stress stays the exact straight line whatever is off. What moves is the split between viscous and swirl stress, and the bulk speed, which settles slowly. With `flux=`
  the bulk is held and the wall stress moves; it settles faster.
- Cost: about the number of classes times the exact term, which is some two thirds of a step.

**Your own term.** `sim.step(cfl=0.7, nonlinear=fn)` calls `fn(sim, uh, oh, H)` three times a step: `uh`, `oh` as above in the moving frame, fill `H[3, point, l, m]` with the force amplitudes and
return the largest |u|/dx + |v|/dy + |w|/dz (`sim.cross(uh, oh, H)` does both for the exact term, so call it first and change H afterwards). Gradients in H do nothing: the projection
takes the pressure out. For a force with a gradient in y write its amplitudes at the points; no derivative of H is ever needed.

## Limits
- One speed, plane channel. Boxes repeat in x and z: nothing longer than the box exists, and the small box holds about two streaks at the wall; its v and w are 14 to 17% too weak at y+ 5.
- `-march=native`: the same machine type gives the same bits, another one the same averages. Turbulence forgets its start, so runs on two machine types part after some time units.
- Results, checks and averages: [report.md](report.md).
