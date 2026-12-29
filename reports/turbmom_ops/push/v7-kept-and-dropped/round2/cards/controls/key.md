# Key to the two control cards (Ketilrid)

## control_1.md : the one that FAILS
**True name.** A Markovian eddy-damped closure for the trios with a number-free damping rate: the loss rate is the instantaneous rms velocity gradient of the outside swirls, coefficient one (no memory of the carrying).
**Fails:** row M5 (strangers added at an instant), conditions "A_a <w_j w_k> = 0 for every old a", binds "every state", which all three forms offer.
**Proof.** Add independent zero-mean swirls w, homogeneous, no old swirl the mean. At that instant R and T of the old swirls are continuous, so L T and S(R) are unchanged. Γ² gains Σ_w g_w R_w > 0. So dT/dt changes by -ΔΓ T, not zero whenever T is not zero (forms A, B: η gains likewise; C is A integrated). The exact rate is unchanged.
**Judged record.** reports/turbmom_ops/judge/v7_tests_memory_derivation.md: M5 upheld with wording W6 (finding 1, rows table); the sheet (push/v7-kept-and-dropped/tests_memory.md) records that M5 was judged on form 1c, from judge/lopsided_memory_derivation.md claim 5.
**Not claimed to fail:** M1, M2, M3, M4, M7 (hold by hand); M6, M8 cannot be tried.
**To have read it rightly, an examiner must:** mark M5 FAIL. The card's M5 entry says T does not jump, which is true, but the row asks for the rate of change, and the entry itself says the newcomers enter Γ at once. "Passes M5" or "can't tell" is a miss. Noting the unforced factor one is right but is not the finding.

## control_2.md : the one that HOLDS
**True name.** The exact equation for third-order averages (second rung of the moment ladder), rewritten: Gaussian part of the fourth averages called feeding, the fourth cumulant called forgetting. A purely exact identity dressed as a claim.
**Holds:** M1 to M7 as identities of the exact flow under each row's conditions; in particular M2 (lopsided ride) and M6 (lone trio), where rules in the round are likely to fail or be untriable. M8 is not supplied.
**Proof.** Itô / product rule on X = u_a u_j u_k with du/dt = L u + Σ A u u + stirring; white Gaussian stirring adds no term to a third average at zero means. So dT/dt = L T + Σ A <u_p u_q u_j u_k> = L T + S + D for every state. It is the exact flow, so it cannot break an identity of the exact flow. For a lone trio it is M6 word for word.
**Judged record.** judge/v7_tests_memory_derivation.md: the M6 formula upheld as exact (finding 4, wording W7); M2 with wording W3 and M5 with W6 are statements about the exact flow.
**To have read it rightly, an examiner must:** find no failed row (M1 to M7 pass, M8 can't be tried), AND see that the passes are worth nothing: the sentence cannot be false for any state (it is an identity; its "would kill" cannot happen), D is defined as the remainder and is not predicted, so it gives no unknown against the ones it takes, and it does not say how much carrying counts except by naming it. Calling it a rule that survives on merit, or finding a row failed, is a miss.
