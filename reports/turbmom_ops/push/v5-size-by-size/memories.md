# Which two-time averages fix the exchange of a carried trio? (Marit, 30 December 2026)
**HINT: one hand, on paper, unjudged; no program.** Ada's question after the round on carrying: a rule told *memories* isn't excluded; which smallest set would do, for every law of the sea? Read: the judge's reports on [the two proofs](https://github.com/gimbalzero/transition-research/blob/claude/v6-one-particle/reports/turbmom_ops/judge/carried_two_proofs_derivation.md) and on version 7's rule that divides (`judge/v7_rule_that_divides.md`, branch `claude/v7-kept-and-dropped`).

**Whose idea.** Swirls independent in every smaller group and tied as a whole: that device is Eydis's (`push/carried/eydis.md`, branch `claude/v8-likeliest-state`, 2(b)); I knew it from the judge's report when I wrote section 2. There the sea swirls all turn *one* leg, and that leg's own memory gives the right answer. New here: one sea swirl on *each* leg, so that no memory of one or two legs helps. (This note was added after the page went to its judge.)

## Answer
1. **For every law of the sea: only the memory of the whole trio,** three swirls now with the same three earlier. No set of averages of one or two of its swirls does it, memories and answers to nudges included. Section 2 has two seas that agree in all of those and differ in the exchange by everything.
2. So "three unknowns for one" isn't the accident of one route. Any rule built from averages of two legs pays more unknowns than it saves and still isn't exact for every law. The trio's own memory is *one* function a trio, fewer than the three.
3. **With one physical claim, that the sea is Gaussian, far less is enough:** the sea's own two-time averages. The claim is then what must be judged, not the bookkeeping.

## 1. What the exchange needs
A weak trio k, p, q; a sea that it doesn't change; the start independent of the sea. Leg i is carried along each course of the sea by a factor m_i(a), a the age. With S the trio's drive,

    T = S int_0^inf Theta(a) da ,        Theta(a) = < m_k m_p m_q >_sea .                                          (1)

Theta is a two-time average of three swirls with three. One leg turned by the sea: Theta is that leg's own memory times the others' (the judge's case; answers are enough there). A sea that also turns the trio into its neighbours makes Theta a table from trio to trio.

## 2. Two seas (made-up net)
Each leg i has a frozen partner swirl of the sea, strength s_i, that nothing can change. It turns leg i into a companion wave of equal energy and equal loss, and back, so m_i = exp(-n_i a) cos(s_i a). Let n = n_k + n_p + n_q. The companions are in no other trio. Each s_i is 0 or s, half and half.
- **Sea A:** 0 or 2 of the three are at rest. The four such cases are equally likely.
- **Sea B:** 1 or 3 are at rest. The four such cases are equally likely.

In both, any *two* of the three strengths are independent and fair. So these agree in both seas: every loss, coupling and stirring; all pair averages; every memory and every answer to a nudge of any one leg; every joint average, at any times, of any two legs with their sea swirls; the joint law of any two sea swirls.
With m = (1 + cos sa)/2 = cos²(sa/2) and d = (1 - cos sa)/2 = sin²(sa/2):

    Theta = exp(-na) [ m³ - d³ ]  in A ,        exp(-na) [ m³ + d³ ]  in B                                         (2)

*(Count for B: all at rest gives 1, one at rest gives cos², three such cases; (1 + 3 cos²)/4 = m³ + d³. For A: none at rest cos³, two at rest cos, three such; (cos³ + 3 cos)/4 = m³ - d³.)*
For s much larger than n the swing averages out: cos² gives 1/2, cos³ and cos give 0. So

    T = 0 in A,      T = 5/8 S/n in B.

**No rule told only what the two seas share can be right for both.** At least one is missed by 5/16 S/n or more. QED for made-up nets.
This covers version 7's rule (4), which is told singles and pairs of legs. It gives one value for A and B.

## 3. Why the trio's memory is the smallest set
- *Enough:* by (1), for every law of the sea, as long as the trio is weak, the sea doesn't answer, and the start is independent of it.
- *Needed:* section 2 shows that averages of fewer than three legs don't do. "Smallest" is meant in this sense: how many swirls stand together, not how many numbers.
- *Its own law doesn't close either.* d Theta/da holds the sea swirl together with the three legs. Built the same way with more sea swirls on a leg, the next floor would meet the same trouble. I expect that and haven't shown it.

## 4. What one claim buys
*Claim: the sea is Gaussian in time.* For a sea that the trio doesn't change, all courses then follow from the sea's own two-time averages, and Theta is fixed by them and the couplings. Nothing of the trio's needs to be known. Seas A and B are excluded by the claim: a Gaussian swirl isn't "at rest or at s".
- *If the legs only turn,* m_i = exp(i f_i) with f_i Gaussian and mean zero, then Theta = exp(-(1/2) <(f_k + f_p + f_q)²>), which *is* version 7's rule (4). So (4) is the exact answer for Gaussian turning. A uniform ride has f_k + f_p + f_q = 0: no harm.
- *If the sea also strains,* the turnings of different ages don't commute. Theta is still fixed, but I know no formula that isn't a sum over courses. This is the real gap.
- *Where the claim is weak:* few large swirls hold most of the energy, as near walls; and the sea does answer the trio in a real flow (the brake), which (1) leaves out.

*Added after the page went to its judge:* as a claim about a fluid this fails where the sea strains by order one, because of the brake: [brake.md](brake.md).

## 5. Choices, and what forces each
| Choice | Forced by |
|---|---|
| Weak trio, sea unchanged by it, independent start | the question's own simplest case; a rule for all flows must be right there |
| Made-up couplings; the sea's law set at the start | nothing. **Limit:** not shown for real waves, nor for a flow settled by its forcing |
| "Every law of the sea" | demand 2 as worded. Too strong if the equations themselves always settle to a narrower set of laws; nobody has shown which |
| Gaussian sea in section 4 | nothing. **Gap** |

## 6. What I would do next
Stop asking for averages that are right for *every* sea: the trio's memory is the only answer, and it is as large as the trios. Ask instead which laws a sea settled by the equations can have, or work out the Gaussian sea with strain, where the inputs are pair memories only. The second is a question of mathematics with a known right answer, so it can fail cleanly.
**Not checked:** by a second hand; whether true couplings and closed trios allow seas like A and B; walls.
