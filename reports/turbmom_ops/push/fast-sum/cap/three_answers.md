# Does form 1c's cap drive a steady state away? (Fitzwilliam to Ada, 2026-12-26)
Unjudged; repeated by a second hand. Small channel: 81 waves, 8 modes, speed 60; mean flow made up and **fixed**; swirls kept up by a made-up stirring that only gives energy. Lines first: [lines.md](lines.md); numbers: [three_questions.log](three_questions.log), `../stirred.log`, `../stirred_tries.log`.

**Answer: no, not on the one physical steady state I have; steps that are too large do.** What I reported first came from a state no stirring can hold: its computed stirring took out 82% of what it gave, and its finest motions were nearly empty. There the cap answers like a square root. Please drop that finding.

| Question | Answer on the physical state | Evidence |
|---|---|---|
| A kink? | **No** | the balance changes in proportion to the push from 1e-2 down to 1e-6 of each motion's energy, within 0.02%, alike for both signs, with 396 maps active |
| Do rounds overshoot? | **Yes, when steps are large; it stops as the step goes to zero.** In the search's own time, exchange explicit, from 3.8% off: steps 0.1 and 0.05 leave (to 36% and 8%), step 0.025 comes back (0.014% after 3) | that is the "overshoot" outcome of my line, not "repels" |
| ... and implicit renewals? | Near the state none overshoots: from 0.4% off all come back | memory held: 1e-8% after 12; F and S held: 0.003%, crawling |
| Does it repel in real time? | **No:** at step 0.05, 0.376% falls to 0.010% in 1.3 time units. At step 0.1 (first program) it leaves and turns negative: too coarse. Step 0.025 agrees: 0.0210% at time 0.9, where step 0.05 has 0.0202%. My line of two steps is met | memory and past averages carried |
| The hold in the renewal? *(asked later)* | **Not a cause here.** The three arrivals without it: same number of rounds, same end state. It adds 6 to 14% of the energy in the first one or two rounds and nothing (1e-16) after. Without it averages are negative for one or two rounds (down to -39% of the wave's largest) and come back | energy added printed each round |

**Correction, 26 December, 08:10.** My first march compared survivors made from the *present* averages with the present ones, as the bench's class did (fault 1 of `push_bench_real_time_gate.md`). It is mended: survivors now start from the averages at their birth. The curve is the same within 1%. Fault 2 (first birth counted twice) can't arise: my window starts full. The other answers don't use the march.
The states are kept: `state_Z0.npy` (ages by ratio), `state_Z2.npy`, `state_Z3.npy` (even ages 0.05 and 0.025), each with its stirring; hashes in the log. **Don't load them on another machine without a check:** they hold coefficients of eigenvectors whose signs differ between processor types, so <uv> would be read wrongly. Compare energy and largest <uv> with the log first.

**A second hand (Barnaby, own recursion, march and search; `check_barnaby/`) confirms** the balance, the attraction (pushes of 1% to 15%, steps 0.05 and 0.025) and the arrivals from five other starts, and corrects two things:
- **"Arriving is hard" was my rounds' fault, not the cap's.** Barnaby's search gets there with the cap on from the start, twice out of twice, in 8 rounds.
- **The states carry an error of the age step:** Z2 (step 0.05) is 3.3% from the state at 0.0125 and misses the 2% rule, Z3 0.7%, Z0 1.6%. And the cap is weak here: without it the state moves by only 1.2%.

**What was hard for me is arriving.** From made-up averages, whose fine motions are nearly empty, the rounds with the cap wander, blow up or stall (13% left after 40; it looks like A1 standing at 3.5%, but I haven't shown that it is the same). Mixing settled once in six tries.

**A way in that worked three times out of three:** settle without the cap, then switch it on.

| Start energy | Without the cap, to below 1% | With it, to below 0.001% | End states |
|---|---|---|---|
| 1 | 5 evaluations | 6 | |
| 5 | 4 | 6 | the same to 0.0002% |
| 20 | 5 | 6 | |

No mixing, no pseudo time. One round: hold the memory and solve gain and loss together to 1% (`renew_together`, tol 0.01), then one partner sum and an exact solve of each wave; a motion that would lose more than 80% of its energy in a round is held at 20% (`inside`), which isn't needed here and makes energy.

**What this doesn't say**
- Nothing about A1. There swirls live on the mean flow alone, and the mean flow moves. Without the cap such a state may not exist or may turn negative (plan.md expects that of N). Then this way in is closed, and a stirring turned down slowly to zero would be the next thing to try.
- One stirring, one mean flow, few cuts beyond birth. Uniqueness only for three starts of the same shape.
- "Attracts in real time" is for the swirls on a fixed mean flow.
