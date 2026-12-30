# Which two-time averages fix the exchange of a carried trio? (Marit, 30 December 2026)
**JUDGED (Torgunn, [report](../../judge/v5_memories_and_repair_derivation.md), whose wordings bind): sections 1, 2 and 4 SOUND WITH LIMITS; UNSOUND as first worded: "only the whole trio's memory", "smallest set", and "any rule from two legs costs more than it saves".** Corrected here; the first version is in commit 74255f32. Ada's question after the round on carrying: a rule told *memories* isn't excluded; which smallest set would do, for every law of the sea? Read: the judge's reports on [the two proofs](https://github.com/gimbalzero/transition-research/blob/claude/v6-one-particle/reports/turbmom_ops/judge/carried_two_proofs_derivation.md) and on version 7's rule that divides (`judge/v7_rule_that_divides.md`, branch `claude/v7-kept-and-dropped`).

**Whose idea.** Swirls independent in every smaller group and tied as a whole: that device is Eydis's (`push/carried/eydis.md`, branch `claude/v8-likeliest-state`, 2(b)); I knew it from the judge's report when I wrote section 2. There the sea swirls all turn *one* leg, and that leg's own memory gives the right answer. New here: one sea swirl on *each* leg, so that no memory of one or two legs helps. (This note was added after the page went to its judge.)

## Answer
1. **Averages that join at most two legs, each with its own sea swirl, are not enough for every law of the sea.** Section 2 has two seas that agree in all of those (with the trio's own action back left out) and give a different exchange. The trio's own memory *is* enough under the conditions of section 1.
2. **Withdrawn:** that it is the only thing that does, or the smallest. In my own example three sea swirls *at one time* also do, and so do two legs together with the third leg's sea swirl. "Three unknowns for one" was counted for version 7's rule only, not for every rule built on two legs.
3. **With one physical claim, that the sea is Gaussian, far less is enough:** the sea's own two-time averages. The claim is then what must be judged, not the bookkeeping.

## 1. What the exchange needs
A weak trio k, p, q; a sea that it doesn't change; the start independent of the sea, the legs stirred independently of each other. The sea only *turns* the legs and doesn't change their strengths or tie them to each other; otherwise S itself depends on the sea's course and (1) is wrong (judge: with a companion of three times the energy, .991 against .952). Leg i is carried along each course of the sea by a factor m_i(a), a the age. With S the trio's drive,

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

At any s the difference is T(B) - T(A) = 2 S int exp(-na) sin^6(sa/2) da, never zero but small for a slow sea (judge).
**No rule told only what the two seas share can be right for both.** For s much larger than n one of them is missed by 5/16 S/n or more.
*"Share" means without the trio's own action back.* The exchange itself changes the legs' energies at second order, and a rule told those, with stirring and losses, can read T off the budget.
This covers version 7's rule (4), which is told singles and pairs of legs. It gives one value for A and B.

## 3. Which rules this excludes
- *Excluded* (made-up nets, a sea whose law is set at the start, leading order): rules told only couplings, losses, stirring, uncoupled pair averages, memories and answers of single legs, joint averages of two legs with their own sea swirls, and sea swirls two at a time. Version 7's (4) and the plain product are among them.
- *Not excluded:* rules told the sea's law, or three sea swirls together; two legs with the third one's sea swirl; the coupled energies with stirring and losses; any rule with a stated claim on the sea. A sea settled by its forcing and real couplings aren't touched.

## 4. What one claim buys
*Claim: the sea is Gaussian in time, and independent of the trio and its stirring.* For a sea that the trio doesn't change, all courses then follow from the sea's means and its own two-time averages, those between different sea swirls included, and Theta is fixed by them and the couplings. Nothing of the trio's needs to be known. Seas A and B are excluded by the claim: a Gaussian swirl isn't "at rest or at s".
- *If the legs only turn,* m_i = exp(i f_i) with f_i Gaussian and mean zero, then Theta = exp(-(1/2) <(f_k + f_p + f_q)²>), which *is* version 7's rule (4). So (4) is the exact answer for Gaussian turning. A uniform ride has f_k + f_p + f_q = 0: no harm.
- *If the sea also strains,* the turnings of different ages don't commute. Theta is still fixed, but I know no formula that isn't a sum over courses. This is the real gap.
- *A clash with itself:* three swirls that are Gaussian together exchange nothing. If every swirl is also somebody's sea, the claim contradicts what is being computed.
- *Where the claim is weak:* few large swirls hold most of the energy, as near walls; and the sea does answer the trio in a real flow (the brake), which (1) leaves out.

*Later:* with the brake kept, a Gaussian sea isn't guaranteed: it holds at one time for equal energies and fails in a made-up net where the small swirls hold far less energy: [brake.md](brake.md).

## 5. Choices, and what forces each
| Choice | Forced by |
|---|---|
| Weak trio, sea unchanged by it, independent start | the question's own simplest case; a rule for all flows must be right there |
| Made-up couplings; the sea's law set at the start | nothing. **Limit:** not shown for real waves, nor for a flow settled by its forcing |
| "Every law of the sea" | demand 2 as worded. Too strong if the equations themselves always settle to a narrower set of laws; nobody has shown which |
| Gaussian sea in section 4 | nothing. **Gap** |
| Companions of equal energy and loss, in no other trio; strengths frozen, 0 or s | needed for (1) and (2) to hold as written; made up |

## 6. What follows
Ask which laws a sea settled by the equations can have, before asking for a rule that is right for all of them. First step, with the brake: [brake.md](brake.md).
**Not checked:** whether true couplings and closed trios allow seas like A and B; walls.
