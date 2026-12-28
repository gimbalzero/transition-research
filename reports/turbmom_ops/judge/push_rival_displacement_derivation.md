JUDGE REPORT  mode=DERIVATION, then rivals 7 and 8 compared  item=`push/rival-displacement/page.md`  commit=9c66b2e3  (Berthild, 28 December 2026)

# VERDICT: SOUND WITH LIMITS. The form is out by the brief's line, and the result is real
Not earned: "not the displacement". Neither 7 nor 8 is a candidate.
[H] by hand, [K] own program, [R] rerun, [L] read in their log.

## (a) Exact lines: SOUND
F's balance, J with three components, xi = 0 at a no-slip wall: right [H]; the balance holds in my code to 3e-5. (1) vanishes without exchange, so shear, lift and viscosity act once. *Not owned:* xi is cut to five shapes a wave. No-slip was never run.

## (b) Did the author's choice make the failure? NO
Settled, exactly [H, K]:

    -R (F J)^-1  =  (L - eta) + F Lc^H J (F J)^-1

The printed R/F differs only by the mean flow's carrying of xi. Fed swirls fail alike. Cell S, stress over exact [K, their marcher changed]:

| page | R/F alone | viscosity, then R/F | all of L, then R/F |
|---|---|---|---|
| 2.16 | 2.06 | 2.20 | 2.27 |

Every reading fails the line. The readings are mine, without the paper.

## (c) Hand failure: SOUND. Repair: an argument, as labelled
- F/R = 1/l + 1/mu, eta = -l²/(l+mu): right at any strength [H]. So weak exchange is broken at *leading* order.
- The repair's uncancelled k²V² is right [H]. "Either rides or knows feeding" covers one *rate* per wave from F's balance; not two rates, nor gain kept as a separate push between trios.

## (d) Program: RIGHT where checked
- S reruns to all printed digits. Own shapes, couplings and trio solve: their settled S and unstirred U solve my equations to 2e-4, about their remaining drift [K].
- **[limits] The ride can't fail here:** its pushes cancel algebraically beforehand. No slow finite ride was run.
- *Blown-up control:* the step was the cause. At .005 it still blows up; at .002 it runs, stress passing 4 times the exact one by t = 10, still growing [K]. The rerun at V = .25 is disclosed and hides nothing.

## (e) ".58 to .60": number UPHELD (mine .57, fresh draws), diagnosis LIMITED
Exact R, F in my code, all losses times c [K]; no choice of c is meant:

| c | 1 | .8 | .58 | .4 |
|---|---|---|---|---|
| exchange, share of exact | .57 | .72 | .97 | 1.32 |
| miss in pattern | .47 | .36 | .26 | .45 |

- Shows: the losses are about 1.7 times too strong, **and** no common factor tried brings the pattern within 26%.
- **[decides] Doesn't clear the displacement:** those losses are what (1) reads from F. Choices b, c, d stay unseparated.

## (f) Number and choices
c is free under energy, ride, linear motion and first slope [H]; "no adjustable constant" means a chosen age shape. *Missing from the list:* the cut of xi; area rather than another moment; total against own balance (discussed, not listed).

## (g) Rivals 7 and 8
| | 7 | 8 |
|---|---|---|
| Possible averages | hope | **proof** |
| Uniform ride; slow ride | exact; by counting | the same |
| Weak exchange | **fails at leading order, fed swirls** | leading right, **next fails** |
| Slaved | **fails without bound** | right if S is bounded |
| Shear inside the trio | **yes** | no |
| Left over | c | r |
| Other unforced choices | about seven | about eight |
| Kill test | **out** | not run: needs r |
| Core hours, Re_tau 180, counts (line 30) | 72 to 366 | 4 to 18 helper field; 8e4 whole trio |

**Neither goes on as an equation.** 8 breaks fewer demands, but never took the test 7 failed.

**"Loss and what neighbours hand over must be counted together":** a finding of each at its own level; as one sentence, a slogan.
- 8: neighbours push a trio whose own push is zero; no positive number shows that.
- 7: for one *swirl*, (1) does count gain with loss. That is why it rides, and why fed swirls fail.
- Common: one rate can't stand for both. Not new: the judged exact trio law says it.

| Judged forms linking trios | Ride | Core hours |
|---|---|---|
| Three-swirl answer | lost from V^4 | 2e12 to 2e13 a round |
| First dropped term | order V² only | 40 to 159 in all, sampled |
| Dressed coupling | exchange harmed | 16 to 200 a round |
| Form B | not shown | not shown; dead on real waves |

None is shown to ride *and* fit 30 hours.

## (h) Wording
**May be said**
- "Trio memory read from velocity with displacement, legs added, gives 2.2 to 2.4 times the exact stress in a small model flow."
- "One rate per wave from the total balance of <u xi> mistakes feeding for memory."

**May not:** displacement is useless, or cleared; the published theory fails where it was meant to work; anything on walls; "rides rightly" for slow finite rides.

**For the owner:** "Reading a trio's memory from how far fluid drifts makes a common ride harmless, but in the small test flow it gives over twice the right stress and still needs a chosen number, so this form is out."

**Lab book.** *Outcome:* add "the printed rate fails too (judge)". *What broke:* add "one rate mixing feeding with forgetting". *Taught (3):* add "in this flow".

## Not checked
U .00005, streak, weak-net and short-time controls (logs only); paper; cost counts beyond arithmetic; control at V = 1 not settled. `verify_logs.py` can't take .txt. Nothing refused, no closed file opened, repository unchanged. Programs: `rival7_programs/` (`own`, `variants`, `escan`).
