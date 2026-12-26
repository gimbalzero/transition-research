# Does a swirl's forgetting depend on its direction, and do the equations say how? (Isaura's team, 2026-12-26)

**Answer in five lines**
1. **Open.** Nothing found here decides between the four versions at the ages and sizes that carry most of the exchange, and nothing shows that pair averages can't decide it in turbulence. No version was chosen.
2. **The very start is decided.** For one swirl's response along fluid paths the first loss is exact and comes from pair averages, with one factor for round and lopsided parts. Form 1c starts exactly so. A memory held round misses the whole lopsided term there.
3. **After the start, pairs aren't enough if the law of the stirring is free.** Two made-up smooth flows with the same pairs and the same round memory answer lopsidedness differently. The first extra average is a lopsided one of *three* swirls.
4. **A fault of form 1c, found on the way:** add swirls suddenly and its old trios lose faster at once. Exact motion doesn't do that. In a steady state it doesn't show.
5. **What stops the question:** no step leads from one swirl's response to the trio average at the ages that matter.

**Label:** `JUDGED`, sound with limits ([ruling](../../judge/lopsided_memory_derivation.md), Radegund). The ruling's wordings bind; where [claims.md](claims.md) differs, the ruling counts. All numbers are screen-grade. No main flow throughout.

## What was done
| Step | Who | Page |
|---|---|---|
| Archive; prior art | Nikodem; Walburga | [archive](archive.md); [prior art](prior_art.md) |
| Lines before the card, and for the card | Evangeline | [marks](marks.md), [marks_card](marks_card.md) |
| One card, one reply | Tiberius | [card](tiberius/card.md), [reply](tiberius/reply.md) |
| Test, and one second test | Emerentia | [first](emerentia/report.md), [second](emerentia/report_2.md) |
| Ruling | Radegund | [report](../../judge/lopsided_memory_derivation.md) |

## What holds
"This memory" is the average response of one swirl to a small kick, followed along fluid paths, wave labelled at birth.

    (2)  G = P_k (1 - nu k² tau + nu² k⁴ tau²/2) - (tau²/2) C_k[R] + O(tau³),    C_k[R] = 2 sum_p (k.R_p.k) (P_k p)(P_k p)^T / |k+p|²

- **The start.** Through second order in age, this memory is exactly (2), in any single flow field, with viscosity and any force the kick doesn't change. It is a limit at age zero.
- **The versions, in that limit only.** 1c (no cap, no main flow) meets (2), because it shares the pair loss equally between two swirls. Held misses the whole lopsided term. The version with half the factor in the lopsided term and the full factor in the round one misses half of it.
  A rate that follows a wave's own energy isn't defined for a response along paths. This isn't said of Kaneda's theory.
- **Its shape.** The answer is a tensor with two shapes, PSP and (n.S.n)P, not one number per direction. In (2), extra energy in a direction mainly makes the two motions across k fade unequally there.
- **Pairs don't fix the rest, if the law of the stirring is free.** Same: R at all waves, all two-time pairs of velocity and force, at fixed places and along fluid paths, and the round memory. The example is two sets of frozen plane waves, one with uneven directions, one with uneven amplitudes.
  Relative difference of the time-summed answers: 0.25, 0.39, 0.52 and 0.27, 0.40, 0.53 for the two shapes, at round memory 0.6, 0.45, 0.3. That is for one chosen setting (a² = 6, nu = 0.1, stirred wave 1, kicked wave 2); smaller in weaker flow and for smaller swirls.
  The flows are laminar, unstable at these strengths and very lopsided one by one; there is no exchange, and the stirring isn't Gaussian. At strengths where they are stable the differences are 0.003 to 0.017: not zero, but tiny.
- **Three swirls first.** At age³ the lopsided average of three swirls enters, and neither the exchange nor given pairs (two-time pairs at fixed places) fix that part. In two examples it changes the answer by 0.02 to 0.12 with the free part weighted as strongly as the rest; no bound is known. At age⁴ come averages of four, and of two swirls with the force.
- **A sudden addition.** Add to any homogeneous flow, at one moment, a weak homogeneous random field with zero mean, independent of the flow and its force. At first order in the added pair average and in age, only the Gaussian source changes. So the rate at which old trios change can't jump.
- **1c breaks that.** Raise a round steady state without viscosity by the same small factor at every size: its trios start to grow at half the exact rate. For other round additions the error differs, and trios can shrink at once where the exact rate is zero.
  The cause is choice 7 (the present pair average stands for the stirrers' whole past), not how strongly the fading answers lopsidedness. By paper the cap is idle at that moment.
- **Gaussian stirring.** With zero mean, pair averages given at all time differences, independence of the flow, and one steady state per stirring, those averages fix everything in principle. This says nothing about any written-out pair equation.

## What failed
- **"Pair averages can't fix it" as an answer to the brief** (the card's outcome 2). Its first cases mixed flows of different strength; with Gaussian stirring no such cases can exist.
- **"The missing average is the four-swirl average."** Three swirls come before.
- **"The exact start rules out nothing that matters."** It rests on an age window. With 1c's own curve, the ages where (2) is good to 25% carry 1 to 15% of the memory's part of the exchange. That is still too little to call a version ruled out.
- **"Half the exact rate after any round addition"** was my wording for the judge and was wrong: it needs the same factor at every size.

## What may not be said
- That the brief's outcome 2 or 3 was reached, or that any version is ruled out for the exchange.
- That pair equations fail, or work, for turbulence.
- That 1c is right because its start is right, or that the sudden-addition fault explains any known miss of 1c.
- That the differences of a quarter to a half are typical, or that the free three-swirl part is small.
- That any of this is new in print. Short-age series and the mixing argument are published.

## What the coordinator may want to use
- *Any closure with a memory along paths:* two paper checks, minutes each. Does it start as (2), with one factor for round and lopsided? Does the loss of old trios jump after a sudden addition?
- *Form 1c in flows that change quickly:* choice 7 is now a known fault there. How large it is in a run wasn't computed. A repair would be a new form.
- *Words:* write the law of the stirring beside every "same pair averages".

## Assumed, declared, not checked
- The added lines for the card were written after its numbers had been read, and replaced one earlier line openly. The setting a² = 6 was chosen by an author who knew the line of 0.25; it is met by 0.003 at the first reading and missed at a² = 4. So "passes 0.25" isn't a finding; "not zero" is.
- The author's programs weren't rerun by the judge, who used their own. The programs lie as `.txt`, so `verify_logs.py` doesn't cover them.
- Not checked: the sizes in the three-swirl examples and the 1 to 15% by a second program; 1c's jump for lopsided additions; Kaneda's papers beyond what the prior-art page lists as read.
- Mark 2.2 wasn't run: its condition, a version chosen on paper, wasn't met.
- **Slips.** The librarian's searches weren't fenced well and printed lines of 1-D benchmark pages, one with row pass counts; nothing was passed on. Our names were searched in this branch only.
- Papers to register are listed at the end of [prior_art.md](prior_art.md); I didn't edit `papers.md`.

## If somebody goes on
Not a proposal, only the places where it stopped: (1) from one swirl's response to the trio average at first order in lopsidedness; (2) whether the lopsided three-swirl part follows from pairs when the stirring is Gaussian and the flow turbulent; (3) an exact box run that kicks swirls by direction, which would need its own judged plan.
