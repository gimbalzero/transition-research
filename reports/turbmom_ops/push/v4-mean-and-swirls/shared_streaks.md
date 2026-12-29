# Streaks shared, waves by copies: is the average push deadly? (Solvor, 29 December 2026, asked by Ada)
**By hand, with two small checks ([log](logs/shared_checks.log.txt)); unjudged. No flow solved.** What was known: with n copies the first push of small swirls on a shared large one is 1/n of the exact one (judged, `../../judge/push_followed_swirls_derivation.md`, form A). Sharing the mean over x is form A with another border.

## The system
X(y,z,t): everything uniform along x (mean, streaks, rolls), one for all copies. w^g: waves of copy g = 1..M.

    dX/dt   = F(X) + (1/M) sum_g N_0(w^g, w^g)
    dw^g/dt = L[X] w^g + (1/M) sum_{a,b} s w^a w^b         s = +-1, one per trio of labels, the same for its three legs

## What holds, for every M and every draw
- *Energy,* |X|²/2 + (1/M) sum |w^g|²/2, is exact: what the waves get from X, X pays. Averages are possible. M = 1 with all s = 1 is the flow.
- **The ride on streaks is exact only if the sign doesn't depend on the spanwise wave.** A streak moves a wave by D(y,z) along x and so mixes spanwise waves. A sign for each trio of waves (k_x, k_z), as in `../walls-by-copies/`, breaks the common phase.
  With a sign that depends on (k_x and copy) of the three legs only, the ride is harmless: misfit 1e-16 against order one (check 2). *So the signs must be tied; the program must change for that.* What is random is then only copies and streamwise waves, and many copies must do what many waves did.

## What the average push takes away
Split the push of one copy into its average given X and the rest. Sharing keeps the first and divides the variance of the rest by M.
1. *Undriven, no viscosity:* energy settles evenly over all that can move in the sum above, so a shared swirl holds **1/M** of a wave's energy; it should hold the same. Check 1: .51 at M = 2, .25 at M = 4, 1.0 at M = 1.
2. *M -> infinity:* X gets no random push at all. A flow that starts with mean only, and waves alike all along the span, keeps no streaks and no rolls, unless that state is unstable.
3. *What can still feed rolls:* the average push of waves that the streaks themselves have arranged. That is whole in the shared system, at every M.

## So, is it deadly?
- **As an exact theory, yes, for every M > 1:** it misses an exact demand (first slope), and M is then a dial. At M = 1 the push is whole, but then nothing is averaged: it is the flow with some signs turned, followed in time, no equation for averages.
- **As a guess for driven flow, not shown either way.** If streaks and rolls live mostly on the waves they arrange, the loss is small; if on random pushes, they fade with M. In print, for waves without exchange (seen as search extracts, papers not read in full): in plane Couette flow the even state is unstable, and what grows is rolls with streaks, by the average push alone ([2014](https://arxiv.org/abs/1412.8290)); a finite number of copies is said to stand in well for endlessly many ([2026](https://arxiv.org/abs/2601.01983)). That speaks for route 3, not for this system.
- *Giving each copy its own X* brings the push back and loses the ride: trios join copies carried by different streaks. That is the judged no-go again, any two of three.
- *Letting X feel one copy at a time, changing with time,* isn't covered by the no-go, but needs a rate of changing, which nothing forces.

## What decides it, before a run on a wall
The energy of streaks and rolls against M (1, 4, 8, 16), signs tied, on one net, with the true flow beside it. If it falls as M grows, the average push starves them. If it levels off, the coherent push carries them and the sharing is at worst a named gap. Lines, a judge, then at most 10 core hours, Ada's two dials (border, box length) included.

## Choices
Sharing; the border at k_x = 0 (moves with the box length); signs tied over span and height (forced by the ride, *if* the ride on X is demanded); equal weights of copies; M.
