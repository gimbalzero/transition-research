# Three questions settled by hand (Solvor, 30 December 2026)
**JUDGED (Asvor, [report](../../../judge/v4_three_questions_derivation.md), whose wordings bind): UNSOUND as a set.** The formulas hold; two of my conclusions don't. These words replace the text below:
1. *Holds, with limits.* "In homogeneous isotropic turbulence with no rotation, suddenly sheared, -<uv> starts to grow at 4/15 k S, and the flux of a passive scalar that starts uniform on planes, with the same mean gradient, at 2/3 k S. So momentum's flux is not a dye's in general. Nothing is shown for steady wall flow." The stamp's claim P is dead as a general identity, *parked* for wall flows. The limit isn't new here (`first_principles/lineC_blind_battery/LOOPC2_FREEZE.md`, K4b); it may be asked only of rules defined for a suddenly sheared state.
2. *Conclusion false.* "The energy freed by wholly mixing u - 2 Omega y inside any shape is even in Omega, so a ball strength set by it cannot tell the unstable side from the stable one. The momentum flux of the same mixing is not even in Omega. Whether 4.C leaves a rotating channel symmetric depends on a flux the seed does not define." **4.C is parked, not dead**, and so is the pair with the stamp.
3. *Narrower.* "In a steady closure with a constant linear drag and a separate white push F >= 0, a mode with z^H F z > 0 is strictly damped, so an exactly neutral mode must be unpushed." Nothing follows for a push with memory or for real flows; and the split into drag and push is itself a choice. The edge stays parked.
4. *The last section is withdrawn:* "The ideas asked by hand leave pressure or swirl-on-swirl partly unstated; this is not shown for every idea."

*Afterwards, by hand, unjudged:* the flux forced by whole mixing is (S - 2 Omega)(l²/4 - y²)/2. At the same shear and strength it is larger where Omega < 0, the side on which the exact equations for motion uniform along the stream are stable, and smaller for 0 < 2 Omega < S, the unstable side. If that stands, whole mixing tells the sides apart the wrong way round.

**As it went to the judge.** The questions are Signy's ([across](across.md)); I am the second hand on 1 and 2 and the first on 3. Check: `../programs/three_by_hand.py` ([log](../logs/three_by_hand.log.txt)). No flow run.

## 1. Is momentum carried like a dye? Not in general
Put a uniform shear S suddenly on isotropic swirls of energy k. At the first instant, exactly (a dye with the same mean gradient beside it):

    dye:       d(-<v theta>)/dt = S <v v> = 2/3 k S
    momentum:  d(-<u v>)/dt = S <v v> - 2 S <e_x e_x v v + e_x e_y u v>  = (2/3 - 2/5) k S = 4/15 k S      (e: direction of the wave)

The second term is the pressure the shear itself makes; swirl on swirl doesn't enter at the first instant. It is standard (rapid distortion). Ratio 2/5; the program gives .400.
So the stamp card's claim P, "momentum's mean flux is a dye's", isn't true for turbulence in general. In a steady wall flow the ratio is something else; nothing general makes it 1.
**What changes:** claim P stays out as a general rule; no search for dye data to support it. An idea that carries momentum as a dye must say what pressure does. *This first instant joins the demands we hold ideas against* (exact, no data, no choice): **-<uv> starts at 4/15 k S.**

## 2. Can balls that mix their mean momentum tell one rotation from the other? No
In a frame turning with Omega a displaced bit of fluid keeps M = u - 2 Omega y. Mix M wholly over a layer of depth l with U = S y:

    energy freed = (S² - 4 Omega²) l³/24 per unit area

It is even in Omega. In a rotating channel the shear has opposite signs at the two walls, so the rule treats both alike and the mean flow stays symmetric; but the exact linear equations for motion uniform along the stream depend on 2 Omega (2 Omega - S), which isn't even.
*Exchanging* two bits instead of mixing them frees -2 Omega (2 Omega - S) d², with the right sign. But without rotation it frees nothing, so it can't replace mixing; adding the two needs a share that nothing forces.
**What changes:** balls with whole mixing (4.C) are stopped as a form, and with them the pair "balls and stamp". The idea of shapes that fit isn't touched.

## 3. Can a swirl that carries energy be exactly neutral? Not while others push it
Take any steady description in which one swirl sees the mean flow, a drag D, and a push F >= 0 from the others without memory:

    (L + D) R + R (L + D)^H + F = 0.      For z^H (L + D) = l z^H:   2 Re(l) z^H R z = - z^H F z

So with energy in the mode and any push on it, Re(l) < 0 strictly. Exactly neutral means: no push.
**Does symmetry keep any class of swirls free of push?** A wave k is pushed by every pair p + q = k with a coupling. On a full set of waves each k has such pairs, also streaks and rolls (k_x = 0), which are pushed by pairs p and k - p of waves that vary along the stream. Mirror symmetry only sorts them: an odd pattern is pushed by odd times even. So no class is spared, unless the others are absent: motion uniform along the stream alone, or a net cut so that a wave has no pair.
What this doesn't cover: a push with memory; a push that is not zero but small against drag and feeding.
**What changes:** "the mean flow with the others' drag is exactly neutral" is dropped for flows whose swirls push each other. The edge remains as a claim that the push is small against the drag for the largest swirls. That is a statement about F, and has to be derived from what swirls do to swirls.

## What the three say together
Each idea tried to fix the mean flow without saying in full what swirls do to one another or what pressure does. Asked by hand, each comes back to it. This is no proof that every idea must.

## Choices
Isotropic swirls at the start in 1 (a limit, not a flow); slabs for balls in 2 (a ball changes the number, not the evenness, since the freed energy is quadratic in S and Omega through (U - mean)² and (2 Omega y)²); a push without memory in 3.
