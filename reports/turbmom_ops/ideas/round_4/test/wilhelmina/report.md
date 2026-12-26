EXAMINER REPORT  mode=EXAMINE  commit=3717acae8de91b314d5f0842a5138f121c6178d1

# Swirls that eat their own shear (Osric's card), examined by Wilhelmina, 2026-12-26
Lines written first (`lines.md`; later notes are marked there). Waves linear, wobble prescribed. No closed flow solved, no slope, friction or bulk velocity.

| Item | Verdict | In short |
|---|---|---|
| F1 ledger | right, with conditions | "Nothing in own-eating supplies the forgetting rate" goes too far for sheets |
| F2 clock | right | uniform shear, no viscosity, no rotation |
| F3 ceiling S² l³/24 | right, if S is the shear **before** the burst | "the other half must be wiped by somebody" is **wrong** |
| F4 two averages | right for its own hand model | not a statement about form A: streaks and sheets both break it |
| "The mean stress reloads the patch in S l²/u_tau²" | **wrong for form A as written** | a quiet sheet is refilled by viscosity alone |
| Form A | **NO DECISION** | the card's lines say "escapes", but only with patches eaten more than my B = 1 allows |
| Form B | not closed (author's word stands) | two numbers missing |
| Form C | open | kinship with 1c is structural; its miss in weak shear is not inherited by proof |
| The idea | **PARKED**, not dead | no step on the card really closes the road |

## 1. The statements, by hand
**F1.** Rederived; own field with a filter along the wall only: gain plus take = 5e-20. It needs a filter that is its own square and symmetric, and a steady state. Two limits:
- "Swirls can lose at most the patch's viscous loss" also needs patches not to feed the mean.
- For sheets v-hat = 0, so r <û²> = nu <s²>: the rate is given, by viscosity and by how steep the eaten edges are. The missing r belongs to patches wiped by smaller swirls, not to form A.

**F2.** Right. Ways out besides curvature and streaks: rotation (on the card), and patches that also stretch.

**F3.** W = S∫Φ - ½∫Φ'² has its greatest value S² l³/24 at Φ'' = -S. A quiet-edged, inviscid sheet, uniform shear, no reloading during the burst. But s must have zero average. If shear runs from S down to 0 and refills evenly, the mean shear is S/2.
Then the mean gives 0.041667 S² l³, all of the take, and the patch gives exactly 0. The "other half" came from counting s from the shear before the burst. Reloading returns the steps; nobody has to turn them into heat.
Written with the *mean* shear the ceiling is four times higher, U'² l³/6.

**F4.** The algebra is right, and to first order in s form A does behave so, since <s> = 0. But its law "growth = a(S+s) - d" is not that of a linear wave in a sheet: by F2 even shear gives a wave no growth rate at all. Growth comes from the bends of the profile.
For streak-shaped patches the conclusion is already refuted by print the card cites: in Farrell & Ioannou's model swirls hold themselves at zero average growth on a wobbling flow. The card sets streaks aside for their slope, not by proof. Only sheets were open.

**Reloading.** With its one swirl weak, A1 is dV/dt = G + nu V'': the push is the same at every height and restores no shear. Refilling takes about l²/(pi² nu): 0.8, 3 and 12 for l = 0.2, 0.4, 0.8, against S l² = 0.8, 2.0, 5.7, and the ratio grows with speed.
The card's time holds only if *other* swirls keep carrying stress above and below on the same sheet. Form A has none.

**Form A can always do something.** At this speed (Re_tau 190) laminar flow has centre-line Re 18050, above 5772. So laminar flow itself is unstable to a sheet wave, and A has a lasting non-laminar motion: at least the known weak one near laminar flow. "Can A live" is therefore not the question; "can it live on a turbulent-looking mean" is.

**Form C.** Any pair equation that keeps every trio and conserves energy trio by trio contains the drag of p and q on x. So the *average* answer of swirls to a patch is inside. What isn't inside is a swirl against the very patch it made, as the card says. "With its miss in weak shear" is not shown: the memory differs from 1c's.

**Which step closes the road?** None. Line 3 rests on F4 (fixed shapes) and on a reload that A doesn't have. Line 4 is an argument about patches wiped by smaller swirls. **Missed ways round:** sheets fed through their steep edges; streaks, closed only by a published miss; patches held by other swirls' stress.

## 2. The decisive test
**An exact help.** On sheets the normal-velocity equation stands alone, and the other one only decays. So waves without variation along the stream die on *any* wobble (run: -0.060 and -0.054; by hand -0.060). An oblique wave is a two-dimensional one with more viscosity and slower wobble.
**Checks.** Poiseuille 0.0037397 as published. Marching against eigenvalue: within 0.003. Step halved: 0.0001. Finer grid: 0.011 at most in a single run, signs the same. A second program with another method: 0.282 and 0.081 against 0.286 and 0.082.
**Runs.** 12 waves, 6 patch families, 5 strengths, 4 times: 1440 cases of 4 runs each, plus long runs. The mean alone: -0.62 to -2.75 (waves of k 0.5 and 0.25: -0.42 and -0.28).

Largest exponent over the 12 waves, in u_tau/h. B is the share of the *mean* shear eaten in one burst; theta is wobble time over S l²/u_tau².
| Patch | rms at B = 1 | B = 1; theta 0.1, 0.3, 1, 3 | rms 0.5 (B 2 to 2.9) | zero crossed at B; theta 0.1, 0.3, 1, 3 |
|---|---|---|---|---|
| l 0.2, wall | 0.17 | -.62 -.62 -.62 -.63 | -.62 +.12 +.30 +.48 | none, 2.8, 2.6, 2.2 |
| l 0.4, wall | 0.18 | -.62 -.51 -.43 -.40 | +.10 +.65 +.53 +.85 | 2.8, 1.7, 1.6, 1.5 |
| l 0.8, wall | 0.22 | -.62 -.63 -.60 -.56 | -.58 -.46 -.40 -.43 | none, none, 2.9, 2.9 |
| l 0.4, away | 0.25 | -.62 -.61 -.54 -.41 | -.62 -.56 -.08 +.24 | none, none, 2.0, 1.6 |
| l 0.4, both walls | 0.18 | -.62 -.36 -.20 +.07 | +.17 +.69 +.97 +1.26 | 2.5, 1.5, 1.2, 1.0 |
Errors 0.01 to 0.16. At rms 1 the largest value is above zero for every patch. Edges half as wide, B = 1: still below zero. Long runs, both walls, B = 1: -0.163 +- 0.009 at theta 1, +0.027 +- 0.012 at theta 3.

**Against the lines.** Card, "can't live" (all below zero at rms 1): **not met**. Card, "escapes" (zero at rms 0.5 or less): **met** by three wall patches at theta 0.3 to 1. My additions, fixed before: an escape counts only at B <= 1 and theta <= 1. There every value is below zero, the best -0.15 +- 0.04. So by the committed lines: **NO DECISION**.

**Were the lines fair?**
- *The card's:* no. "rms" can be read in two ways, 0.18 or 0.32 for the same wobble, and rms 1 asks for shear running backwards. Alone they would have announced an escape that no eaten patch may be able to give.
- *Mine:* too strict, seen afterwards and not moved. I took B = 1 for "quite flat". But a wobble with zero average starts above the mean, so the middle is quite flat only at B = 1.2 to 1.9, on average 1.6. And I called theta 0.1 nearest to the true time because I trusted the card's reload; A's own is viscous, theta about 1 to 2 here and longer at higher speed.
- With both corrected, the crossings at 1.2 to 1.6 lie *inside* what full emptying allows for l = 0.4. That leans towards escape. It is a remark, not a verdict.

**What made-up wobble can't show.** It is a free supply of energy. In all five growing cases I took apart, the wobble's own feed (+0.24 to +0.57) is as large as the whole growth or larger (`feed.log`). In a closed A the exact ledger says a swirl takes nothing from its patch on energy average, it pays nu <s²>.
So an A that escapes this way must take from its patch while weak and pay while strong. Own-eating has just that order, so it isn't excluded, but it needs large bursts. A swirl also flattens the very bend that feeds it. Both push **against** escape. The other way: a self-made wobble is one special path, perhaps well tuned, and random patches can miss it. So "below zero" wouldn't have been a proof either.

## 3. What falls, what stands
- **Falls:** "form A must have a mean that is neutral by itself", as a proven step. Stable means carry growing sheet waves once patches of height about 0.4 lose 1.2 to 1.6 times the mean shear. So F4 can't close A through the closed line on neutral means.
- **Stands:** for patches that lose no more than the mean shear and come back within S l²/u_tau², independent wobble of these shapes doesn't keep any tested linear wave alive at this speed. That is the narrowest true sentence. It closes neither A nor the idea.
- **Broken assumption:** fixed swirl shape in F4; for line 3 also the reload time.
- **Next paper step:** put A's two exact averages side by side, <p> + (feed by the mean) - (loss) = 0 per swirl and <E p> = -nu <s²> for energy, with p the feed by s per energy. Ask how bursty E must then be, with viscous reloading. If more than a burst under F3's ceiling can give, A is closed by an exact argument; if less, A deserves its closed run (the coordinator's decision).
- **Worth another look if** eaten sheets spread by viscosity between bursts still cross zero.

## Not checked
Edges that spread while they refill (they would weaken the bends); more than two patches at once; other speeds; swirls of several waves on one sheet; papers (none opened, Farrell & Ioannou from our prior-art page and memory); novelty; the card's costs; its rotation line; y³. The advocate has not replied.
Vorticity alone decays more slowly (-0.22 for (1.5,3)) than some oblique values in the logs, so those are for normal velocity only; no sign changes. The fixed patch with either sign stayed within its errors at B = 1. Closed-flow solves: 0. About 20 minutes in all.
