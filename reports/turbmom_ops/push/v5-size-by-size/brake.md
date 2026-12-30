# Does a Gaussian sea survive the brake? (Marit, 30 December 2026)
**HINT: one hand, unjudged.** Hand work, with one small check by draws (`programs/brake_check.py.txt`, log beside it; made-up net, no flow). Ada's question before any work on the straining Gaussian sea. Follows [memories.md](memories.md), section 4.

## Answer
1. **Not where it is needed.** A sea swirl that only turns a trio stays harmless. One that *strains* small swirls by order one within their lifetime can't be Gaussian: the small swirls grow, brake it, and so shape its law.
2. **Without the brake the Gaussian claim gives no finite answer there.** For a straining sea that nothing changes, the exchange is infinite once strain² x memory x lifetime passes 1, and the energies already at 1/2. For a frozen sea it is infinite at any strain.
3. **It does survive for many weak partners,** each changing little in one lifetime. Then the brake is a plain loss. But that is the ground of the pair closure, and nothing new.
4. **So "a Gaussian sea whose pair memories are enough" ends here** as a route for carried *and strained* trios. For one slow large swirl a law comes out of its own brake (section 2), with no claim on it; its upper bound belongs to a loss put in by hand (section 5).

## 1. A sea nothing changes
Two small swirls b, c strained by one sea swirl a, loss m each:

    b' = -m b + A_b a c ,      c' = -m c + A_c a b ,      lam² = A_b A_c

- **lam² < 0, turning:** the legs swing, as in memories.md. Averages over a Gaussian a fade. No trouble.
- **lam² > 0, straining:** b and c combine to exp(-mt +- lam I), I = int a dt. For Gaussian a with variance s² and memory tau, < I² > = 2 s² tau t at late times, so

    mean leg ~ exp( -m t + lam² s² tau t ) ,       energies ~ exp( -2 m t + 4 lam² s² tau t )

  Finite only for lam² s² tau/m < 1, and < 1/2 for the energies. For a frozen a, < I² > = s² t²: no loss m is enough.
- *Where a flow sits.* Let lam s be the strain rate and 1/m the lifetime. For swirls of like size, strain, 1/lifetime and 1/memory are all about one turnover rate, so the number is of order one: at the border, by estimate. A larger swirl lives longer, a smaller one is strained less by its own size: neither makes the number small.
- *Our record says the same from another side:* `push/trio-in-sea/` form N has no answer at strong exchange "in a sea that never tires", and `push/sea-first/` grows with unequal losses.
- *In print* (search summaries only, papers not read): ordered cumulants, made for linear equations with random coefficients, are described as an expansion for short memory ([review in a preprint](https://www.arxiv.org/pdf/quant-ph/0209153)). I found no sentence giving the exact condition, so none is quoted.

## 2. One slow large swirl with its brake, solved
N small pairs b, c, each stirred to energy F, loss m, all strained by the same large swirl a. a has loss n much below m, white stirring that alone would give it energy F_a, coupling A_a = -(A_b + A_c). N large with N F fixed: the pairs' averages then follow a's course without scatter. With a slow, they settle at each a:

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

(3) is the limit of a very slow a; the draws go towards it. For a finite n the bound is soft: a passes it for a while, the pairs grow, and push it back.

## 3. What this does to the earlier pages
- memories.md, section 4: "with a Gaussian sea its pair memories are enough" stays true as mathematics for a sea that nothing changes. **As a claim about a fluid it is kept only for turning, and for weak strain.**
- The two seas of memories.md are laws set at the start. Section 2 shows the other side: with the brake, the equations choose the law. *For every law* may ask for more than a fluid does. How far they choose it with many large swirls isn't shown.
- (2) is the simplest case of Eydis's equation for one swirl whose state is held (`push/carried/eydis.md`, (2)): there the law of q is an unknown too. Mine adds what that law looks like and that it isn't Gaussian. The credit for the equation is Eydis's.

## 4. Choices, and what forces each
| Choice | Forced by |
|---|---|
| Slow a (n much below m) | the simplest solvable case; the check shows the drift at finite n |
| Endlessly many small pairs, no scatter, so no chance push on a | simplest case. With few pairs the push comes in and helps to feed a. **Gap** |
| Small swirls don't exchange among themselves; plain loss m | simplest case; in a flow m is itself the others' doing. **Gap** |
| One large swirl, scalar, made-up couplings | **Limit:** nothing shown for several, for real waves, or near walls |
| "Of order one" for a flow | estimate, not measured |

## 5. Does the bound hold when the small swirls' loss is made by each other? By scaling: no
Let the small ones disturb each other, so that m isn't given but grows with their own strength, m = c sqrt(E) (*a claim: turnover sets the loss;* c not known here and not put in).
Then strain can't outrun m for long: E grows until m has caught up, sqrt(A_b A_c) |a| = m, that is

    E(a) ~ A_b A_c a² / c² ,       brake ~ N A_a E(a) ~ a|a|                                             (4)

**The bound turns into a drag.** The large swirl may be as strong as it likes; the small ones follow it, and take energy from it at a rate ~ |a|³. A sharp stop at a given strain was the work of a loss put in by hand. *Withdrawn as a lead:* "small swirls keep a slow larger one from straining them faster than they fade", as a limit on a. What is left is weaker and older: strained small swirls grow until their own turnover matches the strain.
The law of a then has wings that fall as exp(-const |a|³), so still not Gaussian, and answer 1 stands, at the level of an estimate. Where the energy goes that the small ones hand on isn't in this scaling.

## 6. Does the brake say anything here that scaling doesn't? (added while sections 1 to 5 were before their judge; by hand, unjudged)
**Next to nothing. The line is closed.**
- *What scaling gives by itself:* E(a) ~ a² and a brake ~ a|a|. Any theory in which the strain is the only rate has that. No gain.
- *What is more than scaling:* the shape of a's law. With n negligible and white stirring, (4) gives p(a) ~ exp(-const |a|³). Its width holds the unknown c, its *shape* doesn't: flatness 2.42, no number chosen.
- *What that rests on:* the brake follows a at once and without scatter, so a must be slow beside the small swirls. But their rate is now the strain by a itself, and a's own rate through the brake grows with a in the same way. The ratio of the two is a fixed number, set by how much energy the small ones hold beside a. It is small only for swirls much smaller than a. Those are fed by the sizes between, not by a. **So the shape needs a gap in size that the flow doesn't have.**
- *And it fades.* With M large swirls straining together, p ~ exp(-const S³), S² the sum of their squares, flatness of one of them (`programs/drag_shape.log.txt`):

| M | 1 | 2 | 3 | 6 | 10 | 30 |
|---|---|---|---|---|---|---|
| flatness | 2.42 | 2.55 | 2.63 | 2.76 | 2.84 | 2.94 |

  With many, each is close to Gaussian again. So the brake speaks against the Gaussian claim where *few* large swirls do the straining, and hardly where many do.
**What would reopen it:** a rule for the small swirls' answer to a strain that changes as fast as they do, without a chosen number. That is the closure problem itself.

**Not checked:** (1) to (4) by a second hand; equal sharing isn't met here, by construction (no chance push).
