# Amendment to plan.md: trios read in the moving frame (Dashiell, 26 December 2026; frozen with limits by a judge, conditions carried below; no window had run)
**Why:** the trio reading of the frozen plan counts carrying by large swirls as forgetting (`correction.md`, `check_carry.py`). Sets 1 to 3 give no trio number, ever. Their single-swirl curves go to an audit of their own.
**Unchanged:** the question, the theory, the box and its stirring, the signed nudges, length and cut, f and its range, groups and draws, the words with C1 to C3, D_L and D_S, what each outcome means, what may not be claimed.

**Ruling:** `reports/turbmom_ops/judge/push_memory_measured_amendment_gate.md` (Annelise, on commit 7a27dea). B1 to B3 were to be met before the start and are, in this text. R1 to R3 come before any window is read (A6).

## A1. The new reading (`trio.py`, `run2.py`)
Particles start on a grid of N/2 points a side at the time of the nudge. They follow the flow, and each class of nudge has its own small shift dX of their paths. At a later time
flow and nudge are carried back to the starting points:

    u_L(a, t) = u(X(a,t), t),   du_L(a, t) = du(X, t) + dX . grad u(X, t),   d(dX)/dt = du_L

Both are freed of divergence, multiplied wave by wave by the same signs as in the nudge, and read with the same F_C. In the theory the answer is, as before, the sum over the class of couplings x energies x G_k G_p G_q:
u_L gives the two-time factors and du_L the answer, in the theory's own order of times (particles named at the earlier time, velocity read at the later).
A sign is no longer lost where swirls are only carried. It is lost where they are distorted, and also where a larger swirl only turns them, since components are kept in fixed axes. The theory uses the same velocity, so the comparison is fair.

## A2. What is different in the runs
- **Class S** has its small legs in 16 to 23.5, not 16 to 32: the particle grid at N = 96 holds waves below 24. The same edges in every set. So "much smaller" means a ratio of 2 to 4.7.
- **Lags** to 0.48, not 0.72, in 20 steps, all sets alike. The theory's longest trio curve (L) passes the 5% cut near lag 0.45 in set 1, so the cut stays inside.
- No single-swirl nudge. **New seeds and new spin-ups:** 41 to 44, 51 to 54, 61 to 64. No state or window of sets 1 to 3 is used.

| Set | N, viscosity | Step | Windows | Use, as set |
|---|---|---|---|---|
| 4 | 96, 0.0169 | 0.006 | 84 | 1 |
| 5 | 128, 0.0118 | 0.004 | 60 | 2 |
| 6 | 128, 0.0169 | 0.004 | 48 | 3, resolution of set 4 |

Order 4, 6, 5, for the reason in the plan. Number of windows fixed now, from a scatter trial (`trial2.log`: 6 windows from 3 seeds, averages not printed; standard error of ln length 0.038, 0.010, 0.015, 0.006 for L, M, E, S; so at 60 windows half widths of about 0.02 or less in ln length. Rough, with 3 seeds. In ln f they are larger, 1.5 to 4 times for the single curves of set 1). None is added later. Processor time 285 s a window at N = 96, 1180 s at N = 128: 10.5 hours on 4 cores without spin-up; about 16 allowed for, since four chains at once slow each other. They start with `launch2.sh` when set 2 of the plan has freed the cores.

## A3. The gate, passed or dropped before any window (`check_trio.py`, lines pushed in 74e0c17 before its first run; `check_trio.log`)
| Class | Carrying: length / theory (line: within 0.15, error at most 0.05) | Viscosity: length / theory (line: within 0.03) | Result |
|---|---|---|---|
| L (N 64) | 1.011 +- 0.008 | 1.002 +- 0.003 | pass |
| M (N 64) | 1.006 +- 0.002 | 0.999 +- 0.001 | pass |
| E (N 64) | 1.008 +- 0.002 | 1.001 +- 0.001 | pass |
| S (N 96) | 1.001 +- 0.002 | 1.000 +- 0.002 | pass |

