# The door left open: what one part of a flow must tell another (Oddny, 29 December 2026)
**HINT, one hand, by hand only; no program, unjudged. Not part of what the judge of 25c2b99 reads.**

**Idea.** Cut the flow in two, L and R, and write the chances as p(u_L, u_R) = sum over k <= r of f_k(u_L) g_k(u_R). The rank r is a numerical limit: raise it until the answer stops moving. Cost grows as the number of parts times about r³, no longer as a power of the whole. The published route for Hopf's equation (Burgers) is of this family (page, section 1).
**Question.** Does r stay small as the flow gets longer?

**By hand, on a Gaussian,** where all is known (Mehler's formula). Let L and R share K pairs of matched directions with correlations s_1..s_K. Then the weights of the terms are products s_1^m1 ... s_K^mK. With all s equal, the terms that carry most of the squared weight have m = sum m_i near K s²/(1 - s²), and

    r is about (m + K choose K):    s = .7 -> about 4^K,     s = .9 -> about 13^K.

- **Good:** K counts what is shared across the cut. Once L and R are longer than the reach of the swirls, r stops growing with length.
- **Bad:** viscosity makes a flow smooth, so the two sides of a cut nearly agree over every patch of the smallest swirls' size. K is about the *area of the cut* over that size squared. For the channel at Re_tau 80, a cut 160 wall units high and 100 wide, smallest size 15 (my guess): K about 70, so r about 1e42 at s = .7. It grows again with speed.

**So a chain with one cut at a time is out of reach too,** if a flow's chances need about the rank of a Gaussian with the same correlations, *and* if averages need the whole squared weight. The first is a guess, the second is the weak point: the mean flow may need far less. The same doubt hangs over the count by quanta.

**What isn't hit.** A net in which each small patch talks only to its neighbours, with a small rank on each link. Its cost is small per link, but nobody can add such a net up exactly in two or three directions; it is sampled. And "patches talk only to neighbours" is the statement that far parts are independent once what lies between is known. *That is a physical claim in words that could be wrong,* pressure being the first suspect, since it reaches far at once. It comes near version 8's ground (least information beyond local laws), so Eydis is asked before anything is built.

**Before any program**
1. What the judge says of the count by quanta: the same loophole decides both.
2. The smallest test that would decide: how the rank needed *for the mean flow alone*, not for p, grows with the number of waves, on systems small enough to solve. If it stays level, version 9 has a road; if it grows by a factor per wave, it has none.
3. How that rank is found without a run of the flow: from the law itself (what the mean's own answer to a nudge can reach), or not at all. If only runs can supply it, it is learning from data, and closed.

---
# Two steps further, by hand (same day; unjudged, no program)
## A. Why energy is made at the cut, and a cut that shouldn't make any
Swirl on swirl keeps energy because A commutes with E = sum u². After cutting by quanta it doesn't, and the fault grows with the exchange c.
- *Repair one, dead by hand:* replace PAP by the part of it that commutes with PEP. Cut by quanta and E both respect every turning of u-space, so levels of PEP carry a number of angular waves l; levels with different l don't coincide in general, and A only links l with l +- 1. The commuting part of PAP is then nothing: no exchange left.
- *Repair two:* cut by **direction**: keep angular waves up to l <= Q, and one and the same finite set of functions of the size r for every l. Swirl on swirl is r times a turning, so A' = R x (cut turning) commutes with E' = R² x 1 **exactly**, whatever c. The losses become b' = PbP. While r is uncut,

      energy law:  d<E'>/dt = 2 sum_i nu_i ( theta <[b'_i, b'_i*]> - <u'_i²> ),     u'_i = P u_i P.

  *Whatever energy the cut makes or loses sits in the agitation and the losses; none is proportional to c.* Rho stays positive, since b' is only another loss operator. Cutting r as well adds a fault at the largest sizes, again in the losses only.
- **PARKED, not tested.** It would turn the "no" to the first question into a possible "nearly". It doesn't touch the size, so it isn't the next run. *Page, claim 3, stands as worded: not exact for both.*

## B. The mean flow alone: small, but who finds it?
Start from the fluid at rest and watch only the mean, <u_1>(t). Let G be the backward law. All its time derivatives at the start are averages over *rest*, <G^k u_1>, a measure the fluid itself fixes; nothing is measured. From 2K of them follows a chain of K numbers that carries the mean on: a law for the mean alone, K steps deep, K a numerical limit.
- **Small:** K numbers, not 3^n. So the count on the page doesn't close this.
- **The price has moved:** G^k u_1 is a polynomial of degree up to k + 1 in all n waves. Its average over rest is the sum of all ways in which k meetings can close up. That is the series in the number of meetings, summed about rest. Our record has it as F3 (`push/other-foundations/page.md`, "the whole series, sampled"), and version 7 has the same chain as Mori's continued fraction. *This is where three versions meet; it isn't a new object.*
- **What is against it:** turbulence stands E/theta above rest, about 1e16 for water. Each step of the chain is exact in theta, but nothing says it settles before K has grown with E/theta or with the time the flow needs to become turbulent times its fastest rate.
- **Forced or chosen?** Start (rest) and measure (rest) are forced. K is a numerical limit *if* it settles.

**So the smallest question that decides:** on three to nine waves, how does the K needed for 1% in the settled mean grow with E/theta, and with the number of waves? Level or slow in both: a road, and versions 2 and 7 should hear of it. Growing like E/theta: closed for real fluids by counting. Lines come before any program, and after the judge's word on the page.

---
# C. The chain test (29 December 2026; SCREEN)
**JUDGED: NOT UPHELD (Asta, [report](../../judge/v9_chain_about_rest_audit.md), whose wordings bind).** The numbers and references hold and the line was met as written. *What I made of it was wrong.* F turned two knobs at once: distance from rest, and strength of exchange c²F, which goes as speed squared. **May be said:** "On one trio (losses 5, 1, 1), with c = 1 and theta = 1, the two-sided Pade chain built from derivatives at rest does not hold either stirred energy within 1% for any K up to 28 at F = 32; by the lines set beforehand that row reads closed. With weaker exchange the same chain converges quickly at F = 32 and 256, so the failure is not set by E/theta alone; the run does not say what happens for a real fluid." **Struck:** "short only near rest", "30 times rest's energy" (the settled energy is about 11 times), the comparison with water, and everything said of versions 2 and 7: neither F3 nor Mori's chain is this chain. Section D has the two knobs apart. The rest of C is kept as judged.
Lines: [chain_lines.md](chain_lines.md), pushed at f02be00 before the program. `chain.py.txt`, `chain.log.txt`; references `chain_ref`.
**By the lines: CLOSED.** At F = 32 neither energy stays within 1% for any K up to 28.

| F (E/theta) | least K for 1%, stirred wave | least K for 1%, fed wave | miss of the fed wave at K = 10 / 20 / 28 |
|---|---|---|---|
| 2 | 7 | 6 | .03 / .0006 / .00007 % |
| 4 | 3 | 13 | .9 / .014 / .0005 % |
| 8 | 6 | none to 28 | 10 / 3 / 8 % |
| 16 | 20 | none to 28 | about 60 / 47 / 42 % |
| 32 | none to 28 | none to 28 | about 90 / 90 / 89 % |

- Control c = 0 exact at K = 1. The chain is worked out in whole numbers, so rounding plays no part (stricter than the 30 against 50 digits of the lines).
- *Slip:* the first references at F = 16 and 32 missed the .2% rule, so those rows didn't count. They were redone with more rungs (98 to 100) before the verdict was read. The first log is kept.
- **The chain isn't steady:** single links throw the answer far off and the next brings it back. So "K1" jumps about; the last column says more.
- **What it means.** The mean's law is short only near rest. By 30 times rest's energy, 56 exact time derivatives don't give the answer. Water stands at about 1e16.
- **What it doesn't mean.** One trio, one kind of chain (Pade from the first derivatives), start and measure at rest. A chain from another start, or one that looks at finite times instead of derivatives, isn't hit. But another start has to be *forced*, and what turbulence starts from is what we are looking for.

**For versions 2 and 7 (told to Ada):** a series in the number of meetings reckoned from rest, or Mori's chain with rest as its measure, meets this wall.

## Next idea in this field
Everything here failed for one reason: it starts at rest, and turbulence is far from rest. **What start do the equations themselves offer?** The law of chances has a scaling: if u -> a u and t -> t/a, the exchange term keeps its form and only loss and agitation change. So the fixed point at *vanishing* loss, reckoned per unit of energy passed on, might be a start that needs no number. *First question, on paper:* does the lossless law with a stirring at one end and a sink at the other have one fixed point as loss goes to zero, and is it the same whatever the sink? If the sink's form matters, this too is a choice, and the idea stops.

---
# D. The two knobs apart (after the judge, so a map and no test)
`chain_two_knobs`, 28 links, losses and trio as before; least K for 1%, stirred / fed wave. Rows whose reference isn't good to .2% are left out. The judge had run four of these cells first; mine agree.

| exchange c²F | F = 2 to 4 | F = 16 | F = 32 to 64 | F = 128 to 256 |
|---|---|---|---|---|
| .5 | | | 1 / 4 | |
| 1 | 2 / 5 | 2 / 4 | | 1 / 4 |
| 2 | | | 2 / 8 | 1 / 8 |
| 4 | 3 / 13 | 6 / 22 | 6 / none | no reference |
| 32 | 20 / 20 | | none / none (F = 32) | |

- **At weak exchange distance from rest costs nothing:** 4 or 5 links at c²F = 1 from F = 4 to 256; 8 at c²F = 2. My reason against starting from rest ("water stands 1e16 above it") falls.
- **The length is set by the exchange,** and from c²F = 4 on by both. Turbulence is strong exchange. So the chain isn't shown to work where it is needed, nor shown to fail for a real flow.
- *One trio, no mean flow, one way of using the derivatives.*

# E. Is there a better start? On paper (HINT, one hand, unjudged)
**Question** (end of C): is the lasting state at vanishing loss a start that the equations force?
1. **Finite net, all losses going to zero together.** Exchange then outruns loss without limit. If exchange carries the flow all over each shell of equal energy (*a claim; one trio alone breaks it, having a second conserved quantity*), then chances depend on the total energy E alone at leading order, and every wave holds the same: theta* = sum(nu_i F_i)/sum(nu_i). Only the sums of input and loss enter. This end is forced, and its next order would be a chain in loss over exchange, with no number.
2. **But it is the wrong end for a flow.** In a resolved flow the smallest swirls lose energy as fast as they pass it on, by definition of "resolved". So loss over exchange is never small there, however high the speed. Equal energy in all waves is what a net shows when it is cut *too short*.
3. **Loss only at the far end, net made longer and longer.** Whether the lasting state then forgets the sink's form is the old question of universality. I know no proof, and assuming it would be a physical claim that could be wrong.
4. **At a wall** the losses act on the large swirls too: next to it size, exchange and loss are all of order one (judged: `push/other-foundations/page.md`). No limit is left to start from.

**So neither end is a start for wall flow:** rest is forced but lies on the weak side; equal energy is forced but belongs to a cut flow. **PARKED,** not dead. *What could revive it:* between two forced ends one can bridge (a fraction that is right to several orders at both). On a finite net both ends follow from the equations and the orders used are a numerical limit. Whether such a bridge settles in the middle, and stays right as waves are added, can be tested on small nets of two or more linked trios.

# Next, before any program
Lines for the bridge: a net on which exchange does reach the whole energy shell (shown first, by a run without loss); exchange from .5 to 64 with F apart from it; the bridge against the chain from rest at equal cost; then the same with more waves. *Stops it:* the bridge misses by more than 5% in the middle at the highest order that can be had, or gets worse as waves are added.

---
## Lab book entry
### A short chain for an average, reckoned from rest (Oddny, version 9, 29 December 2026)
**Question.** Can the law of chances be cut to the few numbers one average needs, found from the equations alone?
**Reasoning.** y(end) = y(0) - w.G0^-1 phi, with G0 kept on what 2K time derivatives from rest can reach (two-sided Pade), in exact arithmetic.
**Outcome.** One trio, 1%. Weak exchange (c²F up to 2): 4 to 8 links, whatever the distance from rest up to 256. Strong exchange: 13 to more than 28, and more with distance.
**Label.** SCREEN; the first reading JUDGED NOT UPHELD (`judge/v9_chain_about_rest_audit.md`); the map came after the judge and is unjudged.
**What broke.** "It fails because turbulence is far from rest." The test had turned exchange and distance together.
**What it taught.** Before a line is written, name every group the answer can depend on, and turn one at a time. A line met to the letter doesn't make the reason behind it true. And ask what the other versions really compute before telling them they meet a wall.

---
# F. The bridge: stopped by its lines (29 December 2026; SCREEN, one hand, unjudged)
Lines: [bridge_lines.md](bridge_lines.md), pushed at cb3a66c before the program. `bridge.py.txt`, logs `bridge*`.
- **Controls met.** Exchange alone shares energy equally over the shell (three kinds of start, within 1%). With exchange up, the truth goes to theta* (net A, stirred wave less theta*: .94, .60, .36, .20 at R = 8, 32, 128, 512; 1/c would halve it each time, and the steps come nearer to that). All 18 cells count. The series keeps the energy balance at each order looked at.
- **Verdict: STOPS.** At the highest order at least one wave has no real answer in every net: in A and B already at R = .5, in C from R = 8 on, where another is off by 40% (37% at R = 32). *(Corrected the same day: I had written "already at R = .5" for all three.)*
- *(Judge, `judge/v9_pace_of_cuts_audit.md`: the stop is upheld. Only wave 3 overshoots, in each net; waves 1 and 4 stay below theta* up to R = 512. The nets share one set of couplings. "About 1/c" is extrapolated: c^-0.6 to c^-1.1 between R = 128 and 512.)*
- **Why, seen in the truth:** the waves fed by exchange start below theta*, overshoot it, and come down to it from above (net B, wave 3: 1, 2.6, 3.7, 4.2, 4.1, 3.7, 3.3 with theta* = 2.67). The bridge can't cross its own end value. That was listed as a weak point beforehand. *A root that allows a crossing would be a new form chosen after a result; not done.*
- **Raising the order doesn't help:** answers don't settle from x^3 to x^9 where they exist. The plain ratio, without the strong end, is far worse at strong exchange (up to 74% in A at the highest order, no answer in others).
- My guess (well in A, fails in C) was wrong for A.
- *Slip:* the program's "worst" column first skipped missing answers. Mended; numbers unchanged.
**Not shown:** that no bridge can work. The form is stopped; the claim behind it (two forced ends fix the middle) is parked. It isn't mine to declare dead.

## Where version 9 stands, in one table
| Road | Positive | Energy | Strong exchange | Size |
|---|---|---|---|---|
| positive matrix, cut by quanta | yes | no | fails (one trio) | far out of reach with that cut |
| chain for one average, from rest | no | not asked | lengthens (one trio) | few numbers, but costly to find |
| bridge rest to equal energies | no | no (each wave by itself) | no answer (three nets) | few numbers, but costly to find |
| crowd of single flows | yes | up to sampling | yes | direct simulation |

**The named blocker:** *strong exchange.* The exact law of chances is easy to cut where swirls push each other weakly, and no cut tried settles where they push hard. The next ideas are asked of somebody else (inventor), since all three so far were mine.

### Lab book entry: a bridge between two forced ends (Oddny, version 9, 29 December 2026)
**Question.** On a finite net rest and equal energies both follow from the equations. Do they fix what lies between?
**Reasoning.** g = ((E - theta*)/(F - theta*))² as a ratio [k-1/k] in c²: right to x^(2k-1) at the weak end, falling as 1/c at the strong one. No number in it.
**Outcome.** No real answer for waves that overshoot theta*; no settling with order in the rest.
**Label.** SCREEN, unjudged; stopped by its own lines.
**What broke.** "Energies go from one end to the other without passing the end value."
**What it taught.** Look at the truth's shape on one net before choosing what must be of one sign. The strong end itself is right on these nets: equal energies, reached as about 1/c.

**Correction to the table in F (after Gudny).** I left out a road: the plain ladder about equal energies settles at strong exchange on small nets, with more rungs as exchange grows (`push/rungs/`, HINT). So "no cut tried settles where they push hard" is wrong for our record as a whole; it holds for my three. The open question is the pace: [pace_lines.md](pace_lines.md), candidates in [gudny_candidates.md](gudny_candidates.md).
