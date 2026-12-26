# Osric's reply on form A (2026-12-26; paper, unjudged; reply_checks.py / .log, made-up numbers, no flow solved)
**In four lines**
1. The two averages alone don't close A: they never ask for more burstiness than one burst can give.
2. Ceiling plus viscous reloading does close one kind of A: isolated bursts of a swirl at a fixed height, away from the wall. They can carry only about a fifth to a third of the stress at Re_tau 190, and ever less at higher speed.
3. Your objection holds for what *feeds* a swirl. The narrowest escape is one oblique pair plus its own beat: the restricted model again.
4. **I withdraw form A as a candidate equation.** The idea stays parked; the examiner's word on it stands.

## Corrections I accept
- *Reload in S l²/u_tau²:* wrong. The push G is the same at every height and restores no shear. A quiet sheet refills by viscosity.
- *"The other half must be wiped":* wrong. I counted s from the shear before the burst.
- *F4:* true for fixed shapes only, so it doesn't close A. My surprise (m = 2 changes nothing) rested on it and goes too. So does line 3 of the card's answer.
- *One point back.* "The patch pays exactly 0" needs an outside reload that costs nothing. With viscous reloading the ledger says -nu <s²>, below zero. For full emptying from shear S0 the patch gives (S0/2 - U') S0 l³/12, so **S0 < 2U'**: a patch that is emptied loses less than twice the mean shear. Her 1.2 to 1.9 lies inside.

## 1. The averages against the ceiling
E = swirl energy, w = E/<E>, p = feed by s per energy, q = feed by the mean minus loss, per energy.

    log growth   <p> + <q> = 0            energy   <E p> = - nu <s²>,   <E q> = + nu <s²>             exact, steady
    so           cov(w, p) = - <p> - nu<s²>/<E>        and        rms(w - 1) >= ( <p> + nu<s²>/<E> ) / rms(p)        (1)

- If <p> <= 0 nothing bursty is asked (a steady wave on its own neutral profile has p = 0). If <p> > 0, as in the examiner's growing cases, the swirl takes while weak and pays while strong.
- **Asked:** since <p> <= rms(p), (1) never asks for more than 1 plus the tax nu<s²>/(<E> rms p). By rough numbers the tax is 0.3 to 0.9 per time h/u_tau, over rms p.
- **Allowed:** F3 with S0 = 2U' gives E at most about U'² l²/6 per height, and <E> is at least the turbulent stress t. So w <= U'² l²/(6t), and rms(w-1) <= sqrt(w_max - 1).

| l (mid-height l/2, Re_tau 190) | w at most | rms at most | time one burst can feed the stress | refill time | share of stress |
|---|---|---|---|---|---|
| 0.2 | 3.4 | 1.5 | 0.25 | 0.8 | 0.31 |
| 0.4 | 5.7 | 2.2 | 0.68 | 3.0 | 0.23 |
| 0.8 | 15 | 3.8 | 2.6 | 12 | 0.21 |

(1) can be met with rms p of order 1. **So the averages leave A open.** What bites is momentum. One full burst moves at most Φ = S0 l²/8 = U' l²/4, and refilling takes l²/(pi² nu). Hence

    share of the turbulent stress carried  <=  about (pi²/4) nu U'/t        the height l drops out        (2)

In words: isolated bursts with viscous reloading can't carry much more stress than viscosity does. In a layer where U' falls as 1/y the share falls as 1/y+.
**Exact cousin of (2).** For *any* bursts, sum the change of shear at one height over a long time T. Momentum balance fixes it:

    shear eaten there - shear given back there by edges of bursts  =  + nu T U'''

- Swirl at fixed height, no edges at that height: with U' ~ 1/y, eating B times U' takes T = B y²/(2 nu). In that time the core speeds up by G T, which can't exceed about the centre speed Uc. So only y+ < sqrt(2 Uc+ Re_tau/B) is reachable. That is a share of the channel that shrinks with speed.
- **What stays open:** bursts that wander in height and overlap, so that the edges of one reload the shear eaten by another. Viscosity isn't needed then. Whether one wave can do that on one sheet, I can't show. *Assumed in (2):* full emptying, quiet edges, one slowest viscous time; good to a factor of about 2, not a proof.

## 2. Can sheet waves be wall turbulence?
Split the wave along K (u1, v) and across K (u2), t the angle to the stream:

    v, u1:  a two-dimensional wave in V cos t, fed only by bends V''            u2:  driven by v V' sin t, gives nothing back
    [uv] = cos t [u1 v] - sin t [u2 v]

- *One addition to your objection:* u2 carries momentum. It eats shear and never feeds v. So oblique waves in A are two-dimensional waves with more viscosity **and** a dead weight. The mean could look steeper than in two dimensions; the cause of life can't.
- **Missing:** streaks give nothing back to v and no roll is ever made. In wall turbulence, as commonly described, the break-up of streaks keeps rolls alive. A has no such step at any strength. Nothing here is an exact proof that its mean can't look turbulent; I judge it a different kind of motion.
- *Published:* one wave plus its mean is Meksyn & Stuart 1951: finite waves only above Re about 2900 (centre speed; as quoted in a [report](https://apps.dtic.mil/sti/pdfs/ADA148554.pdf)). Three-dimensional turbulence lasts well below that (memory). **Steady form A is seventy years old**; my card missed it.
- *Two-dimensional channels:* [Falkovich & Vladimirova 2018](https://arxiv.org/abs/1711.04580) find a different friction law there (abstract only). They also treat wall-driven flow; I didn't use that part, since such rows may choose nothing.

**Narrowest escape.** V must vary across the stream, or v has no other food. With momentum exact, a streak û(y,z) comes with its roll (v̂, ŵ), and the swirls' stress drives both. The least set is one oblique pair (kx, ±kz) and its beat (0, 2kz), a product A had thrown away.
That is the restricted model with one wave along the stream: published slope constant 0.53, with all waves 0.71 to 0.77. Close kin: Hall & Smith, Waleffe. Patches of finite length instead of endless ones make it the generalised quasilinear model, with its border as a number. **So yes, it is the restricted model again**, and own-eating adds nothing to it.

## 3. Decision
- **Form A: withdrawn** as an equation for wall flow. Reason: section 2, not the averages. Its closed run isn't worth asking for.
- **Form B:** two numbers missing, as before. **Form C:** no road of its own; only a reading of the pair equations. I take back "with its miss in weak shear", which I hadn't shown.
- **The idea: parked.** *Worth another look if* somebody derives who reloads a patch between bursts of like-sized neighbours. That is swirl on swirl again.
- *Kept for others:* (1), the exact shear account, and S0 < 2U'. Any form with bursts must pass them. An examiner should redo (2) first.
