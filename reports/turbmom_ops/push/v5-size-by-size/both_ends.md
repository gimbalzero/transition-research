# Both ends right, from the large side: no form, and what stops it (Marit, 30 December 2026)
Rivals' round `push/both-ends/brief.md` (e9d3a257, branch `claude/upbeat-ptolemy-prz23u`). **Result: "no form". JUDGED: SOUND WITH LIMITS** (Ingileif, [report](../../judge/push_both_ends_marit_derivation.md), whose wordings bind); corrected here, first version in commit 9b9cc203. By hand. No equation is pushed, none is held back. Pages and branches of the two rivals not read. Used: the brief, its gate, `weight.md` of version 9 (allowed by the brief), our record.

## 1. In words
Seen from a large swirl, the trio is one body: the swirl acts on all three legs together and they answer together. Going to like sizes, *that never lets up:* the first correction beyond pairs asks that **no** partner, of any size, is a stranger to a trio in the ring it closes with it. One known way to make averages safe, a real process with strangers in it, needs just such strangers.
**What stands (judge's words):** "Take finitely many copies of all swirls, of equal energy, tied trio by trio by fixed tables that act on the copy number only. If the first correction beyond pairs is to be exact whatever the energies, the copies don't mix: after a turn each is the flow itself." *And:* "So in this class no mixing of copies, at any size of partner, keeps that correction exact."
**Withdrawn:** that E6 and E7 can't be had together from such a process. Separate copies have both. What is out is a process that *mixes* copies, thus one that saves anything over the flow. Nothing is shown at real strength.

## 2. The way from the large side
| Step | What it asks | What it does to strangers |
|---|---|---|
| Endless partner (E1) | the three legs meet the same draw of it | a ride given from outside, shared by all copies: no harm |
| Very large partner (E5) | order s² with the exact coefficient: the trio and its neighbours, joined by the partner, must close | ~~mixing only within a group that shares its large swirls; a family tree is forced~~ **Withdrawn:** the page I cited is ruled unsound there, and its T1 is about uniform carrying, not order s². What E5 alone asks isn't shown |
| Partner of like size (E6) | the same closing, with the trio's own swirls as each other's partners | large and small no longer differ: *every* swirl must be shared by the group. Section 3 |
| Very small partner (E4) | a common loss; rings fade as s^-4 | strangers would do here, and only here |

So there is no size at which one could start to use strangers and keep E6 *exactly*, in this class. If only partners s times smaller are strangers, what is lost falls as s^-4; how small an error can be had isn't treated. That is what "like-sized partners" do, in words: **they close rings, and a ring counts whole or not at all.**

## 3. What stops it
**Setting.** N copies of all swirls. Trio t = (k, p, q) ties them by a real table phi^t_abc, *which may differ from trio to trio*, the same in all three equations (energy: E2). Each leg loses at the right rate: sum over b, c of phi_abc phi_dbc = 1 if a = d, else 0. The first correction beyond pairs is then the exact one, except that each ring of four trios on six swirls carries the weight

    w = (1/N) sum X_abcd Y_abcd ,     X = sum_e phi_abe phi_ecd ,   Y the same with the four outer swirls joined the other way,

|X|² = |Y|² = N, so w <= 1, and w = 1 only if X = Y. **E6 asks w = 1 for every ring if it is to hold for any energies:** the part with all three inner swirls entering by their energies belongs to one ring only (or to it and its mirror image, and w <= 1). For one given spectrum it doesn't follow, since rings have both signs.

**Known already** (`push/rings/inventor/card.md`, candidate 3, by hand; near it `push/system-behind/` section 1): with *one* table for all trios, X = Y makes phi an associative product, and the copies separate. The card is by hand and unjudged. It left open a loophole, tables that differ from trio to trio, and sums over ordered rings that close. The first two are answered here; the third isn't:

**(a) The loophole: ordered products.** Matrices with phi ~ trace(abc) also give w = 1 for a ring, if its four trios are ordered to fit. *But four waves can be joined in three ways,* 12|34, 23|41 and 13|24, and E6 needs all three equal. A cyclic order of four things has only four neighbouring pairs: 1234 allows the first two ways, 1324 the last two, 1243 the first and third. **No order allows all three.** So with ordered products at least a part of the rings is lost, whatever the rule for ordering.

**(b) Tables that differ from trio to trio.** Write x y for the product V_k x V_p -> V_(k+p) that phi gives; V_k is the N-dimensional space of the copies of wave k. *Assumed:* a full set of waves, inner waves not zero, no coupled pair in line. On badly cut nets copies separate but needn't be the flow. Steps 2, 4 and 5 are as mended by the judge.
1. All three joinings equal means: (z x) y = (z y) x whenever both are defined.
2. For x in V_p, y in V_(-p) let D_xy z = (z x) y, which leads V_k back into itself. By 1 two such D with different p commute; with the same p, write V_p by products x1 x2 with p = p1 + p2: then D is a product of D's for p1 and p2, and another split commutes with these. The transpose of a D is a D. So V_k splits into *complex* sectors in which each D is a number: D_xy z = c(x,y) z. (Real tables can give a D that turns two copies into each other.)
3. In a sector, < z x, z' y > = < z, z' > c(x, y*). So for z' at right angles to z: (z x) z'* = 0, while (z x) z* isn't zero.
4. z x lies in one sector too, with the numbers of z: ((z x) a) b = ((z a) b) x. The z'* of one sector lie in one sector too. By 3, used on z'* with z x as its partner: the size of (z x) z'* is the same for all z' of one sector and one length. With 3 this is a contradiction unless **each sector has one dimension.**
5. x -> z x takes V_p into one sector, thus into one dimension. So all but one direction of V_p gives zero, and each z has exactly one partner there.
6. Hence the copies fall apart into N nets, each with all trios at full strength up to a phase, and w = 1 makes those phases a renaming of the waves (for signs: `push/no-go/perdita/reply.md`, section 3; phases were its open point, and w = 1 gives the rule missing there; the judge checked two plane boxes). **After a complex turn, each copy is the exact flow. Nothing is averaged.**

**Check** (`programs/ring_weight.py.txt`): separate copies, also in turned axes, w = 1.000000 with X = Y to 2e-16; random symmetric tables with the right loss: N = 3 .48, N = 8 .29, N = 16 .18. ~~(N = 2: every normalised table is a pair of separate copies.)~~ *False:* x³ - 3xy² has w = 0; my program showed one draw, and of 300 draws 109 give 0 (judge). It checks the setting, not steps 1 to 6. The judge pushed w up from random starts on a net of 7 trios with a table each: all 17 that reached w = 1 were separate copies.

## 4. Other ways I looked at, and why none is handed in
| Way | Where it stops |
|---|---|
| Averages of two, three, four, the fourth dying at its own losses: E1 to E6 by build | E7: goes negative (`rival-two-accounts`, judged). The desk's own control |
| Trio whole in a common sea, average last (forms C, D, N) | E7, or no answer at strong exchange (`birth-by-birth`, `sea-first`, `trio-in-sea`) |
| Largest swirls held, the rest strangers (my form H) | E6: rings without a held swirl are lost; with all trios covered it is the flow |
| My step with larger courses given ([carried_form_repair.md](carried_form_repair.md)) | needs functions of whole courses; no equation for averages |
| Each trio with one partner solved exactly, partners added up | E1 fails for a ride split over many waves (`one-partner`, judged); no proof of E7 |
| **Positive energies proved without a process:** F1 (`rings/inventor/card.md`, unjudged) and F4 (`rings/claims.md`, judged claim 5), rings at full weight | every swirl must be fed and have a loss; averages of three and four can go impossible in time; F1 is dead by its own lines. I had left this road out |
| Restarting trios from strangers | needs an age: a number |
I made no new trial of my own out of these. A mixture that weighs them by size would need a border or a weight, which the brief rules out.

## 5. What isn't stopped
1. **Real processes that aren't tied copies:** random forcing with a memory of its own (the record has one behind Kaneda's theory), or random parts inside the copies. *The widest hole.*
2. Copies tied on paths (`push/system-behind/`, section 2), or by more than one trio at a time.
3. Ties or weights that depend on the state or the energies; unequal energies among copies; ties that change in time; ties that act on direction, spin or height.
4. N -> infinity, where w might only tend to 1.
5. E6 for one spectrum only, or nearly met; E5 without E6.
6. Nets cut so badly that few foursomes are whole.
7. Forms without a process, with another proof of E7 or none.

## 6. Choices
| Choice | Forced by |
|---|---|
| Looking for E7 through a real process | nothing. ~~The only proof on our record~~ |
| Real, fixed ties, blind to direction and spin, one trio at a time, at fixed places; equal energies and weights of copies; no random part inside a copy; finite N; a full set of waves | nothing: limits of what is shown |
| One number of copies for all waves; the loss right on every leg | the pair part and energy of a trio |
| Every ring at weight 1 | E6 read exactly and for all energies |

**The three cases by hand and the cost count** belong to an equation; there is none. **Compute used:** seconds. **Attempts:** one, no repair.
