# The pairs' miss on shear alone in a box twice as wide (Ada, 31 December 2026; lines before the runs)
**Why.** On shear alone pairs give 22% too little stress, nine tenths of it in (0,0,1), the longest wave across the span that the box admits (judged, section 6). Is that a fault at this *size* of swirl, or at *whatever wave is the longest*? Asked nowhere in our record. It decides whether pairs are ruled out as a base for sheared flow or whether the small box was.

**Runs.** The same equations and programs, box doubled across the span: waves (n1, n2 - S t n1, n3/2). S = 1, viscosity .02, no stirring, k² <= 40, start .1 in all waves k² <= 3.2, averaged from 35 to 80. True flow: step .02, 256 draws. Direct pair closure: step .1, past 10 (in the narrow box a half step and a doubled past moved stress by .5%). *Check first:* with the width factor 1 the changed programs give the old ones' numbers.

**Read 1, total stress at the same shear,** miss m = 1 - pairs/true (narrow box .22):
- m below .11 by its error: **"the miss was mostly the narrow box's"**.
- m above .176 by its error: **"the miss stays in a wide box"**.
- else: the number, no word.

**Read 2, where it sits:** the share of the missing stress in (0,0,1/2) and in (0,0,1). One of them above half by its error: **"it sits in the longest wave"** or **"it sits at that size"**. Else "spread", with the five largest.

Beside them, no words: energy, the ratios of both waves, stress of the true flow against the narrow box's.

**What I'd do.** Mostly the box's: one more doubling, then the pair closure, which has a real system behind it, is a base again for sheared flow, to be tried wide. Stays, longest wave: pairs miss the largest motions whatever the box, so they are no base wherever large swirls carry stress. Stays, at that size: what is special there is the balance of shear and viscosity, and a second viscosity comes next.
**Must be said with any answer:** the box is still as short along the stream and in height; one viscosity; no walls; one net; the closure compared at given shear.
**Free choices:** doubling the span and not the length; .11 and .176 (half and four fifths of the narrow miss).

## Change before any answer (11:30 UTC)
**First runs gave no answer.** Pairs ran off after t = 4 (step .1; from a weaker start between 9 and 10). One of 128 true draws ran off after t = 72, another batch before t = 16 (step .02). The wide box holds about nine times the energy (about 11.7 against 1.34, seen up to t = 72), so the steps are too long for it.
**New steps, forced by that only:** true flow .01, seeds 61 and 62, 64 draws each. Pairs .04, past 5, to t = 50, averaged from 35. Because the past is half the first plan's and the step is new, a second pair run must agree within 2% in stress, or no word is said: step .04, past 3 or step .025, past 3, whichever the time allows; both named.
**Seen by now:** the true flow's energy and stress at step .02 to t = 72; pairs to t = 9 from a weak start. No comparison in the settled flow.
**A limit that got heavier:** the wide box isn't the same flow made wider. Its motion is much stronger, and the net k² <= 40 is coarser for it. Both sides are cut alike.

## Stopped, no answer (11:50 UTC)
I stopped the wide runs before either printed a settled value. Reason, from a source and not from a result: Sekimoto, Dong & Jimenez 2016 (arXiv 1601.01646, abstract) ask Lx >= 2 Lz and Ly >= Lz, or the box itself shapes the turbulence; their 2012 abstract says that for Lx/Lz <= 2 one steady streak along the flow dominates the energy. My narrow box is 1:1:1, the wide one 1:1:2. A look at the wide true flow (step .02, one bad batch left out) shows just that: 91% of the energy in (0,0,1/2). The project had this rule already (`b1d/hst_dns.md`, box 3:2:1). I didn't look before section 5. Next: [lines_long.md](lines_long.md).

**Corrected after the runs (31 December):** the same abstract also warns against length above about twice the height; I had missed that. The rule is not in `b1d/hst_dns.md`, which only has the box 3:2:1.
