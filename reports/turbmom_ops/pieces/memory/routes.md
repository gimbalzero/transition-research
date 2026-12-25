# Three routes of the lead's own (piece 1), pushed before any number of theirs exists

Paper, unjudged, nothing computed. They differ in their claim. Somebody else tests them, through Ada; I rule on none. Literature not yet searched, so no word on novelty. Tests: [tests.md](tests.md).

## Route 1: what three swirls share can't end their grip on each other
**In words.** *A swirl much larger than three others carries, stretches and turns them together. That moves their joint correlation; it doesn't end it. Only what acts on them differently ends it.*

**Why it should hold.** Exact: a uniform velocity multiplies the correlation of waves with k + p + q = 0 by a phase of zero. Exact too: a uniform gradient turns three waves that add to zero into three waves that add to zero. So three swirls can't tell the gradient
of a much larger swirl from that of the main flow. The main flow's part is exact linear motion and no loss. The same must be true, in each single flow, of a large swirl.
**What breaks in the older theories.** They give each swirl a loss of its own and add three. The terms in which one stirring wave m acts on two members at once, k to k + m and p to p - m, are left out. Those are the terms that make sharing visible.

**Equation, outline.** T is moved by the exact linear operator of the main flow plus that of a stirring field a with the statistics of R. Averaged to second order in a:
 dT/dt = (main flow, viscosity) T + source(R) + (sum over the three members i and j, i = j and i not j, of the stirring acting on i now and on j a time s earlier) T.
i = j is the loss of the older theories in fixed axes. i not j couples T of one triad to T of its neighbours. For uniform a the sum is exactly zero, so no particle-following trick is needed to be blind to carrying.
**Forms.** (a) the full equation for T over all triad shapes; (b) one rate per triad: the operator's mean value on the source, so neighbours are taken as built like the source. **Choices so far:** stirring Gaussian and independent of T; second order; how long the stirring itself lasts (same rule again).

**Said beforehand.** Memory longer than from the same equation without the shared terms, so a lower Ko. In weak shear more momentum (C1 up). Turning by a large swirl costs nothing. What would count against it: a loss that turns negative for some triad; Ko below 1.45; C2 below 0.12.
**Weakest point.** An average over many large swirls does spread T over directions, though each single one only moves it. Whether that spreading is a loss for the exchange, and how much, isn't settled by the words. And T for neighbouring triads makes form (a) expensive between walls.

## Route 2: the grip has one time, and it is fixed at the start
**In words.** *How fast three swirls begin to lose each other is known exactly from the present state. Nothing later adds a new time.*

**Equation, outline.** For a Gaussian state the first bend of the joint memory curve, c, is an exact fourth-order average of the Navier-Stokes terms, shared terms included. The curve with this bend that assumes nothing more is taken as Gaussian, exp(-c s²/2); triad time sqrt(pi/(2c)).
**Choices.** The Gaussian state for c; the Gaussian curve. A second form with exp(-c s²/2) replaced by 1/cosh(sqrt(c) s) shows how much the second choice matters: both are run, both reported.
**Said beforehand.** Memory shorter than in Route 1, because stirrers don't tire in it: Ko above that of Route 1. If the two curves differ by more than 5% in Ko, the claim "one time" is empty as it stands. **Weakest point:** real states aren't Gaussian, least of all near walls.

## Route 3: the grip ends when the fluid between them has been pulled apart
**In words.** *Three swirls act on each other while the fluid they were made of is still together, seen at their own size.*

**Equation, outline.** Each wave is written on fluid particles. The kept part is the average of exp(i (k.x1 + p.x2 + q.x3)) over the displacements x1, x2, x3 of particles that began one triad apart. Common displacement drops out since k + p + q = 0. Displacements follow from the velocity differences in R.
No threshold for "apart" is chosen: the average of the exponential decides.
**Difference to Route 1.** There, pressure and stretching of the amplitudes end the grip as well; here only positions do. **Choices.** Which three points stand for a triad (a real weakness: the waves fill space); straight paths at first.
**Said beforehand.** Near a wall the grip lasts long along the wall and short across the shear, from R alone. In a mixing layer with large rolls the rolls carry small swirls together and cost them little. **Counts against it:** no answer to the point choice without a number.

## Order
Route 1 first: it takes away the assumption that all earlier tries share, and it is the one whose words may be wrong in an interesting way. Search of the literature first, then the kernel by hand, then a program, with the numbers sent to an independent tester.

---
## Literature, added after the outlines (they stay as pushed)
[Search report](../../prior_art_reports/memory_routes_before.md): all three N2, low confidence. No route was found as outlined, but key older papers weren't read. **Route 3 has a close relative** (Bos & Bertoglio 2006, 2013: Ko about 1.7 from particle displacements, one time per wave, no constant), so its order stays last.
For Route 1 the operator is known for passive fields; the self-consistent use on the third moment wasn't found.

## Route 1, first check by hand
[route_1.md](route_1.md): carrying cancels as claimed; **"turning by a large swirl costs nothing" is wrong and withdrawn**; form (b) has no value for three equal swirls and is out as written. Form (a) is open.
**Second check:** averaged over many large swirls, shared motion does weaken what three swirls hand down, about twice as fast at first as in Kaneda's theory. So "what they share can't end their grip" holds for one flow, not for averages, and the prediction of a lower Ko has lost its ground for large swirls.

**After the ruling, 2026-12-25** (`judge/version2_shared_stirring_derivation.md` on the coordinator's branch): form (b) is open again and written out in [form_b.md](form_b.md); one single flow weakens the hand-down as much as the average does, so the claim in its first words fails for single flows too.
