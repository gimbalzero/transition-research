# Judge GATE report, Result 99 (stored verbatim)

JUDGE REPORT  mode=GATE  result=99  commit=f79db11d8eb12c562d1960c28d35bc9f73563cb2
VERDICT: FROZEN WITH LIMITS
Two implementers would reach the same decisive verdict: the decisive runs DEF, ORA, R1 and R2 are fully defined, and the CORE SUPPORTED / REJECTED / MIXED rule is numeric. But the channel control is not a clean control of R2, and the reported R4 run has an implementation fork.

FINDINGS (most serious first)
 1. The channel control contradicts its own stated reason. R99.md says R1 and R3 are "not controls, since both remove the cap beyond y/h 0.10 and so change the channel by design". R2 does the same thing over y/h 0.10–0.35, because "Λ_u = 2.86y for y/h ≤ 0.35" is uncapped. The R98 log, lines 14–15, gives channel Λ_DNS/y of 2.76, 2.38, 2.09 and 1.82 at y/h 0.1, 0.2, 0.3 and 0.4. So channel R2 is up to about 37% longer than channel ORA at y/h 0.3–0.35, by design. Neither the discriminator nor the reservation gives an estimate for channel R2. The gate "R2 channel within 1.0 point of ORA" therefore tests a known near-wall/log-region change, not whether the core construction is harmless. If it fails, the INCONCLUSIVE comes from that change and not from Couette. If it passes, it adds nothing about the core. I ran no solve to size this.
 2. Peeking is declared but heavy. The 0.35/0.45 joins were chosen knowing Λ_DNS/2.86y ≈ 1.03 at y/h 0.4 (R98 log lines 11 and 13: 2.947 and 2.929). The 2.4 threshold for R2−R1 was set after the estimate of 3.2/3.1 was known. The estimate already puts R2 within 0.2/0.5 of ORA (R99_design.md "SEEN"). The REJECTED threshold of 1.5 has no stated source. The decisive test is therefore mainly a test of the nonlocal k response. The reservation says so ("partly seen"). It is declared, so this is a limitation, not a failure.
 3. R4 fork (reported, not gated). The text says "nut_scale ... applied to ν_t in the momentum and k equations". In cpflow.py:177–187, ν_t enters S = τ/(ν+ν_t), production ν_t·S² and diffusion. Reading A scales every occurrence, which gives production ≈ τ²/(sν_t): production falls as s rises. Reading B keeps production unscaled. The two give different R4 values. Two details are also unspecified: how k_a,DNS is interpolated (PCHIP or linear), and whether s(y) is evaluated at the owning-wall distance. The sink C_D k^1.5/Λ is left unscaled, so "energy-only" is a ν_t multiplier, not an energy change.
 4. Minor forks, probably below 0.1 point:
    - The 0.35–0.45 R2 join could be the weighted blend (1−w)2.86y + wΛ_DNS(y) or a straight line between the endpoint values.
    - The grid that is scored is not named. R98 scored n 1600 without saying so.
    - R1's cap="none" path uses 2·LW7 ≈ 2.858 (cpflow.py: LW7 = κ/(C√CK7)), while R2/R3 use 2.86 exactly, so R2−R1 crosses code paths.
    - No action is stated if DEF or ORA fails to reproduce −16.02/−14.76 or −3.88/−2.91.
 5. Baseline rule: met. In validation/turbmom_scorecard_unified.log:55–56, k-ω 2006 gives −13.3/−12.5 on Couette 509/989 (fails ±3%) and the principle gives −7.0/−6.3. Note that the 2.4-point threshold is the near-wall treatment difference. Here the solver and treatment are the same, so it is a convention, as the reservation states.
 6. Scope: nothing is held out and no rule is proposed, and both are declared. Re_τ 170/258 are diagnostic only.
 7. Freeze order: git log shows only f79db11 for R99. No R99 script, log or branch commit exists yet.

INGREDIENTS: no rule. Every choice is new: the R2 joins at 0.35/0.45, the R3 form (continuous at 0.10, slope 2.86), the R4 s(y) with joins at 0.35/0.45 and k_model frozen from R1, the `nut_scale` option, and the thresholds 1.0, 2.4, 1.5 and 3.

WHAT THE RESULT MAY CLAIM: the measured DEF−R1 cap share in cpflow D7; the frozen SUPPORTED/REJECTED/MIXED outcome for R2 against R1 and ORA in cpflow at Re_τ 509/989, labelled as a test of estimates computed from R98's logged profiles.

WHAT IT MAY NOT CLAIM:
 - a blind or held-out result, a rule, or a prediction;
 - anything about the principle/sigma solver's cap;
 - that a channel-control pass validates R2's core construction (finding 1);
 - rival E support or rejection beyond the reading of nut_scale actually implemented, which the result must state;
 - any causal claim under MIXED or from Re_τ 170/258;
 - a measured spread.

NOT CHECKED: no solver runs (none exist to verify yet). The channel R2 offset is inferred from the logged Λ/y, not computed. The discriminator's estimates were not recomputed. sigma.py was not read, nor the R98 gate reports.

---
## Parent reply
All findings were applied in the next commit, before launch:
1. The channel is now a reproduction control (DEF and ORA must match R98 within 0.1 point). Channel R1, R2 and R3 are reported only.
2. Declared in the limits.
3. R4 is fixed to reading A, with PCHIP and the owning-wall distance; it is labelled a ν_t multiplier.
4. The blend is fixed as weighted, the scored grid is n = 1600, the constant a = 2·LW7 is shared by all runs, and a failed reproduction stops the run as INCONCLUSIVE.
