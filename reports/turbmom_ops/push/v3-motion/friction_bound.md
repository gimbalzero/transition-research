# What an exact motion must have near the wall to keep its friction (Wulfhere's argument, 29 December 2026)
**Judged** SOUND WITH LIMITS (Sigeburg, [report](../../judge/v3_friction_bound_derivation.md), whose wordings bind). The first form is in commit 564c950. Paper only; the least value is checked in `programs/check_bound.py`, the rest by hand, by the judge too. A textbook device, from memory; nothing claimed as new.

## Statement
**Setting.** Plane Couette flow, no slip, no flow through the walls, constant density and viscosity, no pressure gradient. A smooth motion, steady, repeating or chaotic, with averages over the wall and time that exist and don't drift. u is the speed along x from the lower wall, v the speed away from it. For 0 <= y <= d0

    <u²>^(1/2) <= M,   <v²>^(1/2) <= B y²,   and (3 nu/(2 B))^(1/3) <= d0.

Then the wall stress per density obeys **t <= 1.32 M B^(1/3) nu^(2/3).**
**Proof.** t = nu d<u>/dy - <u v> at every height. Average over 0 < y < d: t <= nu M/d + M B d²/3, least at d³ = 3 nu/(2 B).

## What it says
**Friction that doesn't fade, with M of the order of the walls' speed U, needs rms v / y² to reach at least the order Re² somewhere within about a viscous length of the wall, at both walls.** It is a necessary condition only, the same for steady, repeating and chaotic motion.
If B grows no faster than Re^a (and the layer above reaches far enough), C_f fades at least as Re^(-p), p >= (2 - a)/3: p >= 2/3 if B stays bounded. For a wall layer of thickness Re^(-1/2) under a roll of the gap's size, with the wall shear varying over the gap's size everywhere, a = 1/2 and p >= 1/2: an estimate for that layer, not for boundary layers in general.
A channel gives the same powers with M of the order of the bulk speed (the judge's check). Pipe: not checked. With flow through the walls it fails.

## What it doesn't say (I had written otherwise)
- That the *pattern along the wall* must become fine. B bounds v over the layer, not the wall's curvature; and a large B can come from large shear over long lengths as well as from fine pattern.
- That the net of such a motion must grow as a simulation's does.
- Whether motions that keep their friction exist.

## Decision (a judgement, not a consequence)
I don't build a solver to follow one upper family now. If it fades, that speaks for one family only; and I think it unlikely that a branch followed smoothly from low speed makes v grow so by itself. Published work comes first: exact motions with large and small rolls at once.
**Same day:** the guess in that sentence has a counterexample in a heated layer, which has no mean flow; I drew up a plan for shear flow and [withdrew it](plan_steady_shear.md). The decision stands, for the reasons given there.