`check_twin2.py`, in real turbulence (N 96, viscosity 0.0169, lags to 0.24, stirring off): the first-order reading against the difference of two true runs, each with its own particles. Line, written before its first run: 2%. Errors 2e-6 to 1.4e-5, all four pass (`check_twin2.log`).
**What the gate did not show (B3).** It took the large flow V out of the legs (third argument of `Trios`); production takes nothing out. The term it left out, dX . grad V, belongs to the theory's velocity and forgets at the same order.
And its carrying line is wide in f: length within 15% admits every f from about 0.4 up to no eddy forgetting at all. It excludes the old fault (length ratio 0.16 to 0.30), but not an eddy forgetting misread by a factor of 2. The words need f to 15%. R1 closes both.
A class that missed a line would have been dropped, not repaired. The gate has no self-made turbulence: V is one steady flow of one size, so it shows that carrying is out and that forgetting by viscosity is seen, not that every distortion by many sizes is read rightly.
`check_analyse2.py`: made-up windows with a known factor 0.6: **one class of four missed** (M: 0.578, 99% interval 0.555 to 0.598), so its log says FAIL and stays so.
`check_cover.py` was written to find the cause: without noise the program returns 0.6000 for all four, so it has no bias. With 8 groups, as in that test, a "95%" interval holds the truth 87 to 91% of the time; with 20 groups 93 to 94%; with 40, 92 to 96% (400 repeats each).
The interval method is the frozen one and is kept. Sets 4, 5 and 6 have 28, 20 and 16 groups. **So their "95%" is in truth 92 to 94% at best**, 16 groups not tried; neighbouring windows are also related, which widens true errors by up to 20% (judge, finding 6).
**Repair, fixed now:** `firm.py` gives the words twice, with the frozen intervals and with intervals widened by 1.35. The words are the frozen ones; a word is called *firm* only if both give it, else *won by a hair*.

## A4. What I know already, so that nobody takes it for a blind prediction
Set 1 gave the single swirls in the moving frame: answers near the theory (f 0.94, 0.95, 0.95, 0.82), two-time averages shorter (f 0.77, 0.63, 0.45, 0.28). A trio holds one answer and two averages. If memories simply multiply,
the trios are too short in every class. The judge worked this out on set 1's spectrum with the new edges and lags; the single curves behind it are not audited yet:

| | L | M | E | S |
|---|---|---|---|---|
| length / theory, theory's curves stretched | 0.83 | 0.83 | 0.81 | 0.72 |
| the same as f | 0.75 | 0.76 | 0.71 | 0.41 |
| f, from the measured curves themselves | 0.76 | 0.78 | 0.75 | 0.55 |

**So what I expect (B2):** "too short" in all four; D_L about -0.06, "alike"; **D_S about +0.3 to +0.55, "not alike", E longer.** None of this is a blind prediction.
**D_S is no evidence on size of partner.** S reads waves 16 to 23.5, E waves 5 to 12.7, and the two-time average falls with wave size alone. The D_S expected above holds no effect of partner size at all. D_S is printed with its word and never read as partner size, whatever section 5 of the plan says of a "main answer".
**The main answer is D_L alone:** same legs, same output band, ratios of 2 to 13.
Open is whether trios follow the product, and whether D_L comes out as expected.

**No outcome is added to section 6 of the plan (B1).** The one drafted here is withdrawn: by its own premise D_S can't be "alike", so it could not occur. No statement is made that memories multiply, or don't.

## A5. Programs and own work searched
`joint.py`, frozen and unchanged, makes the words from the json files of sets 4, 5 and 6 in this order; it prints them as "set 1, 2, 3". `pack.py` unchanged. `analyse2.py` takes lengths, f, cut, groups and draws from the frozen `analyse.py`.
Searched in Results, derivations, assumptions and theory book: "moving frame", "random sign", "two-time", "like-sized", "carrying", "decorrelation", "by size of partner", "Matsumoto". No earlier measurement of a trio's memory. Nearest: the theory book's open question
whether like-sized trios matter at all, and its twin box with flipped signs (`ideas/round_4/twin_box/plan.md`), which asks for the effect on the flow, not for a memory.

## A6. Before any window of sets 4 to 6 is read
- **R1.** `check_prod.py`: the carry flow with production's legs, every class; its line is in f: the value and its whole 95% interval within 0.87 to 1.15. New seeds 75 (L, M, E: N 64, 12 draws) and 76 (S: N 96, 8 draws). Not blind: the judge's own run gave f 0.99, 1.01, 1.00, 1.04. A class that misses is dropped.
- **R2.** The production checks of section 7 of the plan hold for sets 4, 5 and 6: dissipation / stirring within 10% of 1, or no word; k_max eta at least 1.4; set 6 against set 4 as set 3 against set 1. The halved step is done again for the new reading (`check_step2.py`, 4 windows, stirring off, step and path step halved): limit 1%, as in the plan. Its starting states are the end states of set 1; it prints errors only.
- **R3.** No product of single curves is printed (`analyse2.py` with `-`) until the single curves have passed their audit.
- Without set 5 there is no joint word: then only the words of one speed.
