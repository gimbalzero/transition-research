# Desk report: two proofs of "it can't be done on pair averages" (Tyra, 30 December 2026)
**JUDGED** ([report](../../../../judge/carried_two_proofs_derivation.md), its wordings bind; it differs from this desk report, and where it does, the judge holds). **A: UNSOUND. B: SOUND WITH LIMITS** for its (1), (a), (b) and the one-swirl form; unsound as worded for "all must be held", (d) and "any closure on averages".

## What may be said now
- *B:* "For made-up nets with frozen passive swirls: no rule that is told only one-time pair averages, or the joint laws of groups of a fixed number of those swirls, together with couplings, losses and pair averages at the start, gives the exact settled exchange for every joint law the swirls can have. This is by two laws that agree in all it is told. It gives no lower bound on the miss as the group grows."
- *B:* "One swirl that nothing can change, frozen or driven so that its present state is all that matters, can be held exactly by averages given its state."
- *A:* "To second order in a weak Gaussian newcomer, the change of the small pairs is a term from the newcomer's two-time average plus a term from the small swirls' answer to it. Repeated over ever larger swirls, this recursion needs the small pairs as a function of the larger swirls' whole courses; no short description is known to us that would replace it."
- *Both:* "Given what carries and strains a small swirl, its motion in it is exact; a rule that must be right for every law of the carriers cannot work from their one-time pair averages alone."

**Not excluded by either:** a rule told memories or answers; a rule with one stated physical claim on the large swirls' law; the settled flow of a given geometry.
**May not be said:** "it can't be done on pair averages" without B's words; "two proofs of the same thing"; that demand 2 is too strong for any closure on averages; that a border is unavoidable; that A's step meets demand 2 for any law, demand 4, or "any ratio"; that a gradient fails above a ratio of .18 to .43 for *swirls* (it was a dye).

**Ada's short wording, binding for all (30 December, UTC):** "a rule told one-time averages, or groups of a fixed size, can't be right for every law of large swirls (made-up nets)". No second judge. Both authors have been told, and may read each other's page.

## What I got wrong in the report below
| I wrote | The judge |
|---|---|
| A holds in its main step; (2), (3) follow | (2) drops the mean product <a><B>: exact 0.602 against 0.150 in a strained case. The first wrong step |
| nothing on it | what the small swirls pay (second term of (1)) is never closed, so A's "whole step" isn't written |
| equal sharing: checked | only for small pairs that aren't strained |
| A meets 2a for any law | Gaussian courses only: 0.172 against 0.25 for a two-valued one |
| A and B say the same at the root | they share a reading; the exclusions differ, and A proves no "can't" |
| a rule given k's two-time average "isn't excluded" | stronger: told each leg's exact memory, the plain product form is *exact* in B's own case. So memories are the open door the brief's question needs, and I left them out of my table |
| B (c) follows | its first half does; "must be held together" doesn't |

*The report as it stood, unjudged:*

**Status: by hand and small programs, one hand; not a verdict.** A judge reads both entries together. Entry A: version 5, `push/v5-size-by-size/carried.md` at 7468aa3a. Entry B: version 8, `push/carried/eydis.md` at b76431bc.
**Order kept.** Checks and comparison were pushed (1af6fb9), then the way of reading two proofs (cf17323), and only then did I open A and B. Numbers: `proofs_check.py.txt`, `proofs_check.log.txt`. Neither author has been told anything about the other.

## In five lines
1. Both hold in their main step, with conditions. **They say the same thing at the root:** pair averages don't hold the law of what carries and strains k, and the exchange depends on that law from fourth order on.
2. B *proves* it for a stated class. A shows that *its own route* needs more than averages, and leans on an older result for the rest.
3. **Neither shows "can't be done" once one physical claim is allowed,** and our rules allow one. With the claim "the large swirls together are Gaussian" the pair averages fix the law, and in B's own case the exchange is then exact (0.656). B says so itself, (c); A doesn't.
4. What is excluded: a rule that uses pair averages alone *and* is to be right for every law of the carriers.
5. So there is no form to examine, and no exam. What is left is a question of physics: which law, and why.

## The two claims, spelled out
| | A | B |
|---|---|---|
| Excluded | averaging over a course before the next larger swirl has entered | every rule told only pair averages, or the laws of all groups of fixed size s, plus losses, couplings, starts |
| Flows | endless box, newcomers weak and many | *made-up nets:* frozen swirls, all turning the same k into the same k' |
| Exact or to an error | exact; "to second order .. C_a is enough" | exact; the same boundary at fourth order |
| Kind of proof | (d) a count for its own step; (a) through `riding-pairs` N3 for the rest | (a) two states, given in full |
| Not excluded, by the author | rules not on averages at places; a short description of a course | a stated claim on the joint law; one swirl held by its state |

