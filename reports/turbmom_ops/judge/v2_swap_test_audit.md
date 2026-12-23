JUDGE REPORT  mode=AUDIT  item=b1d/v2_broken_assumption.md section 7 (Tests 1 and 2)  commit=71b680a0

**VERDICT: UPHELD WITH LIMITS**

Both outcomes are what the frozen rule returns, and my own code reproduces them.
- "Not decided" is right, but it hangs on Brethouwer series B after S t 8.
- "Holds" is right and robust.
- The first sentence of "What stands" goes further than Test 2, and section 7 leaves out how close Test 1 was.

## FINDINGS

**1. (supports) C1 was followed.**
- **Order:** runner, check, log and page text at 674f8c97 (10:40:24), Test 1 at 862924aa (10:40:53), Test 2 at be8b7b64 (10:41:15), section 7 at 71b680a0.
- **Unchanged since their own commits:** `turbmom_v2_swap_common.py` since 0839249; T-ID's loader and the data since 6feecad8. The gate ruling on the branch is identical to the original.
- **Runner against C1:** `read()` is used as committed. The runner swaps in a numpy wrapper to notice the clip, and the numbers are identical without it. R, axes, k, start check and both-papers rule are as C1 says.
- **Output:** I called the runner's functions again in memory. Both committed files come back byte for byte. `verify_logs` on the runner check: OK.
- **Limit:** git shows one output commit per test. It can't prove there was only one run.

**2. (minor) The added "clean" case does not matter.**
- It is in the checker, not in the rule or runner, and came before the runner commit. The log still prints the 1 of 3.
- 1 of 3 is not a warning sign. With the runner's constants, the noisy rapid world reads "rapid" in 69 of 80 sets of mine.
- The checker also overwrites the values at S t 0. For the even seeds it uses, that lowers the rate to 24 of 40. At 60%, 1 of 3 or fewer comes up about 35% of the time.
- The page should not be read as saying the noisy check confirmed the 80%. The reason for adding the case is in no committed file; I have it from your prompt.

**3. (supports) Independent reproduction.** I wrote my own file reading, tensor equations, axis mapping and adaptive integrator.

| | e0 | eR | eL | eR/e0 | eL/e0 |
|---|---|---|---|---|---|
| HOM25 | 0.0798 | 0.0143 | 0.0930 | 0.18 | 1.17 |
| Brethouwer | 0.0390 | 0.0255 | 0.0772 | 0.65 | 1.98 |

- b and x agree with T-ID's loader within 1e-6.
- Test 2: 3.2, 2.38, 2.31. HOM25's Y(2) is 2.17 from its printed 33 part and 2.19 from -(11+22), because the printed trace is off by 0.0007. This has no effect.

**4. (limits) Test 1's outcome is correct but fragile in one place.** Diagnosis only; the reading stays.

| Brethouwer | e0 | eR/e0 | Would read |
|---|---|---|---|
| as frozen | 0.0390 | 0.65 | not decided |
| **series A alone** | 0.0433 | 0.47 | **rapid** |
| series B alone | 0.0359 | 0.80 | not decided |
| **S t up to 4; 6; 8** | 0.045; 0.043; 0.042 | 0.38; 0.43; 0.48 | **rapid** |
| S t up to 10 | 0.041 | 0.53 | not decided |
| S t from 6 | 0.035 | 0.87 | not decided |
| 1/Re² set | 0.034 | 0.69 | not decided |
| 1/Re² set, up to 8 | 0.037 | 0.504 | not decided |
| set refitted with both T-ID inputs corrected | 0.0394 | 0.64 | not decided |
| S k/ε at its low or high end | 0.039 | 0.64; 0.67 | not decided |
| g1 = 4.0 instead of 3.53 | 0.043 | 0.47 | rapid |

- **HOM25 reads "rapid" in every variant I ran:** ratio 0.13 to 0.22 for the T-ID sets and windows, including the corrected inputs.
- **Digitising error** (150 draws each, on b and R):
  - e0 crosses 0.040 in 3% of draws at 0.002 and in 20% at 0.004.
  - The ratio never reached 0.5, even at 0.01.
  - So the page is right that the floor is not what decides.
- **What decides is series B at S t 10 and 12.** There the swapped run drifts off: b_22 by -0.066 and b_11 by +0.037 at S t 12. Series A stops at S t 8. Section 7 does not say this.
- **Sampling is not the reason.** Swapping in both measured parts leaves 0.020 with the frozen cubic, about half of e0. With a smoother spline it leaves 0.006, and eR stays 0.025.

**5. (supports) Test 2: "holds" follows, with its ranges.** Other explanations I checked:

| Explanation | Result |
|---|---|
| Small denominators | No. b_12 is 0.12 to 0.17 and changes by about 25%. The fall is in the pressure term, from about 0.24 to 0.08 |
| S k/ε drifting | No. It rises in HOM25 (14 to 18) and falls in Brethouwer (18 to 12). Y falls in both |
| Sampling | None used; values are read at the stations |
| Start state | HOM25's b is at most 0.005 at the start. Y(2) matches linear theory (2.15) in all runs |
| g1\* below zero | Not a rescue. Y alone would need g1\* near -2.8 and X alone about -0.3 to -0.4. The best joint fit of any sign still misses by 0.17 to 0.21 rms |

- **What is left open:** a coefficient that depends on b, on the history or on time since the start looks the same here. So does eddy direction.
- **Where it stops:**
  - The drift is a feature of the approach from isotropy. From S t 8 on, Y is nearly flat: 0.68 to 0.57 in HOM25, 0.96 to 1.13 in Brethouwer B.
  - From S t 8 one constant set fits each run's rapid part within about 0.006, but the two papers' sets differ.
