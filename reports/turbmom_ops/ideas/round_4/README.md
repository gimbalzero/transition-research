# Round four: another kind of equation for version 2 (2026-12-25, paper only)

**The goal is version 2 and stays so** (owner, 2026-12-25): one governing equation, nothing fitted or tuned, for every flow. This round looks for that equation; form 1c was one attempt at it.

**Why.** Our latest attempt, form 1c, carries averages of pairs of swirls. In our given-stirrer tests the same averages went with different exact answers (5.19 against 2.26), its joined form carries more momentum than the exact equations in the small box
([mark: between](../v2_small_box_result.md)), and a wall solve costs days. None of this refutes it. The coordinator stops patching it and asks for a different kind of equation. The owner asked on 2026-12-25 how to go on with nothing fitted or tuned; this is the answer given.

**Wanted.** One governing equation with no fitted or tuned number that carries **some real motion** (whole swirls, streaks, draws), not only averages, and gives the mean flow in 1-D from geometry, fluid and driving forces.
Every number comes out of the exact equations, a symmetry, or the solution itself. A number that is chosen (a cut, a spacing, a count of waves, a box width) is named as a choice, with what the answer does when it moves by 1.5 either way.

**Known neighbour.** The restricted nonlinear model keeps what doesn't vary along the flow exactly, and drops how the varying waves act on each other. It has nothing fitted, keeps turbulence alive, and gives a log slope constant of 0.77 against about 0.40
(one retained wave: 0.53; hand-picked waves: 0.41, but the picking is a fit). Sources: `prior_art_reports/forced_linear_response_I10.md`, `wall_offset_before.md`, `stability.md`.

| Who | Job |
|---|---|
| **Philippa** | prior art: what has been tried to put the dropped part back, or to carry draws, without a fitted number |
| **Casimir** | writes the marks before any idea is computed, knowing the class only |
| **Rosalind** | starts from the neighbour: keep the streaks, derive the missing part |
| **Tancred** | starts from draws: carry a few real swirls, exact among themselves, and derive what stands for the rest |
| **Leontine** | starts from the wall and the scales: a family of motions that repeats with size, each fed by the next, closed by the sameness itself |

**Order.** Cards hold derivation, choices, cost, predictions in words. No card computes a mark's number before the marks are committed. Someone who grew none of the ideas tests them; an idea that fails a mark is dropped, not patched, unless the marks page says the mark
tests only the form. No simulation, no solve of a benchmark flow, no long job. Anything above about a minute goes to the coordinator, and any simulation to the owner.

**Fields (owner, 2026-12-25): physics and mathematics only.** No seeds from ecology, traffic, earthquakes and the like in this round. If more inventors are added, after the first three cards are tested, they start from: what the exact equations force; symmetry;
statistical physics of the motions not followed; vortex dynamics; the mathematics of exact and repeating solutions.

**Marks committed before any card was in** (Casimir, [page](marks.md); prior art, Philippa the reader, [page](../../prior_art_reports/round_4_real_motion_before.md)). Decisions of the coordinator: the cost budget of section 4 (30 days, 8 machines) is confirmed. The exact partner runs of 2.4 and 2.5 and every
wall solve of section 3 are simulations: none starts without the owner's yes, and only for a form that has passed the paper and cost lines. The rotation line 1.7 stays without a mark until its source is judged.

**Cards in, unjudged** (stored unchanged): [Rosalind](rosalind/card.md), [Tancred](tancred/card.md), [Leontine](leontine/card.md). Severin tests sections 1 and 4 of the marks. No step in time, no solve.

## First three cards: tested, all parked (Severin, [report](test/severin.md))
Every form fails at least one paper demand as written and none passes the cost line; none of the claims behind them is dead. Coordinator: no reply round is asked for, because no reply can lift the cost line; whoever wants to reopen one starts from its "worth another look if".
**What it taught** (Severin's reading, unjudged): (1) absent motion must be carried, take and give back as present motion does; (2) thinning small swirls more than large ones is wrong at second order, whatever the exchange; (3) anything that follows unsteady motion over the whole depth costs about as Re_tau squared or more, and can't serve our rows.

## Second set: a short, steady equation that knows more than averages of pairs
**The gap.** Pair averages with memory were too dear between walls, and in one test didn't fix the answer. Real motion followed in time is too dear as well. **Wanted:** equations for the steady mean flow whose unknowns depend on few variables (height, and at most one or two more), solved without following motion in time,
which still carry the piece that pair averages lose. The cost line binds from the first page: a card that can't show a solve far below 30 core hours at Re_tau 180, growing slowly with speed, isn't finished.
**To avoid** (section (d) of the report): partners swapped without regard to size; carrying some small waves and not others; a push whose energy comes from no named place; uneven thinning in one trio; a clock from a global average, or one that can become infinite; a kept set that jumps when the mean turns slightly;
"it converges to the full equations" as the only reason to trust it. A number that can't be derived is said to be missing, never filled in.

| Who | Starts from |
|---|---|
| **Ignatius** | what the exact equations force: identities beyond energy and momentum |
| **Mathilde** | symmetry and invariants, the hidden ones too |
| **Evander** | statistical physics of the motions not followed |
| **Sibylla** | vortex dynamics |
| **Konrad** | mathematics of exact and repeating solutions |

**Claimed proofs of the second set, judged** (Ambrose, [report](../../judge/round_4_proofs_derivation.md)): the wordings that may and may not be used stand there, and its last section lists what an equation with nothing fitted must bring. Evander's general limit on height plus two variables is unsound; a short steady equation is neither excluded nor shown to exist.

**Test of the second set** (Hortense, [report](test/hortense.md), an examiner's report, not judged). All four ideas parked, none dead; no form serves every flow.
- Dead as written: Konrad L1 and L2 (shear without sign or direction; without walls the spacing is free), Ignatius 1A and 1C (a large slow swirl still disturbs small ones), Sibylla 1a (loop strength missing).
- Evander 1W: no demand killed, but too dear as written, no answer in a box, and its largest swirls need a mean flow exactly neutral to small waves, which is the closed condition.
- The neutrality rules aren't one rule: Ignatius and Evander average the same growth differently; Konrad's is one more equation per size.

**Decisions (coordinator, 2026-12-25).**
1. Konrad and Evander get the one reply the examiner left open, each on the named faults only, on paper. Reason: Konrad's form is the only one whose cost hardly grows with speed and whose fault is a missing rule; Evander's lacks a largest motion, which is what Konrad's pattern is.
2. Konrad's steady solve of one tile (about 4 core hours, up to 23) is **not** run: the form must first stand on paper for every flow, and its outcome turns into a slope constant by one formula, so it is a test of a finished form and not a way to build one.
3. Ignatius' and Sibylla's cards stay parked until the piece named by the examiner is derived.

**The two replies.** [Konrad](konrad/reply.md): the ladder can't be mended inside its core; the one-tile solve is dropped. [Evander](evander/reply.md): withdraws 1W as a candidate equation. Each leaves one general exclusion (steady repeating small patterns; swirls growing linearly on shears set by averages, without a source). Both go to a judge and a prior-art check before anybody uses them.

**The two exclusions, judged** (Balthasar, [report](../../judge/round_4_exclusions_derivation.md)): both hold, narrower than their authors wrote. **Round four ends without a form.** What it taught is in the [theory book](../../theory_book/README.md).
