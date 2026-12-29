JUDGE REPORT  mode=GATE (balance derivation included)  item=v4 carry reading (carry_lines.md)  commit=4e8bef225

GATE: OPEN WITH NAMED CHANGES. The balance and the program are right and the runs may go as coded; what is wrong is what two of the words and their next steps say, and those must be corrected in the file before any value is read.

Claims: 1 upheld. 2 identity upheld; "split not arbitrary beyond the marks" only partly. 3 not upheld as written. 4 upheld with limits. 5 not upheld.

NAMED CHANGES (before the runs are read)
 a. "Handing on" must be named for what it is, and its consequence (size by size) withdrawn or separately justified (finding 1).
 b. "No missing loss" must not turn "a gap was not shown" into "no gap"; its consequence must follow only from what was shown (finding 2).
 c. The words and next steps must claim no more than the list under WHAT THE RESULT MAY CLAIM (findings 3, 4, 5).
 d. The sentence "Made-up runs give each word right" must match its log (finding 6).
 e. "What it can't say" must cover finding 8.

FINDINGS (paths under reports/turbmom_ops/push/v4-mean-and-swirls/)

1. DECIDES. "Handing on" (waves on waves into waves) is not passing to other sizes. It is exactly transport across y: its summed contribution to dS/dt is 2<sin y w_x w_y^2>, nonzero only because the weight cos y varies. Derivation: Q(w, -(w.grad)w) = 2<cos y (w.grad)(w_x w_y)> = 2<sin y w_x w_y^2>. Own check (32^3, random waves |k_i|<=3): program f[9] = -6.771684e-03, separate full-FFT route -6.771684e-03, third moment -6.771684e-03. Transfer between sizes cancels in the unweighted sum, so it cannot produce this share. carry_lines.md, verdict table: "handing on -> the lead goes to version 5 (size by size)" does not follow. A cascade that drains the waves would act through the kept terms and be read as "indirect". The per-wave-number table shows redistribution among sizes, but its sum is this transport term.

2. DECIDES. "NO MISSING LOSS" fires when gap/restricted less its bar is under .05 (carry_read.py word()). That is failure to show a gap of .05, not absence of one. The committed pilot bar on gap/restricted is .063 (logs/carry_pilot_bars.log.txt), so a true gap near .10, two bars above zero at that precision, gets this word. The table then says "Section 8 is withdrawn ... a memory for momentum isn't what this model lacks here". The bar check on shares is also skipped for this word, and there is no bar limit on the gap itself.

3. LIMITS (decides the wording). A share is not a mechanism. Pressure share = D_full/S_full / gap, where D is a budget term of the full flow alone; the restricted run enters only through the gap in the denominator. The share is exact bookkeeping, but:
 - it can exceed 1, or be far above .5 merely because the gap is small, while the kept terms move the other way. PRESSURE still comes out with indirect as low as minus half the pressure share (abs(v[j]) <= .5*v[i]), for instance pressure 1.8, indirect -0.8, handing on 0;
 - it says nothing about what the flow would do without the term, or whether a model supplying it would close the gap: the kept terms respond;
 - "indirect" is one minus the other two. It holds differences in production-side pressure, the streak and roll terms, ww into the x-mean, viscosity, and the small storage residual. It can be large from kept terms responding, or from a dropped share being negative (dropped term builds S). It does not show "what is dropped doesn't end the momentum", nor that it "changes which swirls live", nor that version 4 should go "back to energy, not memory". Those are hypotheses the number does not test.
 - "pressure": "The memory in version 2.2 has to deliver this very term ... exact demand with its sizes" overreaches. It is a measured size in one low-speed periodic box, not an exact demand.

4. LIMITS. Pressure kept whole mixes redistribution between components (pressure-strain) with transport across y by pressure: f[10] = strain 2<p cos y (d_y w_x + d_x w_y)> plus a transport part carried by sin y (-2<p sin y w_x>, sign convention aside). On my random field they were comparable and opposite (+7.3e-2, -4.2e-2; illustrative only, not the developed flow). The word "pressure" cannot say which. The stated reason, that the cut isn't unique, is weak for the xy component: the usual alternative (deviatoric) differs only on the diagonal.

5. LIMITS. Choices not listed among the marks:
 (i) "loss" = production by the instantaneous plane mean b', including its fluctuations. Using the time-mean shear would move a correlation between production and the kept terms, and change G, the gap and every share. carry_lines.md says only u = b + r + w.
 (ii) Normalising by S (G = P/S) is named only as "the choice of S". S differs between the two flows (S = 1 - nu A, and A differs), so the gap per S and a gap in P are different numbers.
 (iii) The weight cos y decides how much any transport term counts (findings 1, 4).
 Nothing forces (i).

