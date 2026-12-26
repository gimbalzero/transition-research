# Can pair averages be ruled out near a wall? Report of the no-go team (Odette, 2026-12-26)

## The answer in five lines
1. **No proof was found that pair equations fail for wall flow, and two natural ways to such a proof are closed.** Nothing here says work on them should stop, and nothing says it will succeed.
2. *Closed: "the averages don't hold enough".* In steady flow the full pair averages R and the mean U already fix how swirls act on swirls. Even an exact rule exists, but it holds its own answer, so it is no use as an equation.
3. *Closed: "two fluids with the same squares and other signs".* Between walls, a sign on each whole trio that keeps the fluid's renaming rule only gives waves another name: the same flow.
4. *There is a floor on made-up nets:* a squares-only rule must miss the shear on one of two sheared nets, one laminar and one turbulent. No net of that set is a fluid, so this gives no floor for a wall flow.
5. *What is still needed* is a bound, in **one** settled wall flow, on what a named list of terms leaves out. Nobody has one.

## How it was done
Perdita worked out the proofs. Lysander wrote test lines and hunted for counterexamples without seeing them (lines committed at c71b491, card at b3d078e), then tested the card. Perdita replied once. Evadne judged the final claims.
Paper and small algebra only: no flow simulated, no closure solved on a wall flow, nothing fitted, no benchmark row, no closed file.

| Page | What |
|---|---|
| [judge's report](../../judge/no_go_pair_averages_derivation.md) | verdicts; the wordings that may and may not be used |
| [reply](perdita/reply.md), [card](perdita/card.md) | final claims and proofs (the card's faults are listed in the reply) |
| [test](lysander/examine.md), [lines](lysander/lines.md), [counterexamples](lysander/counterexamples.md) | the examiner's pages |

## What stands (judged)
| # | Statement, short | Verdict |
|---|---|---|
| 1 | No rule N[R,U] of one instant is right for all starts: reversing all swirls keeps R and U and turns N. Miss at least the size of N on one of the two. Says nothing on steady flow | sound |
| 2 | Steady unforced plane flows with equal nu, rotation, walls, R and U have equal N = -(L R + R L^H). If long-time averages exist and one is named, an exact rule exists that makes no energy and keeps averages possible. It breaks linear response, so we wouldn't accept it | sound with limits |
| 3 | Many copies with random couplings have walls, shear, a mean that answers, and an exact two-time pair equation, **at the level of counting**. A no-go proof must use something they lack: for example true signs, slow carrying, the renaming rule, or being a single copy | sound with limits |
| 4 | True flow between walls, weakly stirred, near a laminar state that is the only lasting one: a pair rule with nothing fitted is right to leading order. A floor that doesn't vanish there is wrong | sound with limits |
| 5 | Eight-swirl sheared nets: same squares, one always laminar (S = f/nu), one with a steady turbulent state at S_c. A squares-only rule with one answer per start misses ln S on one of them by at least ½ ln(f/(nu S_c)), where that state is stable | sound with limits |
| 6 | Sign theorem: e(k,p) e(k+p,q) = e(p,q) e(k,p+q) for all waves, so e(k,p) = s(k) s(p) s(k+p), a renaming u_k -> ±u_k. Holds between walls with all heights, and in a box, for all waves; not for nets cut to few waves | sound with limits |
| 7 | "R and U don't determine N" can't exclude every *unrestricted* function of the full R and U, for the steady answer. It says nothing on written-out forms | sound with limits |
| 8 | "In the twin box 'they matter' can never show that a squares-only rule misses a fluid" | **unsound**; see below |

## What it means for others
**Twin box (Anneliese).** The plan needs no change. Judged wording: "'They matter', by itself, doesn't show that a given squares-only rule misses the true run, and no other choice of whole-trio signs, except a renaming, makes the twin a fluid.
It does count against any rule or derivation that must also be right for the twin. 'Small here' keeps the meaning W7 gives it." The true run there is itself a cut net, not a fluid in the theorem's sense.
**Squares-only forms, 1c included.** One offered as *derived* must still show where the fluid's own signs enter (W7). "It is blind to signs, so it is wrong" isn't an argument any more. "It could know the signs" isn't one for it either.
**How squares are treated may cost more than the lost signs.** On the eight-swirl net with stirrers that forget at the rate they push, the two-time pair equation gives S = 30.6; the four true answers lie between 18.2 and 24.8. The same was seen on six swirls. *Tested, not judged; two made-up nets.*

## The premise a successful equation must add
We can't name one that is proved to be necessary. What is left is a choice with a burden of proof:
- a rule that uses squares only must give a reason why lost signs don't matter in the fluid. "Partners are strangers" and "the fluid's exact laws give them back" are two possible reasons, not the only ones;
- any rule must also single out the turbulent state, since laminar flow passes every steady identity (judged before).
Perdita's proposal, "say what fixes the shape of R", was tested and dropped: the shape is the whole answer less one number, and at high speed an error in it grows by turbulent over viscous stress.

## What failed on the way
- "About 15% error for like-sized swirls": one row of a table with two numbers; the range is 2.5% to 39%. Withdrawn.
- "Squares-only rules must add one of two things": neither complete nor sufficient. Withdrawn.
- "One law leaves no twin at all", "can never show": too wide, struck by the judge.
- "The net settles at S_c": in part of the range it swings; its mean stayed within 4% in the runs made.
- 11 forms of the statement were tried; the list is in section 8 of the card.

## What I would do next (my view, untested)
1. **Stop looking for an impossibility proof** from what pair averages contain. It closes here, for the reasons in lines 2 and 3.
2. **Test a form on one true flow, without solving it.** For a steady channel the exact N is -(L R + R L^H). Put the true R and U from Bertrand's channel into a form's N and compare. It can show a form wrong before anybody pays for a wall solve.
   It must not adjust or choose one. It needs R at both heights, for 1c also over time, and a plan with lines first. A small miss there wouldn't show that the form's own solution is near.

## Decided by me, and not checked
- Lysander wrote the lines *and* tested the card. The definition asks for two people; I kept one, because the lines were committed before the card was shown. The judge was new to the case.
- *Not checked by anybody:* phases instead of signs; between walls, a freedom in how "obeys the renaming rule" is tested (the judge's limit 1; in a box numbers speak against it); a rigorous limit in statement 3; statement 3 with real heights; the twin box in shear.
- Statements 3 and 4: the examiner's scripts were read by the judge, not rerun. Literature: a few searches, summaries only. **No claim that anything here is new.**
