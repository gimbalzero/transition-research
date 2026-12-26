# C-exact: do swirls live when the exact equations are cut to the bench's waves? (Cressida, 2026-12-26)
> **Judge: UPHELD WITH LIMITS** (Hildegund, `judge/push_exact_control_audit.md`, on commit 8a1d793). The corrections there are entered below word for word.
**Answer.** Yes, for 20 time units, on average over the draws. The word is **"lives for 20 units"**, the same in all three runs.
The exact equations on the same waves keep swirls alive for 20 units, on average over the draws; 128 of 128 alive; from this start, in this box, on this net,
without plane-average swirl, one mean flow for 128 draws. The control hadn't died by 20 units.
What this allows about form 1c is fixed in wording E of [the ruling](../../judge/push_bench_real_time_gate.md), and nothing is added to it here.
To t = 30, no new word: on average over the draws <uv> stayed above 10% of the wall stress to 30 units in all three runs; 128 of 128 alive in each, from this start, in this box, on this net, without plane-average swirl, one mean flow for 128 draws; the control hadn't died by 20 units. The runs still agree within the lines.

Screen-grade. [Plan, frozen with six conditions](plan.md); [comparison to 20](run_logs/COMPARE.log) and [to 30](run_logs/COMPARE30.log); [checks](../../../../validation/turbmom_exact_control_checks.log); [words tried](../../../../validation/turbmom_exact_control_words.log).

## What ran
Each draw follows the exact equations for its swirls, projected on the bench's own waves and modes (Re_tau 150, box pi x pi/2 half gaps, waves up to (7, 7), 28 and 30 fields across).
All 128 draws share one mean flow, driven by a constant force and by the stress averaged over the draws and their mirror images. They start as Gaussian draws with the bench's strong averages, energy 6. No closure for the exchange between swirls enters. Two things differ from separate channels: all draws share one mean flow, and what a draw's swirls do to its own plane average is dropped. No number was chosen to reach an outcome.

| Run | What | Word at t = 20 | Energy over its start | Slope of ln energy a unit | Slope of ln largest <uv> | Largest budget miss | Alive (largest share) |
|---|---|---|---|---|---|---|---|
| E0 | control: swirls don't act on swirls | no answer | 0.115 +- 0.006 | -0.0960 +- 0.0026 | -0.1766 | 1.0e-4 | not asked |
| E1 | exact, step 0.004 | lives for 20 units | 0.573 +- 0.010 | +0.0008 +- 0.0032 | +0.0003 | 1.3e-4 | 128 of 128 (1.3%) |
| E2 | exact, step 0.002 | lives for 20 units | 0.559 +- 0.012 | -0.0014 +- 0.0036 | -0.0023 | 3.7e-6 | 128 of 128 (1.3%) |
| E3 | exact, other draws | lives for 20 units | 0.559 +- 0.013 | -0.0003 +- 0.0024 | +0.0003 | 1.3e-4 | 128 of 128 (1.5%) |

Energy had fallen to 0.56 to 0.57 of its start by t = 20; as the slopes are about zero from t = 10 on, nearly all of this came before.

- **Half the step (E1, E2; the same draws, so a step test and not a second sample):** no difference in energy to 0.1% at t = 1, 0.2% at t = 2 (line 5%); later never above 3.4% in energy (lines 9 to 13%) and 4.8% in the largest <uv>.
- **Other draws (E1, E3):** never above 3.6% in energy, 2.4% in the largest <uv>.
- **Control:** E0 ends below half of the lowest of the others, as condition 3 asks. It hadn't died, so it doesn't show that swirls must die without acting on each other.
- The nearest line of 0.01 is 2.9, 2.4 and 4.0 standard errors away in E1, E2 and E3; E2 with two standard errors allows a fall of about 0.9% a unit. The slope of ln(largest <uv>) has no standard error. The errors miss what the draws do together; the differences between runs give no sign that they are too small.

## On to t = 30 (no new word; the word at 20 stands)
1. Largest <uv> above 10% of the wall stress from t = 10 to 30: **yes**, in all three.
2. Lines between the runs hold at t = 20, 21, ... 30: **yes**. Energy differs by at most 2.7% (lines 7 to 13%), the largest <uv> by at most 4.1%.

All three ended at t = 30, finite and within the budget line, with 128 of 128 draws alive (largest share 1.4 to 1.6%). 
All of condition 5 is met. C-exact therefore doesn't stand in the way of reading a 'died' of form 1c between 20 and 30 units; the conditions in `push_bench_real_time_extension.md` and `push_bench_real_time_window.md` must be met as well.
"Lives for 30 units" may not be said. No slope was printed past 20, and E0 wasn't continued.

## What it doesn't show
- That the state is steady, or lasts for good: the slowest viscous time is about 60 units.
- That real channel flow lives in this box: the net is coarse and has no room for the smallest swirls.
- That single channels don't die: the draws share a mean flow, and what each would do with its own wasn't tested.
- Anything from another start, box, net or Reynolds number: only one of each was tried.
- That form 1c is right or wrong. This is a control; what it allows about form 1c is in the ruling's wording E.

## What I had seen, and choices I made
- Before the plan I had read, in files on my reading list, that the bench's search A1 didn't settle, that A1 and V-A1 kept energy near 3, that A1 had negative averages, and that A2 was paused. I saw nothing of any real-time run (RT1 to RT5) before the word was committed. My prediction ("the swirls don't die; lives, or still fading or growing, about even") was therefore not blind.
- My choices, all in the frozen plan: 128 draws rather than the 32 asked for; the average taken over mirror images too; the lines between the runs, which the judge capped at 25%.
- Friction, bulk velocity and profile were neither printed nor looked at. End states and full tracks hold them and aren't committed.
- Added after the audit: [reduced tracks](tracks/), one row a step (time, energy, largest <uv>, alive draws; the energy's standard error at whole t), and [the words from them](../../../../validation/turbmom_exact_control_recompute.log) in under a second, as committed. The largest <uv> is given over one number that isn't stated, the same for all runs, with a flag for its side of the 1% and 10% lines, and from t = 0.5 on. In wall units it would put a lower bound on the bulk velocity through the mean balance of forces. Not in the files, so taken from the logs: finite, budget, row guard, the slopes' standard errors, the largest draw's share, whether the bulk velocity came to rest.
- E1's and E2's words were held back from the branch and from the coordinator until all three runs had ended.

## What went wrong on the way
- The check against Bertrand's independent program (K4) missed at first. Theirs follows a plane-average sideways flow for a single draw, which this job leaves out; and my start for that check was badly projected. With both put right, the difference falls with the step cubed to below 1e-6.
- The energy-budget check missed its line at step 0.004 on the small test net; it falls about 30 times per halving, and the check now uses 0.001. In the production runs the miss is 1.3e-4 of the work against a line of 1e-2.

- Found after the audit, by CI: the basis and the draws depend on the class of processor, because eigenvectors come out turned differently. The same seed gives another, equally good sample there, so repeating E1 on another machine tests it like E3, not number for number; and a saved state may only be continued on the class that wrote it. All seven runs were made in one container, and energy and <uv> go on without a jump at t = 20. Check K8 printed a sampling error that differs for this reason (1.2 to 3.0%, line 10%); it now prints only whether the line is met.

## What wasn't checked
- No second program ran the whole job: K4 covers one draw to t = 0.1, not the average over draws or the long run.
- No finer net, larger box or other start. The judge didn't rerun a production run.
- The code checks and the made-up words were rerun after the last run, with logs identical to the committed ones.
