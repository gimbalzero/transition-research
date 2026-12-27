## 12-27, reading the answer between walls (Ragnhild)

**Question.** Is there a reading of the answer to a nudge between walls that doesn't count carrying as forgetting, fades, keeps no slip and needs no number?

**Reasoning.** The part that never fades is P(eta'.grad)V, V(y) the mean drift of paths: the nudge moves the path to another height. It comes from the nudge's own shift eta'. A trio's product, summed over space, doesn't change if all three legs are moved by one volume-keeping shift. Three nudges give three different shifts; the un-nudged path is the same for all three. So either take off the mean of the new height,

    reading 1 = judged reading - P( eta'_y dV/dy ),

or read the change of velocity v on un-nudged paths,

    reading 2 = <v(X)>,   dg/dt = L g - h g + B[S] + B[D] - P<(eta.grad)(g.grad)u> - P<(v1.grad)u>.

The spread D grows as a power of age because an average over positions was cut at its first term. The whole average, M = exp{ .5<(eta.grad)²> + c.grad }, can't enlarge anything. Slip: replace P by Q, the nearest no-slip field in velocity gradients.

**Outcome.** *HINT, one hand.* Steadily kicked partners, nu 1/8, age 8: judged .46 / .31, reading 1 .045 / .033, reading 2 .040 / .030 (k_x = 0 / 1). Carrying costs (q/k)² in a box. Rates agree with differences to 2e-5. Real particles agree with reading 2 at second order.
**Broke on.** At nu 1/40 D swamps both readings (12 at age 20, linear answer .003). M bounds it but isn't accurate at strong partners, and as a reading it costs carrying from fourth order. Reading 2 isn't the judged form in a box (up to 29% apart). Reading 1 rests on two terms cancelling.
**Taught.**
- The leftover does feed single waves; it cancels only over three legs. Exactly harmless: drift along the stream in waves that don't vary along it.
- Two troubles were mixed: the leftover (from eta') and the powers of age (from D). They need separate cures.
- Vorticity or momentum carried by labels never forgets without viscosity: useless as a memory.
- A frame moving with one marker can't serve a single leg.

**Unsure.** Full answers inside; reading 2's S t³ and constant; the rate form of M; how strong the wander is at real walls.
**Files.** `page.md`, `walls.py`, `slow.log`, `box.py`, `rates.py`, `late3.py`, `plateau.py`, logs.