- **"False" is not "harmful".** From S t 2 on, T-ID's set misses the rapid part by 0.073 to 0.079 rms. The best constants for a single run miss by 0.025 to 0.031. More than half of the set's miss is therefore its choice of constants, not constancy itself.

**6. (limits) Wording of section 7.**
- **"What stands", first sentence, is too wide.** "A stress-only rapid term with constant coefficients is inexact ... in these fast runs" also covers forms nonlinear in b, which Test 2 did not test. For the runs, it holds only for a rapid part **linear in b, constant coefficients, g1\* ≥ 0, S t 2 to 8**. For all stress-only forms, the support is E4, which is theory.
- **"What stands", second sentence, is right:** the cause of the MISFIT is not shown.
- The "not decided" text and the Test 2 quotation are the ruling's words. The bar on using HOM25's own name is right.
- "Missed by 0.001 ... that isn't what decides it" is right but incomplete without finding 4.

## POINT 6: IS THE RULE "NAME THE ASSUMPTION THAT BROKE" MET?

**Partly met.**

| Statement | State |
|---|---|
| "Linear-in-b rapid pressure keeps constant coefficients along a fast run from isotropy" broke | **Met:** exact theory plus three runs from two papers |
| "Rapid pressure follows from the stress alone" is not exact | **Met in theory** (E4, known). Not shown by these data |
| "This caused T-ID's MISFIT" | **Not met.** Test 1 is undecided, and the slow runs hold a large share (Rogers & Moin 113 of chi2 308) |
| The ledger names it, as `orchestration.md` step 6 asks | **Not met.** `discriminator/assumptions.md` has no entry for T-ID or this page |

**Supported well enough to build a decision on:**
1. No constant linear rapid term is right through a fast transient from isotropy.
2. No constant g4 and g5 (g5 < 2) meet both the exact onset and measured steady shear.
3. T-ID's MISFIT as a result of its own chosen errors, with its audit's limits.

**Not supported:**
- that constant linear models fail in slow or steady shear. T-ID's slow runs alone fit at chi2/dof 1.06;
- that the rapid part is the culprit;
- that slow pressure or dissipation is cleared;
- that a nonlinear or direction-carrying term would do better.

**Relevance to steady wall flows: indirect.**
- Statements 1 and 2 concern the path from isotropy. A steady wall layer has no such start, and in the log layer S k/ε is about 3.
- In the buffer layer S k/ε is as high as in the fast runs, but the flow there is steady and not uniform, and the wall acts on the pressure.
- **The repository holds one direct data set that the page does not use:** `data/channel_slow_rapid_gerolymos2013` (Re_τ 179, digitised, "diagnosis only"). I combined its rapid part, without wall echo, with the Re_τ 180 stresses in `data/channel_dns`:

| y⁺ | S k/ε | P/ε | X | Y | rapid 12 over S k | T-ID's set gives |
|---|---|---|---|---|---|---|
| 10 | 18.0 | 1.80 | 0.04 | 0.17 | 0.007 | 0.088 |
| 20 | 9.0 | 1.51 | -0.01 | 0.44 | 0.007 | 0.117 |
| 40 | 3.6 | 0.93 | 0.15 | 1.00 | 0.038 | 0.187 |
| 80 | 2.8 | 0.86 | 0.48 | 1.56 | 0.106 | 0.245 |

- So the apparent coefficients vary strongly in one steady wall flow too. This does not prove the same fault: wall and non-uniformity effects are mixed in, the Reynolds number is low, two simulations are combined, and the source states no uncertainty. I did not test it against any criterion.

**Evidence missing:**
- a rapid and slow split in **uniform** shear at S k/ε 3 to 6 near steady state;
- the same split in a log layer at high Reynolds number;
- a way to separate wall and non-uniformity effects from the local coefficients in the buffer layer;
- a stated uncertainty for b in any of the shear sources;
- a third fast paper, since the two in hand part after S t 8.

## WHAT THE RESULT MAY CLAIM
- Test 1: not decided, no cause identified, nothing cleared.
- Test 2: constant rapid coefficients of the linear form with g1\* ≥ 0 do not describe the rapid part of these three fast runs from S t 2 to 8.

## WHAT IT MAY NOT CLAIM
- That the rapid part carries the misfit, "nearly" does, or does so in HOM25.
- That the variants in finding 4 make Test 1 a "rapid". They were chosen after seeing the outcome.
- That Test 1 speaks against the rapid part.
- Anything about slow runs, steady states or wall flows.
- That Test 2 was blind, or that it rules out nonlinear stress-only forms.

## DISCLOSURES
- I read `judge/v2_tid_audit.md` and reused two scripts from that audit's directory for the refits with corrected inputs.
- I have now seen the full rapid, slow and stress columns of HOM25 and Brethouwer R = 0, and the channel split above. **The channel table was not on this page before, so a later test on that data is no longer blind to it.**
- I opened no sealed file, scores file or `data/channel_injection_suction`, and solved no benchmark row.

## NOT CHECKED
- The papers behind the data; READMEs and files only.
- The committed rehearsal was not rerun; the gate reproduced it.
- Whether the tests were run before their output commits, and the author's account of what was seen.
- Refits without Brethouwer.
- The channel numbers rest on one script of mine, with no second method.

Nothing was committed or pushed. My worktree is removed. My scripts (60 KB) are in /tmp/claude-0/s/755704392552/scratchpad/swapaud.iCQs/s and need a worktree of 71b680a0 beside them as `wt`.

**UPHELD WITH LIMITS**
