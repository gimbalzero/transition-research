JUDGE REPORT  mode=DERIVATION  item=neighbouring bursts (statements 1 to 13)  commit=ce1d2b9e  (Hyacinth, 2026-12-26)

VERDICT: **UNSOUND as a set of wordings.** Statements 5, 7, 8 and 13 are each false in part inside the conditions they state. In all four a condition is missing; the mechanism behind them stands. 2, 3, 4 and 10 stand; 1, 6, 9, 11 and 12 stand with limits.

Checks: my own `check_a.py` to `check_d.py` with logs, all in /tmp/claude-0/s/148847363155/scratchpad/hyacinth/. Six committed programs were re-run from copies (`rerun/`): reply_checks, repair_try, checks, ex2_accounts, ex3_form1, ex5_streaks. All six logs match, run times apart. No flow solved.
Marks: [decides], [limits], [minor].

## The common conditions (C)
- [limits] **Which average?** C says û is zero "on time average". In one column with bricks the time mean isn't even: my run gives U' from 0 to 5 around a mean of 1. The authors' brick value 1.5 "in even mean shear" is therefore an average over columns with shifted bricks. Statements 3 to 6 hold with either average, if û, U, t and the sums all use the same one. C must say which.
- [minor] C needs bursts that are instantaneous: no push, viscosity or second burst acts during one. "ΔV = Φ'" implies it. Statement 8 is about duration and so stands outside C.
- [minor] All sums are long-time limits. A finite time leaves the change of ½∫û² over.

## 1. Reload: SOUND WITH LIMITS
Rederived by parts: ∫Φ'' = 0, ∫yΦ'' = -∫Φ' = 0, ∫y²Φ'' = 2∫Φ, with the end steps counted.
- [limits] "Widens" needs ∫Φ > 0, which C doesn't state. Levelling a patch where V falls with height gives ∫Φ < 0 (my example: -82.5), and the second moment shrinks.
- [minor] "No shear is made" is about the net amount. Locally Φ'' has both signs. "Spread" is a second moment, not a width, unless the patch's total shear is positive.

## 2. Shear account: SOUND
It is the derivative of G + nu U'' + t' = 0. Integrated back, it gives momentum with G unknown. So it holds less and adds nothing.

## 3. Energy, before and after: SOUND
Rederived. One burst changes ½∫û² by -∫û'Φ + ½∫Φ'². Between bursts û_t = nu û'' - t', and the t' part averages to zero. No sign of Φ, no levelling rule and no limit on overlap is needed.
Checked on 3000 random cycles between walls with push, viscosity and shares from 0.05 to 1.95: largest relative miss 4e-6, with every time integral exact.

## 4. Work bound: SOUND
Let P be the work of the mean flow and A² = ∫Φ'². Then ∫V'Φ = A²/a. With 3 this gives (2-a)/(2a) ΣA² <= P. Also P = -Σ∫(U - mean)Φ' <= ΣAB. Together P <= 2a/(2-a) ΣB².
- **Any mean profile: yes**, also with U' of either sign, with walls, push and viscosity. U must be the average of this same column, not a profile given from outside.
- **One common share isn't needed.** The same two lines with weights give P <= Σ [2a_j/(2-a_j)] B_j². The largest ratio I found with mixed shares was 1.0000. A single bound 2a/(2-a) ΣB² then needs a = the largest share.
- **a <= 1 isn't needed**; 0 < a < 2 is enough.
- The bound is reached: bricks laid a whole row at a time with equal waits give 2.000 against their own time mean.
- [limits] It needs levelling by one share across the whole patch. A burst that empties the patch unevenly isn't covered.
- [limits] Read backwards, 4 is a *lower* limit: ΣB² >= (2-a)/(2a) P. At given U and stress, bursts can't be arbitrarily few or small. This bears on 9 and 11.

## 5. Strangers: UNSOUND as worded
- [decides] **First sentence.** Independence of earlier bursts isn't enough; the rate and the mix of places and sizes must also be **constant in time**. Two counterexamples inside the stated conditions:
  - *Clocked:* places are drawn at random and times are Poisson, but only row A is used in odd half-periods and only row B in even ones. Work/(aΣB²) is 0.922 and 0.395 (4 and 20 bursts per half) instead of 1. With a constant mix it is 0.996 and 1.000.
  - *Bricks on a fixed timetable:* nothing is random, so each burst is independent of all earlier ones. They give 1.5, or 2.0 against their own time mean. So the new wording doesn't keep bricks out. "(Poisson in time)" stands in part 1 of the reply and not in the statement.
  With a constant Poisson rate and a fixed mix the sentence is right: a burst then samples the time average. The share must not depend on the past either.
