JUDGE REPORT  mode=AUDIT  item=push/kaneda-shear/page.md 3h and fourth lab book entry  commit=eb300f3 (frozen plan aa6b201)
Judge: Leofric.
VERDICT: UPHELD WITH LIMITS
The frozen run and its word at look-back 2 are right and reproduce; some sentences about other ages go beyond the rule, and one of them is false.
Lines are in reports/turbmom_ops/push/kaneda-shear/page.md.

WHAT IS RIGHT
- Same test. draws_return.cpp, return_read.py and run_return.sh are unchanged from aa6b201 to eb300f3. In plan_return.md only the status line changed. The logs' command lines match run_return.sh.
- Reproduces. Reader replayed from batches.tar.gz: identical to result.log. Seed 3 rerun (2000 draws): all 250 rows identical.
- Word follows. r = .1385, e = .0126 <= .025; |r - .1326| = .006 <= .043; |r - .2448| = .106 > .043; X22 check 1.9% < 5%; no batch ran off (0/250, 0/2000).
- Own estimator: same r at all eight ages; delta-method and bootstrap errors .0041 at age 2. Dropping the 1, 5, 20 or 100 batches largest in deviation gives .137 to .142. No heavy tail (excess kurtosis 1.7).
- Own program (written for this audit: own net, linear propagator and convolution; finite pushes of +-.02 s_j on a copy of the small waves, exchange differenced centrally; same Heun and half-kick scheme, step .05; 26 880 windows). Age 1: return .239 +- .005, loss .547 (theirs .240, .547). Age 2: return .152 +- .008, loss .598 (theirs .139 +- .004, .595). The age-2 difference is 1.5 joint errors. It gives the same word: form far, pairs within .043.
- Closures: form and pairs at .5 to 2 match cut_A.log and cut_P.log; my rerun (form state to t = 16) gives .2037/.2409/.2442/.2447, and .2448 at ages 3 and 4.

FINDINGS (most serious first)
1. [decides for this sentence, not for the word] :335 "Up to age 1 the form follows the flow's return". False at .5: flow .234 +- .001, form .204 (.210 at the flow's reading time, finding 3), more than 15 errors lower. The form rises from .204 to .241 while the flow stays flat (.234 to .240). It is also a comparison at ages where the plan reads no word.
   Accept: "At age 1 form and flow give nearly the same number (.241, .240); at .5 the form is lower (.204, .234); at 2 it is higher (.245, .139). Only age 2 carries a word."
2. [limits] :302 "has not levelled off at 2, as far as can be told", :333 "still falling at 2". The rule's answer is "can't be told"; "still moving" was not granted (|D| - 3 errors = .023 < .03). "Has not levelled off" says what the rule withheld. The statistics do show a lower value at 3 (D = -.044 +- .007), but by the plan's own gate the step change at age 3 is not resolved (3 x .0081 > .015).
   Accept: "From 2 to 3 the flow's figure changes by -.044 +- .007 (one statistical error); by the rule, level or still moving can't be told. The word belongs to age 2."
3. [limits] :292-:300, the columns are not the same quantity at ages .5 and 1.5. Draw windows start at whole times, so the flow is read at half-integer times at these ages (also 2.5, 3.5). The closures were read at whole times, with windows starting at half-integer times. I reran both closures with half-integer reading times: form .2098 at .5 and .2496 at 1.5 (printed .204, .244); pairs .163 and .136 (printed .163, .137). The plan's "(the draws' windows start at whole times too)" does not secure this at half ages. Ages 1, 2, 3, 4 and the word are unaffected.
   Accept: form .210 and .250 in those rows, or a note that the two columns are read half a period apart there.
4. [limits] :302 "at .5 and 1 pairs lie well below the flow and the form lies near or on it; from 3 on the flow lies below both". The numbers support the ordering, but these are readings at ages the rule gives no word to, and "near" is not defined there. At age 3 the step error is unresolved by the rule.
   Accept: give the numbers only, with "no word at these ages". The first half of the sentence, that "pairs aren't seen to be off" belongs to age 2 alone, is supported and needed.
5. [minor] :292-:300, the errors are statistical only. The step error (the "step change" column of result.log, already doubled) is .006, .009, .003 and .010 at ages 2.5 to 4, as large as the printed errors or larger, and by the gate's measure unresolved from 3 on (3 x its error = .024 to .044). Rows 2.5 (.090) and 3.5 (.066), printed in result.log, are left out; they show the late values scatter (.090, .095, .066, .077).
   Accept: "one statistical error; step error not included, and unresolved from 3 on".
6. [limits] :304-:305 leave out two limits the frozen plan states. Section 5: "whether duration or lean makes it is open". Section 6: lean differs (-1.79 flow, -2.04 form, -1.66 pairs) and more lean gives more return; the figure is not converged in rule 7's sense and enters no score. The return/(-R12) line lessens but does not replace the first. The step error used is twice the step change (first order assumed); no step-free value is claimed or shown.
   Accept, added to :305: "Cause is not shown: duration or lean is open. Not converged in rule 7's sense; enters no score."
7. [limits] :333, :2 give the result without "this stirred flow, this net" (:333 has no scope at all; :2 has the age only).
   Accept: "Looking back 2 units, on the stirred flow at shear 1, net 17.5: ...".
8. [minor] :335 "Loss and gain differ more between flow and closures than the return does, so no single part is 'the' miss". The first half is true at age 2 (form: .21, .27 against .11; pairs: .14, .16 against .006). The second is an inference within one definition of the split, and needs "at age 2".
   Accept: "At age 2, in this split, loss and gain differ more than the return does; which part makes the miss isn't shown."
9. [minor] :332 omits "on all waves but the streak" and w = 0 at the window's start. As written w could include the streak's own wave.
10. [minor] :298-:299 form .245 at ages 3 and 4 is in no committed log (the cut logs stop at 2). My rerun gives .2448, so the number is right. logs/ret is not listed in tools/verify_logs.py (research rule 7).
11. [minor] The spread between the 8 seeds at age 2 is wider than the batch error says (chi2 13.9 on 7, about 5%; seed-mean error .0057 against .0041). With .0057, e = .018, still under .025; word unchanged. Other ages: 6.8 to 12.

WHAT THE RESULT MAY CLAIM: with the streak held and the push raised, looking back 2 units, on the stirred flow (shear 1, net 17.5, viscosity .10): return/R22 .139 (e = .013); the form's .245 is too large beyond e + .03; pairs' .133 is not seen to be off. As description: the flow's figure at 2 is lower than at 1.
WHAT IT MAY NOT CLAIM: a word at any other age; that the flow is, by the rule, "still moving"; that the form follows the flow up to age 1; cause, or that the return makes the form's miss; that pairs have the balance right; a step-free or rule-7 converged value; anything about other nets, shears or flows.

NOT CHECKED: the step run (seed 9) and seeds other than 3 not rerun (replayed from their batches only). Known answers, pilot and known4 not rerun (the gates reproduced several). verify_logs.py not run: it does not cover these scripts. Gate 1 not read, so ":334 My first plan ..." is unchecked. My program shares the scheme's order and step .05, so it does not test the step error. Reading B not rerun. Date and order of the run against the freeze rest on commit history; done.log is not committed. No sealed, scores, exam or CLOSED file, and no listed data directory, was opened.
Repository unchanged (git status clean). At most two compute processes at a time (apart from one 0.3 s trial), all mine, all finished. My temporary directory aud_out/leofric.lzYn1T (with my program and its output) is removed.
