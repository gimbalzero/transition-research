JUDGE REPORT  mode=DERIVATION  item=D51  commit=7d779c87a1f3be6cdfd08b8cb2eb1dd142b0f2fc
VERDICT: SOUND WITH LIMITS
The strict comparison survives position dependence under the stated monotonicity, axis and continuation hypotheses.

FINDINGS (reports/turbmom_derivations.md)
1. Lines 4639–4648 and 4695–4696. The proof needs the continued plane branch at slightly higher S through half defect. I verified the argument conditional on W. Local Lipschitz control away from zero stress gives no uniform bound at the axis by itself. The text's sufficient-condition aside does not establish W for the examples. The perturbation needs only sufficiently small positive ε. A neighbourhood of rates can require positions beyond 1, even though the final comparison only concerns the inner half.
2. Lines 4625–4638 and 4672–4704. Integrated momentum gives fR with R asymptotic to Sξ/2 in both geometries. A gives X proportional to S^(−1/(m+1)) and R proportional to S^(m/(m+1)) at fixed small defect. These powers follow from integration, with N₀ and m assumed, not calibrated. Raising plane S gives strict initial ordering. At first equal R, M makes the plane inverse slope at least as large as the round one, and the disc average strictly exceeds the local value, forcing (R_plane−R_round)′ positive. At first equal X alone the lower round R forces (X_round−X_plane)′ positive. Both contradict left contact. W preserves weak ordering in the limit. At the common endpoint X equality forces R equality by the left derivative, and the strict disc inequality then forbids it.
3. Lines 4706–4735. An overall multiplier rescales both rates. The 0.82–1.0 ratio band (scorecard.py:115) is seen, with no guaranteed gap. Measured position samples (including SHL31, commit 3fa184f) violate M as tabulated. Small rises do not establish physical nonmonotonicity beyond experimental uncertainty.
4. Pinned verify_logs.py --jobs 2 replay of validation/turbmom_d51_cmono.py passed. Seed 49 gave 60 ratios 1.01426–1.10508 and maximum tolerance change 5.2e−6. These are checks of examples. No blind prediction, new calibrated coefficient or uncertainty band.

WHAT THE RESULT MAY CLAIM: Strict ordering conditional on M, A, W and positive self-similar thin jets.
WHAT IT MAY NOT CLAIM: Exclusion of all position-dependent closures or a finite error floor.
NOT CHECKED: General W sufficiency, finite-Re effects, literature priority and raw experimental errors. None enters the conditional proof.

Differences from the first judge
I agree with report 2 on the verdict and the axis caveat. The latest wording explicitly separates leading values from uniqueness. My reading also distinguishes the continuation domain in W from the interval needed for the endpoint contradiction.
