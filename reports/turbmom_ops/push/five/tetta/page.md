# Why a finite form can't be exact beyond pairs and stay possible (Tetta, sceptic; 2 January 2027; one hand, UNJUDGED)

**JUDGED (Saethryth, 2 January 2027, [report](../../../judge/push_five_no_finite_form_derivation.md)): the theorem under (S) SOUND WITH LIMITS; the title and the first paragraph UNSOUND.** "Demands (1) and (2) alone do it" is false: the bare series cut at g^4 and squared meets both. (S), holding pairs and the loop once each in the form's own full lines, does the work, and for more than four leaves cross averages between waves with the same leaves are needed too. Not covered and missing from the list: one-time averages of few waves, ratios, forms only nearly exact. The loss figure -0.30 is for free corners; with Navier-Stokes corners it was rare and small (-.02). T1011, T0988 and T0960 held the core argument before, for copies; the remark in notes.md that no line does is wrong. May not be said: that no finite form can work, or that the goal is impossible.

**Claim.** Energies are squares of summed amplitudes. A form that is exact through g^4 already holds some cross terms of
such squares, and a square can't be held in part: positivity then demands all of them. A finite set of equations
in averages can't hold all. Demands (1) and (2) alone do it; (3) to (6) aren't used.

## 1. Smallest case by hand
Four filled waves 1,2,3,4 (Gaussian, unit energy, independent); every other wave empty; the wave for each subset of
{1234}: 15 waves, 25 trios. Wave m = 1234 is first reached through three trios in a row, by 15 trees
(caterpillars ((12)3)4 and balanced (12)(34)). At first order in time
  b_m = t^3 x1x2x3x4 SUM_T v_T ,   v_T = (three corners of T) / 6 or 3
  truth      E_m = t^6 (SUM_T v_T)^2
  pairs      E_m = t^6  SUM_T v_T^2
  any form   E_m = t^6  SUM_TT' M_TT' v_T v_T' ,  M = weight the form gives that diagram (one diagram = two trees glued).
For pairs + every four-trio loop, M = 1 on T=T' (15) and on trees one move apart (60), 0 on the other 150
(120 glue to the prism, 30 to K33). That M is I + (line graph of Petersen), with eigenvalue **-1, five times**.
With corners all of size 1 and suitable signs:  **truth +1/9, pairs +2/3, pairs+loops -5/9.**
With real Navier-Stokes corners (random wavevectors and polarisations, no chosen signs): negative in 1.8% of 20,000,
lowest -0.63 of pairs.

## 2. The general statement
Class: equations whose terms are sums over the net with net-independent weights, power series (or polynomial) in the
couplings and averages; and **(S)** they hold the pairs' term and the four-trio loop in their own full lines, counting
no diagram twice. (1) puts the loop there; (S) says it is there at every depth.
(2) here: no negative energy on any net (waves may carry several components) from any Gaussian start.

**Step 1.** By (S), M_TT = 1, and M_TT' = 1 if T' is one move from T (their glued graph is pairs' chain, or one
four-trio loop in full lines). This holds whatever the higher terms are.
**Step 2.** Give every tree its own waves; then the v_T are free numbers and (2) says M has no negative direction:
M_TT' = <u_T, u_T'> for some vectors u. Length 1 and overlap 1 force u_T = u_T' (Cauchy-Schwarz).
**Step 3.** All trees with given leaves are joined by such moves (standard; from memory). So **every M_TT' = 1**:
the form is the truth at leading order in every empty wave, with every two-tree diagram at full weight.
**Step 4a.** Those include two caterpillars that glue to graphs no line or corner insertion can build, at every size
(checked to 14 trios). So: **no finite list of loops in pair averages.**
**Step 4b.** Take two caterpillars on k^2 leaves, the j-th leaf of the i-th stretch of one joined to the i-th leaf of the
j-th stretch of the other. Shrinking each stretch to a point gives the complete graph K(k,k): such diagrams have no
bounded width. A finite system whose unknowns carry at most r wave labels (pairs, triples, corner functions,
ladders iterated without end) only ever builds diagrams of bounded width (hyperedge-replacement theorem, Courcelle;
from memory). So: **no finite closed system of averages of any fixed order**, under (S).

**Not covered** (each is a real gap in the proof):
- terms that are not power series: roots, max, eigenvalue clipping;
- unknowns that are not averages with a fixed number of waves: sampled amplitudes, whole distributions, endlessly
  many averages;
- forms without (S), e.g. a higher term that re-weighs a diagram already held;
- weights that look at the net;
- (2) asked only of stirred, filled flows;
- forms that live only on Navier-Stokes (paths, places): section 1 holds for its corners, steps 2 to 4 use free nets.

## 3. What holds the loops back?
- **No small number: agreed for fixed signs.** In pairs' steady state the forgetting rate obeys eta^2 ~ n A^2 C (n partners).
  The first corner correction sums one free wave: relative size n A^2 C / eta^2 = 1 if the signs agree, n^(-1/2) if
  they are random. Crowding helps only by scrambled signs; Navier-Stokes corners are fixed smooth functions, and
  T1010 found the loop staying .03 to 1.7 of pairs' next correction in a large crowd.
- **Loss doesn't save (2).** m's whole energy is of the order the form gets wrong, so weak exchange changes nothing,
  and at early times loss changes nothing. Steady state, leaves stirred, equal loss on every wave, lowest order:
  closure = SUM M_TT' K_TT' v_T v_T' (K = the truth's table); M*K has five negative eigenvalues. Free corners reach
  **-0.30 of pairs** (unit corners: none negative, lowest +.13). Waldrada's "none negative with loss 1" is about
  three nets where the failure sat later; it doesn't carry over.
- **In the truth nothing holds the loops alone.** They aren't small: 1/9 = 2/3 plus terms that nearly cancel it,
  all inside one square.

## 4. What the old papers say (detail and marks in notes.md)
- Kraichnan 1961: a model system obeys pairs, so pairs is possible; adding the next irreducible terms diverges late on
  a random oscillator ("inadmissible higher approximations"). Read by a colleague in full, by me only as her summary.
- Stefanucci et al. 2014 (electrons): vertex terms give negative spectra; cure = complete the square with more diagrams,
  and exactly conserving *and* positive forms are "exceptional" (HTML read, first 100,000 characters). Same idea as here.
- Pawula 1967: a Kramers-Moyal series stops at second order or not at all (search summary). The nearest kin.
- Not found: this statement for closures of fluids or nets. That is a shallow search, no proof of novelty.

## Checked, choices, failures
- Second route: the closure itself marched in time on the 15-wave net, with its own diagram list from K4 (march3.py):
  E_m/t^6 = -0.553 (t=.05, 24 steps, tending to about -0.55; -5/9 expected at t=0), pairs .665 (2/3). Truth by
  direct integration over leaf values: .1097, .1109 (1/9). Lines in lines.txt before the runs.
- My first march was wrong (end weights seeded empty waves: pairs gave 102); mended, and the first T=0.05 rows are used.
- Choices: unit corners picked by sign search (existence only); Gaussian leaves; equal loss rates; NNI = "one move".
- **Kills this:** a finite form with (S) that stays non-negative on all nets; a flaw in step 2 or 3; a judge finding
  the march and M share an error (both are mine).
- Not checked: Navier-Stokes corners beyond three trios in a row; smaller nets than 15 waves with repeated leaves; the
  lossy steady state by marching; unequal losses; steps 4a/4b beyond what is stated.