- **Second sentence.** Right as a comparison with the *number* aΣB²: it is statement 4 divided by a.
- [limits] It isn't always a comparison with a population that exists. The same bursts under the same U(y) carry a different stress when arranged differently, and momentum with a constant push must allow both. In even shear on a ring it does; for a general U(y) that isn't shown.
- [limits] "The same bursts" must mean the same places, sizes, number and share. It says nothing about what neighbours do to the rate.

## 6. Even shear: SOUND WITH LIMITS
Follows from 4 with B² = U'²l³/12 and U'∫Φ = a U' S l³/12.
- [limits] It is true only for S = 12∫yV dy/l³, the shear weighted with a parabola across the patch. The statement says "the shear found" without a definition. For bricks the shear at the patch middle is 10 U' on my grid and unbounded in the continuum.
- [minor] With mixed shares the weight is a l³ and a in the bound is the largest. No single burst is bounded.

## 7. Accounts of V don't choose: UNSOUND as worded, the claim behind it stands
- [decides] **"For every smooth U with U' > 0 and stress t >= 0" is too much, twice.** U and t aren't free of each other: momentum gives t' = -G - nu U'', so most pairs meet no account at all. And between walls at rest U' > 0 everywhere is impossible, so under C the sentence covers no channel. What is needed: t obeys momentum with U, t U' >= 0, and t/U' stays finite where U' = 0.
- **With those conditions it holds, also in a channel.** Made-up symmetric channel, walls at rest, viscosity, two profiles: counts >= 0 give the asked stress to rounding *at finite sizes*. For one profile, 0.72 bursts per unit time of mean size 0.64 do it, and so do 166 of mean size 0.10. A run of the first returned U to 1e-3 (two seeds). So both rate and size stay open.
- "Exactly in the limit of small bursts": right for n l³/12 = t/(aU'), which misses by terms of order l² at finite size. The limit isn't needed for openness in the cases tried.
- [limits] "Every law that reaches a steady state obeys them" is true, but by construction: the column's momentum and energy are followed, not tested. It must not be read as evidence for any law. The accounts do exclude laws that never settle.
- [limits] **Not everything is open.** With U, t and size given, the rate of strangers is fixed. In even shear, levelled populations of any arrangement have Σ n l³/12 >= (2-a)/(2a) t/U'. "Neither how often nor how high" is right for each alone, not for their combination.

## 8. Duration: UNSOUND as worded (first limit), second limit SOUND WITH LIMITS
Rederived: |uv| <= swirl energy E, so ∫Φ dy <= ∫E dt; and E(t) <= e0 + the energy taken *up to t*.
- [decides] **First limit: W must be the largest amount taken at any moment during the burst.** W as the net take of the finished burst is not enough. A burst that turns the patch over fully (a = 2) has net W = 0 but passes through the full take. With e0 = 0.01 of the full take it lasts 5.97, while the formula demands at least 200 (a = 1.9: 4.43 against 9.50). This uses the stress limit and energy only; I don't claim a flow does it. For levelling whose share grows from 0 to a <= 1, net and largest W agree and the limit holds.
- **Second limit:** right with the net W, since dG/dt <= Sm (e0 + G) at every instant. The lower end 0 isn't needed; |V'| <= Sm is enough.
- [limits] It is empty just where neighbours matter: a patch reloaded by steps has no finite Sm. The first limit doesn't have this fault.
- **"Confined" must mean:** all energy of the swirls that carry this Φ comes from e0 and from -uv V' on this patch. None comes in by pressure, by carrying, from other swirls, from a streak or from shear outside. Energy may leak out, since a loss only lengthens the burst. e0, W and Φ are taken per area of the patch itself, not of the whole plane. W is the shear's work on the swirl during the burst, reloading in that time included.
- [limits] e0 is free, so neither limit gives a number.

## 9. No slow limit: SOUND WITH LIMITS
The step is right and is judged claim C1 again: what holds for all solutions holds for the laminar one, where rate and stress are zero.
- [limits] It is nearly empty: "a premise that laminar flow meets can't exclude laminar flow". It doesn't say that no limit exists for bursting flow, or that such a limit is out of reach.
- [limits] **"At given shear" misleads.** Given the mean *profile* U(y), exact identities do give the stress: t'' = -nu U''' with t = 0 at both walls fixes it, and it is zero only for the laminar profile. Statement 4 then gives a positive lower limit on ΣB² for levelled bursts. The last clause saves 9 only if it means "where laminar flow has these same given data". Safe data are the push, or the wall speeds, and not U(y).

## 10. Short-time sign: SOUND
Exact series from the linear equations, averaged over directions: <v²>/<v0²> = 1 - 4x²/35 and <w²>/<w0²> = 1 + 8x²/35. The spectrum's shape doesn't matter. It is a statement for x << 1, about linear motion only, and "round" means isotropic. That streaks feed rolls doesn't follow from it alone.

## 11. Answer to the question: SOUND WITH LIMITS
- First sentence: follows from 2, 3 and 7, for columns that trade no momentum sideways. That condition is missing from the answer.
- [limits] "The **balance** leaves open": the author replaced this word by "the accounts of V", rightly. It must not come back.
- [limits] "They need a law for what one burst leaves behind" says more than was shown. Shown: some further law for the next burst is needed. That it must be about what one burst leaves behind is form 1's choice.
- [limits] "The count matches" rests on one made-up system. It had 0 free directions of 567 and of 381, *given* the seed law, the ripening tilt q, whole wiping, chance arrivals, a viscous cut and the stress. A matching count isn't existence: with two further seed laws no solution was found, and seven of nine repair runs found none. "One size range and one clock" doesn't tell a reader this.
- [limits] It says less than supported on one point. What stays open isn't "a number", as the question asks, but whole functions of height and size. In even shear their combination n l³ is tied to t/U' within the factor 2/(2-a).
- **Is the question answered?** For the accounts of the column: yes, "no". For "can it close by itself" in a fluid: no, and the last clause says so. Points 3 to 6 of the question (rolls, log law, rotation, why bursting lasts) aren't answered here, and the answer doesn't say so.

## 12. Breeding with made-up laws: SOUND WITH LIMITS
Supported. The log shows three seed laws, two starts each, U' equal to 4e-12 or better. On two further height grids of mine yU' is again uneven in all three: largest over smallest between heights 0.1 and 0.5 is 6.0, 28 and 6.6 (60 heights) and 3.5, 5.5 and 4.8 (100 heights).
- [limits] The three are those that converged. Five seed laws were tried, and two gave no solution. The statement must say so.
- [limits] "Without a length of their own" holds for the formula, not quite for the program. It rescales each parent's seeds so that all of them land on allowed patches, so seeds that would fall below the cut or beyond a wall are moved inside.
- [limits] The values of yU' aren't converged (2.6, 5.1 and 5.9 at height 0.1 on 60, 80 and 100 heights). Only "not even" may be used. The range is about 18 in size, with no stretch far from both the cut and the wall. So this is no evidence against a log law on a long range, and it doesn't carry over to other wiping rules.
- [minor] "Steady" means a root of the steady equations. Coming back after a push wasn't followed in time.

## 13. Wiping: first sentence SOUND, second UNSOUND as worded
- First: rate/(A S) = ∫(l + l')dl'/l'², which grows as l/cut. Right, at fixed A.
- [decides] **Second: "only if" holds just for n = A S/l² down to the smallest size.** The sentence speaks of any steady breeding law. Counterexample: a ladder of sizes l <= 1 in one even shear, a seed law that depends on the size ratio only (4 seeds, larger by e^0.7 on average, spread 0.5), whole wiping at any touch. At l = 0.8 the wiping rate is 0.73, 0.91, 0.995, 1.034 for cuts 1e-2 to 1e-5. The steps shrink as 1/ln²(cut), as expected here, towards a finite limit. Counts fall steeply at small sizes, so the smallest size *is* forgotten with harm = 1. Below 1e-5 my solver fails, as it does for 2 seeds. With seeds larger by e^0.3 or less the rate does grow as l/cut. So the seed law decides, not the harm alone.
- [limits] Even for that n the condition is necessary, not sufficient: harm times places = r/ln(1/r) falls faster than r, yet the integral still runs away. Necessity also needs a harm that rises steadily with r.

## Wording
**MAY be claimed**
- "Levelling moves shear to the ends of the patch without changing its sum or centre; a neighbour that overlaps an end finds it there, without viscosity."
- "For columns that trade no momentum sideways, with bursts that level a share a of what they find, the mean flow's work is at most 2a/(2-a) ΣB², for any mean profile. Bursts at a constant random rate with a fixed mix take exactly aΣB²." Mixed shares: Σ 2a_j/(2-a_j) B_j².
- "In even mean shear the parabola-weighted shear found, averaged with weight l³, is at most 2U'/(2-a)."
- "Momentum, the shear account and the energy of the column fix neither the rate nor the size of bursts: for a mean profile and the stress that momentum gives it, with t U' >= 0 and t/U' finite, there are many populations, in the limit of small bursts for every such profile. Any law for the next burst that settles obeys these accounts. The swirls' own equations aren't touched."
- "A burst fed only by e0 and its own patch lasts at least ∫Φ dy/(e0 + the largest amount taken on the way), and at least ln(1 + W/e0)/Sm where the patch's shear stays below Sm."
- "What holds for all steady solutions, laminar flow with the same push or wall speeds included, gives no positive lower limit on rate or stress."
- Statement 10 as it stands.
- "Of five made-up seed laws three gave a steady population, none with even yU' over a size range of 18; two gave no solution."
- "If counts go as S/l² down to the smallest size and any touch wipes a seed whole, the smallest size sets the wiping rate."
- As the answer: "The accounts of the column leave functions open, not one number. A law for the next burst is needed. One made-up kind of law closes the count, once everything in it is given."

**MAY NOT be claimed**
- That neighbours at most double the stress, or move a log slope by at most the root of 2, without "same bursts, same mean profile".
- That bursts merely independent of earlier ones take exactly aΣB², or that this wording excludes bricks.
- That *any* pair U' > 0, t >= 0 can be met, or that rate and size are open even in combination.
- That the duration limit holds with the net take in every case, or gives a rate.
- That no lower limit on stress or rate exists for bursting flow, or at a given mean profile.
- That bursts can't close in the fluid's equations, or that they can.
- That a seed law without a length can't give a log law, or that whole wiping always lets the cut in.
- "Derived", "predicted" or "new" for any law here. Nothing fixes a rate, a size or a slope. Novelty of 4 and 5 is unsearched.

## NOT CHECKED
Novelty and all papers. Gideona's `ex1`, `ex3b`, `ex3c`, `ex4`, `statements` and `ledger` were not re-run. `tools/verify_logs.py` was not used, because the programs are stored as .py.txt; I ran copies and compared the logs with diff. The repair (reply, part 2) beyond its log and its scaling. Patches with width, bursts that overlap in time. Whether real motion can follow the overturning path in 8. Section 4 of the card beyond the two series.

## Verdicts
| # | Statement | Verdict | What decides it |
|---|---|---|---|
| 1 | Reload | SOUND WITH LIMITS | "widens" needs ∫Φ > 0 |
| 2 | Shear account | SOUND | derivative of momentum |
| 3 | Energy, before and after | SOUND | rederived; 3000 cycles |
| 4 | Work bound | SOUND | any profile; one common share and a <= 1 not needed |
| 5 | Strangers | UNSOUND as worded | rate and mix must be constant in time; clocked bursts give 0.4, bricks 1.5 to 2; the bound on the number aΣB² stands |
| 6 | Even shear | SOUND WITH LIMITS | only for the parabola-weighted shear |
| 7 | Accounts of V don't choose | UNSOUND as worded | U and t are tied by momentum, U' > 0 excludes channels; the core stands with t U' >= 0 and t/U' finite |
| 8 | Duration | UNSOUND as worded | first limit needs the largest, not the net, take; second limit right |
| 9 | No slow limit | SOUND WITH LIMITS | nearly empty; false if "given shear" means the profile U(y) |
| 10 | Short-time sign | SOUND | exact series |
| 11 | Answer | SOUND WITH LIMITS | holds for accounts of the column; "balance" and "need a law for what one burst leaves" say too much |
| 12 | Breeding, made-up laws | SOUND WITH LIMITS | three of five laws tried; only "not even" is converged |
| 13 | Wiping | first sentence SOUND, second UNSOUND as worded | holds only for n = A S/l²; a scale-free seed law with whole wiping forgets the cut |
