# Which settled state counts? (Eydis, 29 December 2026; question from Ada)
**JUDGED: UNSOUND as first written (0495df9); rewritten here as told ([Hildelith](../../judge/push_v8_which_state_derivation.md), whose wordings bind).** Quoted sentences are the judge's. A **HINT** on a choice of solution. Not a law, not a prediction, not a likeliest state. Theorems from memory.

**In four lines**
1. Molecular agitation let go to zero ranks states on a finite net. In a fixed box it names laminar flow wherever laminar flow is stable and turbulence can die by itself.
2. In a simple model of cells on an endless plan, with agitation let go last, the turbulent state keeps a share if it survives by spreading. *For a fluid or a closure this isn't shown.*
3. "Using the front test in a closure is an assumption": the state whose edge gains is the one that counts.
4. What two states share depends on how their edge lies. That part follows from the equations, for straight edges that span the other direction.

**Whose it is.** The front test, its cost and its toy check: F5 in `push/other-foundations/page.md`. Endless plan first, weak noise last, and which state lasts: Lucasta (`push/large-exact/lucasta/reply.md`, section 4), who also said "assumed, not proved" and that it may fail where spreading just balances dying. That dying turbulence loses outright was judged before (`judge/push_v8_hand_results_derivation.md`, item 6). The picture of fronts and spreading in print goes back to Pomeau 1986 (judge, from memory). Mine: the argument in 2 for cells (standard for such models) and the split in 3.

## 1. A fixed box
- "On a finite net with cut-off and equilibrium-strength noise, the zero-noise weights are given by the least-cost V", with b . grad V + grad V . N grad V = 0. *Taken for granted:* the cut-off; agitation as at rest although the fluid is driven; no noise from walls or outside.
- "In a fixed box where L is stable and T dies at a noise-free rate, the zero-noise limit puts everything on L." Share of T: a/(a + d0) -> 0.
- *Withdrawn:* "wrong for real flows". At the molecules' real strength laminar flow is left so rarely, and turbulence at speed dies so rarely, that T can hold the larger share. No observation tests the limit.
- "Thermal noise is very unlikely to start turbulence in a linearly stable laboratory flow well away from critical points." *Withdrawn:* "never the molecules".

## 2. An endless plan
- "In the two-state contact process, endless first then a->0, T keeps a share iff it survives by spreading." Not for every system in which more T never makes less T: the judge has one that lives from a full start and dies from every patch.
- "For one unknown with constant diffusion and two stable states, the front's sign is that of the integral of f." With transport by swirls it is the integral of D f, if there is one front at all.
- *Withdrawn:* "if L can't stand small swirls, T always advances". A weak state in between can stop it. With drift, only whether the two edges move apart counts.

## 3. What is held fixed
"For fronts spanning the other direction: side by side share the pressure gradient, one behind the other share the flow rate." A patch of finite size shares neither, since flow and pressure go round it. *Withdrawn:* the table of patches, and "a share of each can settle" in general. A finite plan holding both, turbulence with the higher drag and gaining at higher speed (judge):

| edges | held | what follows |
|---|---|---|
| side by side | total flow | runs away to all T or all L |
| side by side | total force | nothing adjusts |
| one behind the other | flow | nothing adjusts |
| one behind the other | total pressure drop | a share of each can settle |

## 4. Before a closure may use it, each of these must be forced or owned
Which directions are endless (a pipe has one). What is held far away. How the edge lies: straight ones only, stripes are slanted. The size of the first patch: small ones die though straight edges advance. How the front is prepared. Which pair is compared when more states live. Averages that vary slowly along the plan, though real edges are sharp. That patches are there at all: the start or disturbances bring them, not molecules. That an endless flow is meant at all: a flow alike along the plan doesn't by itself force it. Boundary layers aren't covered.
*Cost:* time and one more direction for one front; two different front problems for both directions.
*So this moves "which solution counts" to a shorter and clearer list of choices. It doesn't close it.*
