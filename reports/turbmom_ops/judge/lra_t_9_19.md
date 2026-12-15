JUDGE REPORT  mode=DERIVATION  item=DERIV_LRA_T.md 9.19  commit=2879b4f
VERDICT: SOUND WITH LIMITS
The weight assignment, the per-component conservation argument and the A R damping form all hold. Four things are overstated or missing: the entry calls conservation exact without the grid qualification that 9.18 accepted, it cites fp49 for something fp49 does not test, its realisability check runs on the wrong nodes, and the m^G weight choice has no ledger entry or validity bound.

FINDINGS (most serious first)
 1. The realisability check is on the wrong nodes (DERIV_LRA_T.md:1734). The entry says the three θ ≥ 0 are checked "at every S1 node and angle, as θ_min in a⁵".
    - opmem.theta_min (opmem.py:73-80) loops over the S1 nodes, QQ = s1_quadrature (fp67:33).
    - The noise that F ≥ 0 depends on uses the transfer nodes alpha_quadrature(th, …) (fp67:53, quad.py:17-30). These are a different node set.
    - So the stated check does not cover the θ_k that actually multiplies NN. "F ≥ 0 if θ_k ≥ 0" holds on paper, but the guarantee as written does not reach the solver. This gap is inherited from a⁵ (9.17 answers item 4), and 9.19 relies on it.
 2. Conservation is labelled [EXACT] with no qualification (1726-1728). 9.18 answers item 3, after my 9.18 findings 5-6, already stated two conditions:
    - Conservation is exact only in the continuum. On the wall grid it depends on resolution.
    - T is shared only if all three members use one τ quadrature.
    9.19 drops both. With three different weights read from per-angle tables at |m|τ (memory.py:33-39, np.interp on S_GRID), the quadrature condition now applies to two tables, not one.
 3. The fp49 coverage is overstated (1727, "fp49, which holds for arbitrary tables"). fp49 builds Q = G @ R in every mode (assemble.py:60, ModeCache). Its G and R are random, but Q is always tied to them.
    - The two-memory case has Q = m R and G = m^G P, so Q ≠ G R.
    - Per-weight conservation needs each component (k-response, p-response, q-response) to sum to zero on its own. fp49 tests only the total.
    - On paper the component-wise identity does follow: the triad energy form is trilinear in (u_k, u_p, u_q) separately, so it vanishes for any tensor. The code mapping also matches. For member p, x = −q, y = k gives the k-response component, the same one as the k-noise.
    - The numerical check is owed (plan item 3). It should not be cited as already done.
    - I re-ran fp49 with verify_logs: OK.
 4. The m^G choice is not a full ledger item (1709, 1738).
    - It is called "a choice", but it has no ledger row, no physics justification beyond "R-independent", and no expected failure.
    - The a⁵ validity rules (9.17 answers item 4: max m ≤ 1.01, |m(TMAX5)| ≤ 1e-2, tail share) are not extended to m^G.
    - tr(W P) weights every solenoidal grid direction equally, so m^G may depend on n. The only m^G evidence is n48 (fp81 *_wP.log). No two-grid check exists.
 5. "S1 keeps m" (1712) is argued as if it followed from the leg type. ∫Q_q ≈ (∫m_q) R_q inside S1 is the A6″ scalar projection applied to a different contraction, so it is an assumption and should be labelled as one.
 6. Minor: the realisability conditions are too strict.
    - The Lyapunov form needs only F ≥ 0 and B stable.
    - θ_p and θ_q enter A, which may have either sign. Their being non-negative matters only as other members' noise weights, and the entry does not say so.

Verified on paper and in the code:
- The assignment is correct (transfer.py:7, 41-45, 107-112; memory.py:94-99). For ordered (x = p, y = q), the damping has legs Q_p, G_q P_q, Q_k†, so it carries θ_q. Q_k is the correlation leg and G_q the response leg. The other order carries θ_p. The noise NN(Q_p, Q_q)G_k† carries θ_k.
- With scalar legs the damping is θ_q Γ(R_p, P_q) R_k, which has the A R form.
- m^G = m gives a⁵.
- The m^G/m ratio from the two n48 fp81 logs is 1.06-1.19, as stated.
- Omitted limit, checked: when R ∝ P (equipartition), m^G = m, as FDT requires.

WHAT THE RESULT MAY CLAIM:
- With scalar correlation (m) and response (m^G) legs, the noise into k carries θ_k and the k-damping through the y-response carries θ_y.
- Energy is conserved per triad in the continuum.
- The damping keeps the A R (Lyapunov) form.
- F_k ≥ 0 wherever θ_k ≥ 0 at the transfer nodes.

WHAT IT MAY NOT CLAIM:
- That conservation is exact on the wall grid.
- That fp49 already verifies the three-weight case.
- That the θ_min check over S1 nodes guarantees F ≥ 0.
- That m^G is grid-converged or bounded.
- That the P weighting or S1-from-m is derived.
- No prediction is made, so nothing here is freezable as a prediction.

NOT CHECKED:
- The BKO93 RMC and test-field-model prior art (not in the repository).
- fp67, fp81 and fp89 were not re-run (run times too long; not needed for the structural points).
- No independent numerical test of the Q ≠ G R three-weight identity: my brief allows re-running committed scripts only.