## Entry A, step by step
| Step | Desk |
|---|---|
| (1), how small pairs change when one newcomer enters | **follows** to first order in the number of newcomers. Checked by hand on one trio with linear small swirls: the first term gives A_b(A_b E_a E_c + A_c E_a E_b)/sum of losses, the second A_b A_a E_b E_c/sum, together the exact T. *Condition not written:* <B> = 0, or a's mean taken off as it is in N; a Gaussian newcomer (listed as a choice) |
| (2), (3) | follow, same conditions |
| "stepped to the end, the first term is the average over Gaussian courses" | follows |
| (4), one U in both parts | *a claim, and labelled so.* Equal sharing with any U: checked, 0 to rounding; with two different U it fails, as said. N at one time is the Gaussian value: checked (2001 drawn, 1995). "B U M r" is to be read as B U (M r + r M^T) |
| (4), a tension | "small swirls are Gaussian given the larger courses" is used again at *every* step. But small swirls that are Gaussian given a aren't after averaging over a (fourth average 1.16 of the Gaussian in a simple case). So the claim can't be exact at two sizes in a row. A lists it as a gap, not in these words |
| 3, point 1, "r must be known in *every* course of A" | **too strong as worded.** A step first order in number needs dr/dA and d²r/dA² at A = 0 only. The need for whole histories comes when the same is asked again for every larger swirl in turn |
| 3, point 2, "could it be rebuilt? no, by the record" | holds as far as N3 does: two laws of a ride, same two-time averages at places, *answers G different.* Judged limit, quoted by A: a rule that is also given G isn't touched |
| 3, point 3, loss from fourth order | follows (1 - x² + x⁴; fourth averages 3 against 1) |
| 3, "Count" | (d): shows cost, excludes nothing |
| 4, sizes | right to leading order. With the whole function a tenth is missed at 0.41, 0.28, 0.17 (A: .43, .27, .18), strain from nearer sizes 70 to 90% (A: 68 to 90). A dye, one spectrum, fast q: A says so |

## Entry B, step by step
| Step | Desk |
|---|---|
| (1), T = S<g/(g²+s²)> | follows; checked by matrix |
| (a) .656 against .500 | checked. **Condition on the wording:** "every pair average of the *frozen swirl* is the same". k's own two-time average is not (at age 2: 0.135 against -0.416). A closed rule must compute it from what it is told, so it is excluded; a rule *given* k's two-time average, or G, from outside isn't. The same limit as N3's |
| (b) .650/.800 and .649/.571; n - 1 signs alike | checked, exactly |
| (b) "for any s" | follows, *for nets in which many swirls all turn k into one and the same k'.* In a box without walls different waves lead to different k', except endlessly long ones (a ride). Between walls many shapes share one wave. B's limits don't name this |
| (c) one at a time won't do; with a claim all must be averaged together | follows |
| (d) the border | an argument on "hold or average" rules, and B says so. No proof. The stronger record it cites is about power series of rules for *all* nets |
| 3, one q held by its state | follows with its one claim; the drive term comes from the last term of (2): checked by hand. Demand 6 not shown, by its own word |
| 3 (iii), 4: which q | a border by the brief's rule; B says so |

## Tried on three things
| | A | B |
|---|---|---|
| Plain pairs with whole memory | excluded (known) | excluded |
| Told pair averages *and* the law of the carriers together | not excluded | not excluded |
| The exact answer | not excluded: it holds the whole law | not excluded |

## Do they say the same?
*Common:* given what carries k, nothing is forgotten; forgetting is made by averaging over it; second order needs only pair averages, fourth doesn't.
*Only in B:* the proof for groups of any fixed size; holding one swirl by its present *state*, where an unstirred q is fed without more; the open door (c).
*Only in A:* the step (1) with ride, strain, brake and push for any size ratio; the chance push N as something pairs don't hold; the numbers on where a gradient fails.
*No contradiction.* B says that with a course held the feeding of an unstirred q is missing; A holds courses and supplies it separately, by N.
*Escapes both:* a rule with a stated claim on the joint law of the carriers. Said as a description. Whether a fluid obeys such a claim is asked by neither proof.

## Demand 2 in Ada's three lines
| | A | B |
|---|---|---|
| 2a one passive swirl | met, any law, its course given | met, any law, its state held |
| 2b many at once | met only with all courses held; newcomers Gaussian is A's claim | not met by its form; needs a claim, says B |
| 2c power of the error in q/k | none given. For a gradient in place of a wave: next term (q/k)² beside the kept one | none for its form |

On the desk's checks both partial forms pass 1, 3 and 5a by hand; 1, 2a and 5a **can't fail** once q is held. 6 isn't shown by either. *After the gate:* no check has one q that both carries and is braked, so nothing is said here on demand 5 as a whole.

## Known before?
N3 and N1 (`riding-pairs`), the passive-swirl relation (`between-nets`) and "steady R and U already fix N" (`judge/no_go_pair_averages_derivation.md`) are near. The last one matters: **both proofs use made-up or prescribed laws of the carriers. For the settled flow of a given geometry nothing is excluded by either.** New to our record, as far as I searched: B's case for groups of any size.
**Not checked by me:** B's drawn number -.613; print; pressure, walls.
