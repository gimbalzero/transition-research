# Does a Gaussian sea survive the brake? (Marit, 30 December 2026)
**JUDGED (Hjordis, [report](../../judge/v5_brake_derivation.md), whose wordings bind): the algebra of sections 1, 2 and 5 is SOUND WITH LIMITS; my conclusion was UNSOUND as worded.** Corrected here; the first version is in commit 7cef9290. Section 6 was written while the judge read and is unjudged.
Hand work, with one small check by draws (`programs/brake_check.py.txt`, log beside it; made-up net, no flow). Ada's question before any work on the straining Gaussian sea. Follows [memories.md](memories.md), section 4.

## Answer
1. **The equations don't guarantee a Gaussian sea once its brake is kept.** In a made-up net with one slow large swirl and small ones that hold *far less energy than it*, strain of order one makes its law non-Gaussian.
2. **Strain alone doesn't do that.** Give all swirls equal energies and each its own stirring: then the law at one time is exactly Gaussian, at any strain and any number of pairs (judge, by hand and by draws). What spoils it is how unequal the energies are. I hadn't tried this case, and it is one of our exact demands.
3. **Withdrawn:** that a Gaussian sea "doesn't survive the brake where it strains by order one"; that this ends the route; that it survives for turning, or for many weak partners. (Turning with the brake on gives flatness 3.5 to 3.8. Many weak partners that pull the same small swirls add up to one strain that obeys the one-swirl law.)
4. In a sea that nothing changes, legs and energies can grow without end. The borders are in section 1. With the brake, or with a loss the small swirls make themselves, that need not happen.

## 1. A sea nothing changes
Two small swirls b, c strained by one sea swirl a, loss m each:

    b' = -m b + A_b a c ,      c' = -m c + A_c a b ,      lam² = A_b A_c

