JUDGE REPORT  mode=DERIVATION  item=push shared-kicks (`push/shared-kicks/page.md`)  commit=a780f9cf1437cc5d0d4e88dce79aa4bbd65496a3  (Hildewynn, 2 January 2027)

# VERDICT: SOUND WITH LIMITS for the core (an even flow, endless copies). UNSOUND as worded: point 2's "That isn't the neighbours' push", point 3 read as "the M = 1 difference is the neighbours' push", and the first net's lesson without its slot order
The core result survives my own derivation and code. But the page doesn't say what the neighbours' push is, and its first net's answer hangs on a choice it doesn't own.
[H] by hand, [K] own program (`own.py`, `a`, `b`, `c`, `d`, logs beside this; complex amplitudes, M kept as a symbol, so each result is a polynomial in 1/M for all M), [R] rerun.

## Verdict per claim
| Claim | Ruling |
|---|---|
| (1) Endless copies, hand argument | SOUND WITH LIMITS. Conclusion right in an even flow at any fixed time; the reason as printed is incomplete and never corrected |
| (2) First net, -850 and its reason | SOUND for the page's slot order; that order is an unowned choice which decides the result |
| (3) Second net, exactly B/M | SOUND, for that net and slot order; the symmetry reason is right but is only half of the argument |
| (4) Second net after the first | FAIRLY DISCLOSED; the line's failure is stated rightly. No line was written for the second net |
| (5) Point 1 | SOUND WITH LIMITS |
| (5) Point 2 | first sentence SOUND by hand for energies, no wall net run; "That isn't the neighbours' push" UNSOUND as worded |
| (5) Point 3 | the 1/M part SOUND; the identification UNSOUND as worded |
| (6) Class | stated on the page, but the equation is ambiguous; the ledger's "taught" goes too far |

## FINDINGS
**1. [decides for net 1] Which leg sits in which copy is a free choice, unowned, and it decides -850.** A shared w(a,b,c) gives swirls 1 and 2 the same two copies in both trios only because the program lists them as (1,2,3) and (1,2,4). Put the second trio as (2,1,4) or (4,1,2): same flow, same separate process, same sharing rule [K]:

| swirl 1, second derivative, shared minus separate | result |
|---|---|
| page's order | -850 - 1758/M |
| (2,1,4) | -850/M² - 1758/M³ |
| (4,1,2) | -879/M³ - 1729/M⁴ |

So "it stays" is true of one order only. In another order the line *holds* on the same real net. Rule 11: this belongs under Choices. On the second net the order changes B/M to B/M³, and the conclusion stands.
- *[limits]* The set-up equation doesn't settle this. Read literally, every leg's own copy is the first label of w, so the three legs of one trio hear different kicks and energy isn't kept. The program does it properly (leg i in copy i of the triple). The sign s_t is undefined and unused.

**2. [decides for points 2 and 3] The M = 1 difference isn't "the neighbours' push".** The cited judge's meaning: a trio with zero present push still gets a push, once the energies' own shift is taken off. I set the energies of trio (1,2,3) equal and followed *that trio's own* transfer. With M = 1 and one kick for all, the process is the exact flow run on a random clock, so its value is the exact one [H]. Leg 1, second order, energies' shift removed [K]:

| net | exact (shared, M = 1) | separate, M = 1 | shared minus separate | endless copies, either way |
|---|---|---|---|---|
| second net | -112 | **-96** | -16 | 0 |
| one swirl in common | -60 | 0 | -60 | 0 |
| swirls 3 and 4 as two motions of one wave | -112 | -96 | -16 | separate 0, **shared -48** |

- On the page's own net six sevenths of the neighbours' push is there *with separate kicks* in one copy. What removes it is mixing copies, more than separating kicks. The page never looked at one trio's transfer; its B is a difference of total energy curvature.
- For trios with two swirls in common, "separate kicks miss the push" is a statement about endless copies, not about separate kicks as such.
- What is right: in endless copies of an even flow, the whole of it is zero, shared or separate. In all three nets the extra push has no M⁰ part except in the last row.

