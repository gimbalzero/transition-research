# Version 5: size by size (Marit)
**Status, 29 December 2026:** record and papers read; statement 1 written, unjudged; lines pushed before any program ([lines.md](lines.md)). Nothing has been run. No number for any flow.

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

## 3. Statement 1: a cut that doesn't feel the filter needs no filter (HINT, unjudged)
**Setting.** Finite net, du/dt = L u + A(u,u) + f. Filter setting h = (extra friction, extra stirring), from an open connected set H that holds all settings used. X = all averages the cut keeps, whole memories included. The exact step is linear in the change of the filter, and so is every cut considered:

    dX = F(X, h) dh ,        X(h0) = X0 known at very strong friction ,        wanted: X at h = 0            (1)

F is smooth, so (1) has one solution along each path, forwards and backwards.

**Claim.** The answer at h = 0 is the same for every path from h0 inside H **if and only if** there is a function Y(h) with X = Y(h) all along every such path.

*Proof.* If Y exists, the end value is Y(0). Conversely, let two paths reach the same h with X1 and X2. Follow both by one and the same path to 0. The ends agree by assumption; running that common path backwards gives X1 = X2. So X at h depends on h alone; call it Y(h). QED

**What it says.** Friction and stirring are part of the net. So Y is a rule that gives the averages of the net with friction and stirring h, for every h in H, without any sizes being taken in one by one: an ordinary closure. The other way round, any closure that is smooth in friction and stirring can be written as such a step by differentiating it, and is then blind to the filter.

**Hence two kinds of cut:**
- *Blind to the filter.* An ordinary closure in other clothes. The size-by-size step is then a way to solve it, not a source of physics. The published examples are the closures from chosen sets of diagrams; the first of these is our pair closure, the next ones are "the first dropped term" and "the three-swirl answer". All three have been judged under version 2, with their faults.
- *Not blind.* Its answer holds the filter's shape as a hidden choice. If the true answer is one number, two filters with answers a1 and a2 mean that one of them is wrong by at least |a1 - a2|/2.

**Limits.** All paths inside H are meant. A cut that agrees for two or three shapes only isn't covered. Folds, where a step has no unique continuation, aren't covered. The filter must act through friction and stirring. Nothing is said on how good a closure is.
**Known?** That the diagram closures are blind to the filter is published. I haven't searched for the converse; it is elementary and I claim no novelty.

## 4. What is left for version 5
By statement 1 a single cut can't be the source of the equation and also free of a hidden choice, unless it is an ordinary closure. Three doors remain:
- **(a) A row of cuts whose answers come together,** so that filter and cut become numerical limits like a grid. Published hope is thin (25% between orders in the chain model). *This is tested first, see lines.md: it is the cheapest way to learn that the idea is dead.*
- **(b) A blind cut that nobody has written down as a closure.** The step would then be a way to find closures: ask which F make (1) independent of the path. That is a demand with content, and could be asked together with the ride and with energy trio by trio.
- **(c) A filter that is physical.** Real viscosity lowered from large to small is one path without a new size. It is a natural choice, but I see nothing that forces it, and unstirred wall flow begins laminar there, as thin slices do.

**Shear.** It enters L whole, so the step is unchanged. A cut of our own to look at if (a) passes: keep the pair law in *every* uniform gradient G(t), and let each newcomer act on smaller swirls as a ride plus a gradient. Physical claim, which could be wrong: *a swirl of like size acts on another as a uniform gradient does.* The filter's shape will matter there too, by statement 1. PARKED.
