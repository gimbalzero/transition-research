# Lines for the fourth test: do the rings that matter pass through the largest swirls? (Marit, 29 December 2026)
**WITHDRAWN on 29 December, before any program; reason at the end. Nothing was run.**
Pushed before any program for it exists. Additions go at the end with a reason; no line moves.

**Question.** Hold a few of the largest waves, so that every trio with one of them stays whole within a copy, and scramble all other trios (form H, [page.md](page.md), section 10). How fast does the miss of whole trios alone go away as more are held, and is it the *large* ones that count?

**Known beforehand.** Model shear flow S of `push/many-waves/`, 94 waves. Stress too large by .072 (T, none held), .071 (pairs), .062 and .048 (linked, L and Lr); exact: 0. `push/average-last/` closed at most a third of the pairs' miss with a large wave held, without the push on the held one. No benchmark row, nothing set from it.

**Forms.** N = 64 copies of the whole net, step .02, random permutations, fixed in time, own ones for each trio and wave; all as T in [lines_3.md](lines_3.md), second version. Trios are kept whole if they have at least one held wave; a wave and its mirror image are held together.
- **H(n):** the n largest waves held, by the whole number a² + g², ties by one random order per run. n = 6, 12, 24, 48 of 94.
- **C(n):** the same, but the n held waves are drawn at random, new in each run. n = 12, 24. The control: same number held, no size.
Four runs each for H, eight for C, since the choice of waves scatters.

**Read.** r = stress over exact stress, less 1; m(n) = |r| / |r_T|, with T from the runs of result 3. Error of m with the exact side's error shared, as the audit of result 3 asks. Beside it, no line: energy; share of trios kept whole; share of the swirl energy in the held waves.

**Checks** (a failed one stops the reading; cause found; all runs again)
1. n = 0 gives T's equations and n = 94 the plain net, compared swirl by swirl on one state: 1e-5. For n = 12, routing compared with a second program written from this page, right-hand side to 1e-5.
2. Exchange sums to zero in every draw to 1e-6 of its size; stirring = net loss within three standard errors.
3. Error of m at most .06 for H(12), H(24), C(12), C(24).
4. H(12) with 128 copies, and with half the step: m moves by less than .15, with an error of the difference at most .08.
Within 15 core hours for everything. A blow-up means "no answer" and gives the second word.

**Lines** (94 waves; tried in this order; e = error of the quantity compared)
| Test | Word | What I do |
|---|---|---|
| m_H(12) + 2e <= .5 and m_C(12) - m_H(12) >= 2e | a few large swirls carry most of the miss in this flow | audit; then the same number held in a flow with a wider range of sizes, before any cost |
| m_H(24) >= .8 (central) | holding a quarter of the waves, the largest, doesn't mend it | the form is parked; the claim on rings through large swirls fails in this flow |
| m_H(12) + 2e <= .5, but the control does as well | the number held counts, not their size | said so; no order by size from this test |
| else | open | said so |

**What it can't show.** One flow, waves within a factor of about 2 in size, total stress only. H with many held is close to a simulation, so a small miss at n = 48 is no success. Nothing on cost, walls or an equation for the momentum. **Label: SCREEN.**
*Choices nothing forces:* 12 and 24; .5 and .8; stress as measure; size by the wave in the plane; 64 copies; permutations fixed in time; "at least one held" as the rule for a whole trio.

## Withdrawn, 29 December
[Judge](../../judge/v5_lines_4_gate.md): not testable as written. "Largest" could be read as the wrong end; the control keeps fewer trios whole at the same number held (.35 against .43 at 12), so it can't tell size from count; and H doesn't keep "rings through large swirls": a ring closes only if *each* of its trios has a held wave.
All that can be mended. **I don't mend it, because the run would change too little.** H becomes the exact flow at 78 of 94 waves by covering every trio, at 12 it keeps only .15 of the shortest rings, and whatever came out, H stays a simulation, N times over, and not an equation. By our rule a run that changes no decision isn't made. This says nothing on whether large swirls matter more; that wasn't tested.
