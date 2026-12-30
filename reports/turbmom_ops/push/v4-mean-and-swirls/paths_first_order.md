# Version 2.2's equation to the first order beyond pairs, a second derivation (Solvor, 30 December 2026)
**CAUTION: the section "Numbers" holds the values that version 9's lines ([paths_lines.md](https://github.com/gimbalzero/transition-research/blob/claude/v9-chances-in-motion/reports/turbmom_ops/push/v9-chances-in-motion/paths_lines.md), pushed 04:20 UTC, before mine) are meant to test. Whoever gates or changes those lines shouldn't read it first.**

**Unjudged. Agrees with version 9's derivation in every term (section "Comparison", added after both were pushed).** The rest was written before opening version 9's `paths_*` files or numbers; Ada's question of 04:23 UTC. From version 2.2's equations only: [next-form](../next-form/page.md), (2) to (7), judged there. Seen before: version 9's older crowd pages, with K and L. Programs `programs/paths/`; logs [check](logs/paths_first_order.log.txt), [crowd](logs/paths_crowd.log.txt). No flow run.

**Setting** (version 9's crowd_lines.md): no mean flow, settled, energies R_q = E_q P_q given, loss n_q (there q²), P_q = 1 - qq^T/q². With no main flow L_k = -n_k, waves stand still, B_w = -(n_w - n_k). C_q(t,r) = G_q(t,r) R_q.

## Derivation
**1. Look-back integral.** T = int_0^oo G_k x G_p x G_q sigma dtau, sigma fixed by the energies. To lowest order G_k = exp(-n_k tau) P_k, so T0 = sigma/D, D = n_k + n_p + n_q. If (3) reads dG_k/dtau = -n_k G_k + M_k(tau), M_k of first order in E, then G_k's change is int_0^tau exp(-n_k(tau - t')) M_k(t') dt', and with lam = n_p + n_q

    X = sum over the three legs of  M~_k T0,    M~_k = int_0^oo exp(-lam tau) M_k(tau) dtau                    (a)

(the 1/D from the outer integral is the one in T0). A stirring white in time doesn't enter.

**2. Inner integrals.** Partner q, bent swirl m = k + q; a = n_q, b = n_m, K = n_k; v = P_q k, s = v.k, w = P_k q; ages x = r - s before and y = t - r after the bend:

    c_q(t,t) = E v (1 - e^-a(x+y))/a
    c_q(t,r) = E v [ (1 - e^-ax) + (1 - e^-ay) ]/a           the shift made before r and after it
    c_q(r,t) = E v ( e^-ay - e^-a(x+y) )/a
    j(r)     = P_m q (1 - e^-by)/b

**3. The three pieces** (D = lam + K, A = lam + a, B = lam + b; sum over all q, both signs):

    loss h :     - 2 E s w w^T / ( m² D (D+a) )
    scattered S: - E (b - K) [ 1/(D+a) + 1/(B+a) ] / (B D)   P_k P_m [ s + v q^T ] P_k
    nudged Z:    + E (a - K) / (D A (A+b))                    P_k [ v (P_m q)^T + P_q P_m q q^T ] P_k

The first term of (7), taken as - c q^T after the judge's correction, falls out of the sum over q and -q (v and a don't change, q does).

**4. What can be read off.** Large slow partners (q -> 0): w²/m², b - K and s P_m q-terms vanish, so carrying gives nothing. All losses equal: S and Z vanish, h alone is left. Transfers sum to zero over the three legs, since each piece acts on one T.

## Check: the equations solved in time
Six waves with unequal energies (the edges of a tetrahedron, both signs), loss k²/2, equations (2) to (7) stepped in age with full answers inside; swirls bent out of the six answer linearly (that changes the next order only). (T - T0)/coupling² against the formula, as a share of the correction:

| coupling² | .02 | .01 | .005 | pairs joined to zero |
|---|---|---|---|---|
| miss | .0539 | .0278 | .0142 | .0018, then .0005 |

The miss halves with the coupling squared, and what is left falls fourfold: the formula is the equations' first order. Two age steps agree to 1e-4. *Same hand, so a misreading of (2) to (7) would be in both.*

## Numbers
Read along P, X.P/P.P; ball radius 4, n = 12; the same to the last digit but one from n = 4, and within .001 at radius 5. Swirls may be bent out of the ball. "Exact" is K + L of version 9's judged crowd page.

| trio, energy | h | S | Z | X | K | exact, K + L |
|---|---|---|---|---|---|---|
| 1, U1 | -.300 | -.099 | -.010 | **-.409** | -.386 | -.396 |
| 1, U2 | -.094 | -.030 | -.005 | **-.129** | -.158 | -.141 |
| 2, U1 | -.473 | -.150 | -.018 | **-.641** | -.401 | -.362 |
| 2, U2 | -.150 | -.047 | -.008 | **-.205** | -.200 | -.186 |
| 3, U1 | -.048 | -.015 | -.005 | **-.069** | +.062 | +.853 (radius 4, not settled) |
| 3, U2 | -.017 | -.005 | -.002 | **-.024** | -.062 | -.002 |
| 4, U1 | -.082 | -.029 | -.003 | **-.114** | -.168 | -.339 |
| 4, U2 | -.027 | -.009 | -.001 | **-.038** | -.071 | -.081 |

My energy per wave (U/n³ in each of the two directions, partners of both signs) is version 9's: checked below. X - K is what paths add, to be held against L.

**No conclusion here:** whether paths stand in for the loop is for version 9's lines, on its own measure (all three transfers, not only along P), once gated.

## Comparison with version 9 (added 04:30 UTC, after both were pushed: mine b90fdae9f, theirs d77841344)
| Term | Tensor | Age function |
|---|---|---|
| h | same | same |
| S | same | same: their three integrals give my bracket |
| Z, first term | theirs with the corrected sign, mine left out: zero over q and -q | same |
| Z, second term | same | same |
| trio integral | theirs G x C x C with C = G U, mine G x G x G with sigma(R): one thing in a settled state | same |

*In numbers,* their program and mine on all eight cells, n = 4, radius 4, three transfers each ([log](logs/paths_compare.log.txt)): equal to about four digits in trios 1, 2 and 4, to .4% in trio 3. Theirs steps in age and moves toward mine when the step is halved (trio 3, U1: 1.8% off at their usual 240 steps, .4% at 480); mine has no step.
**No difference is left, so nothing goes to a judge from the comparison.** Two hands agree on what version 2.2's equations say; both read the same page, so an error *in that page* would not show here.
*Named by version 9:* 2.2 leaves out D in C = G R + D, which would enter the trio integral at this same order. Neither of us has it.

## Choices
None in the equations beyond 2.2's own listed gaps. Read along P, energies held, the four trios and two spectra: version 9's.
