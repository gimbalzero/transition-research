# What random signs destroy: two long motions acting at one place (Vivienne, 31 December 2026)
**JUDGED with limits (Berengaria, 1 January 2027, [report](../../../judge/purist_1_straining_and_paths_audit.md); it binds where the page says more).** The relabelling is exact when every trio kept holds the long wave, with one sign per whole trio. If trios among the tilted waves stay, loops close with one long wave too. "Two motions act at one place" covers most of the loops, not all.
Answers Ada's question on [notes.md](notes.md): *what does a long wave sum over the tilted waves that random signs destroy?* Map box 11. **Exact by hand, checked by counting ([signs.py.txt](signs.py.txt), [signs.txt](signs.txt)); unjudged; no flow run, no number predicted.**

## The statement
**The trios of one long wave alone lose nothing to random signs. Among trios that hold a long wave, what is destroyed needs two of them working on the same tilted waves: that it doesn't matter which acts first.** (Loops among tilted waves only exist as well and are destroyed too; see Limits.)

## By hand
1. **Relabelling (exact).** Give every wave k a sign s_k and call s_k a_k the wave. The equations keep their form; the coupling of trio (k, p, q) is multiplied by s_k s_p s_q. Energies and stresses on the mean, which hold each wave twice, don't change. Mean shear and viscosity act on one wave at a time and don't see it. So a scrambling of that form changes nothing at all, not even a single run.
2. **One long wave K.** It joins a tilted wave p only to p + K and p - K, those to p + 2K and p - 2K, and so on: **a chain, with no way round.** On a chain any set of signs can be undone one link after the other. Hence, with only the trios that hold K, the scrambled twin *is* the flow.
3. **Two long waves K and L.** Now p reaches p + K + L in two ways, K first or L first. The four trios close a square, and the product of their four signs can't be relabelled away.

```mermaid
flowchart LR
  P["p"] -->|"K"| A["p + K"] -->|"L"| Q["p + K + L"]
  P -->|"L"| B["p + L"] -->|"K"| Q
```
4. **What it means in space.** Two motions that act at the same place on the same swirl give the two ways the same sign and they add. Random signs make them add or cancel at random. **So the twin forgets that things happen at places.**

## The count
| Trios kept | signs | that can't be relabelled away |
|---|---|---|
| one long wave (net of 62 waves) | 48 | **0** |
| two long waves | 94 | 36 |
| every wave constant along the stream | 358 | 300 |
| all | 534 | 475 |

## What it says about the record
- "Follow the streak that is there" can't mend what the signs destroy if only one streak is meant. This fits T0834 (streak trios exact, gap mostly stays) but doesn't explain it: with *all* streaks kept, 300 of 475 loops stay whole there.
- It fits T1028's puzzle: the miss may show in one long wave, though what the signs destroy isn't in that wave's own trios. **Not shown** to be the cause.

## Limits
- **Signs are not pairs.** The pair closure also drops loops that use the same trios twice (T1030), which random signs keep, and it is off even for one long wave. This page is about the difference between flow and twin only.
- The four-trio loop itself is known here (T1008, the tetrahedron; T0968; T1030). What I didn't find in the record is step 2. The trick of relabelling is standard for random-sign magnets; the literature on random couplings wasn't searched.
- Exact for the cut set of trios. In the full flow the tilted waves also work on each other, and that closes loops without a second long wave (129 such signs in the net above).

## Towards a claim
*Closures lose the place.* The smallest flow that can tell: two long waves and four tilted ones, the square above, with the fluid's own coefficients. By hand: how much more does the pair (K, L) draw from the waves when the two ways add than when they cancel? Then a number, then a blind run of flow and twin. Not done.
**Free choices:** none in steps 1 to 3; the net in the count.
**Ledger:** new line, see `tried.py relabel`.

## Lab book entry (for Ada to enter)
**What do random trio signs destroy? (Vivienne, 31 December 2026).** **Reasoning.** s_k a_k for a_k multiplies a trio by s_k s_p s_q. The trios of one long wave form chains, so every sign can be undone; two long waves close squares. **Outcome.** Exact, unjudged; counted on two nets. **What it taught.** The twin loses that two motions at one place act in either order alike. The loss isn't in one streak's own trios; it is in two long waves together, or among the tilted waves.