- **lam² < 0, turning:** the legs swing, as in memories.md. Averages over a Gaussian a fade. No trouble.
- **lam² > 0, straining:** b and c combine to exp(-mt +- lam I), I = int a dt. For Gaussian a with variance s² and memory tau, < I² > = 2 s² tau t at late times, so

    mean leg ~ exp( -m t + lam² s² tau t ) ,       energies ~ exp( -2 m t + 4 lam² s² tau t )

  The mean leg stays bounded only for lam² s² tau/m < 1; the energies, and the exchange of a with the pair, only for < 1/2. (I first gave 1 for the exchange: wrong. For a trio's product of three legs the border is 3, 1 or 1/3, by which legs are strained and by whom: judge.) For a frozen a, < I² > = s² t²: no loss m is enough.
- *Where a flow sits.* Let lam s be the strain rate and 1/m the lifetime. For swirls of like size, strain, 1/lifetime and 1/memory are all about one turnover rate, so the number is of order one, by estimate. That can't place a flow against borders of 1/3, 1/2, 1 or 3. A larger swirl lives longer, a smaller one is strained less by its own size: neither makes the number small.
- *In print* (search summaries only, papers not read): ordered cumulants, made for linear equations with random coefficients, are described as an expansion for short memory ([review in a preprint](https://www.arxiv.org/pdf/quant-ph/0209153)). I found no sentence giving the exact condition, so none is quoted.

## 2. One slow large swirl with its brake, solved
N small pairs b, c, each stirred to energy F, loss m, all strained by the same large swirl a. a has loss n much below m, white stirring that alone would give it energy F_a, coupling A_a = -(A_b + A_c). N large with N F fixed, *so each pair holds far less energy than a:* the pairs' averages then follow a's course without scatter. With a slow, its brake rate included, they settle at each a:

    < b c > = a F (A_b + A_c) / (2m (1 - x)) ,       x = A_b A_c a² / m²                                  (1)
    a' = -n a - kap a/(1 - x) + stirring ,            kap = N F A_a² / (2m)                                 (2)

The brake isn't a plain loss: it depends on a itself. The settled law of a follows, with nothing assumed about it:

    p(a)  ~  exp( -a²/(2 F_a) ) (1 - x)^g ,           g = kap m² / (2 n F_a A_b A_c)                        (3)

- **A_b A_c > 0, straining:** p ends at |a| = m / sqrt(A_b A_c). *A slow large swirl can't strain small ones faster than they lose energy.* That is the very place where the sea of section 1 had no answer. The bound doesn't depend on N F; only the approach to it does.
- **A_b A_c < 0, turning:** the brake weakens for strong a, and the law gets a sharp middle and wide wings.
- **Gaussian only** if x stays small wherever a goes: weak strain, plain loss kap.

**Check by draws** (m = 1, F_a = 1, a and pair averages marched together):

| case | n/m | < a² > draws, (3) | flatness draws, (3); Gaussian 3 | beyond the bound |
|---|---|---|---|---|
| straining, A = 1, 1, -2 | .02 | .205, .179 | 2.56, 2.25 | 1.8% |
| | .005 | .187, .179 | 2.38, 2.25 | .7% |
| turning, A = 2, -1, -1 | .02 | .642, .637 | 3.51, 3.59 | no bound |
| | .005 | .643, .637 | 3.60, 3.59 | no bound |

(3) is the limit of a very slow a with kap falling as n does (N F = n here, or 4n); the draws go towards it, slowly: with A = 3, 1, -4 the judge finds .101 against .080 at n = .01 and .086 at .002. At like rates (n = .3 to 3) the same net gives flatness 2.9 to 3.0, near Gaussian. For a finite n the bound is soft: a passes it for a while, the pairs grow, and push it back.

## 3. What this does to the earlier pages
- memories.md, section 4 stays true as mathematics for a sea that nothing changes. As a claim about a fluid it is neither shown nor ended here.
- The two seas of memories.md are laws set at the start. Section 2 shows the other side: with the brake, the equations choose the law. *For every law* may ask for more than a fluid does. How far they choose it with many large swirls isn't shown.
- (2) is the simplest case of Eydis's equation for one swirl whose state is held (`push/carried/eydis.md`, (2)): there the law of q is an unknown too. Mine adds what that law looks like and that it isn't Gaussian. The credit for the equation is Eydis's.

## 4. Choices, and what forces each
| Choice | Forced by |
|---|---|
| Slow a (n much below m) | the simplest solvable case; the check shows the drift at finite n |
| Endlessly many small pairs, no scatter, so no chance push on a | simplest case. With few pairs the push comes in and helps to feed a. **Gap** |
| Small swirls don't exchange among themselves; plain loss m | simplest case; in a flow m is itself the others' doing. **Gap** |
| Small swirls with far less energy than a | nothing. **This is what makes the law non-Gaussian** |
| White stirring of a; equal loss and stirring of b and c; one direction of strain | simplest case. White stirring shapes (3) |
| One large swirl, scalar, made-up couplings | **Limit:** nothing shown for several, for real waves, or near walls |
| "Of order one" for a flow | estimate, not measured |

## 5. Does the bound hold when the small swirls' loss is made by each other? By scaling: no
Let the small ones disturb each other, so that m isn't given but grows with their own strength, m = c sqrt(E) (*a claim: turnover sets the loss;* c not known here and not put in).
Then strain can't outrun m for long: E grows until m has caught up, sqrt(A_b A_c) |a| = m, that is

    E(a) ~ A_b A_c a² / c² ,       brake ~ N A_a E(a) ~ a|a|                                             (4)

**The bound turns into a drag.** The large swirl may be as strong as it likes; the small ones follow it, and take energy from it at a rate ~ |a|³. A sharp stop at a given strain was the work of a loss put in by hand. *Withdrawn as a lead:* "small swirls keep a slow larger one from straining them faster than they fade", as a limit on a. What is left is weaker and older: strained small swirls grow until their own turnover matches the strain.
The law of a then has wings that fall as exp(-const |a|³), so not Gaussian, again only where the small ones hold little energy and stay fast beside a. Where the energy goes that the small ones hand on isn't in this scaling.

## 6. Does the brake say anything here that scaling doesn't? (added while sections 1 to 5 were before their judge; by hand, unjudged)
**Next to nothing. The line is closed.**
- *What scaling gives by itself:* E(a) ~ a² and a brake ~ a|a|. Any theory in which the strain is the only rate has that. No gain.
- *What is more than scaling:* the shape of a's law. With n negligible and white stirring, (4) gives p(a) ~ exp(-const |a|³). Its width holds the unknown c, its *shape* doesn't: flatness 2.42, no number chosen.
- *What that rests on:* the brake follows a at once and without scatter, so a must be slow beside the small swirls. But their rate is now the strain by a itself, and a's own rate through the brake grows with a in the same way. The ratio of the two is a fixed number, set by how much energy the small ones hold beside a. It is small only for swirls much smaller than a. Those are fed by the sizes between, not by a. **So the shape needs a gap in size that the flow doesn't have.**
- *And it fades.* With M large swirls straining together, p ~ exp(-const S³), S² the sum of their squares, flatness of one of them (`programs/drag_shape.log.txt`):

| M | 1 | 2 | 3 | 6 | 10 | 30 |
|---|---|---|---|---|---|---|
| flatness | 2.42 | 2.55 | 2.63 | 2.76 | 2.84 | 2.94 |

  With many, each is close to Gaussian again. That holds for each one alone, with M swirls pulling in different directions. If they all pull the same small swirls the same way, their *sum* keeps the one-swirl law, however many they are (judge).
**What would reopen it:** a rule for the small swirls' answer to a strain that changes as fast as they do, without a chosen number. That is the closure problem itself.

**Not checked:** (1) to (4) by a second hand; equal sharing isn't met here, by construction (no chance push).
