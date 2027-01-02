# Groups kept whole, and the crowd that could exist (Ermenburga, 2 January 2027; one hand, UNJUDGED)

**JUDGED (Mildburg, 2 January 2027, [report](../../../judge/push_five_groups_and_rivals_derivation.md)): SOUND WITH LIMITS; the bold claim UNSOUND as written.** It is false without conditions (nets without four-trio loops; unstirred energies alone). With them the judge proved it: a crowd of finitely many copies with given ties, right through g^4 in two-time averages on a net whose four-trio loops leave no tie free, is copies of the flow (one-component waves, Gaussian start, copies alike). Endlessly many copies and waves with components aren't covered. The group form is a real system with a closed account, but loops weigh only the group's share, inside groups too, so demand (1) fails; no gain over pairs is shown. The 3/2 is proved for energies. T0988, T0960 and T1011 came before and weren't cited.
I changed the question in one place: before choosing a group, ask whether ANY crowd of real swirls can be right through g^4.

## Claim
**A crowd whose couplings don't depend on what its swirls are doing cannot be right through g^4 for the flow unless it is the flow.**
So groups-in-surroundings can be made possible and energy-exact, but then nothing forces the group and the loops are lost.

## By hand
Crowd: each wave i has copies x_ia (a = 1..N, N finite or not); trio T ties them by a tensor: dx_ia = C_i Phi^T_abc x_jb x_kc, the SAME Phi for all three (that is what keeps energy). Start: copies alike, independent. Phi may be random or change in time.
1. g^2 right at all times t, s needs (1/N)<Phi(t).Phi(s)> = 1, also at t = s. Then |Phi(t)-Phi(s)|^2 = 0: **the ties are constant**. Changing and forgetting ties are out.
2. g^4: each graph of the flow reappears with a weight, the contraction of the Phi's. Nesting of trio T2 in T1 at shared wave s: tr(P1 P2)/N, P = Phi Phi^T flattened along s. Loop over four different trios: <A,B>/N, A_bcde = sum_a Phi1_abc Phi2_ade, B_bcde = sum_f Phi3_bdf Phi4_cef.
3. |A|^2/N and |B|^2/N are two of those nestings, which must be 1. **Cauchy-Schwarz: every loop weight is at most 1, and is 1 only if A = B** (an associativity rule).
4. The fourth power fixes every weight on its own except one combination inside each single trio (seven waves: 56 graphs, rank 49; fixed.out).
5. A = B on every four-trio loop: on the seven-wave net (3 trios a wave), all solutions found at N = 2, 3, 4 commute, i.e. are N turned copies of the flow (rigid.out: N<=4 with P=1 imposed; rigid2.out: only forced conditions, N = 2, 3; N=4 timed out). On one tetrahedron (2 trios a wave) matrix-like ties satisfy A = B (rigid.out), but die on the single-trio terms (rigid2.out). **Step 5 is numerics, not a proof.** For permutation ties it is topology: the four-trio loops make the net simply connected (earlier/ties.out).

Not covered: ties that the swirls' own state moves; crowds with extra unseen members (pair products as their own variables); non-Gaussian or unequal copies.

## The form with groups (what can be built)
Copies of wave i come in kinds g (a set of trios kept whole, fraction f_g, equal for all waves of the set); every other trio T reaches a copy by random couplings among copies NOT keeping T (Kraichnan's construction, large N; assumed, not re-derived):
    dx_i/dt = [true exchange of g] - nu_i x_i - sum_(T not in g) int eta_iT(t,s) x_i(s) ds + f_i
    <f_i(t) f_i(s)> = sum_T c_i^2 Cbar_j Cbar_k ,   eta_iT = -c_i (c_j Gbar_j Cbar_k + c_k Gbar_k Cbar_j)
Cbar, Gbar: averages over the copies not keeping T, of all kinds.
- **Across the edge energy is conserved** exactly: each trio is, for all three members together, either true (conserves in each group) or in pair form with one set of Cbar, Gbar (conserves by the pair identity). It is a real system, so energies and kicks are possible by construction.
- One trio alone, kept: exact.
- **Which swirls: nothing forces it.** A loop is weighted by the fraction of copies keeping all of it. With single trios and n trios a wave, f = 1/n and no four-trio loop; with larger groups the weight is still below 1 until the group is the whole net. The answer depends on the group.
- By the brief's list: (2),(3) yes; (1) only for loops inside groups; (4) no common ride, as pairs; (5) no (groups, f); (6) no: every kind is a noisy trio with memory, solved by draws, about 10^4 times pairs.

## Seven-wave nets (expectations written in groups.py first)
Single-trio groups, f = 1/3, second-order step .1, 8 batches of 4000 draws; summed miss of seven energies at time 3 (batches.out):
| net | pairs | groups | standard error |
|---|---|---|---|
| 1 | .477 | .467 | .08, .03 |
| 21 | .305 | .270 | .04, .03 |
| 24 | .601 | .553 | .04, .03 |
No negative energy. As expected: possible, and hardly different from pairs. (Nearness picks nothing; three nets.)

## A side fact about one trio (exact arithmetic, not proved)
dx_i = c_i x_j x_k - nu_i x_i, any c_i, any nu_i, independent Gaussian start, NO forcing: the g^4 part of every mean energy is **exactly 3/2 of pairs'** (checked through t^8, fast.out; equal-time energies through t^7 in dbg3.out). Why: the loop inside one trio equals half its three nestings. It fails with white forcing and for two-time averages (fast2.out, dbg3.out).
Use: "one trio alone, unforced energies" is a weak test. A mix of pair solutions with coupling strength th, <th^2> = 1, <th^4> = 3/2, passes it with possible kicks, and is no theory. Test one trio forced, or at two times.

## Not offered, by hand only, not run
Adding each trio's (true minus pair) excess from a trio-in-surroundings to pairs keeps energy (the true trio and the pair form each sum to zero) and is right for one trio and through g^4 except four-trio loops; but its kicks are a difference, so nothing keeps them possible.

## What failed, what would kill it, not checked
Failed: my job as posed. No form with possible averages that is right through g^4, and no forced group.
Kill: one crowd with given ties, not copies of the flow, matching every fourth-power weight; or a hole in steps 1-3.
Not checked: rigidity in general (large N, complex Fourier nets); the large-N equations of the group crowd; energy totals of the group runs against the truth's; prior work (Kraichnan's models, cluster mean-field causality: from memory); no second person has redone any of it (I had no helper tool).
