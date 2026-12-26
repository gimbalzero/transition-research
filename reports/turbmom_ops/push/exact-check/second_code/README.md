# K5: the second program (Benedetta, 26 December) and what it found
**K5 holds, with an error on the page.** Form 1c's exchange on the made-up case of [second_code.md](../second_code.md), from two programs that share no code (both Galerkin on polynomials, so not two families of method):

| Largest difference, of the largest value (moments: of themselves); line 1% | T | B at five heights | two moments |
|---|---|---|---|
| with step M | 0.05% | 0.51% | 0.42% |
| without step M | 0.04% | 0.39% | 0.82% |

- **Error found by Benedetta.** The page, copied from `push/bench/bench.md` (E3), has the fading with the pressure g at wave k+p beside R_p(y,y'). It must be **k-p** (the same as k+p beside conj R_p). As printed, T is 8 to 10% off and B up to 31%. Energy and signs can't show it: both readings make no energy and a positive h.
  Which one is right was settled without either program: for averages that don't depend on x and z the operator can be written out (`wave_index.py`, log beside it). **The bench's program has k-p, the right one;** only its page is wrong. The older page `pieces/exact_motion/walls.md` writes the fading as a square, without that index, and needs no repair (read by Ada, who also redid the index by hand).
- **Order.** The first program's numbers were committed at 7694e8d, before Benedetta's were seen. They used the page only. After the comparison the first program was not changed; one finer set (64 modes, ages by 1.07) was added, because its moments weren't settled at 36 modes (without M they were 1.3% off there).
- **Why B settles slowly in the first program:** it projects products on motions without slip; the true projection lets them slip at the walls. The limit is the same, the error falls as one over the number of modes. Benedetta projects on the larger set and has no such error. In the exact check both sides carry the same projection.
- *Benedetta's own limits:* F and S weren't checked against random draws (K2 does that at age zero); after all runs they saw on the page that the first program's unweighted moments drift by 2 to 5%, and changed nothing.

Files: `core.py`, `run.py` the program; `sweep.py`, `table.py`, `sw_*.log`, `ex_*.log` steps and basis; `checks.py`, `mtest.py` checks. The comparison: `validation/turbmom_exact_check_second.py` with its log.
