# Plan: C-exact, the exact equations on the bench's waves (Cressida, 2026-12-26)
**Question.** Do swirls stay alive for 20 time units when the exact equations are cut to the waves and modes on which form 1c will be followed in real time? Job and words: wording C to E of [the ruling](../../judge/push_bench_real_time_gate.md).
**No production run has been started.** On this flow only short code checks ran (to t = 1 at most); they print differences, times and a hash, nothing of the flow.
**What I had seen when I wrote this.** `bench/plan.md` and the ruling, both on my reading list, say that the bench's search A1 didn't settle and that A1 and V-A1 kept energy near 3; the blackboard says A1 had negative averages. Of any real-time run (RT1 to RT5, C-dead) I have seen nothing. It also says that A2 was paused at a saved round; of A2 I know no more. The coordinator was told at once.
**Conduct** (condition 3 of `judge/push_bench_real_time_check.md` at f3a269f, whose judge holds that this reading doesn't void the control). Program, number of draws, seeds and steps are committed before the run. Until the word of C-exact is committed I open neither `run_logs/` nor `status.md` of `claude/push-bench`, nor any branch `claude/push-rt*`, fetch none of them, open no page or commit title for news, and am told nothing of RT1 to RT5. The words follow `bench/real_time.md` at 7ce8d209, read as that one file.

## 1. What runs
Units: half gap 1, friction velocity 1, driving 1, nu = 1/150 (Re_tau 150; row guard asked before and after each run, its answer kept closed). Box pi x pi/2 half gaps, waves up to (7, 7), wave (0, 0) left out, 28 fields of v-type and 30 across the wave: the bench's own space (check K1).

    swirls, each draw:   du/dt = P[ u x omega + U and U' terms + nu lap u ],   P: projection on these waves and fields; pressure drops out
    mean flow, one:      dU/dt = 1 + nu U'' - d<uv>/dy,                          <uv> averaged over the plane and all draws

- **Start:** the bench's profile 16(1 - y^8) and its strong averages R (energy 6), built by its own `start`. Draws are Gaussian with <c c^H> = R and <c c^T> = 0.
- **128 draws.** The ruling asks at least 32; 128 halve the scatter and cost 0.7 s a step on 4 cores.
- **Images (my choice, for the judge).** The stress is averaged over each draw and its images turned over in y and in z, which move exactly as the draw does (K7). So U keeps the symmetry the bench assumes, and no mean flow sideways arises. The number of independent draws stays 128.
- **Dropped in each draw:** what its swirls would do to its own plane average ("no plane-average swirl").
- Program `src/turbmom/exact_control.py`, fourth order in time, viscosity exact; runs, words and comparison `tools/exact_control_run.py`.

| Run | What | Step | Draws (seed) | Time |
|---|---|---|---|---|
| E0 | swirls acting on swirls off: a control that must not live | 0.004 | 128 (1) | minutes |
| E1 | exact | 0.004 | 128 (1) | 1 h |
| E2 | exact, half the step | 0.002 | 128 (1) | 2 h |
| E3 | exact, other draws | 0.004 | 128 (2) | 1 h |

All to t = 20, in this order, through `tools/run_resumable.sh`, state saved every 0.1 units. While a run goes on it prints the time only. States and tracks hold the mean flow: not committed, hash only.

## 2. Checks, all passed before this page was pushed ([log](../../../../validation/turbmom_exact_control_checks.log))
| # | Check | Result |
|---|---|---|
| K1, K2 | same fields and same exact linear operator as the bench | below 1e-11 |
| K3 | energy trio by trio (40 trios); mean flow to swirls, both sides | below 1e-11 |
| K4 | one draw against Bertrand's `chdns.py`, same waves and polynomials, own mean flow, to t = 0.1 | 2.5e-4 to 5e-7, falling with their step cubed |
| K5 | laminar flow stays; small swirls and decay rates against the linear operator | 3.6e-7; below 1e-11 |
| K6 | step 0.004, 0.002, 0.001 against 0.0005 at t = 0.1 | 1.2e-3, 7.5e-5, 4.4e-6 |
| K7, K8 | images; averages of the draws against R | below 1e-11; as expected scatter |
| K9 | resume bit-identical (also by killing the real tool, run T) | yes |
| K10, K11 | energy budget; the words on eleven made-up tracks | 2e-6; all right |

K4 is as fair as it can be made, with two changes: their program allows 29 fields across the wave, so both use 29; and the plane-average sideways flow, which theirs follows, is switched off there. It checks the equations and the program for one draw, not the average over draws (K3b, K7 and K8 do that).

## 3. Words, first line that fits (wording C, on the averaged energy and largest <uv>)
- **Didn't count:** any number not finite; or the energy budget missed by over 1% of the work in a unit, 2% in the first.
- **Blew up:** energy above 1e4.
- **Died:** largest <uv> below 1% of the wall stress for 5 units while the energy falls from unit to unit. The run stops there.
- **Came to rest:** bulk velocity, energy and largest <uv> each within a band of 0.5% over the last 5 units. (Hardly possible with 128 draws: scatter alone is about that or more.)
- **Lives for 20 units:** largest <uv> above 10% of the wall stress throughout the last 10, and the slopes of ln(energy) and ln(largest <uv>) over them both between -0.01 and +0.01 a unit. **Still fading / still growing:** the <uv> line met, a slope outside. If one falls and the other grows: "still fading".
- **No answer:** everything else. "Averages went negative" can't happen: averages over real draws are always possible.

**Between runs** (`COMPARE`). *Step:* E1 and E2 within 5% in energy and largest <uv> at t = 1 and 2. Later single draws part, as turbulence does, and only averages can agree: energies at every whole t within 5% or 3.5 standard errors of the difference, whichever is larger. *Draws:* E1 and E3 by the same later line at every whole t. *E0* must not be called "lives", "came to rest", "still growing" or "didn't count". A miss of any of these: C-exact **didn't count**.
**The word of C-exact** is the word E1, E2 and E3 share. If they differ: **"no single word"**, and all three are given.
A slope near the line of 0.01 can fall on either side by scatter alone. The slopes are printed with their standard error; the line isn't moved for it.

**On to t = 30** *(ruled by the coordinator on 26 December, before anybody had read a real-time run and before any run of mine; added here before the first run).* When the word of C-exact is committed, E1, E2 and E3 go on from their saved states to t = 30, **in every case**, also after "died". No new word is given; the word at t = 20 stands. Said is only:
1. whether the largest <uv> stays above 10% of the wall stress in all three from t = 10 to 30 ("yes" needs all three to end, finite and within the budget line);
2. whether the lines between the runs hold at t = 20, 21, ... 30.
Only a number that isn't finite, a missed budget line or energy above 1e4 stops a run here, and that is said. `ON-E1` to `ON-E3`, then `COMPARE30`. Tried on 8 draws: ended at t = 1, gone on to 1.5 and killed on the way, against one run straight to 1.5: bit-identical.

## 4. What each outcome allows (table E of the ruling)
| Word | May be used as |
|---|---|
| lives, came to rest | "the exact equations on the same waves keep swirls alive for 20 units, from this start, in this box" |
| still growing | the same, "still growing", with the slope |
| still fading | *C-exact has no answer*: swirls hadn't died by 20 units, with the slope; it doesn't support a "died" of form 1c |
| died | this net and box don't hold swirls from this start: form 1c's "died" says nothing about form 1c |
| no single word, no answer, blew up, didn't count | no answer, with the reason |

**Printed:** words, number of draws, budget, energy over its start, slopes. **I ask the judge to allow two more:** the standard error of energy and slope (leaving out one of 16 groups of draws at a time; the draws share a mean flow, so it misses what they do together), and the differences between runs in per cent. Never friction, bulk velocity or a profile.

**What this can't show.** Whether real channel flow lives in this box: the net is coarse and has no room for the smallest swirls. Whether swirls last for good: the slowest viscous time is about 60 units. One start only. 128 draws with a common mean flow are neither one channel nor the endless number of draws a closure stands for: an average can live while single draws die, and I wouldn't see it from these numbers.
**Prediction, now.** The swirls don't die. "Lives" and "still fading or growing" about even, because the mean flow adjusts slowly under a fixed driving. E0: "still fading" or "no answer".
**Clock.** The word about 4.5 hours after the ruling, t = 30 about 2 hours later. Nothing starts after 27 December, 03:00 UTC.
**Taken unchanged:** `v2_plane.py`, `v2_bench*.py` from `claude/push-bench` at 8eaad1a3 (net, basis, start); `chdns.py`, `_chdns.cpp` from `claude/push-truth-library` at a14b56a8 (check K4 only).
