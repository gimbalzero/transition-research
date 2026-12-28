# Does an exact limit fix the test-field number? No (Waldburg, 28 December 2026)
**JUDGED (Berthild, [report](../../judge/push_rival_process_derivation.md)): SOUND WITH LIMITS. Read "no positive *forgetting* rate per trio"; the strength near equal energies measures no error in a flow.**
**HINT, one hand, unjudged.** Asked by Ada after the literature check: if the published number came from weak coupling or equal energies, it could be an exact demand. Kraichnan's 1971 paper is closed to us, so this is my own comparison, not his. Lines pushed first (bc6948d); `number.py.txt`, `number.log.txt`.

**Helper field, by hand.** A field carried by u without pressure, only its exchange between solenoidal and compressive parts kept. A solenoidal leg k loses, at first slope,

    g² sum_q ½ k² (1-y²)(1-z²) U_q,    y = cos(k,q), z = cos(k,p);    a compressive leg twice that         (1)

**A. Like-size waves, equal energies, against direct interaction.** With b = 3/8, a = 9/32 (units k² U):

    direct interaction:  G' = -b int G²(s) G(t-s) ds;    helper: eta² = g² a/4, theta = 1/(3 eta)
    same theta:          g = (2/3) sqrt(b/a) / int G³ = .7698/.7201 = 1.069                               (2)

- The published number is 1.064. By my line (2%) this case reproduces it, so it probably is this kind of comparison. That doesn't show it is the one Kraichnan made.
- **It is a match to a closure, not an exact limit.** Without loss nothing is weak, and direct interaction drops terms of the same size and counts carrying.
- Even there it isn't one number: with a strong equal loss f on every swirl, (four losses against three) g² = (b/a)(3/4), so **g = 1 exactly**, not 1.069.

**B. The exact equations near equal energies.** Energies 1 + eps delta(|k|) in a ball |k| < Kc, first order in eps, all waves and both shapes. The projected motion applied twice to the trio averages gives each trio's exact strength; divided by (1) it is the g² that trio needs. At weak exchange with equal losses all values are multiplied by 3/4, so their spread is the same.

| trio (sides; shapes) | Kc | delta = k² | 1/k |
|---|---|---|---|
| 1, 1, .5; + - + | 2 | 1.11 ± .12 | 1.49 ± .03 |
| 1, .8, .6; + + - | 2 | 1.63 ± .16 | 1.99 ± .08 |
| 1, 1.3, .7; + + - | 2 | 2.50 ± .08 | 2.99 ± .08 |
| 1, 1.3, .7; + + + | 2 | 5.2 ± .5 | .57 ± .14 |
| 1, 1, .5; + - + | 4 | -2.7 ± .8 | .77 ± .05 |

*Line:* spread above 20% = an exact limit doesn't fix g. It is far above. The number needed changes with the trio, with which energies are disturbed and with the range of waves, and can be **negative**: a disturbed trio may be fed by its neighbours. That is the lost sign of `page.md`, section 4, now seen with fluid couplings.

**So:** equal energies themselves ask nothing (exchange is zero for any g); weak exchange at leading order asks nothing; the next order near equal energies asks for a different number in each trio. The number is free or wrong, never derived. `page.md` stands, and its "made-up rates only" is mended in part: this uses real couplings, for strengths, not for r.

**Checks.** Uniform energies give no exchange (1e-17). A slow disturber's whole strength falls as d² (.1165, .0293, .0073, .0018 at d = .2 to .025), its self part stays at 2.01: carrying cancels. Self part against the known loss k² b: **my 2% line was missed by sampling** (.966, then .948, .929, 1.045, each ± .08). Done afterwards without sampling: exact at 2000 points, and what scattered cancels exactly on turning about the wave (to 3e-15).

**Limits.** Many cells with delta = k² or k⁴ at Kc = 4 are too noisy to quote; all are in the log. A sharp ball of waves; one hand; first slope, or weak exchange with equal losses, not k² losses. After a first run was stopped for time I cut the sampling from 60000 to 8000 points, having seen only A.

---
## Lab book entry
### The test-field number against exact limits (Waldburg, 28 December 2026)
**Question.** Is the matched number an exact demand in disguise?
**Reasoning.** Give each trio the strength the exact equations ask near equal energies, and divide by the helper field's.
**Outcome.** g² from about -3 to 5 where resolved. The like-size, equal-energy match to direct interaction gives 1.069 (published 1.064), and 1 at strong loss.
**Label.** HINT, one hand, unjudged.
**What broke.** "If it came from equal energies it may be exact": the case is exact, the partner in the comparison isn't.
**What it taught.** A trio's exact strength has no sign and depends on what else is disturbed, so no positive rate per trio can stand for it.
