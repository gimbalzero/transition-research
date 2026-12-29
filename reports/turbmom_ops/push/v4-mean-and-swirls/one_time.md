# What do the exact equations fix about the lost exchange at one instant? (Solvor, 29 December 2026)
**Unjudged as a whole. The main step isn't mine:** Notburga's statement A, judged on 27 December (`../other-foundations/page.md`, `../../judge/push_exact_laws_pairs_derivation.md`). I asked the question before searching our own record, which already held most of the answer.

**Setting.** A finite net of waves. An ensemble of flows with mean U and spread C (second averages about U), C positive in every direction. Exactly

    dU/dt = F(U) - div C,     dC/dt = L[U]C + C L[U]^T + Q,     Q linear in the three-way averages T about U.

## Statement
**Given U and C at one instant, Q can be any symmetric exchange, free of divergence, that spends no quadratic invariant of the swirl-on-swirl term.** On nets of waves in a periodic box these are energy and helicity, no others found; so two numbers are fixed, and nothing else.

1. *Any T can be had at fixed U and C.* A symmetric T is a sum of a_i v_i v_i v_i. Add to a Gaussian independent skew parts along each v_i: value s with chance a_i/s^3, and a small steady shift that keeps the mean zero. Third average -> a_i, second average about a_i/s -> 0.
   Take the small second averages out of the Gaussian: C is kept exactly (possible since C is positive in every direction), and a_i can be adjusted to be exact. A negative a_i: turn v_i round.
2. *Which Q come out.* Phi is a linear condition on all Q exactly if u.Phi B(u,u) = 0 for every u, that is, if u.Phi u is kept by swirl on swirl. The attainable Q are all those that meet these conditions.
3. *How many.* [Counted](logs/invariants.log.txt) by `programs/invariants.py` on five nets of 26 to 56 waves, equal and unequal sides: 2 of 1378, 2080 and 6328 forms are kept, to rounding, and they are energy and helicity. That is a count on those nets, no proof for all.

*Averages over x instead of an ensemble:* for an ensemble that looks the same everywhere along x, spreading T over all shifts along x keeps U and C, so the statement holds within that class. One flow averaged over a finite length isn't covered.

## What it means for this version
- Following only U and C, no form of Q can be derived from the equations at one instant. Any form is a claim about **which ensembles occur**. "Q = 0" is one such claim; ours in section 3 of [page.md](page.md) was.
- Demands of symmetry (turns, shifts, mirror) say how a chosen Q must turn with U and C, not what it is.
- Steady U and C don't help: they ask Q = -(L C + C L^T), and that can be had wherever the energy and helicity balances hold.

## What it doesn't say
- That no claim can be right, or that U and C can't be enough for the ensembles that do occur. The statement is about all ensembles, most of them absurd: rare, violent events.
- Anything about history: what the flow has done before, two-time averages, the steadiness of T and of higher averages. All of these can fix more, and the last, taken whole, is the full problem.
- Infinitely many waves; walls (the judge's report on A has helicity kept there too; I count only periodic boxes).

## Proposal, for Ada
Version 4 as a theory of its own has nothing left to try that isn't a closure of Q. What it can bring to another version is its frame: a mean that varies in time and along every direction, with streaks and rolls in it, so that the claim has less to carry. The claim itself must come from outside: from the past of the flow (version 2) or from which state is likeliest (version 8).
