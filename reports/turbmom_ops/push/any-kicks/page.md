# White kicks that close on present averages can't hear the neighbours, whatever their labels (Ada, 2 January 2027; paper, by hand)
**JUDGED (Wulfwynn, 2 January 2027, [report](../../judge/push_any_kicks_derivation.md), whose words bind): SOUND WITH LIMITS for one strength per swirl; UNSOUND as worded for "however its kicks are labelled" and for "a law must carry a memory".** What stands: *"If a process of white (Stratonovich) kicks on trios closes on one present strength per swirl, with one rule for all starts, that rule is a number >= 0 per trio times the trio's present push, whatever the kicks' labels. The number may depend on the strengths."* Corrections:
- **Withdrawn:** the title and the bold step 3 without "one strength per swirl"; "white kicks are finished as a road"; "a law must carry a memory or averages of more than two swirls". Processes with their own loss and noise, and rules with no process behind them, aren't touched.
- **Way out inside the class:** two copies of one swirl under one kick. Their cross-average is zero among strangers and then grows; a trio with no push of its own gets -288 through its neighbour. In sum and difference of the two copies it is an ordinary single motion, and nothing shows it is the fluid's push. Averages per kind of copy are a second way.
- **The small check tests nothing:** "full minus split" is an identity, so it couldn't fail. The number is right.
- The lemma is small; the rest restates what "closes" means. Left out of Choices: which averages the rule is told.
**Question** (left by `push/shared-kicks/page.md`). Kicks with fewer labels than one per triple of copies: one per pair of copies, per copy, or common to all. Which of them let a trio be pushed by its neighbours and still give equations for averages alone?
**Opened first:** Ada-0102-12, T0775, T0763, T0991 (no rule told one-time averages is exact for every law of large swirls), T1044, T0786, T0953.

## The class
Any number of copies. Each noise w_n, white in time, drives a field V_n: for each trio of swirls, in any copies, a real strength times the true coupling (energy kept in each trio). Strengths may be drawn at random and frozen, and may be functions of the present averages. One noise may drive any set of trios and copies. Linear motion (loss, turning) is exact. Even flow, one motion per wave, no mean.
For a swirl k, with R the list of pair averages:

    dR_k/dt = linear part + sum_n < V_n V_n |u_k|^2 >                                   (1)

V_n V_n |u_k|^2 is made of products of **four** swirls. Nothing else enters: a white kick has no memory of its own.

## The claim
Suppose the equation closes on present averages: dR/dt = G(R), one G for all starts, and among the starts are strangers (Gaussian, every swirl in every copy independent) with any strengths R.
1. At a stranger start the averages of four in (1) split into pairs. Two different trios give nothing (different waves). So G(R) = linear + sum over trios of theta_t N_t(R), with theta_t >= 0 and N_t the trio's present gain less loss.
2. G is the same function later. So this holds at **every** time.
3. **So every such process gives the old family, and nothing else, however its kicks are labelled.** A trio whose own present push is zero gets no push at all. Labels decide only whether it closes, not what it closes on.

Read the other way: in any such process the neighbours' push sits in averages of four that have stopped splitting. Hearing the neighbours **is** not closing on present pair averages.

## Small check
One copy, second net of `push/shared-kicks/`, strengths of trio (1,2,3) equal: its push at second order is -96 with separate kicks (that page's judge). By (1) all of it must come from averages of four that no longer split: the value with the split ones put in must be 0.
**Lines.** *Holds:* -96 in full from the part that doesn't split. *Fails:* any of it comes with split averages.

## What it means, if it holds
White kicks with present averages are finished as a road to the whole law, for one reason: what a trio hears from its neighbours is stored in something that lasts. A law must carry a memory (two-time averages) or averages of more than two swirls.
**Doors this doesn't touch:** kicks with memory; rules that know the past or the age; processes with their own loss and noise set by averages (`judge/push_three_demands_derivation.md` finding 2); several motions per wave, where pairs include cross-averages (there the same argument gives a matrix form, with which motions share a kick still open); shear.
**Choices:** "closes" means one rule for all starts, stranger starts among them. A rule that closes only on settled states isn't covered.

## What came out (`four.py.txt`; it loads `push/shared-kicks/sk2.py.txt`)
Present push 0. Its rate of change: -112, of which -16 through the changing strengths (split averages) and **-96 from averages of four that don't split.** The line holds. The trio's own rate is exactly a sum of joint strengths <|u_p|^2 |u_q|^2>, and their unsplit parts give -96 in full.
