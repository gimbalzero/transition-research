**Signy: across the version 4 round.** Paths are under `reports/turbmom_ops/` (branch `claude/v4-mean-and-swirls`); `R/` = `push/v4-mean-and-swirls/round/`. No solver, no files written. Items marked "my hand" are mine alone and unjudged.

## 1. Recurring faults

**A. What the other swirls do is left out, or put in by hand, and the free choice sits there.**
- *Shown:* the edge forms A, B and C, balls (4.C) and span tension (5.1), as written, cannot change with the strength of swirl on swirl (`judge/v4_strength_test_derivation.md`). The same report says this kills no core.
- *Shown only as a gap:* the carried stamp has no rule for routes or merging (`R/cards/stamp.md`).
- *Looks alike:* cat's eyes need their vorticity resupplied (`R/prior_art/eyes.md`, shallow search).

**B. Nothing picks the turbulent state among those the conditions allow.** This is separate from A: the census keeps all of swirl on swirl and still has it.
- *Shown:* for the single matrix, steady identities cannot exclude laminar flow or mixtures (`theory_book/README.md` section 3; `R/prior_art/matrix.md`). The census's equal count differs from the time average on small systems (`judge/v4_strength_test_derivation.md`, finding 5).
- *One hand:* the vortex-wave arrays leave one function free (`R/prior_art/arrays.md`).
- *Looks alike:* kicks and drag (1.3) and paths (1.4), where the level may drop out (`R/exam/ingrun.md`).

**C. The rule is built from something a needed force cannot act on.** These are three different omissions that look alike.
- *Viscosity:* 5.1 and 5.2 fail laminar flow and the wall as written (`R/exam/ingrun.md`, `dagrun.md`, apart, not judged).
- *Rotation:* edge A and B (judged). Eyes and drift speed 2.2 fail it in the examiners' reading.
- *Pressure:* the stamp's claim P (`R/cards/stamp.md`) and the journeys (`R/exam/dagrun.md`). See question 1.

## 2. "What do the other swirls do to one swirl?" Not one statement

- **Edge** (`R/cards/edge.md`): unknown drag D, such that dv/dt = L[U]v + Dv has zero largest growth wherever momentum is carried. This is an average answer to a disturbance.
- **Stamp** (`R/cards/stamp.md`): U(y) = <U_home + G a>; strength = Var(U_home + G a) − merged part. The unknowns are where one bit of fluid was last at a wall, how long ago (a), how fast viscosity merges, and the pressure's part. This is about one particle's path.
- **Version 2** (`theory_book/README.md` section 1): 0 = L R + R L^H + N. The unknown is N, both the push and the drain, with no net energy.
- **Version 7:** I found nothing under "version 7", "Yrsa" or "kept and dropped" in the blackboard or lab book, so I cannot compare it.

The three have the same source, but none gives another as far as these files show. The blackboard reports that the answer to a nudge and the two-time average differ (section 4).

One link is real. The edge's damping is a plain loss that pays nobody. A plain loss as the whole exchange breaks the energy balance (`push/v4-mean-and-swirls/let_go.md`). "A sea that doesn't pay" is where version 2's form D failed (`theory_book/lab_book.md`, 29 December).

## 3. Pairs (neither is strong)

**Edge with kicks and own-wake drag (1.3, `R/seeds/ingvild.md`).**
- *It would state:* (L+D)R + R(L+D)^H + F = 0, with push F and drag D made by the same swirls, and U from momentum. 1.3 holds the push that the edge lacks.
- *But (my hand):* take a left eigenvector z of L+D with eigenvalue λ. Then 2 Re λ (z^H R z) = −z^H F z. A mode carrying energy can be exactly neutral only if nobody pushes it. So the pair loses the edge condition and becomes a pair closure.
- *Open:* D and F.
- *First demand:* slow large swirls carry small ones whole. `R/exam/dagrun.md` expects random kicks to spread them instead.
- *Against:* every known way of letting pairs ride costs an exact demand (`theory_book/README.md` section 4, judged).

**Balls (4.C) with the carried stamp.**
- *It would state:* fluid at y got its momentum by mixing within balls that contain y and lie wholly in the fluid. Strength is the scatter minus what viscosity merged.
- *What each holds:* balls give the reach the stamp lacks. The stamp gives the merging subtraction, the laminar test and the quantity carried under rotation, u − 2Ωy.
- *Open:* the count constant, the merging rate, the flux at a point, pressure.
- *First demand:* laminar flow, then −uv ∝ y³ at the wall.
- *Against:* the stamp grower tried mixing in balls and found weight and reach unforced (`R/cards/stamp.md`, F3). Questions 1 and 2 below also hit it.

## 4. Never tried

- **Starting from an exact statement about swirl on swirl,** such as slow carrying or the four-fifths law. The judge says a derivation must use that strength somewhere (`judge/v4_strength_test_derivation.md`). None of the three grown cards starts there.
- **The sudden-shear limit as a filter.** It is exact, needs no data, tests pressure, and is not among the demands in `theory_book/README.md` section 2.
- **A form of the edge that sees rotation.** Form C does, partly, and was never computed (`R/cards/edge.md`). Its size-local threshold still needs the damping.

## 5. Three questions

**1. Is momentum carried like a dye when shear is suddenly put on isotropic swirls?**
- *My hand, using the standard exact rapid-pressure result:* no. The dye flux starts growing at (2/3)kS. The momentum flux starts at (2/3 − 2/5)kS = (4/15)kS, a ratio of 2/5.
- *If a second hand agrees:* drop claim P as a general statement. Don't go looking for dye data to support it. Any pair or seed that carries momentum like a dye must carry pressure. Add this limit to the demands.
- *If not:* P stands and the data search stays worthwhile.
- *Limit:* this does not give the ratio in a steady wall flow. It shows that nothing general makes it 1.

**2. Can a ball rule tell Ω from −Ω at the same shear?**
- *My hand, slab version:* mixing u − 2Ωy completely frees mean energy (S² − 4Ω²)ℓ²/24, which is even in Ω. The linear equations are not even: motion uniform along the stream is stable or not according to the sign of 2Ω(2Ω − S).
- *If no forced way of counting breaks the evenness:* stop 4.C as a form, and the second pair with it.
- *If one does:* 4.C is worth growing.

**3. Is there any class of motion that the other swirls do not push, forced by symmetry?** It follows from the eigenvector line in section 3. An hour by hand on which trios can feed each class would settle it. I expect there is none, but have not checked.
- *If there is one:* the edge can be exact there, and it should be regrown on that class only.
- *If there is none:* drop "exactly neutral" for any mean plus drag with a push. Keep the edge only as a claim about a vanishing push, which must then be derived.