6. LIMITS. carry_lines.md says "Made-up runs give each word right"; logs/carry_cases.log.txt has a BAD line (MIXED read as unconverged). The log itself reproduces byte for byte.
 The blemish: the net line is a sound two-bar test, not too strict in kind. With identical truth in both nets, my repeat (300 draws) gives false "share moves" in 10% of the large-share MIXED case, 8% of the made-up PRESSURE case and 3% of a small-gap case. It errs toward no word, which is acceptable. It is loose in another place: the .1 limit on share bars applies only to 32^3; the 48^3 bar E is uncapped, so a noisy fine run widens its own tolerance hypot(E,e) without limit.

7. LIMITS. Convergence and replay. Only the word and the three shares are compared between 32^3 and 48^3; loss rates, gap and terms get no net line, and .1 absolute on a share is looser than research rule 7 (2%). The values are screen-grade unless shown otherwise. tools/verify_logs.py skips both carry scripts ("no .log": logs are logs/*.log.txt, not beside the stem). Direct re-runs of carry_checks.py, carry_cases.py and the pilot --bars (blocks 50, 100, 200) match their committed logs exactly. No time-step comparison is in the lines.

8. LIMITS. "What it can't say" omits: handing on is spatial transport only; pressure includes transport; the shares are of one weighted moment (cos y) and say nothing on normal stresses or other parts of <uv>(y); G = P/S is not a memory time and no fluid is followed; why production differs (<vv> or shear) is not separated; a run's restricted state may be one of several lasting states, or die.

9. MINOR. No guard if the restricted run relaminarises: S, production and terms go to 0, the ratio of means silently keeps the live stretch plus the decay, and no status says so.

10. MINOR. carry.py, re-launch of a finished job: UnboundLocalError on n at the final savez (reproduced at 16^3; data not overwritten). run_carry.sh prints CARRY DONE whatever the jobs did. Resume of an unfinished job is bit-identical (16^3, 50 then 60 units against 60 straight, all arrays equal); no committed log shows this.

11. MINOR. Text "no other share is larger than half of it" against code using absolute values; the code governs, and the text should not be read as signed.

12. LIMITS. Freeze order: lines, program and pilot bars are one commit (18:55 UTC), two to three minutes after the pilot files (18:52-18:53). The marks cannot be shown to precede the bars, and share bars scale with share and gap, so they carry some size information. "Values not looked at" is not verifiable. The one inference drawn (handing on small) is declared.

CHECKED AND FOUND RIGHT
 - Restricted solver drops exactly ww into waves (copies.py rhs with xmean); ww into the x-mean is kept.
 - b, r, w pairs complete; (b,b) vanishes since b_y = 0; force drops out of dS/dt identically; plane-mean tendencies add nothing; TERMS indices 9, 10 and shares 4, 5, 6 are matched correctly.
 - f[9], f[10] agree with a separate FFT/Poisson route (-3.069074e-02 both for pressure).
 - gap = D_full/S_full + (kept per S, full less restricted) follows from the terms summing to zero; unique for this split and this normalisation. Production by a second route: 7e-17.
 - Jackknife on the final ratios keeps correlations within a block; independent full and restricted runs; bars are 2 standard errors; the sum check is 4 standard errors, as the text says ("2 bars"). Slow changes longer than about 200 units would not be in the bars (only 10 blocks of 200 per model).
 - Every word can be produced by the program; HANDING ON is physically a small third moment, as the file half says.

WHAT THE RESULT MAY CLAIM (safest wording; all "in this box, at this viscosity, two starts, screen-grade")
 - gap shown: "production per unit of S is higher in the full flow than in the restricted one by X +- bar."
 - pressure: "in the full flow, the whole pressure of waves on waves into waves (redistribution and transport together) takes from S an amount that is X of the difference in that rate. Not shown: that its absence causes the difference."
 - handing on: "the same for transport across y of <w_x w_y> by the waves. Nothing about sizes."
 - indirect: "the difference is mostly in terms both models keep. Why they differ is not shown."
 - mixed: "this split singles out no term." 
 - no missing loss: "no difference of at least .05 of the restricted rate was shown at this precision"; only if the bar excludes .05 may it be said there is none that large.
WHAT IT MAY NOT CLAIM
 A cause; a memory time or its absence; a demand on a rule; anything about passing to smaller sizes from the handing-on share; anything about walls, other speeds, boxes or flows.

NOT CHECKED
 Pilot values (deliberately not opened; only --bars output, file times and one log header line). No runs of the lines. Cost estimate. Whether 32^3/48^3 resolve this flow. The two arXiv statements and the two searches. page.md sections other than by reading (2 and 8 not re-derived). requirements.md beyond its first part. No sealed or closed file opened.
 Computations were short scripts of mine calling carry.terms and carry_read.jack (removed afterwards; the method is stated in findings 1, 4, 6, 10); nothing in the worktree was written.
