# Lines: the examiner of memory (Oddny, 29 December 2026)
**REPLACED by [memory2_lines.md](memory2_lines.md).** Gate: NOT READY (Steinvor, `judge/v9_examiner_of_memory_gate.md`): the kick below has two values up to 64% apart, some nets are ambiguous, marks are tied. Nothing was programmed or run from this page.
**A plan. Nothing is programmed or run before a gate judge has read it.** Ada's yes 19:21 UTC, 10 core hours. Our record: [memory_record.md](memory_record.md); why: [next_step.md](next_step.md).

**Question.** On small nets of real waves, how far off is the pair closure's settled answer to a push, trio by trio, and which kind of trio is worst?
**What it can't answer:** anything about many partners (there pairs are exact for random couplings), a flow, walls, or carrying: answers here are *at fixed places*, on a net with an edge and no carried fluid.

## 1. The flow
Six half waves that are the edges of a tetrahedron, so four trios, each wave in two of them. Each wave has two spins; couplings are the exact ones of the Euler equations with pressure, for these waves and no others. Loss nu k². White stirring that alone would hold wave k at energy F_k a spin.

    du_a/dt = sum_bd B_abd u_b* u_d* - nu k_a² u_a + stirring

**The closure in the form that belongs to this net (Ada's first point):** the direct-interaction equations of *these cut equations*, partners outside the net absent from the start. They read answers at fixed places, take no carrying out, and so meet no choice between readings (`judge/push_kaneda_cut_net_derivation.md` on `claude/upbeat-ptolemy-prz23u`; that trouble is Kaneda's form's). Only this closure is examined.

## 2. "Memory", said exactly
The stirring is given a small *joined kick* on one trio t: three kicks that come together, so that  d<u_i u_j u_k>/dt gains eps  and no average of one or two swirls gains anything directly. In the law of chances that is a fixed term, - eps d_i d_j d_k p.

    memory of trio t:   m_t = d< u_i u_j u_k > / d eps ,  settled, everything else free to answer.

- *Exact:* one linear solve with the settled p. No noise.
- *Pair closure:* eps enters its trio equation beside its own source; without feedback m_t is the area of G_i G_j G_k; *with* feedback energies and answers move too. **The number compared is the one with feedback,** since the exact one has it; the bare area is shown beside it.
- *Why this one:* it is the quantity in which Eydis found a form wrong with every energy right; it needs no flow lifetimes and no two-time average, both of which misled here before. *Free choice, listed:* steady rather than in time; kick rather than a change of coupling.
- Each trio has eight spin combinations. m_t is a small table; compared are its entry for the spins in which the kick is given, for all eight, and the mean over them.

## 3. The kinds of trio, named now (Ada's second point)
| Mark | Physics | Said to be so when |
|---|---|---|
| size | like-sized / one long partner | longest over shortest wave number under 2 / 2 or more |
| stirred | all legs stirred / one or more unstirred | F_k > 0 or = 0 |
| loss | even / one lossy leg | largest over smallest nu k² under 4 / 4 or more |
| carrier | none / one leg carries the others | energy of the longest wave under 3 times the others' mean / 3 or more, *by the exact energies* |
| mean shear | off in this plan | on: a second plan, since shear turns waves and a fixed net then has no settled state |

"Size" and "loss" go together with viscosity alone. To part them, one net has its losses set by hand (equal), and is marked as such.
**Nets.** T1: edges of (0,0,0), (1,0,0), (0,1,0), (0,0,1), like-sized. T2: edges of (0,0,0), (1,0,0), (1,2,0), (0,1,3), with ratios up to about 3.3. Each with stirring *even* (all F = 1), *long* (only the two longest waves, F = 3), *holes* (two unstirred waves that share no trio, others 1). T2 also with equal losses. That is seven nets, 28 trios.
**Exchange** R = (sum of squared couplings to a wave, mean) x theta* / (mean loss)² = 1, 2, 4, 8, turned by nu alone.

## 4. When a number counts
- **Exact side settled:** from rung M - 2 to M and M - 1 to M no m_t moves by 2% or more, and two rulers (.6 and 1 times the largest F) agree within 2% at that M. Rungs to 9, to 10 if it fits. Nothing unsettled is compared.
- **Checked by random paths** on T1 *holes* at R = 2: energies within 1%, one m_t within 5% (kicks with a finite eps, same random numbers with and without, eps halved).
- **Closure side:** step halved and range doubled move no m_t by 1%; two eps agree; started from no exchange, from the exact energies and from three times them. Different answers are all reported. *With unstirred waves:* any answer before its nudge, or an energy balance off by over 1e-3, and that net's closure numbers aren't used.
- *Sum rule on the exact side:* energies from the solve obey sum nu k²(E - F) = 0 to rounding; a kick changes no energy at first order at R -> 0.

## 5. Readings, fixed now
r = closure's m_t over the exact one (mean over spins). Every trio, net and R is shown, and every row that applies.

| For each kind, at each R with at least 4 settled trios of it | Verdict |
|---|---|
| r within .9 to 1.1 for all of them | pairs' memory is **right** for that kind there |
| r beyond .8 or 1.25 on the *same* side for at least three quarters | **wrong** for that kind there, too short or too long |
| else | can't tell |

*Two marks that always come together on these nets are named together, never apart.*

| What each outcome changes |
|---|
| right for every kind at every settled R: memory isn't the pair closure's gap on small nets; versions 2 and 7 are told to stop mending it there, and version 9 stops this line |
| wrong for a kind: versions 2 and 7 get the kind, the side and the exact numbers as a *test*. **No number found here may set, choose or mend anything in a form (Ada's third point);** a mend must come from the equations and then meet these numbers |
| settled at R = 8 nowhere: strong exchange stays unexamined, and I say so instead of reading R = 4 as if it were |
| can't tell for most kinds: one more set of nets with new shapes, lines first, or stop |

**Budget:** 10 core hours, exact side first at R = 2 and 8 for T1 *holes* (the hardest and the easiest question first). If R = 8 won't settle there, the plan goes on at 1, 2, 4 and says so.
**My guess:** right within 10% at R = 1; at R = 4 too long for trios with an unstirred leg, right for the others.
**Free choices:** the two shapes, the stirrings, R, the bounds of the marks, 2%, 10%, 25%, three quarters, the kick. None changed after a number.
**Size:** functions whose waves sum to zero: 6991 by rung 6, 219,562 by rung 9, 617,194 by rung 10 (`memory_count.py.txt`).