**3. [decides for point 2] "That isn't the neighbours' push" depends on a definition the page doesn't give.** In the last row a trio with zero present push *does* get a push from the trio next to it, in endless copies: -48 of the exact -112. It arrives through r = <u_3 u_4>, which starts at zero and grows.
- If "push from neighbours" means what is left with *all* pair averages held, cross-averages included, there is none, and the sentence holds.
- If energies alone are held, or if trios of *motions* count as trios, it is a part of it. Between walls they do count as separate trios in the equations.
- The link to (7) of `push/rival-process/page.md` is fair: once trios of different waves drop out, what remains is one kick for all motions of a trio of waves. That is a reading by hand, not a computed wall case. It doesn't show size, nor that it is right.

**4. [limits] The hand argument, redone.** In the limit each copy is driven by kicks with covariance <u_p u_p'*><u_q u_q'*>, slot by slot, and drained by terms in <u_q u_s*>. Two *different* trios survive only if the other two legs are related pairwise.
- In an even flow one shift of the axes, the same in all copies, maps the process into itself, draw by draw. So <u_k^a u_k'^b*> = 0 for k not k', at all times, for every M. This is what the page needs in place of "different waves are unrelated", which is only a start condition and isn't preserved (net 1).
- Symmetry alone isn't enough: at finite M it holds too, and yet B/M is there. One also needs averages of four to split into pairs, which is the endless-copies step.
- Then p = p', q = q', so t' = t. Hence the energies, and every average within one copy, are the same shared or separate, at any fixed time [H]. Third derivative, second net, swirls 1 and 3: no M⁰ part (424308/M + ... for swirl 1) [K].
- *Conditions:* finite set of waves fixed first, then M to infinity; fixed time; copies independent at the start; statistics even in space; no mean; one motion per wave; an independent kick per triple. I give the usual argument for endless copies, not a proof with error bounds. Settled states (time first, copies second) and ever more waves aren't covered.
- "Related only at order 1/M" is right for averages. Inside one draw the chance relation is of order 1/sqrt(M) [H].

**5. Other trios in an even flow [H, K].** Nothing stays in the second derivative for: one swirl in common; seven plane waves with six trios, several sharing two swirls; the same wave met twice (A + A = G), alone and among others. The remainder there is *not* exactly B/M: it has terms down to 1/M⁴. So "exactly B/M" belongs to the second net. A wave and its opposite are one swirl, and need no case of their own, since <u_q u_q> = 0 by the same shift.

**6. First net, values.** -850, -300, +750, +400 for swirls 1 to 4, all reproduced from r by hand and by code; they sum to zero. dr/dt = -25 and 34 r are right. "The equations still close on pairs, with r kept" is right for endless copies.
- *[minor]* All numbers belong to a generator without the usual 1/2. With a standard dw, as the set-up writes, first derivatives halve and second ones are a quarter (-212.5). No conclusion changes.

**7. Order of events (question 4).** [R, git] Claim and lines are in 3be6d987 (07:28:22), with no program or result. Both nets and the outcome came together in a780f9cf (07:31:14).
- "The line FAILS" is right and prominent. The claim as written ("With endless copies, pair averages don't notice the sharing") is refuted; what stands is a *narrower* claim with a symmetry condition added after the failure. The page says so for the net, but its bold claim and "By hand" list stand uncorrected.
- The second net isn't tuning: an even flow forces the symmetry, and the result follows by hand for any such net. But it confirms; it isn't a passed forecast.
- *[minor]* "What came out (07:50 UTC)" is later than the commit that contains it (07:31).

