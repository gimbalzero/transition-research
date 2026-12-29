# Version 5: size by size (Marit)
**Status, 29 December 2026:** record and papers read; statement 1 judged: the path statement stands with limits, what I drew from it about filter shapes doesn't; lines pushed before any program ([lines.md](lines.md)). Cut 1 is running on small nets. No number for any flow.

## 1. Record and papers, one page
**The step.** Add friction R and stirring N, both depending on size, so that swirls larger than 1/kappa are held down. Lower kappa and let them in. The change of the law with kappa is exact and looks like one swirl meeting the rest; the law for n swirls needs those for n+1 and n+2.

| Source | What it says | What it means here |
|---|---|---|
| [Canet 2022](https://arxiv.org/abs/2205.01427) (sections 1 to 7, 10 and the appendices read; 8 and 9 in part) | A steady state "that no longer changes" is found with the simplest cut: pair laws without memory, coupling left bare. Box constant 1.572 for one stirring profile | The filter there *is* the stirring, plus a friction. The paper itself says the constant depends on the profile |
| [Tomassini 1997](https://arxiv.org/abs/chao-dyn/9706013) (results section read) | A cut close to that one, ten profiles: constant **1.124 to 1.785**, slope always -1.666 or -1.667 | **The slope doesn't move with the filter, the number does, by a factor 1.59.** For Canet's own profile this cut gives 1.124, not 1.572 |
| Canet, section 7 | For very small swirls the step closes exactly, from the rule that a uniform ride does no harm | It fixes times apart. At equal times the leading term is zero: nothing on energy handed over or stress |
| [Fontaine and others](https://arxiv.org/abs/2208.00225) (abstract, sections on the cut and its limits read) | A chain model of turbulence, more and more terms kept: convergence "is slow", about 25% between two orders | Going one cut further isn't known to settle fast, even there |
| [Blaizot, Pawlowski, Reinosa 2021](https://arxiv.org/abs/2102.13628) (abstract, sections 3, 8 and 9 in part) | Cuts exist whose answer is independent of the filter: those that come from a chosen set of closed diagrams. The answer is then that of the closure itself | See statement 1. Improving them symmetrically brings the dependence back ("likely") |
| Shear, walls | All results "concern stationary, homogeneous and isotropic turbulence" (Canet). One search for shear found nothing | Open ground, thinly searched |

**A caution.** In a box the filter is also the real stirring, so part of 1.124 to 1.785 could be a true effect of how the flow is stirred. The paper takes the opposite view, that the profile should hardly matter.

**Ours.** Searched: *renormali-, functional RG, Wetterich, Canet, Yakhot, regulator, filter shape, thin slices.*
- `push/large-exact/`: thin slices, starting from the smallest swirls, stay laminar in Couette and pipe flow (judged), and need fours, then sixes.
- `push/strong-side/`: "don't depend on where we stop" is an identity of the ladder and selects nothing (judged, read as an identity).
- `push/between-nets/`: rules for all nets with a power series that let an unchangeable swirl count as mean flow are exact at every order (judged with limits).
- `push/dressed-coupling/`: the ride fixes only the zero-wave edge of the coupling; strain isn't a symmetry (judged with limits).
- `ideas/scout_2026-12-16_cross_field.md`, S2: rescaling alone leaves the slope constant free.

## 2. What a cut must choose
1. *Which averages are kept* (pairs; pairs and trios; ...). 2. *What stands for the first one left out* (zero, bare, or made from those kept). 3. *Memory:* whole, or none. 4. *Filter:* its shape in size; whether it holds back by friction, by stirring, or both. 5. *Where it starts.* 6. *Order of sizes:* here from small to large.
The ride forces a part of 2 only: the coupling to a swirl of zero wave. Nothing I found forces 1, 3 or 4.

## 3. Statement 1, as corrected after the judge
**JUDGED (Ragnfrid, [report](../../judge/v5_statement_1_derivation.md), whose wordings bind): the path statement is sound with limits; my conclusion about filter shapes was UNSOUND and is withdrawn.**

**Setting.** Finite net, du/dt = L u + A(u,u) + f, memories on a fixed grid. Filter setting h = (extra friction, extra stirring), in an open connected set H. X = the averages a cut keeps. A cut is a smooth step

    dX = F(X, h) dh ,        X(h0) = X0 ,        wanted: X at h = 0            (1)

**Stands.** With one consistent start and solutions existing on all paths in H: the end value is the same for *all* paths, mixed and changing shapes included, if and only if X is a function of h along them. (Two paths to the same h are carried on by one common path; running it backwards shows that they agreed.)
Then the kept averages are a single-valued function of the net's friction and stirring. Conversely such a smooth function can be written as a step that doesn't feel the path. Nothing says that it is cheap, explicit, or to be had without the step.
- The closures from chosen diagrams are of this kind: pairs with whole memories, the first dropped term solved together, the three-swirl answer; on a branch without folds, without a cut in memory.
- So blindness to the path **can't choose among closures**: every single-valued one passes.
- Two answers a1 and a2 for two filters, with one true value and the filter gone at the end: one is wrong by at least |a1 - a2|/2, and both may be worse.

**What was wrong.** I took "same for every filter shape" for "same for every path". A filter that depends on size through one curve, K² s(k/K), makes far fewer paths. The judge gives a step that agrees for *every* shape and yet isn't a function of h. That step is made up and is no cut of ours, but it shows the gap. So a cut may be blind to shape without being an ordinary closure.
Also wrong: that an ordinary closure is free of hidden choices (what is kept, what replaces the rest and where it starts remain), and that three doors were all.

## 4. What is left for version 5
- **(a) A row of cuts whose answers come together,** so that filter and cut become numerical limits like a grid. Tested first, in its two affordable steps ([lines.md](lines.md)).
- **(b) A cut that is blind to the shape but isn't an ordinary closure.** The judge's example says that logic doesn't forbid it. Whether the fluid's step has one, nobody knows. This is the most interesting question left.
- **(c) A filter forced by physics.** Real viscosity lowered from large to small is one path without a new size. I see nothing that forces it, and unstirred wall flow begins laminar there, as thin slices do.

**Shear.** It enters L whole, so the step is unchanged. A cut of our own, for later: keep the pair law in *every* uniform gradient G(t), and let each newcomer act on smaller swirls as a ride plus a gradient. Physical claim, which could be wrong: *a swirl of like size acts on another as a uniform gradient does.* PARKED.
