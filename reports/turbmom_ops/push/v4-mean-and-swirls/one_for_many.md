# Can one patch of small swirls stand for many? (Solvor, 30 December 2026)
**DRAFT, unjudged; a search of the record and a colleague's counterexamples come first.** By hand, checked on a model solved exactly ([log](logs/one_for_many.log.txt)); no flow run. Question and first guess from Ada.

## 1. The case
One large swirl A lies over N patches of small swirls, f_j its pattern's value in patch j, (1/N) sum f_j² = 1. s_j is the product of small swirls in patch j that pushes A. Energies are per volume. The exchange keeps energy:

    dA/dt = ... + (c/N) sum_j f_j s_j ,        small energy in patch j:  de_j/dt = ... - c f_j A s_j

To second order in c the small swirls answer A and also push by chance: s_j = xi_j + c f_j int chi(t-t') A(t') dt'. The xi_j of different patches are strangers and alike. Then A receives

    brake   c² chi * A          (the N answers add up: no N left)
    kick    variance c² <xi²>/N
    and each small patch feels  c² <A²>  as the forcing or loss through A.

**In words:** the answers of the patches agree, so they add; their chances don't, so they mostly cancel.

## 2. A scheme with M patches and fixed weights
A receives c sum_m a_m f_m s_m from the M followed patches; they feel b c f_m A. The three demands are

    brake:  b sum_m a_m f_m² = 1        kick:  sum_m a_m² f_m² = 1/N        feel:  b² = 1  (if <A²> is right)

By Cauchy's inequality (sum a f²)² <= (sum a² f²)(sum f²). So all three hold only if

    **sum over the followed patches of f_m²  >=  N ,**

that is, only if as much of the large pattern is followed as there is. For patches that sample the pattern fairly: **M >= N.**
- *One number carries it:* (kick x feel)/(brake)² doesn't change when A is rescaled. It is 1/N in the flow and at least 1/M in the scheme. So measuring A in other units, or giving patches other weights in the energy, doesn't help.
- *Weights that vary at random* don't help, if they know nothing of the patch: the average of a² is never below the square of the average of a.
- Two of the three can always be had. Ada's two cases are the first two rows below; energy is kept trio by trio in rows 1 and 3.

| One patch for N = 16, model solved exactly | large energy / flow's | small energy lost through A / flow's | exchange |
|---|---|---|---|
| brake and feel right | 16 | 16 | balances |
| kick and feel right | 2.9 | 12 | small pay 4 times what A gets |
| brake and kick right | 1 | 16 | balances |
| 8 patches, brake and feel right | 2 | 2 | balances |
| 16 patches | 1 | 1 | balances |

## 3. What it takes to get round it
The bound uses: patches that are strangers; weights that don't tell answer from chance. So a scheme must **part the answer from the chance push**, pass the first on whole and the second at 1/sqrt(N). And then the small must *pay* for the kick at 1/N of it, while the patch feels the whole of A and pays 1/sqrt(N).
- *The answer known by a law:* that is a closure of the brake and the kick, Marit's (3) and (4).
- *Twins:* two patches with the same chance under +A and -A. Half their difference is the answer, half their sum the chance. In the model the large energy then comes out right, **but the payment doesn't:** the small gain energy where they should lose it. And twins of real swirls part company by themselves, so "the same chance" lasts only for a while.
- *Averages in place of a patch:* pair averages hold brake and kick apart from the start, with N counted. That is the route we came from.
I know no way that keeps energy and isn't one of these. Not shown that there is none.

## 4. How much does the wrong kick matter?
In a scheme with brake and feel right the kick on A, set against the brake, is e/E_A, the small swirls' energy per volume over the large one's, where the flow has e/(N E_A). In the flow this is small, and a large swirl lives on the mean flow. In the scheme:
- if every factor of size holds the same energy (a claim for walls), e/E_A is of order one at *any* size ratio: it doesn't fade;
- for a spectrum k^(-5/3) it fades as r^(-2/3): .25 at a ratio of 8.
*This is a comparison of two terms, not an error in a mean flow.* Trios whose members fit into one box are followed whole and aren't touched by any of this; the bound is about trios that reach from one box into a larger one.

## 5. Answer to Ada
**One patch, or any fixed number below N, with fixed weights: no.** To second order, for patches that are strangers, exactly. It isn't steady against chance alone: it is brake, kick *and* what the small swirls feel, three demands on two free numbers.
What a scheme would need is a law for the answer, apart from the chance push, with the payment closed. That is the same open statement as in versions 2 and 5. So small boxes don't go round it. The route is closed for fixed weights, not for a scheme that brings such a law.

*False if:* patches aren't strangers over the life of the answer (long streaks, one large swirl over all); the kick on large swirls doesn't matter in the flow asked about and may be cut out, its energy paid elsewhere; higher orders in c change the count.

## Choices
f_j² = 1 on average; second order; one large swirl at a time (many at once add up for strangers); in the model, linear small swirls with a given stirring.