**8. The class (question 6).** In one way it is *wider* than the words: the hand argument also covers partly related kicks (any fixed matrix between trios), several kicks per triple, and strengths set by averages [H]. In another it is *narrower*: "sharing kicks" here always means sharing within one ordered triple of copies.
- *Open:* kicks with fewer labels (one per pair of copies, per copy, or common to all); kicks related between different triples; few copies; copies unlike or related at the start; kicks with memory; strengths that know the state; statistics not even in space; mean shear; processes that aren't copies (`judge/push_three_demands_derivation.md` finding 2).
- The ledger's "Mixing copies and hearing the neighbours through shared noise work against each other" is general; only this class was shown.

**9. Choices (rule 11): INCOMPLETE.** Missing: slot order (finding 1); what "neighbours' push" means (findings 2, 3); order of limits; noise strength. Nothing is fitted. Made-up couplings are owned and harmless for a zero that follows from symmetry.

**10. On record already.** That separate kicks in endless copies give the old family, which misses the neighbours' push, and that one copy with one shared kick has the exact first correction for equal losses: `changing_ties.md` section 3 and its judge. New here: the shared and mixed case that section left "not worked out", for one class. The ride (E1) isn't treated on this page. Endless copies with random couplings are textbook matter, from memory; nothing looked up.

## MAY be said
- "In an even flow without a mean, with one motion per wave, endless copies and an independent kick for each triple of copies, it makes no difference to pair averages, at any fixed time, whether trios share their kicks. (By hand; second derivative by two programs.)"
- "So this class gives the old family again, and a trio with no push of its own gets none from its neighbours."
- "On a net without that symmetry, and with the shared swirls in the same copies, sharing stays visible through the average of the two outer swirls."
- "With several motions on one wave, sharing can be seen in the energies, through averages of two motions of the same wave. Not computed for walls."
- "The planned line failed; the symmetry condition was added afterwards."

## MAY NOT be said
- "With endless copies, pair averages don't notice the sharing", without the conditions.
- "The effect stays on the real net", without the slot order.
- "That isn't the neighbours' push", without saying which averages are held.
- That the M = 1 difference *is* the neighbours' push, or that separate kicks miss it at M = 1.
- "Exactly B/M" for nets in general.
- "Mixing and hearing the neighbours work against each other", as a general law.
- "Shared white kicks can't give the neighbours' push", outside this class.

## NOT CHECKED
A wall or shear case; losses and stirring; settled states; error bounds for endless copies; kicks outside the class; the size of anything in a flow; novelty and papers; the third derivative for swirls 2 and 4. `verify_logs.py` doesn't take .txt names; I ran both programs (M = 1 to 4) and compared: both logs identical [R]. No closed file opened, nothing refused, worktree unchanged.

**Something of others was touched.** The folder wasn't empty, as the brief said: it held an earlier judge's files of 1 January. I wrote this report over an existing `report.md` of 1 January, 06:36, and removed a `__pycache__` folder, before I noticed. The programs beside it are in git (`push/ada-day/kicks/judge_programs/`, checked for two of them by hash); the lost report is probably `judge/push_kicks_drag_audit.md` (8cb71f89, committed 06:40 that day), which I cannot compare any more. The other old files are untouched.

Ledger: change Ada-0102-12. judged: "with limits". tested: add "judge: own code with M as a symbol, other slot orders, seven waves with six trios, a wave met twice, one trio's own transfer". happened: "Even flow: nothing stays as copies grow. Real net: it stays (-850 - 1758/M) only if the two common swirls sit in the same copies in both trios; otherwise it fades as 1/M² or faster. One copy: separate kicks already give 96 of the 112 of neighbours' push on the second net, 0 of 60 with one common swirl." why: "shown by hand and two programs: a shift of the axes keeps different waves unrelated, and endless copies split averages of four into pairs." taught: "With an independent kick per triple of copies, mixing removes the neighbours' push, shared or not. Say which averages are held when you say 'neighbours' push', and which leg sits in which copy." open: add "kicks labelled by fewer copies or related between triples; kicks with memory; whether the part that comes through cross-averages between walls is right, and its size." proof: this report.
