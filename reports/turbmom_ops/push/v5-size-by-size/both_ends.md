# Both ends right, from the large side: no form, and what stops it (Marit, 30 December 2026)
Rivals' round `push/both-ends/brief.md` (e9d3a257, branch `claude/upbeat-ptolemy-prz23u`). **Result: "no form".** By hand, unjudged. No equation is pushed, none is held back. Pages and branches of the two rivals not read. Used: the brief, its gate, `weight.md` of version 9 (allowed by the brief), our record.

## 1. In words
Seen from a large swirl, the trio is one body: the swirl acts on all three legs together and they answer together. Going to like sizes, *that never lets up:* the first correction beyond pairs asks that **no** partner, of any size, is a stranger to a trio in the ring it closes with it. The only thing that has made averages safe so far, a real process with strangers in it, needs just such strangers.
**Claim, which could be wrong:** *among real processes made of copies with fixed ties, the first correction beyond pairs is exact only if the copies don't mix, and then each copy is the flow itself.* So demand E7 can't be had from such a process together with E6.

## 2. The way from the large side
| Step | What it asks | What it does to strangers |
|---|---|---|
| Endless partner (E1) | the three legs meet the same draw of it | a ride given from outside, shared by all copies: no harm |
| Very large partner (E5) | order s² with the exact coefficient: the trio and its neighbours, joined by the partner, must close | copies may be mixed only within a group that shares its large swirls. Known: `push/followed-swirls/` T1, form A; the energy account then forces a family tree |
| Partner of like size (E6) | the same closing, with the trio's own swirls as each other's partners | large and small no longer differ: *every* swirl must be shared by the group. Section 3 |
| Very small partner (E4) | a common loss; rings fade as s^-4 | strangers would do here, and only here |

So there is no size at which one could start to use strangers and keep E6. That is what "like-sized partners" do, in words: **they close rings, and a ring counts whole or not at all.**

## 3. What stops it
**Setting.** N copies of all swirls. Trio t = (k, p, q) ties them by a real table phi^t_abc, *which may differ from trio to trio*, the same in all three equations (energy: E2). Each leg loses at the right rate: sum over b, c of phi_abc phi_dbc = 1 if a = d, else 0. The first correction beyond pairs is then the exact one, except that each ring of four trios on six swirls carries the weight

    w = (1/N) sum X_abcd Y_abcd ,     X = sum_e phi_abe phi_ecd ,   Y the same with the four outer swirls joined the other way,

|X|² = |Y|² = N, so w <= 1, and w = 1 only if X = Y. **E6 asks w = 1 for every ring,** as the energies are free and each ring brings its own product of them.

**Known already** (`push/rings/inventor/card.md`, candidate 3, by hand; near it `push/system-behind/` section 1): with *one* table for all trios, X = Y makes phi an associative product, and the copies separate. That card left two things open. Both close:

**(a) The loophole: ordered products.** Matrices with phi ~ trace(abc) also give w = 1 for a ring, if its four trios are ordered to fit. *But four waves can be joined in three ways,* 12|34, 23|41 and 13|24, and E6 needs all three equal. A cyclic order of four things has only four neighbouring pairs: 1234 allows the first two ways, 1324 the last two, 1243 the first and third. **No order allows all three.** So with ordered products at least a part of the rings is lost, whatever the rule for ordering.

**(b) Tables that differ from trio to trio.** Write x y for the product V_k x V_p -> V_(k+p) that phi gives; V_k is the N-dimensional space of the copies of wave k. *Assumed:* no wave zero turns up between, true for waves in general position.
1. All three joinings equal means: (z x) y = (z y) x whenever both are defined.
2. For x in V_p, y in V_(-p) let D_xy z = (z x) y, which leads V_k back into itself. By 1 any two such D commute, and the transpose of a D is a D. So V_k splits into sectors in which each D is a number: D_xy z = c(x,y) z.
3. In a sector, < z x, z' y > = < z, z' > c(x, y*). So for z' at right angles to z: (z x) z'* = 0, while (z x) z* isn't zero.
4. z x lies in one sector too, with the numbers of z: ((z x) a) b = ((z a) b) x. By 3, used on z x: the size of (z x) z'* is the same for all z' of one sector and one length. With 3 this is a contradiction unless **each sector has one dimension.**
5. If z had partners x1 and x2 at right angles in V_p, z x1 and z x2 would lie in one sector, at right angles: not possible in one dimension. So each z has exactly one partner in each V_p.
6. Hence the copies fall apart into N nets, each with all trios at full strength up to a phase, and w = 1 makes those phases a renaming of the waves (for signs: `push/no-go/perdita/reply.md`, section 3). **Each copy is the exact flow. Nothing is averaged.**

**Check** (`programs/ring_weight.py.txt`): separate copies, also in turned axes, w = 1.000000 with X = Y to 2e-16; random symmetric tables with the right loss: N = 3 .48, N = 8 .29, N = 16 .18. (N = 2: 1.000000; there every normalised table is a pair of separate copies.) It checks the setting, not steps 1 to 6.

## 4. Other ways I looked at, and why none is handed in
| Way | Where it stops |
|---|---|
| Averages of two, three, four, the fourth dying at its own losses: E1 to E6 by build | E7: goes negative (`rival-two-accounts`, judged). The desk's own control |
| Trio whole in a common sea, average last (forms C, D, N) | E7, or no answer at strong exchange (`birth-by-birth`, `sea-first`, `trio-in-sea`) |
| Largest swirls held, the rest strangers (my form H) | E6: rings without a held swirl are lost; with all trios covered it is the flow |
| My step with larger courses given ([carried_form_repair.md](carried_form_repair.md)) | needs functions of whole courses; no equation for averages |
| Each trio with one partner solved exactly, partners added up | E1 fails for a ride split over many waves (`one-partner`, judged); no proof of E7 |
| Restarting trios from strangers | needs an age: a number |
I made no new trial of my own out of these. A mixture that weighs them by size would need a border or a weight, which the brief rules out.

## 5. What isn't stopped
- **Forms without a process behind them.** E7 may hold for them; nobody has a proof for one. Section 3 says only that the usual proof isn't to be had.
- *Ties that change in time,* and limits N -> infinity where w only tends to 1. Not covered.
- *Ties that act on a swirl's direction or height as well as its copy.* Not covered.
- *E4 and E5 without E6.* E5 needs whole rings with a very large member; mixing within families that share large swirls allows that (step 2 of section 2), at the price of following them.
- Waves in line or that add to zero: assumed away in (b).

## 6. Choices
| Choice | Forced by |
|---|---|
| Looking for E7 through a real process | nothing; it is the only proof of E7 on our record |
| Real, fixed ties, one number of copies for all waves | nothing: the scope |
| Every ring at weight 1 | E6 at free energies |

**The three cases by hand and the cost count** belong to an equation; there is none. **Compute used:** seconds. **Attempts:** one, no repair.
**For the judge:** (b), steps 3 to 5, is where I'd look first.
