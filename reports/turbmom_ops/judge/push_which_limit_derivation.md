# JUDGE REPORT, mode DERIVATION: `push/which-limit/page.md` at 2ea80f63 (Reglind, 28 December 2026)

# VERDICT: UNSOUND as worded in four places; the core survives
**Stands:** the ruler family, Q = R under stated demands, No-go II and III, "only takes", the entropy algebra, excluding one factor for the whole answer.
**Falls as printed:** "every least-change limit"; No-go I without "from W and R alone"; "the same trace for every ruler"; "the closure's own uncertainty".
**Main sentence:** earned only as "none of those tried".

## Rulings
**a. One matrix Q: SOUND for section 1's quadratic measure, UNSOUND as "every" [decides].**
- By hand and program: the nearest point after a step tends to -QΛW dt (miss 6e-2, 6e-3, 6e-4 as dt falls tenfold; four rulers).
- Least change of the answer, |dG|², gives dG = -ΛG R(s): no Q reproduces it. Scaling the whole answer is a least change too: in the R-measure's largest singular value it ties with the clip. The page itself puts it outside (*).
- [limits] *"They differ only where a cut direction isn't an axis of R"* is wrong for two cut directions. R = diag(1,4), both axes cut, N = [[1,.8],[.8,1]]: off-diagonal parts of m are .16, .16 (energy), .10, .40 (R).

**b. Q = R from relabelling, joining, small steps: SOUND WITH LIMITS, a conditional theorem.**
- Each step re-derived. Any φ continuous at 1 works, also with infinite slope there (own run, slow); a jump doesn't.
- [decides for its use] *What selects is "the repair uses only W and R", not relabelling.* With energy or F carried along as a tensor those rulers are covariant too (off 2e-15). The page says so for energy under "weakest point"; line 1 doesn't.

**c. The no-gos.**
- ***No-go I: algebra SOUND, statement UNSOUND as printed [decides].*** The page's own Q = F is a counterexample: covariant, idle, and continuous if the emptying motion is still pushed (F = diag(1,.3): .7860, .7998, .8000 at r = 1e-2, 1e-4, 1e-6). If F fades with r it fails (.6447).
- [limits] Unsaid: the emptying motion must keep a share K > 1 - a² of its memory. If it forgets, R is harmless too.
- It carries over to small steps (own run: strong motion .651 with R at every r; .733 with energy, as when alone).
- *No-go II: SOUND.* Needs idleness, not covariance. *No-go III: SOUND.* Needs idleness; "a few motions" as in the example suffices.
- ***The emptied motion is treated one-sidedly [limits].*** Two unrelated motions can't remember one past direction by a² = .64 and K = .9, however weak one is. So the input is wrong somewhere, and small energy doesn't say where. In a finite net over a finite time a motion weak *throughout* changes strong ones little: exact. That a *repair* must ignore a motion empty *now* is a closure demand. The exact flow meets both demands, since its averages need no repair. **The clash is between demands on a repair, not in the physics.**
- [limits] *"Every α < 1 passes"* holds beyond the example while the normalized state stays bounded, as in small steps (by hand, and run with tilting axes). **In one large step it can fail:** with K = r^-.6 the weak W still vanishes, yet at α = .8 the strong motion falls to .35, .23, .16, .11.

**d. "Only takes" gives Q = cR: SOUND inside (*),** if asked for every cut direction. xy^H + yx^H has a negative direction unless x and y are parallel. A preference, as the page says. That energy raises directions was already judged.

**e. Relative entropy.**
- *Algebra of Q = F: SOUND* (m = FΛ is the minimiser; 2000 allowed variations, none lower).
- *As a reason: UNSOUND [decides for 4A].* The cost belongs to one drift of one process; (*) gives each birth its own. A process with births F never breaks the limit. No process behind our closure is known, and one wide family is excluded (`push_inner_limit_derivation.md`). So "the statistics behind the closure ask for" it isn't earned.
- *4B: SOUND WITH LIMITS as algebra.* No limit needed; F/2R is right. It gives up the exact first slope, unsaid there. The harm by slow carrying and "F goes to cR" are scalings for larger partners.

**f. Candidate 5 and the trace.**
- *5B and the three-way clash: SOUND,* for R > 0 and C = G R(s); textbook.
- ***"Same trace for every ruler": UNSOUND [decides].*** True for a *given* cut direction; at age zero the ruler chooses that direction. R = [[1,.6],[.6,.5]], X + F = diag(1,-1): 2.24 (energy), 2.40 (R^½), 2.50 (R), each the page's formula with its *own* v. In 98 random cases energy gives .54 to 1.00 of the R value, median .97 to .98. The size of the damage is chosen too.

**g. Scaling the whole answer: SOUND.** Unrelated systems stay unrelated: exact. The coupling replays (.56). It excludes one factor for a whole net, not a factor per unrelated block, and gives no size inside one flow.

**h. Table and advice.**

| Demand | what it is | page's row |
|---|---|---|
| Independent systems | exact; a closure must have it | right |
| Relabelling | exact with *all* tensors carried along; "without energy" is a preference | energy's "no" needs that condition |
| Only takes | preference, not exact | right |
| Empty motion harmless | exact for motions weak throughout; for a repair, a closure demand | F: yes if still pushed, no if F fades with r; R^α: bounded states |
| Idle where not needed | closure demand | **missing** |
| W and R only; quadratic measure | preferences | **missing** |

- *Several rulers as a sensitivity check: SOUND.* The end of memory is already judged to depend on the cap.
- ***"The closure's own uncertainty": UNSOUND [decides].*** α = 0, ½, 1 bounds nothing: in 80 random cut states Q = F lay outside their range in 71, R^¼ in 1, R^¾ in 3. It leaves out all else the closure assumes. It may not serve as an error limit or excuse a miss.

**Smaller.** [limits] "Brings you closer to the truth" needs the exact R(t) and a quadratic norm. [minor] `rulers.log` block 5 finds no dependence on the norm, `norms.log` up to 2.4%; the page doesn't mention the first. I find up to 1%, so it is real. [minor] `norms.py` reads a private scratch path. [minor] "None fitted" is true, but Q is a free choice.

## Is the main sentence earned?
"Nothing I tried forces one limit": **yes.** "None is forced" (book entry): **only as "by none of the demands tried".** No argument covers every possible demand; walls and infinitely many motions weren't used.

## May be said
"If change is measured by a quadratic ruler Q on the present side, the limit in small steps is dG/dt = (L - h - QΛ)G. None of the demands tried forces Q. Using only W and R, relabelling with independent systems gives the R-measure; so does 'only takes'. Such a limit can't also let a motion that empties, but still remembers, fade from the others. That is a clash between demands on the repair, not in the fluid. Scaling a whole net by one factor breaks the independence of unrelated systems. What depends on the ruler should be shown for several."

## May not be said
That every least-change limit has this form; that no limit at all can be covariant, idle and continuous; that the physics contradicts itself; that relabelling alone selects R; that the first slope's damage is the same for every ruler; that every α < 1 is harmless in a large step; that the closure's statistics ask for Q = F; that α = 0, ½, 1 gives an uncertainty; that nothing can force a limit.

## Not checked
Any flow or solved state; walls; infinitely many motions; the cited papers, and Mirsky beyond memory; the archive search; F of a real net. My cases are small, real, made up. Both author programs replayed identically from copies (`norms.py` with its path changed); `verify_logs.py` can't take .txt. No closed file opened, nothing refused, repository unchanged. Programs: `own.py`, `own2.py`, logs beside this.
