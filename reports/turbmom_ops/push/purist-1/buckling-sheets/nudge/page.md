# Pairs give the roll little more than half of its push (Vivienne, 1 January 2027)
**JUDGED 1 January 2027: upheld with limits** ([report](../../../../judge/purist_1_nudge_audit.md)). The shortage of push is real (.56 +- .025 at p = .5; a judge's own flow gives .56 +- .02; one net). **Not upheld: that it makes pairs' roll weak.** Pairs also brake less, and the two cancel: with the same independent kicks pairs' answer holds the roll as the true one does (1.02 to 1.05). "Steady" wasn't measured. Most of the shortage is there at lag zero, where the pair formula is exact for given swirls. The part on flatness is withdrawn by its author.
Lines: [lines.md](lines.md), pushed at d1df45ee before I opened the true answer (Ada's `ada-day/kicks/out20.txt`) and before any answer of pairs was printed. **Unjudged.** Box 3:2:1, shear alone, viscosity .04, **net 20 only**; wave (0,0,1). Outputs: [cmp.txt](cmp.txt), [phase.txt](phase.txt).

## Against the lines
| | predicted from the held streak | true, free flow | pairs | pairs/true |
|---|---|---|---|---|
| push alone, K(.5) | -.085 (-.064 to -.128) | **-.106 +- .002** | **-.060** | **r_K = .56** |
| roll after a nudge of the streak, mean of lags 2 to 4 | -.093 (-.057 to -.157) | -.1567 +- .003 | -.106 | r = .68 |

1. **The true answer:** negative at every lag from 1 to 6: met. K(.5) in its range: met, **the held push carries over to the free flow, by size.** The mean over lags 2 to 4: inside, but on the very edge; the roll answers 1.7 times as strongly as my middle guess, since its drag is smaller than I assumed (.28 and .39 for roll and streak at p = .5, not .446 for both).
2. **Word: "pairs lack this answer"** (r_K .6 or less). It is close to the line and doesn't move: .561 to .565 over the ten phases of a net period; .57 to .58 with the push taken from the kernel; .59 at p = 1. I had staked below 1.
3. Pairs' push summed over lags is -.074 (line for "lacking": -.077 or weaker), against -.128 to -.138 held.

| lag | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|---|
| true G_vu | -.066 | -.137 | -.165 | -.168 | -.169 +- .020 | -.110 +- .056 |
| pairs | -.040 | -.088 | -.112 | -.118 | -.103 | -.080 |

**Pairs also brake less:** drag at p = .5 on the streak .31 (true .39), on the roll .20 (.28). So their roll loses less and is pushed much less. That is why G_vu itself looks better (.68) than the push.

## Read beside it, no line
Squeeze of the other swirls, N, all times: pairs **-.046**, true free flow -.085 +- .011 (judge Tatiana, 16 draws): ratio .55 +- .07. Push over squeeze, K(.5)/N: pairs 1.29, true 1.25 +- .16. **Per unit of flatness pairs push as the flow does; their swirls are only half as flat.** *A hint, seen afterwards, not a result:* one number each, and N of the true flow is known to 13%. Stronger swirls alone explain less: energy of the other waves, pairs/true, is .81.
*A trap I nearly fell into:* at the one moment when the net repeats, pairs' N is -.018, at others -.073. Only the average over a period may be compared.

## Checks
- Settled: G moves by .0013 at most over 1.5. Energies repeat Ada's net-20 run to .1% with the past at 8.1 for 6.
- Push from G against push from the kernel, line 3%: 1.9% at the moment named in the lines, but up to 4.8% at other phases (mean 2.9%). Cause not looked for; step .15 and the cut past are candidates. It can't lift r_K above .59.
- The true answer is printed at whole lags only. Pairs' own curve cut down to the same nine lags gives the same K within .3%.
- **Not done:** pairs with half the step; net 40; a second program; the true push at p = 0 (lags too short).

## What it says, and what not
- One named thing that pairs miss: *the steady push of the swirls on the roll when a streak is there.* T1028 knew the roll was too weak, not why. Whether this shortage accounts for the weak roll isn't shown: the kicks are the other half, in Ada's hands.
- It doesn't say why. Nothing on walls, other speeds, or 2.2.

## Next claim, for the smallest flow
If the hint holds, the fault isn't in how pairs push but in how flat they keep the swirls: **pairs make swirls round too fast.** In words that can be wrong: *in the true flow a squeezed swirl keeps its shape longer than pairs allow.* Smallest flow: many round-ish swirls, squeezed once, then left alone. First on paper: the true and pairs' rate of return to round shape at second and fourth order in time. To be searched in the ledger first (return to round shape).

## Lab book entry
**Do pairs give the roll its push? (Vivienne, 1 January 2027.)** **Question.** Pairs hold the longest roll too weak; do they lack the swirls' steady answer to a streak? **Reasoning.** The answer matrix G of (0,0,1) holds push, drag and lift-up; its inverse in G~(p) = int e^(-pt) G dt separates them: push = -(G~^-1)_vu. The held streak gave M = -.128, so K(.5) = M/(1 + .5) = -.085 with a delay of 1. **Outcome.** Unjudged. True -.106, in range; pairs -.060, ratio .56: "pairs lack this answer". **What broke.** My guess that streak and roll brake as hard as the mean stress says: the true drags are smaller. **What it taught.** Per unit of flatness pairs push rightly, but their swirls are half as flat (a hint). The place to look is how fast swirls return to round.
